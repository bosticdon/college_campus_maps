import sys,json
from PIL import Image
def exif_from_bytes(b):
    for hdr in (b'Exif\x00\x00MM\x00*',b'Exif\x00\x00II*\x00',b'MM\x00*\x00\x00\x00\x08',b'II*\x00\x08\x00\x00\x00'):
        i=b.find(hdr)
        if i>=0:
            if hdr.startswith(b'Exif'): i+=6
            ex=Image.Exif(); ex.load(b[i:]); return ex
    return None
def dms(v,ref):
    d=float(v[0])+float(v[1])/60+float(v[2])/3600
    return -d if ref in ('S','W') else d
out=[]
for f in sys.argv[1:]:
    b=open(f,'rb').read(); ex=exif_from_bytes(b); r={'file':f}
    if ex:
        g=ex.get_ifd(0x8825); r['dt']=ex.get_ifd(0x8769).get(36867) or ex.get(306); r['model']=ex.get(272)
        if 2 in g and 4 in g:
            r['lat']=dms(g[2],g[1]); r['lon']=dms(g[4],g[3]); r['alt']=float(g.get(6,0)); r['dir']=float(g[17]) if 17 in g else None
    out.append(r)
print(json.dumps(out,indent=1))
