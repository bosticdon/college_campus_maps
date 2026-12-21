"""Minimal HEIC (iPhone) -> JPEG: parse meta, pull grid tiles, decode with ffmpeg, stitch with PIL."""
import struct, sys, subprocess, io, os, tempfile
from PIL import Image

def boxes(b, start, end):
    i = start
    while i < end:
        size, typ = struct.unpack('>I4s', b[i:i+8]); hdr = 8
        if size == 1: size = struct.unpack('>Q', b[i+8:i+16])[0]; hdr = 16
        if size == 0: size = end - i
        yield typ.decode('latin1'), i + hdr, i + size
        i += size

def parse(b):
    meta = next(((s, e) for t, s, e in boxes(b, 0, len(b)) if t == 'meta'))
    ms, me = meta[0] + 4, meta[1]
    info = {'items': {}, 'loc': {}, 'props': [], 'assoc': {}, 'refs': [], 'primary': None}
    for t, s, e in boxes(b, ms, me):
        if t == 'idat':
            info['idat'] = s
        if t == 'pitm':
            v = b[s]; info['primary'] = struct.unpack('>H', b[s+4:s+6])[0] if v == 0 else struct.unpack('>I', b[s+4:s+8])[0]
        elif t == 'iinf':
            v = b[s]; p = s + 4; n = struct.unpack('>H' if v == 0 else '>I', b[p:p+(2 if v == 0 else 4)])[0]; p += 2 if v == 0 else 4
            for tt, ss, ee in boxes(b, p, e):
                iv = b[ss]
                if iv >= 2:
                    if iv == 2: iid = struct.unpack('>H', b[ss+4:ss+6])[0]; q = ss + 8
                    else: iid = struct.unpack('>I', b[ss+4:ss+8])[0]; q = ss + 10
                    info['items'][iid] = b[q:q+4].decode('latin1')
        elif t == 'iloc':
            v = b[s]; p = s + 4
            a, c = b[p], b[p+1]; p += 2
            osz, lsz, bsz = a >> 4, a & 15, c >> 4; isz = c & 15 if v in (1, 2) else 0
            n = struct.unpack('>H' if v < 2 else '>I', b[p:p+(2 if v < 2 else 4)])[0]; p += 2 if v < 2 else 4
            rd = lambda sz, p: (int.from_bytes(b[p:p+sz], 'big') if sz else 0, p + sz)
            for _ in range(n):
                if v < 2: iid = struct.unpack('>H', b[p:p+2])[0]; p += 2
                else: iid = struct.unpack('>I', b[p:p+4])[0]; p += 4
                cm = 0
                if v in (1, 2): cm = b[p+1] & 15; p += 2
                p += 2  # data ref idx
                base, p = rd(bsz, p)
                ec = struct.unpack('>H', b[p:p+2])[0]; p += 2
                ext = []
                for _ in range(ec):
                    if isz: _, p = rd(isz, p)
                    off, p = rd(osz, p); ln, p = rd(lsz, p)
                    ext.append((base + off, ln))
                info['loc'][iid] = ext; info.setdefault('cm', {})[iid] = cm
        elif t == 'iref':
            v = b[s]; p = s + 4
            for tt, ss, ee in boxes(b, p, e):
                w = 2 if v == 0 else 4; q = ss
                frm = int.from_bytes(b[q:q+w], 'big'); q += w
                cnt = struct.unpack('>H', b[q:q+2])[0]; q += 2
                to = [int.from_bytes(b[q+k*w:q+(k+1)*w], 'big') for k in range(cnt)]
                info['refs'].append((tt, frm, to))
        elif t == 'iprp':
            for tt, ss, ee in boxes(b, s, e):
                if tt == 'ipco':
                    for pt, ps, pe in boxes(b, ss, ee): info['props'].append((pt, ps, pe))
                elif tt == 'ipma':
                    v = b[ss]; fl = int.from_bytes(b[ss+1:ss+4], 'big'); q = ss + 4
                    n = struct.unpack('>I', b[q:q+4])[0]; q += 4
                    for _ in range(n):
                        if v < 1: iid = struct.unpack('>H', b[q:q+2])[0]; q += 2
                        else: iid = struct.unpack('>I', b[q:q+4])[0]; q += 4
                        k = b[q]; q += 1; lst = []
                        for _ in range(k):
                            if fl & 1: x = struct.unpack('>H', b[q:q+2])[0] & 0x7fff; q += 2
                            else: x = b[q] & 0x7f; q += 1
                            lst.append(x)
                        info['assoc'][iid] = lst
    return info

def item_data(b, info, iid):
    if info.get('cm', {}).get(iid) == 1:
        return b''.join(b[info['idat']+o:info['idat']+o+l] for o, l in info['loc'][iid])
    return b''.join(b[o:o+l] for o, l in info['loc'][iid])

def hvcc_annexb(b, ps, pe):
    p = ps + 22; n = b[p]; p += 1; out = b''
    for _ in range(n):
        p += 1; cnt = struct.unpack('>H', b[p:p+2])[0]; p += 2
        for _ in range(cnt):
            ln = struct.unpack('>H', b[p:p+2])[0]; p += 2
            out += b'\x00\x00\x00\x01' + b[p:p+ln]; p += ln
    return out

def sample_annexb(d):
    out = b''; p = 0
    while p < len(d):
        ln = struct.unpack('>I', d[p:p+4])[0]; out += b'\x00\x00\x00\x01' + d[p+4:p+4+ln]; p += 4 + ln
    return out

def prop(info, iid, typ):
    for x in info['assoc'].get(iid, []):
        pt, ps, pe = info['props'][x-1]
        if pt == typ: return ps, pe
    return None

def decode_items(b, info, ids):
    # concatenate all tiles as frames of one stream (same hvcC) and decode in one ffmpeg call
    stream = b''
    hv = prop(info, ids[0], 'hvcC')
    for i in ids:
        stream += hvcc_annexb(b, *prop(info, i, 'hvcC')) + sample_annexb(item_data(b, info, i))
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, 's.hevc'); open(src, 'wb').write(stream)
        subprocess.run(['ffmpeg', '-v', 'error', '-f', 'hevc', '-i', src, '-vsync', '0', os.path.join(td, 'f%04d.png')], check=True)
        return [Image.open(os.path.join(td, 'f%04d.png' % (k+1))).convert('RGB') for k in range(len(ids))]

def convert(path, out, maxdim=1400):
    b = open(path, 'rb').read(); info = parse(b); pid = info['primary']
    if info['items'][pid] == 'grid':
        g = item_data(b, info, pid); flags = g[1]
        rows, cols = g[2] + 1, g[3] + 1
        W, H = (struct.unpack('>II', g[4:12]) if flags & 1 else struct.unpack('>HH', g[4:8]))
        tiles = next(to for t, f, to in info['refs'] if t == 'dimg' and f == pid)
        imgs = decode_items(b, info, tiles)
        tw, th = imgs[0].size; canvas = Image.new('RGB', (cols*tw, rows*th))
        for k, im in enumerate(imgs): canvas.paste(im, ((k % cols)*tw, (k // cols)*th))
        img = canvas.crop((0, 0, W, H))
    else:
        img = decode_items(b, info, [pid])[0]
    r = prop(info, pid, 'irot')
    if r:
        ang = (b[r[0]] & 3) * 90
        if ang: img = img.rotate(ang, expand=True)
    img.thumbnail((maxdim, maxdim)); img.save(out, quality=80)
    return img.size

if __name__ == '__main__':
    print(convert(sys.argv[1], sys.argv[2]))
