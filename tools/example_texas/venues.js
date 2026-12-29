// Gregory Gymnasium: volleyball. The brown-roofed hall with the long skylight; its OSM footprint also takes in the south and east wings, drawn here as plain blocks (Esri imagery, Nearmap Nov 2025).
// Volleyball cameras from the 2024 install photos: floor pylons, two net cams, block cams on the balcony rail and a ceiling block-touch cam. Positions are approximate.
(() => {
  const F = [[-563,-215],[-505,-215],[-505,-170],[-563,-170]];
  prism([[-578,-165],[-497,-165],[-497,-112],[-578,-112]], 0, 16, hex('#cdbfa6'), hex('#b5654f'));
  prism([[-505,-213],[-449,-213],[-449,-163],[-505,-163]], 0, 12, hex('#cdbfa6'), hex('#ad5b46'));
  { const Z = [[-580,-218],[-445,-218],[-445,-110],[-580,-110]]; EXC.push({p: Z}); REPL.push(Z); }
  arena('gre', F, {c: [-534, -192.5], ang: 0, L: 29, W: 22.5, h: 17, rise: 5, roof: 'gable', roofC: '#6b4e42', wall: '#d2c3a6', court: 'vb',
    bowl0: [11.5, 7.5], bowl1: [22, 16.5], rows: 8, rake: 6, board: true,
    vbc: [[-6, 6.4, 1, 'Near sideline'], [6, -6.4, 1, 'Far sideline'], [-9.9, 5.6, 1, 'Left end line'], [-3, 6.4, 1, 'Left attack line'], [9.9, 5.6, 1, 'Right end line'], [3, 6.4, 1, 'Right attack line'],
          [0, 5.5, 2.6, 'Net near'], [0, -5.5, 2.6, 'Net far'], [-14, -16, 9, 'Left block (balcony)'], [14, -16, 9, 'Right block, CAM-7 (balcony)'], [-9, -6, 15, 'Left block touch far (ceiling)']]}); })();
// Moody Center: basketball. Square bowl turned 45 degrees under a white roof, on Robert Dedman Drive (Esri imagery)
(() => {
  const hull = P => { const p = P.slice().sort((a, b) => a[0]-b[0] || a[1]-b[1]), cr = (o, a, b) => (a[0]-o[0])*(b[1]-o[1]) - (a[1]-o[1])*(b[0]-o[0]), lo = [], up = [];
    for (const q of p) { while (lo.length > 1 && cr(lo[lo.length-2], lo[lo.length-1], q) <= 0) lo.pop(); lo.push(q); }
    for (const q of p.reverse()) { while (up.length > 1 && cr(up[up.length-2], up[up.length-1], q) <= 0) up.pop(); up.push(q); } return lo.slice(0,-1).concat(up.slice(0,-1)); };
  const MF = hull(FOOT.M); REPL.push(MF);
  arena('moody', MF, {c: [33.5, 168.5], ang: Math.PI/4, L: 50, W: 48, h: 30, rise: 4, roof: 'oct', inset: .78, roofC: '#eeeeec', edgeC: '#c9cbcc', wall: '#9a9fa3', court: 'bb',
    bowl0: [17, 11], bowl1: [44, 38], rows: 24, rake: 15, board: true}); })();
// UFCU Disch-Falk Field: baseball. Home plate in the south-west corner under the roofed grandstand, field opens north-east; artificial turf (Esri imagery)
(() => { const home = [428.5, 324.7], a = -0.933;
  diamond(home[0], home[1], a, {base:27.43, fence:112, mound:18.44, tw:30, id:'dff', allDirt:false, dc:'#6b4a36'});
  const fc = [home[0] + Math.cos(a)*45, home[1] + Math.sin(a)*45];
  const front = rot(arc(22, Math.PI*.58, Math.PI*1.42, 16), home[0], home[1], a);
  const {topY} = standAuto(front, fc, {D:22, NR:20, mid:9, roof:.55, rc:'#2f3a33', c1:'#2e5a43', c2:'#264c38'});
  const pb = rot([[-40, 0]], home[0], home[1], a)[0];
  FEAT.push({n:'Press box & suites', y:topY + 9, p:pb, v:'dff'});
  const zone = rot([[-55,-75],[135,-75],[135,75],[-55,75]], home[0], home[1], a); EXC.push({p: zone}); REPL.push(zone);
  V.dff.x = home[0] + Math.cos(a)*40; V.dff.z = home[1] + Math.sin(a)*40; V.dff.walkP = rot([[-14, 0]], home[0], home[1], a)[0]; V.dff.walkF = home; })();
// Red and Charline McCombs Field: softball. Home plate in the south-west corner by the grandstand and press box, field opens north-east (Esri imagery)
(() => { const home = [574.9, 208.4], a = -0.851;
  diamond(home[0], home[1], a, {base:18.29, fence:64, mound:13.11, tw:24, id:'mcc', allDirt:false, dc:'#c26a3a'});
  const fc = [home[0] + Math.cos(a)*30, home[1] + Math.sin(a)*30];
  const front = rot(arc(14, Math.PI*.6, Math.PI*1.4, 14), home[0], home[1], a);
  const {topY} = standAuto(front, fc, {D:12, NR:12, gap:1.4, roof:.5, rc:'#3c4a41', c1:'#bf5700', c2:'#a64b00'});
  FEAT.push({n:'Press box', y:topY + 8, p:rot([[-24, 0]], home[0], home[1], a)[0], v:'mcc'});
  const zone = rot([[-35,-50],[80,-50],[80,50],[-35,50]], home[0], home[1], a); EXC.push({p: zone}); REPL.push(zone);
  V.mcc.x = home[0] + Math.cos(a)*24; V.mcc.z = home[1] + Math.sin(a)*24; V.mcc.walkP = rot([[-10, 0]], home[0], home[1], a)[0]; V.mcc.walkF = home; })();
// Mike A. Myers Stadium: soccer. Pitch inside the running track, turned about 15 degrees off north-south; long stands on both touchlines (Esri imagery)
(() => { const [cx, cz] = [90.2, -9.1], a = 1.832, ca = Math.cos(a), sa = Math.sin(a), P = ([x, z]) => [cx + z*ca - x*sa, cz + z*sa + x*ca];
  V.myers.x = cx; V.myers.z = cz;
  prism(sup(47, 92, 56, 2.6).map(P), 0, .3, hex('#b8473b'));
  prism(rect(72, 112).map(P), .3, .45, C.grass2); prism(rect(68, 105).map(P), .45, .5, C.grass);
  for (let k = -5; k < 5; k++) if (k % 2 === 0) prism([[-34,k*10.5],[34,k*10.5],[34,(k+1)*10.5],[-34,(k+1)*10.5]].map(P), .5, .55, hex('#6fb562'));
  const Wl = [1,1,1,.9]; loop(rect(68, 105).map(P), .7, Wl); { const A = P([-34, 0]), B = P([34, 0]); line([A[0],.7,A[1]], [B[0],.7,B[1]], Wl); }
  loop(arc(9.15, 0, Math.PI*2, 28).slice(0,-1).map(P), .7, Wl);
  for (const sg of [-1, 1]) { loop([[-20.15,sg*52.5],[20.15,sg*52.5],[20.15,sg*(52.5-16.5)],[-20.15,sg*(52.5-16.5)]].map(P), .7, Wl);
    loop([[-9.16,sg*52.5],[9.16,sg*52.5],[9.16,sg*(52.5-5.5)],[-9.16,sg*(52.5-5.5)]].map(P), .7, Wl);
    prism(rect(7.32, 2).map(p => P([p[0], sg*53.5 + p[1]])), .5, 2.44, hex('#f4f4ee')); }
  let tW = 0, tE = 0;
  for (const sx of [1, -1]) { const {topY} = standAuto([[sx*52, -75], [sx*52, 0], [sx*52, 75]].map(P), [cx, cz], {D:18, NR:22, gap:1.2, roof:0, c1:'#b8b8b2', c2:'#a5a59f', wc:'#d8cdb6'}); if (sx > 0) tW = topY; else tE = topY; }
  prism([[-78,-8],[-72,-8],[-72,8],[-78,8]].map(P), tE, tE + 5, hex('#f0f0ec'), hex('#bf5700'));
  for (const [x, z] of [[-60,-70],[-60,70],[60,-70],[60,70]]) { const q = P([x, z]); tower(q[0], q[1], 34, a + Math.PI/2); }
  FEAT.push({n:'Press box', y:tE + 8, p:P([-75, 0]), v:'myers'}, {n:'Main stand', y:tW + 4, p:P([62, -20]), v:'myers'});
  const zone = rect(170, 200).map(P); EXC.push({p: zone}); REPL.push(zone);
  V.myers.walkP = P([40, -20]); V.myers.walkF = P([-10, 10]); })();
// Darrell K Royal-Texas Memorial Stadium (landmark): a stepped bowl in place of its single 63 m OSM block, field north-south
(() => { const [ix, iz] = [-148.5, -128.5], [ox, oz] = [-155, -146], N = 18;
  let prev = sup(36, 66, 56, 6).map(([u, v]) => [ix + u, iz + v]);
  for (let r = 1; r <= N; r++) { const t = r/N, cx = ix + (ox-ix)*t, cz = iz + (oz-iz)*t, q = sup(36 + 82*t, 66 + 49*t, 56, 6 - 2.5*t).map(([u, v]) => [cx + u, cz + v]);
    ring(q, prev, 0, 2 + 40*t, hex(r % 2 ? '#bdb8ae' : '#aaa59b'), hex(r % 2 ? '#c9c4ba' : '#b6b1a7')); prev = q; }
  prism(rect(49, 110).map(([u, v]) => [ix + u, iz + v]), 0, .4, C.grass); prism(rect(49, 9).map(([u, v]) => [ix + u, iz - 50 + v]), .4, .45, hex('#bf5700')); prism(rect(49, 9).map(([u, v]) => [ix + u, iz + 50 + v]), .4, .45, hex('#bf5700'));
  const Z = sup(120, 117, 40, 4).map(([u, v]) => [ox + u, oz + v]); EXC.push({p: Z}); })();
// Capture rack and replay room: the west side of Darrell K Royal-Texas Memorial Stadium, north end (GPS of the 2024 rack and replay-room photos)
(() => { const [x, z] = toXZ(30.28459, -97.73348); V.rack.x = x; V.rack.z = z; })();
