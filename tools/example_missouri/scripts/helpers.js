// ---------- Missouri venues ----------
// close-up Google Earth views, lined up on the stitched aerial (scale m per pixel, offset in m)
const IMG = (lat, lon, s, ox, oz) => { const [cx, cz] = toXZ(lat, lon); return ([x, y]) => [cx + (x-400)*s + ox, cz + (y-302)*s + oz]; };
const standAuto = (front, fc, o) => { const t = off(front, 3), i = front.length >> 1;
  if (Math.hypot(t[i][0]-fc[0], t[i][1]-fc[1]) < Math.hypot(front[i][0]-fc[0], front[i][1]-fc[1])) front = front.slice().reverse(); return stand(front, o); };
const ARENAS = ['mizarena', 'hearnes'];
// indoor arena: walls on the OSM footprint, a lift-off roof, a seating bowl and the court, all in groups that swap when the venue is selected
function arena(id, F, o) { const [cx, cz] = o.c, ca = Math.cos(o.ang), sa = Math.sin(o.ang), h = o.h, L = o.L, Wd = o.W;
  const M2 = ([u, v]) => [cx + u*ca - v*sa, cz + u*sa + v*ca], M3 = (u, y, v) => [cx + u*ca - v*sa, y, cz + u*sa + v*ca];
  { let W2 = F.slice(); const ar = W2.reduce((t, p, i) => { const q = W2[(i+1)%W2.length]; return t + p[0]*q[1] - q[0]*p[1]; }, 0); if (ar > 0) W2.reverse();
    MK = 1; for (let i = 0; i < W2.length; i++) { const p = W2[i], q = W2[(i+1)%W2.length]; quad([p[0],0,p[1]], [q[0],0,q[1]], [q[0],h,q[1]], [p[0],h,p[1]], hex(o.wall)); } MK = 0; }
  cap(F, .2, hex('#d8d2c4')); loop(F, h + .2, [.1,.1,.1,.25]); SOLID.push(F); EXC.push({p: F});
  V[id].x = cx; V[id].z = cz; V[id].h = h + o.rise;
  grp('roof_' + id); lgrp('roof_' + id);
  cap(F, h, hex(o.flat || '#cfd1d2'));
  const rc = hex(o.roofC), N = 18;
  if (o.roof === 'barrel') { // arches span the short side, run the length of the hall
    for (let i = 0; i < N; i++) { const t0 = Math.PI*i/N, t1 = Math.PI*(i+1)/N, v0 = -Math.cos(t0)*Wd, v1 = -Math.cos(t1)*Wd, y0 = h + Math.sin(t0)*o.rise, y1 = h + Math.sin(t1)*o.rise;
      quad(M3(-L,y0,v0), M3(-L,y1,v1), M3(L,y1,v1), M3(L,y0,v0), i % 2 ? rc : rc.map(c => c*.95));
      tri(M3(-L,h,0), M3(-L,y1,v1), M3(-L,y0,v0), hex(o.wall)); tri(M3(L,h,0), M3(L,y0,v0), M3(L,y1,v1), hex(o.wall)); }
    for (let k = -8; k <= 8; k++) { const u = k*L/8.5; for (let i = 0; i < N; i++) { const t0 = Math.PI*i/N, t1 = Math.PI*(i+1)/N;
      line(M3(u, h + Math.sin(t0)*o.rise + .15, -Math.cos(t0)*Wd), M3(u, h + Math.sin(t1)*o.rise + .15, -Math.cos(t1)*Wd), [.25,.25,.25,.4]); } }
  } else if (o.roof === 'oct') { // low hipped roof rising from the footprint edge to a flat white top
    const I = F.map(([x, z]) => [cx + (x-cx)*o.inset, cz + (z-cz)*o.inset]);
    for (let i = 0; i < F.length; i++) { const p = F[i], q = F[(i+1)%F.length], pi = I[i], qi = I[(i+1)%I.length];
      quad([p[0],h,p[1]], [q[0],h,q[1]], [qi[0],h+o.rise,qi[1]], [pi[0],h+o.rise,pi[1]], hex(o.edgeC || '#5c6166')); }
    cap(I, h + o.rise, rc); loop(I, h + o.rise + .1, [.2,.2,.2,.35]); loop(F, h + .1, [.1,.1,.1,.4]);
  } else { // gable: ridge down the long axis
    quad(M3(-L,h,-Wd), M3(L,h,-Wd), M3(L,h+o.rise,0), M3(-L,h+o.rise,0), rc); quad(M3(L,h,Wd), M3(-L,h,Wd), M3(-L,h+o.rise,0), M3(L,h+o.rise,0), rc.map(c => c*.92));
    tri(M3(-L,h,-Wd), M3(-L,h+o.rise,0), M3(-L,h,Wd), hex(o.wall)); tri(M3(L,h,Wd), M3(L,h+o.rise,0), M3(L,h,-Wd), hex(o.wall));
    line(M3(-L,h+o.rise+.1,0), M3(L,h+o.rise+.1,0), [.2,.2,.2,.5]); }
  grp('arena_' + id); lgrp('arena_' + id);
  const SR = (a, b) => sup(a, b, 64, 3.4).map(M2), [a0, b0] = o.bowl0, [a1, b1] = o.bowl1, NR = o.rows;
  let prev = SR(a0, b0);
  for (let r = 1; r <= NR; r++) { const t = r/NR, q = SR(a0 + (a1-a0)*t, b0 + (b1-b0)*t); ring(q, prev, 0, .5 + o.rake*t, hex(r % 2 ? (o.s1 || '#c9a23c') : (o.s2 || '#b38e2e')), hex(r % 2 ? (o.s1 || '#d4ad46') : (o.s2 || '#bf9935'))); prev = q; }
  if (o.upper) { const q = SR(a1 + 2.5, b1 + 2.5); ring(q, prev, 0, o.rake + .4, hex('#bdb9ae'), hex('#cfcac0')); prev = q;
    for (let r = 1; r <= o.upper; r++) { const t = r/o.upper, q2 = SR(a1 + 2.5 + o.up*t, b1 + 2.5 + o.up*t); ring(q2, prev, 0, o.rake + 1 + 5*t, hex(r % 2 ? '#3b3b3d' : '#2f2f31'), hex(r % 2 ? '#464648' : '#3a3a3c')); prev = q2; } }
  for (let k = 0; k < 12; k++) { const t = k/12*Math.PI*2 + .26, c = Math.cos(t), sn = Math.sin(t), e = q => Math.sign(q)*Math.abs(q)**(2/3.4);
    line(M3(e(c)*a0, .6, e(sn)*b0), M3(e(c)*a1, o.rake + .4, e(sn)*b1), [1,1,1,.5]); }
  const cw = o.court === 'bb' ? [34, 20] : [24, 14]; prism(rect(...cw).map(M2), .2, .35, hex(o.apron || '#1d1d1f'));
  if (o.board) { prism(rect(8, 5).map(M2), o.h - 3, o.h + 1, hex('#232326')); for (const sg of [-1, 1]) quad(M3(-3.8, o.h - 2.6, sg*2.52), M3(3.8, o.h - 2.6, sg*2.52), M3(3.8, o.h + .6, sg*2.52), M3(-3.8, o.h + .6, sg*2.52), hex('#33507a')); }
  prism(rect(10, 1).map(([u, v]) => M2([u, cw[1]/2 - 1.6 + v])), .35, 1.2, hex('#1e1e20')); quad(M3(-5,.4,cw[1]/2 - 2.11), M3(5,.4,cw[1]/2 - 2.11), M3(5,1.15,cw[1]/2 - 2.11), M3(-5,1.15,cw[1]/2 - 2.11), hex('#f1b82d'));
  const W8 = [1,1,1,.95], ln = (u0, v0, u1, v1) => line(M3(u0,.55,v0), M3(u1,.55,v1), W8);
  grp('ct_' + id); lgrp('ct_' + id);
  if (o.court === 'vb') {
    prism(rect(18, 9).map(M2), .35, .45, C.court); loop(rect(18, 9).map(M2), .55, W8); ln(0,-4.5,0,4.5); ln(-3,-4.5,-3,4.5); ln(3,-4.5,3,4.5);
    for (const sv of [-1, 1]) prism(rect(.25, .25).map(([u, v]) => M2([u, sv*5.5 + v])), .45, 2.6, hex('#555550'));
    quad(M3(0,1.6,-5.5), M3(0,2.45,-5.5), M3(0,2.45,5.5), M3(0,1.6,5.5), hex('#e8e8e0')); quad(M3(0,1.6,5.5), M3(0,2.45,5.5), M3(0,2.45,-5.5), M3(0,1.6,-5.5), hex('#e8e8e0'));
    if (o.vbc) { for (const [u, v, y, n] of o.vbc) { if (y < 3) { prism(rect(.55, .55).map(([a, b]) => M2([u + a, v + b])), .45, 1.5, hex('#1c1c1e')); prism(rect(.45, .35).map(([a, b]) => M2([u + a, v + b])), 1.5, 1.8, hex('#ff6600')); }
        else prism(rect(.6, .4).map(([a, b]) => M2([u + a, v + b])), y - .3, y + .3, hex('#ff6600')); CAMS.push({n, y: Math.max(y, 1.8), p: M2([u, v]), v: id}); } }
    else { for (const su of [-1, 1]) for (const sv of [-1, 1]) { const u = su*9.9, v = sv*4.9;
      prism(rect(.55, .55).map(([a, b]) => M2([u + a, v + b])), .45, 1.5, hex('#1c1c1e')); prism(rect(.45, .35).map(([a, b]) => M2([u - su*.05 + a, v + b])), 1.5, 1.8, hex('#ff6600')); }
    for (const sv of [-1, 1]) prism(rect(.4, .3).map(([a, b]) => M2([a, sv*5.5 + b])), 2.6, 2.9, hex('#ff6600'));
    CAMS.push(...[[-9.9,-4.9,'Pylon cam'],[9.9,-4.9,'Pylon cam'],[-9.9,4.9,'Pylon cam'],[9.9,4.9,'Pylon cam'],[0,-5.5,'Net cam'],[0,5.5,'Net cam']].map(([u, v, n], i) => ({n, y: i < 4 ? 1.8 : 2.9, p: M2([u, v]), v: id}))); }
  } else {
    prism(rect(28.65, 15.24).map(M2), .35, .45, C.court); loop(rect(28.65, 15.24).map(M2), .55, W8); ln(0,-7.62,0,7.62);
    loop(arc(1.83, 0, Math.PI*2, 24).slice(0,-1).map(M2), .55, W8);
    for (const sg of [-1, 1]) { const ex = sg*14.325, kx = ex - sg*5.8, hx = ex - sg*1.6;
      loop([[ex,-2.44],[kx,-2.44],[kx,2.44],[ex,2.44]].map(M2), .55, W8);
      const a3 = arc(6.75, -Math.PI/2*.88, Math.PI/2*.88, 20).map(([a, b]) => [hx - sg*a, b]); a3.slice(1).forEach((p, i) => ln(a3[i][0], a3[i][1], p[0], p[1]));
      prism(rect(.3, .3).map(([a, b]) => M2([ex + sg*1.2 + a, b])), .45, 3.4, hex('#555550'));
      prism(rect(.12, 1.83).map(([a, b]) => M2([ex - sg*1.2 + a, b])), 2.9, 3.95, hex('#e8e8e0'));
      loop(arc(.23, 0, Math.PI*2, 12).slice(0,-1).map(([a, b]) => M2([hx + a, b])), 3.05, [1,.4,0,1]); } }
  FEAT.push({n:'Scorer’s table', y:1.4, p: M2([0, cw[1]/2 - 1.6]), v:id}); if (o.board) FEAT.push({n:'Video board', y:o.h + 2, p:M2([0, 0]), v:id});
  grp('base'); lgrp('base');
}
// ball field with a traced outfield: warning track, striped grass, diamond, padded wall
function tracedField(GE, homePx, a, surfPx, wallPx, o) { const [hx, hz] = GE(homePx), surf = surfPx.map(GE), wall = wallPx.map(GE);
  prism(surf, 0, .45, hex(o.track || '#b8473b'));
  const ctr = centroid(surf), grass = surf.map(([x, z]) => { const dx = x-ctr[0], dz = z-ctr[1], l = Math.hypot(dx, dz); return [x - dx/l*4.6, z - dz/l*4.6]; });
  prism(grass, .45, .5, C.grass);
  const ca = Math.cos(a), sa = Math.sin(a);
  for (let k = -12; k < 12; k += 2) { const S = [[-20, k*6], [160, k*6], [160, k*6+6], [-20, k*6+6]].map(([u, v]) => [hx + u*ca - v*sa, hz + u*sa + v*ca]), c2 = clip(S, grass); if (c2.length > 2) prism(c2, .5, .53, hex('#6fb562')); }
  diamond(hx, hz, a, {...o, custom: true});
  for (let i = 0; i < wall.length-1; i++) { const p = wall[i], q = wall[i+1], dx = q[0]-p[0], dz = q[1]-p[1], l = Math.hypot(dx, dz), n = [dz/l*1.2, -dx/l*1.2];
    prism([p, q, [q[0]-n[0], q[1]-n[1]], [p[0]-n[0], p[1]-n[1]]], 0, 3, hex('#1f4a33')); }
  return {home: [hx, hz], ctr};
}
