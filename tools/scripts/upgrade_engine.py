"""Engine v2 for every school page: indoor arena lighting, sharper ground (Esri tiles streamed near the camera), fuller trees.

Usage: python3 tools/scripts/upgrade_engine.py schools/*/index.html
Idempotent: pages that already carry the v2 marker are skipped.
"""
import re, sys

MARK = '/* engine v2 */'

# ---- PM shader: new uniforms, value noise, indoor lighting --------------------------------------
PM_HEAD_OLD = "'precision highp float;varying vec3 vn,vc;varying float vk;' + FOG + 'float H(vec2 q){return fract(sin(dot(q,vec2(12.9898,78.233)))*43758.5453);}'"
PM_HEAD_NEW = (PM_HEAD_OLD
  + "\n  + 'uniform vec4 ind,ind2;uniform vec3 dcm;float N(vec2 q){vec2 i=floor(q),f=fract(q);f=f*f*(3.-2.*f);return mix(mix(H(i),H(i+vec2(1,0)),f.x),mix(H(i+vec2(0,1)),H(i+vec2(1,1)),f.x),f.y);}'"
  # indoor: six overhead light banks over the court, gloss on the floor, wood planks (basketball), seat rows in the bowl
  + "\n  + 'vec3 IND(vec3 col,vec3 n){vec2 d=wp.xz-ind.xy;float ca=ind2.x,sa=ind2.y;vec2 lc=vec2(d.x*ca+d.y*sa,-d.x*sa+d.y*ca);'"
  + "\n  + 'bool bb=ind2.z<1.5;float hl=bb?14.:9.5,hw=bb?8.:5.,hh=ind.w,dc=distance(wp,cam);bool fl=n.y>.95&&wp.y<.7;'"
  + "\n  + 'if(fl&&abs(lc.x)<(bb?17.:12.)&&abs(lc.y)<(bb?10.:7.)){if(bb){float pw=.2,pi=floor(lc.y/pw),pj=floor(lc.x/2.4+H(vec2(pi,1.))*3.);col*=mix(1.,(.9+.18*H(vec2(pi,pj)))*(.95+.05*step(.07,fract(lc.y/pw))),1.-smoothstep(40.,160.,dc));}else col*=.97+.06*N(lc*3.);}'"
  + "\n  + 'else if(!fl&&n.y>.3&&length(d)>(bb?16.:10.)){float s=atan(d.y,d.x)*length(d)/.52,f=fract(s);col*=mix(1.,mix(.68,1.,smoothstep(0.,.12,f)*smoothstep(1.,.88,f)),1.-smoothstep(50.,180.,dc));}'"
  + "\n  + 'vec3 V=normalize(cam-wp);float df=0.,sp=0.;for(int i=0;i<3;i++)for(int j=0;j<2;j++){vec2 u=vec2((float(i)-1.)*hl*.8,(float(j)*2.-1.)*hw*1.15);'"
  + "\n  + 'vec3 L=vec3(ind.x+u.x*ca-u.y*sa,hh-1.5,ind.y+u.x*sa+u.y*ca)-wp;float dl=dot(L,L);L=normalize(L);float at=1./(1.+dl/(hh*hh*1.2));df+=max(dot(n,L),0.)*at;if(fl)sp+=pow(max(dot(n,normalize(L+V)),0.),350.)*at;}'"
  + "\n  + 'df=df/(1.+.35*df);return col*(.36+.08*(n.y*.5+.5)+.42*df)*vec3(1.,.98,.94)+vec3(1.,.96,.88)*sp*(bb?.35:.2);}'")

MAIN_OLD = "+ 'void main(){vec3 n=normalize(vn);float d=max(dot(n,normalize(vec3(-.45,.8,.35))),0.);float h=.74+.16*(n.y*.5+.5);vec3 col=vc;'"
MAIN_NEW = (MAIN_OLD
  # streets, sidewalks and pitch overlays (k = 5) give way to the sharp imagery near the camera, with a dithered edge
  + "\n  + 'if(vk>4.5&&vk<5.5&&n.y>.9&&dcm.z>0.){float r=distance(wp.xz,dcm.xy)/dcm.z;if(H(floor(gl_FragCoord.xy))>smoothstep(.78,.9,r))discard;}'"
  # leaf clumps on tree canopies (k = 3), fading out with distance
  + "\n  + 'if(vk>2.5&&vk<3.5){float dd=distance(wp,cam);col*=mix(1.,.78+.44*N(wp.xz*1.15+wp.y*.8)*(.6+.4*N(wp.zx*2.6-wp.y*1.4+7.)),1.-smoothstep(150.,600.,dd));}'")

WIN_OLD = "+ 'if(vk>.5&&abs(n.y)<.3){"
WIN_NEW = "+ 'if(vk>.5&&vk<2.5&&abs(n.y)<.3){"

END_OLD = "+ 'gl_FragColor=vec4(F(min(col*(h+.22*d),vec3(1.))),1.);}');"
END_NEW = ("+ 'vec3 sky=mix(vec3(.67,.69,.71),vec3(.80,.84,.90),n.y*.5+.5);float ao=(abs(n.y)<.3&&vk<2.5)?mix(.8,1.,smoothstep(0.,5.,wp.y)):1.;'"
  + "\n  + 'vec3 lit=col*(sky*ao+vec3(1.,.95,.85)*.3*d);'"
  + "\n  + 'if(ind.w>0.&&abs(vk-1.)>.5&&wp.y<ind.w+.3){vec2 e=wp.xz-ind.xy;e=vec2(e.x*ind2.x+e.y*ind2.y,-e.x*ind2.y+e.y*ind2.x)/vec2(ind.z,ind2.w);if(pow(abs(e.x),3.)+pow(abs(e.y),3.)<1.)lit=IND(col,n);}'"
  + "\n  + 'gl_FragColor=vec4(F(min(lit,vec3(1.))),1.);}');")

# ---- frame: indoor uniforms + detail ground -------------------------------------------------------
PMU_OLD = "gl.useProgram(PM); gl.uniformMatrix4fv(gl.getUniformLocation(PM,'vp'), false, VP); gl.uniform3fv(gl.getUniformLocation(PM,'cam'), eye); gl.uniform2fv(gl.getUniformLocation(PM,'fog'), fog);"
PMU_NEW = (PMU_OLD + "\n  { const A = window.ARI || {}, a = A[typeof cut === 'string' ? cut : (cut ? Object.keys(A)[0] : '')];"
  " gl.uniform4fv(gl.getUniformLocation(PM,'ind'), a ? [a.cx, a.cz, a.A, a.h] : [0,0,0,0]);"
  " gl.uniform4fv(gl.getUniformLocation(PM,'ind2'), a ? [a.ca, a.sa, (a.bb || (typeof court !== 'undefined' && court === 'bb')) ? 1 : 2, a.B] : [1,0,0,1]);  gl.uniform3fv(gl.getUniformLocation(PM,'dcm'), DCM); }")

GROUND_DRAW_RE = re.compile(r"(  for \(const o of GROUND\) \{ gl\.bindTexture\(gl\.TEXTURE_2D, o\.t\);[^\n]*\n)(  gl\.depthMask\(true\);)")

ATTR_LINE = "const attr = (pr, name, b, size) => { const loc = gl.getAttribLocation(pr, name); gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.enableVertexAttribArray(loc); gl.vertexAttribPointer(loc, size, gl.FLOAT, false, 0, 0); return loc; };"
DETAIL = r"""
// sharper ground: Esri World Imagery tiles (z17-z19) streamed around the camera and faded in over the baked aerial
const PD = prog('attribute vec3 p;attribute vec2 uv;uniform mat4 vp;uniform vec3 cam;varying vec2 vu;varying vec3 wp;void main(){gl_Position=vp*vec4(p,1.);vu=uv;wp=p;}',
  'precision highp float;varying vec2 vu;uniform sampler2D tx;uniform vec3 dc;' + FOG + 'void main(){vec3 c=texture2D(tx,vu).rgb;float a=1.-smoothstep(dc.z*.7,dc.z,distance(wp.xz,dc.xy));gl_FragColor=vec4(F(c),a);}');
const DT = new Map(); let DTq = 0, DTn = 0;
function dtile(z, x, y, fetchIt) { const k = z + '/' + x + '/' + y; let t = DT.get(k); if (t) { t.u = DTn; return t; } if (!fetchIt || DTq >= 8) return null;
  const n = 2**z, la = Y => Math.atan(Math.sinh(Math.PI*(1 - 2*Y/n)))*180/Math.PI, lo = X => X/n*360 - 180;
  const [x0, z0] = toXZ(la(y), lo(x)), [x1, z1] = toXZ(la(y+1), lo(x+1));
  const b = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([x0,0,z0, x1,0,z0, x1,0,z1, x0,0,z0, x1,0,z1, x0,0,z1]), gl.STATIC_DRAW);
  t = {u: DTn, ok: false, b}; DT.set(k, t); DTq++;
  const im = new Image(); im.crossOrigin = 'anonymous';
  im.onload = () => { DTq--; t.t = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, t.t); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, im); gl.generateMipmap(gl.TEXTURE_2D);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE); t.ok = true; dirty = true; };
  im.onerror = () => { DTq--; t.bad = true; };
  im.src = 'https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/' + z + '/' + y + '/' + x; return t; }
const DUV = (() => { const u = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, u); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([0,0, 1,0, 1,1, 0,0, 1,1, 0,1]), gl.STATIC_DRAW); return u; })();
let DCM = [0,0,0];
function drawDetail(fog) { DTn++; DCM = [0,0,0];
  const c = walk ? [walk.x, walk.z] : [cam.tx, cam.tz], d = walk ? 80 : cam.dist;
  const z = d < 260 ? 19 : d < 900 ? 18 : d < 2000 ? 17 : 0; if (!z) return; let loaded = 0, want = 0;
  const lat = LAT0 - c[1]/KZ, lon = LON0 + c[0]/KX, tm = 40075016*Math.cos(lat*Math.PI/180)/2**z;
  gl.useProgram(PD); gl.uniformMatrix4fv(gl.getUniformLocation(PD,'vp'), false, VP); gl.uniform3fv(gl.getUniformLocation(PD,'cam'), eye); gl.uniform2fv(gl.getUniformLocation(PD,'fog'), fog);
  gl.uniform1i(gl.getUniformLocation(PD,'tx'), 0); gl.enable(gl.BLEND); gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA);
  for (const zz of [z - 1, z]) { if (zz < 17) continue; const n = 2**zz, R = walk ? 300 : Math.min(d*1.15, zz === 19 ? 240 : zz === 18 ? 700 : 1500)*(zz < z ? 1.5 : 1), tmz = tm*2**(z - zz);
    gl.uniform3fv(gl.getUniformLocation(PD,'dc'), [c[0], c[1], R]);
    const X = (lon + 180)/360*n, Y = (1 - Math.log(Math.tan(lat*Math.PI/180) + 1/Math.cos(lat*Math.PI/180))/Math.PI)/2*n, r = Math.min(7, Math.ceil(R/tmz));
    for (let x = Math.floor(X) - r; x <= Math.floor(X) + r; x++) for (let y = Math.floor(Y) - r; y <= Math.floor(Y) + r; y++) {
      const t = dtile(zz, x, y, zz === z); if (zz === z) want++; if (!t || !t.ok) continue; if (zz === z) loaded++;
      gl.bindTexture(gl.TEXTURE_2D, t.t); const a = [attr(PD,'p',t.b,3), attr(PD,'uv',DUV,2)]; gl.drawArrays(gl.TRIANGLES, 0, 6); a.forEach(l => gl.disableVertexAttribArray(l)); } }
  gl.disable(gl.BLEND); if (want && loaded/want > .6) DCM = [c[0], c[1], walk ? 300 : Math.min(d*1.15, z === 19 ? 240 : z === 18 ? 700 : 1500)];
  if (DT.size > 420) { const old = [...DT.entries()].sort((a, b) => a[1].u - b[1].u).slice(0, DT.size - 320); for (const [k, t] of old) { if (!t.ok && !t.bad) continue; if (t.t) gl.deleteTexture(t.t); gl.deleteBuffer(t.b); DT.delete(k); } } }
"""

# ---- trees ----------------------------------------------------------------------------------------
TREE_RE = re.compile(r"const tree = \(x, z, kind, s, lite, tone\) => \{.*?cap\(sh, \.035, SHC\); \} \};", re.S)
TREE_NEW = r"""const tree = (x, z, kind, s, lite, tone) => { const mk0 = MK, g0 = tone != null ? TONES[tone][rnd() < .5 ? 0 : 1] : greens[Math.floor(rnd()*greens.length)], g = g0.map(c => c*(.9 + rnd()*.2)), tc = trunk.map(c => c*(.85 + rnd()*.25));
    const rg = (N, r, cx, cz) => Array.from({length:N}, (_, i) => { const t = i/N*Math.PI*2 + rnd()*.3; return [cx + Math.cos(t)*r*(.88 + rnd()*.24), cz + Math.sin(t)*r*(.88 + rnd()*.24)]; });
    const cone = (r, yb, yt, col) => { const R = rg(7, r, x, z), top = [x + (rnd()-.5)*.4*s, yt, z + (rnd()-.5)*.4*s]; R.forEach((p, i) => { const q = R[(i+1)%7]; tri([p[0],yb,p[1]], top, [q[0],yb,q[1]], col); tri([q[0],yb,q[1]], [x,yb + .6*s,z], [p[0],yb,p[1]], col.map(c => c*.62)); }); };
    const lobe = (cx, cy, cz, rx, ry, col) => { const S = 7, PH = [-1.5708, -.45, .55, 1.5708], rot = rnd()*6.283;
      const P = PH.map(ph => Array.from({length:S}, (_, i) => { const t = rot + i/S*6.2832, w = 1 + (rnd() - .5)*.3; return [cx + Math.cos(t)*Math.cos(ph)*rx*w, cy + Math.sin(ph)*ry*(1 + (rnd() - .5)*.15), cz + Math.sin(t)*Math.cos(ph)*rx*w]; }));
      for (let r = 0; r < PH.length - 1; r++) { const sh = [.66, .92, 1.12][r], cc = col.map(v => Math.min(1, v*sh*(.95 + rnd()*.1)));
        for (let i = 0; i < S; i++) { const j = (i+1)%S, a = P[r][i], b = P[r][j], c = P[r+1][j], d = P[r+1][i]; if (r < PH.length - 2) tri(a, d, c, cc); if (r > 0) tri(a, c, b, cc); } } };
    if (lite) { prism([[x+.45*s, z], [x-.25*s, z+.4*s], [x-.25*s, z-.4*s]], 0, 2.9*s, tc); MK = 3;
      if (kind) cone(3.4*s, 2.2*s, 13*s, pine); else lobe(x, 7*s, z, 4.3*s, 3.6*s, g); MK = mk0; { const M0 = M; grp('shadow'); cap(rg(7, 4*s, x + SX*6.5*s, z + SZ*6.5*s), .035, SHC); M = M0; } return; }
    prism(rg(5, .38*s, x, z), 0, (kind ? 3 : 4.6)*s, tc); MK = 3;
    if (kind) { const pc = pine.map(c => c*(.88 + rnd()*.22)); cone(3.8*s, 2*s, 8.2*s, pc); cone(3*s, 5*s, 11*s, pc.map(c => c*1.05)); cone(2.1*s, 8*s, 14*s, pc.map(c => c*1.1)); }
    else { lobe(x, 7.4*s, z, 3.6*s, 3.1*s, g); const nl = 2 + (rnd() < .6 ? 1 : 0) + (rnd() < .3 ? 1 : 0);
      for (let i = 0; i < nl; i++) { const t = rnd()*6.283, r = (1.6 + rnd()*.9)*s; lobe(x + Math.cos(t)*r, (5.8 + rnd()*2.8)*s, z + Math.sin(t)*r, (2.4 + rnd()*.8)*s, (2 + rnd()*.6)*s, g.map(c => c*(.9 + rnd()*.18))); } }
    MK = mk0; { const M0 = M; grp('shadow'); cap(rg(9, 4.1*s, x + SX*6.5*s, z + SZ*6.5*s), .035, SHC); M = M0; } };"""

ARENA_RE = re.compile(r"^function arena\(id, F, o\) \{", re.M)
ARENA_NEW = "function arena(id, F, o) { { const R = Math.max(...F.map(p => Math.hypot(p[0]-o.c[0], p[1]-o.c[1]))), ex = o.upper ? 2.5 + (o.up || 0) : 0, A = o.bowl1 ? o.bowl1[0] + ex + 2.5 : R*.8, B = o.bowl1 ? o.bowl1[1] + ex + 2.5 : R*.8; (window.ARI = window.ARI || {})[id] = {cx:o.c[0], cz:o.c[1], ca:Math.cos(o.ang), sa:Math.sin(o.ang), h:o.h, bb:o.court === 'bb', A, B}; }"
UGA_OLD = "V.stegeman.x = cx; V.stegeman.z = cz; V.stegeman.ang = ang;"
UGA_NEW = UGA_OLD + " (window.ARI = window.ARI || {}).stegeman = {cx, cz, ca, sa, h, bb:false, A:RD - 1, B:RD - 1};"

FOOT_OLD = "Streets, building outlines and landmark names come from OpenStreetMap;"
FOOT_NEW = "Close-up ground imagery streams from Esri World Imagery (Esri, Maxar, Earthstar Geographics). Streets, building outlines and landmark names come from OpenStreetMap;"

SHADOW_PASS = r"""
// soft shadows: one translucent pass, stencil keeps overlapping shadows from doubling up
const PS = prog('attribute vec3 p;uniform mat4 vp;uniform vec3 cam;varying vec3 wp;void main(){gl_Position=vp*vec4(p,1.);wp=p;}',
  'precision highp float;' + FOG + 'void main(){gl_FragColor=vec4(.02,.04,.07,.34*(1.-FD()));}');
function drawShadows(fog) { const m = meshes.shadow; if (!m) return;
  gl.useProgram(PS); gl.uniformMatrix4fv(gl.getUniformLocation(PS,'vp'), false, VP); gl.uniform3fv(gl.getUniformLocation(PS,'cam'), eye); gl.uniform2fv(gl.getUniformLocation(PS,'fog'), fog);
  gl.enable(gl.BLEND); gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA); gl.clear(gl.STENCIL_BUFFER_BIT); gl.enable(gl.STENCIL_TEST); gl.stencilFunc(gl.EQUAL, 0, 255); gl.stencilOp(gl.KEEP, gl.KEEP, gl.INCR);
  const a = attr(PS,'p',m.p,3); gl.drawArrays(gl.TRIANGLES, 0, m.count); gl.disableVertexAttribArray(a); gl.disable(gl.STENCIL_TEST); gl.disable(gl.BLEND); }
"""

def patch(path):
    s = open(path, encoding='utf-8').read()
    if MARK in s: return 'skip (already v2)'
    def rep(a, b, s, n=1):
        assert s.count(a) == n, (path, a[:60], s.count(a)); return s.replace(a, b)
    s = rep(PM_HEAD_OLD, PM_HEAD_NEW, s); s = rep(MAIN_OLD, MAIN_NEW, s); s = rep(WIN_OLD, WIN_NEW, s); s = rep(END_OLD, END_NEW, s)
    s = rep(PMU_OLD, PMU_NEW, s)
    s, k = GROUND_DRAW_RE.subn(r"\1  drawDetail(fog); drawShadows(fog); gl.useProgram(PM);\n\2", s); assert k == 1, (path, 'ground draw')
    s = rep(ATTR_LINE, ATTR_LINE + DETAIL, s)
    s = s.replace(ATTR_LINE + DETAIL, ATTR_LINE + DETAIL + SHADOW_PASS, 1)
    s = rep("cv.getContext('webgl', {antialias:true, alpha:false})", "cv.getContext('webgl', {antialias:true, alpha:false, stencil:true})", s)
    s = rep("function shadow(F, h, y = .04) { const S = F.map", "function shadow(F, h, y = .04) { const M0 = M; grp('shadow'); const S = F.map", s)
    s = rep("  cap(S, y, SHC); }", "  cap(S, y, SHC); M = M0; }", s)
    s, k = TREE_RE.subn(lambda m: TREE_NEW, s); assert k == 1, (path, 'tree')
    if ARENA_RE.search(s): s, k = ARENA_RE.subn(ARENA_NEW, s, count=1)
    elif UGA_OLD in s: s = rep(UGA_OLD, UGA_NEW, s)
    if FOOT_OLD in s: s = s.replace(FOOT_OLD, FOOT_NEW, 1)
    a = "// streets: flat ribbons with a soft centre line\n"; s = rep(a, a + "MK = 5;\n", s)
    i = s.index("// sports pitches, courts and tracks from OpenStreetMap") if "// sports pitches, courts and tracks from OpenStreetMap" in s else -1
    if i >= 0: j = s.index("\n// ", i + 10); s = s[:j] + "\nMK = 0;" + s[j:]
    else: i = s.index("// street furniture"); j = s.index("\n// ", i + 10); s = s[:j] + "\nMK = 0;" + s[j:]
    s = s.replace("/* ---------- tiny WebGL engine ---------- */", "/* ---------- tiny WebGL engine ---------- */ " + MARK, 1)
    open(path, 'w', encoding='utf-8').write(s); return 'patched'

if __name__ == '__main__':
    for p in sys.argv[1:]: print(p, patch(p))
