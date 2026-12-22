// Lloyd Noble Center: men's and women's basketball. Round arena on the OSM footprint, white roof (Google Earth)
(() => {
  arena('lnc', FOOT.P, {c: toXZ(35.18752, -97.44431), ang: 0, L: 46, W: 46, h: 18, rise: 9, roof: 'oct', inset: .6, roofC: '#d9d6cf', edgeC: '#b8b4ab', wall: '#c9c2b4', court: 'bb',
    bowl0: [18, 12], bowl1: [48, 42], rows: 24, rake: 14, upper: 0, board: true}); })();
// McCasland Field House: volleyball. Long arched-roof field house; court shown with the 12 Hawk-Eye cameras (numbered as in the install photos) from the SEC volleyball camera plan
(() => {
  arena('mc', FOOT.G, {c: [152, -1226], ang: Math.PI/2, L: 34, W: 24, h: 11, rise: 6, roof: 'barrel', roofC: '#9fb0c2', wall: '#b9876a', court: 'vb',
    bowl0: [12.5, 8.5], bowl1: [22, 17], rows: 10, rake: 6, upper: 0, board: true,
    vbc: [[-11.6,4.6,1.5,'10 · Sideline near'],[-9,7.4,1.5,'3 · Left end line'],[-3,-6.8,1.5,'4 · Left attack line'],[3,-6.8,1.5,'5 · Right attack line'],[9,-6.5,1.5,'6 · Right end line'],[11,-4.5,1.5,'9 · Sideline far'],
          [-12.5,-1.7,8,'2 · Left block far'],[-12.5,1.9,8,'1 · Left block near'],[12.8,-1.7,8,'7 · Right block far'],[12.8,2,8,'8 · Right block near'],[0,-5.5,2.9,'11 · Net far'],[0,5.5,2.9,'12 · Net near']]}); })();
// Gaylord Family-Oklahoma Memorial Stadium: football (no Hawk-Eye replay), drawn simply as a landmark; the field runs north-south
(() => { const [cx, cz] = toXZ(35.20566, -97.44203), t = Math.PI/2, az = [Math.cos(t), Math.sin(t)], ax = [-Math.sin(t), Math.cos(t)];
  const P = ([u, v]) => [cx + u*ax[0] + v*az[0], cz + u*ax[1] + v*az[1]];
  prism(rect(62, 132).map(P), 0, .5, hex('#7fb070'));
  { const W = [1,1,1,.9]; for (let k = -5; k <= 5; k++) { const a = P([-24.4, k*9.14]), b = P([24.4, k*9.14]); line([a[0],.55,a[1]], [b[0],.55,b[1]], W); }
    for (const sg of [-1, 1]) prism([[-24.4,sg*45.7],[24.4,sg*45.7],[24.4,sg*54.8],[-24.4,sg*54.8]].map(P), .5, .56, hex('#841617')); }
  let prev = sup(36, 70).map(P);
  [[60,90,14],[88,112,32],[112,128,48]].forEach(([a, b, h], k) => { const q = sup(a, b).map(P); ring(q, prev, 0, h, hex(k % 2 ? '#b9b6ad' : '#c8c5bc'), hex('#d6d3ca')); prev = q; });
  { const O = sup(112.5, 128.5).map(P); MK = 1; for (let i = 0; i < O.length; i++) { const a = O[i], b = O[(i+1)%O.length]; quad([b[0],0,b[1]], [a[0],0,a[1]], [a[0],48.4,a[1]], [b[0],48.4,b[1]], hex('#b9705a')); } MK = 0; SOLID.push(O); EXC.push({p: O}); }
  loop(prev, 48.2, [.1,.1,.1,.2]); })();
// L. Dale Mitchell Park (Kimrey Family Stadium): baseball. Home plate on the south-west, field opens north-east, grandstand wrapped behind home (traced from Google Earth)
(() => { const home = [-227, 715], a = -.785;
  diamond(home[0], home[1], a, {base:27.43, fence:100, mound:18.44, tw:30, id:'box', allDirt:false, dc:'#7a4a3a'});
  const fc = [home[0] + Math.cos(a)*45, home[1] + Math.sin(a)*45];
  const {topY} = standAuto([[-246,676],[-250,706],[-244,729],[-219,737],[-188,732]], fc, {D:18, NR:16, mid:8, roof:.5, rc:'#2f4a3a', c1:'#1f3a2c', c2:'#173024'});
  FEAT.push({n:'Press box', y:topY + 8, p:[-252, 735], v:'box'}, {n:'Grandstand', y:topY + 4, p:[-262, 712], v:'box'});
  for (const p of [[-250,620],[-120,610],[-115,735],[-268,745]]) tower(p[0], p[1], 34, Math.atan2(home[1] - p[1], home[0] - p[0]) + Math.PI/2);
  const zone = [[-285,600],[-105,600],[-105,760],[-285,760]]; EXC.push({p: zone}); REPL.push(zone);
  V.box.x = -180; V.box.z = 668; V.box.walkP = [-175, 675]; V.box.walkF = home; })();
// Love's Field: softball (opened 2024). Home plate on the south-east corner, field opens north-west; grandstand and team building behind home (OSM pitch + Google Earth)
(() => { const home = [170, 677], a = -2.356;
  diamond(home[0], home[1], a, {base:18.29, fence:66, mound:13.11, tw:24, id:'sb', allDirt:false, dc:'#b5643a'});
  const fc = [home[0] + Math.cos(a)*30, home[1] + Math.sin(a)*30];
  const {topY} = standAuto([[120,688],[150,690],[180,690],[183,665],[182,640],[181,615]], fc, {D:12, NR:11, gap:1.4, roof:.7, rc:'#dfe1e2', c1:'#5a1414', c2:'#4a1010'});
  prism([[186,640],[212,640],[212,668],[186,668]], 0, 9, hex('#c9c2b4'), hex('#6b6f75'));
  FEAT.push({n:'Grandstand & press box', y:topY + 6, p:[160, 700], v:'sb'}, {n:'Team building', y:11, p:[199, 654], v:'sb'});
  for (const p of [[95,600],[190,600],[195,700],[90,700]]) tower(p[0], p[1], 24, Math.atan2(home[1] - p[1], home[0] - p[0]) + Math.PI/2);
  const zone = [[80,590],[220,590],[220,715],[80,715]]; EXC.push({p: zone}); REPL.push(zone);
  V.sb.x = 135; V.sb.z = 645; V.sb.walkP = [140, 650]; V.sb.walkF = home; })();
// John Crain Field: soccer. Pitch runs east-west (OSM), team bench buildings on the north side, bleachers on the south touchline
(() => { const [cx, cz] = [-432, 936], a = 0, ca = Math.cos(a), sa = Math.sin(a), P = ([x, z]) => [cx + z*ca - x*sa, cz + z*sa + x*ca];
  V.soccer.x = cx; V.soccer.z = cz;
  prism(rect(76, 116).map(P), 0, .3, C.grass2); prism(rect(64, 104).map(P), .3, .5, C.grass);
  for (let k = -5; k < 5; k++) if (k % 2 === 0) prism([[-32,k*10.4],[32,k*10.4],[32,(k+1)*10.4],[-32,(k+1)*10.4]].map(P), .5, .55, hex('#6fb562'));
  loop(rect(76, 116).map(P), 2.2, [.15,.15,.15,.55]);
  const Wl = [1,1,1,.9]; loop(rect(64, 104).map(P), .7, Wl); { const A = P([-32, 0]), B = P([32, 0]); line([A[0],.7,A[1]], [B[0],.7,B[1]], Wl); }
  loop(arc(9.15, 0, Math.PI*2, 28).slice(0,-1).map(P), .7, Wl);
  for (const sg of [-1, 1]) { loop([[-20.15,sg*52],[20.15,sg*52],[20.15,sg*(52-16.5)],[-20.15,sg*(52-16.5)]].map(P), .7, Wl);
    loop([[-9.16,sg*52],[9.16,sg*52],[9.16,sg*(52-5.5)],[-9.16,sg*(52-5.5)]].map(P), .7, Wl);
    prism(rect(7.32, 2).map(p => P([p[0], sg*53 + p[1]])), .5, 2.44, hex('#f4f4ee')); }
  const {topY} = standAuto([[40, -30], [40, 0], [40, 30]].map(P), [cx, cz], {D:8, NR:8, gap:1.2, roof:.8, rc:'#dfe1e2', c1:'#5a1414', c2:'#4a1010'});
  for (const z of [-14, 14]) prism(rect(8, 20).map(([x, w]) => P([-44 + x, z + w])), 0, 3.6, hex('#8a4b3a'), hex('#cfc8b8'));
  for (const [x, z] of [[-46,-56],[-46,56],[46,-56],[46,56]]) { const q = P([x, z]); tower(q[0], q[1], 26, a + Math.PI/2); }
  FEAT.push({n:'Team bench buildings', y:6, p:P([-44, 0]), v:'soccer'}, {n:'Bleachers', y:topY + 4, p:P([44, 0]), v:'soccer'});
  const zone = rect(120, 140).map(([x, z]) => P([x, z])); EXC.push({p: zone}); REPL.push(zone);
  V.soccer.walkP = P([-28, -20]); V.soccer.walkF = P([34, 10]); })();
// Replay room and capture rack: inside Memorial Stadium (GPS of the 2023 site-survey photos, west side)
(() => { const [x, z] = toXZ(35.20558, -97.44310); V.rack.x = x; V.rack.z = z; })();
