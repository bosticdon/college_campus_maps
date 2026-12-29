// Memorial Gymnasium: volleyball and basketball. The cross-shaped grey-roofed hall at 25th Avenue South; walls on a simplified footprint of the main hall (the OSM outline also takes in the annexes), court running east-west (Esri imagery, Vivid May 2025).
// Volleyball cameras from the 2025 site visit: floor pylons and the two net cams. Positions are approximate.
(() => { const c = [59, -74], ang = 0;
  const F = rot(rect(96, 92), c[0], c[1], ang); REPL.push(FOOT.M); EXC.push({p: FOOT.M});
  prism([[108,-60],[138,-60],[138,5],[108,5]], 0, 12, hex('#c9c1b0'), hex('#4d5257'));
  arena('mem', F, {c, ang, L: 48, W: 46, h: 24, rise: 7, roof: 'gable', roofC: '#a7abad', wall: '#cbbfa8', court: 'vb',
    bowl0: [17, 10], bowl1: [44, 42], rows: 20, rake: 11, board: true}); })();
// Hawkins Field: baseball. Home plate in the south-west corner under the grandstand and press box, field opens north-east toward Memorial Gym (Esri imagery)
(() => { const home = [8, 85], a = -0.81;
  diamond(home[0], home[1], a, {base:27.43, fence:100, mound:18.44, tw:28, id:'hawk', allDirt:false, dc:'#7a5136'});
  const fc = [home[0] + Math.cos(a)*45, home[1] + Math.sin(a)*45];
  const front = rot(arc(22, Math.PI*.55, Math.PI*1.45, 16), home[0], home[1], a);
  const {topY} = standAuto(front, fc, {D:16, NR:14, mid:7, roof:.5, rc:'#5b6268', c1:'#2f4a3d', c2:'#283f34'});
  FEAT.push({n:'Press box (Cams 1-3 on the pillar)', y:topY + 8, p:rot([[-36, 0]], home[0], home[1], a)[0], v:'hawk'}, {n:'Review area (106 Team Room)', y:4, p:rot([[-8, 20]], home[0], home[1], a)[0], v:'hawk'});
  const zone = rot([[-50,-70],[120,-70],[120,70],[-50,70]], home[0], home[1], a); EXC.push({p: zone}); REPL.push(zone);
  V.hawk.x = home[0] + Math.cos(a)*36; V.hawk.z = home[1] + Math.sin(a)*36; V.hawk.walkP = rot([[-12, 0]], home[0], home[1], a)[0]; V.hawk.walkF = home; })();
// Vanderbilt Soccer/Lacrosse Complex: soccer. Pitch runs north-south; the long grandstand on the west touchline (Esri imagery)
(() => { const [cx, cz] = [-21, 276], a = 1.678, ca = Math.cos(a), sa = Math.sin(a), P = ([x, z]) => [cx + z*ca - x*sa, cz + z*sa + x*ca];
  V.soccer.x = cx; V.soccer.z = cz;
  prism(rect(76, 116).map(P), 0, .3, C.grass2); prism(rect(66, 104).map(P), .3, .5, C.grass);
  for (let k = -5; k < 5; k++) if (k % 2 === 0) prism([[-33,k*10.4],[33,k*10.4],[33,(k+1)*10.4],[-33,(k+1)*10.4]].map(P), .5, .55, hex('#6fb562'));
  const Wl = [1,1,1,.9]; loop(rect(66, 104).map(P), .7, Wl); { const A = P([-33, 0]), B = P([33, 0]); line([A[0],.7,A[1]], [B[0],.7,B[1]], Wl); }
  loop(arc(9.15, 0, Math.PI*2, 28).slice(0,-1).map(P), .7, Wl);
  for (const sg of [-1, 1]) { loop([[-20.15,sg*52],[20.15,sg*52],[20.15,sg*(52-16.5)],[-20.15,sg*(52-16.5)]].map(P), .7, Wl);
    loop([[-9.16,sg*52],[9.16,sg*52],[9.16,sg*(52-5.5)],[-9.16,sg*(52-5.5)]].map(P), .7, Wl);
    prism(rect(7.32, 2).map(p => P([p[0], sg*53 + p[1]])), .5, 2.44, hex('#f4f4ee')); }
  const {topY} = standAuto([[40, -46], [40, 0], [40, 46]].map(P), [cx, cz], {D:10, NR:10, gap:1.2, roof:0, c1:'#b8b8b2', c2:'#a5a59f', wc:'#d8cdb6'});
  for (const [x, z] of [[-42,-56],[-42,56],[42,-56],[42,56]]) { const q = P([x, z]); tower(q[0], q[1], 26, a + Math.PI/2); }
  prism([[-6,-6],[6,-6],[6,6],[-6,6]].map(([x, z]) => P([x - 45, z + 8])), 0, 3, hex('#f2f2ee'), hex('#1d1d1f'));
  FEAT.push({n:'Grandstand', y:topY + 4, p:P([48, -10]), v:'soccer'}, {n:'Review area (canopy) + fiber box', y:5, p:P([-45, 8]), v:'soccer'});
  const zone = rect(120, 140).map(P); EXC.push({p: zone}); REPL.push(zone);
  V.soccer.walkP = P([30, -15]); V.soccer.walkF = P([-10, 10]); })();
// FirstBank Stadium (landmark): stands on both touchlines and the south end around Dudley Field (north end rebuilt 2025)
(() => { const fx = -82, fz = -2;
  prism([[fx-33,fz-58],[fx+33,fz-58],[fx+33,fz+58],[fx-33,fz+58]], 0, .4, C.grass);
  for (const sx of [-1, 1]) prism([[fx+sx*36,fz-62],[fx+sx*80,fz-62],[fx+sx*80,fz+62],[fx+sx*36,fz+62]], 0, sx < 0 ? 26 : 18, hex('#b7b2a8'), hex('#c4bfb5'));
  prism([[fx-36,fz+62],[fx+36,fz+62],[fx+36,fz+96],[fx-36,fz+96]], 0, 14, hex('#b7b2a8'), hex('#c4bfb5'));
  prism([[fx-36,fz-96],[fx+36,fz-96],[fx+36,fz-62],[fx-36,fz-62]], 0, 22, hex('#d8d4ca'), hex('#e9e8e4'));
  EXC.push({p: [[fx-84,fz-98],[fx+84,fz-98],[fx+84,fz+98],[fx-84,fz+98]]}); })();
// Capture rack (Control Room 107) and replay room: both inside Memorial Gymnasium, on its west side (GPS of the 2024 install and 2025 site-visit photos)
(() => { const [x, z] = toXZ(36.14445, -86.80772); V.rack.x = x; V.rack.z = z; })();
