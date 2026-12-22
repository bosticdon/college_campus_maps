// Mizzou Arena: men's and women's basketball. Walls on the OSM footprint, pale blue-grey dome roof (Google Earth); court runs ESE-WNW as in the survey photos
(() => {
  arena('mizarena', FOOT.P, {c: toXZ(38.93250, -92.33385), ang: .53, L: 60, W: 60, h: 22, rise: 9, roof: 'oct', inset: .6, roofC: '#b7c4cc', edgeC: '#8f9ba3', wall: '#a8836a', court: 'bb',
    bowl0: [20, 14], bowl1: [48, 42], rows: 22, rake: 13, upper: 8, up: 9, board: true}); })();
// Hearnes Center: volleyball. Flat dark roof on the OSM footprint; olive seats; court in the middle with the standard Hawk-Eye volleyball camera set
(() => {
  arena('hearnes', FOOT.G, {c: toXZ(38.93431, -92.33060), ang: -.846, L: 80, W: 60, h: 20, rise: 3, roof: 'oct', inset: .9, roofC: '#4d5157', edgeC: '#62666b', wall: '#c9bea6', court: 'vb',
    bowl0: [13, 9], bowl1: [46, 36], rows: 18, rake: 11, upper: 6, up: 9, board: true, s1: '#8c9467', s2: '#7b845a'}); })();
// Faurot Field at Memorial Stadium: football (no Hawk-Eye replay), drawn simply as a landmark along the line of the field
(() => { const [cx, cz] = toXZ(38.93584, -92.33321), t = -1.182, az = [Math.cos(t), Math.sin(t)], ax = [-Math.sin(t), Math.cos(t)];
  const P = ([u, v]) => [cx + u*ax[0] + v*az[0], cz + u*ax[1] + v*az[1]];
  prism(rect(62, 132).map(P), 0, .5, hex('#4f9a5a'));
  { const W = [1,1,1,.9]; for (let k = -5; k <= 5; k++) { const a = P([-24.4, k*9.14]), b = P([24.4, k*9.14]); line([a[0],.55,a[1]], [b[0],.55,b[1]], W); }
    for (const sg of [-1, 1]) prism([[-24.4,sg*45.7],[24.4,sg*45.7],[24.4,sg*54.8],[-24.4,sg*54.8]].map(P), .5, .56, hex('#1d1d1f')); }
  let prev = sup(36, 70).map(P);
  [[60,92,12],[86,118,26],[108,142,38]].forEach(([a, b, h], k) => { const q = sup(a, b).map(P); ring(q, prev, 0, h, hex(k % 2 ? '#b9b6ad' : '#c8c5bc'), hex('#d6d3ca')); prev = q; });
  { const O = sup(108.5, 142.5).map(P); MK = 1; for (let i = 0; i < O.length; i++) { const a = O[i], b = O[(i+1)%O.length]; quad([b[0],0,b[1]], [a[0],0,a[1]], [a[0],38.4,a[1]], [b[0],38.4,b[1]], hex('#c9c4b8')); } MK = 0; SOLID.push(O); EXC.push({p: O}); }
  loop(prev, 38.2, [.1,.1,.1,.2]); })();
// Taylor Stadium (Simmons Field): baseball. Home plate on the south-west, field opens north-east, grandstand along the third-base side and behind home (traced from Google Earth)
(() => { const GE = IMG(38.9359, -92.3382, .3076, -1.1, 0);
  const wallPx = [[283,105],[420,100],[505,112],[580,180],[608,225],[612,300],[612,438]];
  const surfPx = [[262,445],[258,300],[268,105], ...wallPx, [615,450],[400,452]];
  const {home, ctr} = tracedField(GE, [275,432], -.78, surfPx, wallPx, {base:27.43, fence:115, mound:18.44, tw:30, id:'box', lines:[100, 103]});
  const {topY} = standAuto([[262,220],[255,320],[252,420],[262,455],[300,470],[400,472],[490,470]].map(GE), ctr, {D:18, NR:16, mid:8, roof:.45, c1:'#1d1d1f', c2:'#2b2b2d', cr:'#f1b82d', rc:'#8f98a8'});
  FEAT.push({n:'Press box', y:topY + 10, p:GE([215, 470]), v:'box'}, {n:'Grandstand', y:topY + 5, p:GE([225, 330]), v:'box'});
  for (const p of [[250,90],[640,170],[650,460],[180,300]]) { const P = GE(p); tower(P[0], P[1], 30, Math.atan2(home[1] - P[1], home[0] - P[0]) + Math.PI/2); }
  const zone = [[160,40],[660,40],[660,520],[160,520]].map(GE); EXC.push({p: zone}); REPL.push(zone);
  const c = GE([450, 280]); V.box.x = c[0]; V.box.z = c[1]; V.box.walkP = GE([460, 300]); V.box.walkF = home; })();
// Mizzou Softball Stadium: home plate on the south, field opens north, grandstand and press box wrapped behind home
(() => { const GE = IMG(38.9340, -92.3285, .3037, -1.4, -4.2);
  const wallPx = [[220,205],[245,165],[290,135],[355,120],[420,125],[470,148],[505,195],[512,212]];
  const surfPx = [[355,350],[210,210], ...wallPx, [520,215]];
  const {home, ctr} = tracedField(GE, [355,335], -1.571, surfPx, wallPx, {base:18.29, fence:67, mound:13.11, tw:24, id:'sb', lines:[57, 57], allDirt:false, dc:'#c9743f'});
  const {topY} = standAuto([[240,295],[290,335],[355,352],[420,335],[470,295]].map(GE), ctr, {D:14, NR:12, gap:1.4, roof:.7, rc:'#e6e7e8', c1:'#1d1d1f', c2:'#2b2b2d'});
  FEAT.push({n:'Press box', y:topY + 6, p:GE([355, 410]), v:'sb'}, {n:'Softball clubhouse', y:10, p:GE([175, 210]), v:'sb'});
  for (const p of [[200,140],[510,140],[530,290],[190,300]]) { const P = GE(p); tower(P[0], P[1], 24, Math.atan2(home[1] - P[1], home[0] - P[0]) + Math.PI/2); }
  const zone = [[150,80],[560,80],[560,470],[150,470]].map(GE); EXC.push({p: zone}); REPL.push(zone);
  const c = GE([360, 215]); V.sb.x = c[0]; V.sb.z = c[1]; V.sb.walkP = GE([370, 230]); V.sb.walkF = home; })();
// Audrey J. Walton Stadium: soccer inside the athletics track. Pitch runs north-south (traced from Google Earth), main stand and press box on the west side
(() => { const GE = IMG(38.9360, -92.3398, .3065, -1.1, -.3), [cx, cz] = GE([402, 345]), a = Math.PI/2, ca = Math.cos(a), sa = Math.sin(a), P = ([x, z]) => [cx + z*ca - x*sa, cz + z*sa + x*ca];
  V.soccer.x = cx; V.soccer.z = cz;
  prism(rect(70, 110).map(P), 0, .3, C.grass2); prism(rect(64, 104).map(P), .3, .5, C.grass);
  for (let k = -5; k < 5; k++) if (k % 2 === 0) prism([[-32,k*10.4],[32,k*10.4],[32,(k+1)*10.4],[-32,(k+1)*10.4]].map(P), .5, .55, hex('#6fb562'));
  const Wl = [1,1,1,.9]; loop(rect(64, 104).map(P), .7, Wl); { const A = P([-32, 0]), B = P([32, 0]); line([A[0],.7,A[1]], [B[0],.7,B[1]], Wl); }
  loop(arc(9.15, 0, Math.PI*2, 28).slice(0,-1).map(P), .7, Wl);
  for (const sg of [-1, 1]) { loop([[-20.15,sg*52],[20.15,sg*52],[20.15,sg*(52-16.5)],[-20.15,sg*(52-16.5)]].map(P), .7, Wl);
    loop([[-9.16,sg*52],[9.16,sg*52],[9.16,sg*(52-5.5)],[-9.16,sg*(52-5.5)]].map(P), .7, Wl);
    prism(rect(7.32, 2).map(p => P([p[0], sg*53 + p[1]])), .5, 2.44, hex('#f4f4ee')); }
  const {topY} = standAuto([[56, -40], [56, 0], [56, 40]].map(P), [cx, cz], {D:10, NR:10, gap:1.2, roof:.8, rc:'#3a3a3c', c1:'#1d1d1f', c2:'#2b2b2d'});
  prism(rect(6, 14).map(([x, z]) => P([68 + x, z])), topY, topY + 4, hex('#a8836a'), hex('#3a3a3c'));
  for (const z of [-8, 8]) prism(rect(3, 10).map(([x, w]) => P([-38 + x, z + w])), 0, 2.8, hex('#d8d2c6'), hex('#1d1d1f'));
  for (const [x, z] of [[-62,-72],[-62,72],[64,-72],[64,72]]) { const q = P([x, z]); tower(q[0], q[1], 28, a + Math.PI/2); }
  FEAT.push({n:'Team benches', y:4, p:P([-38, 8]), v:'soccer'}, {n:'Main stand & press box', y:topY + 6, p:P([68, 0]), v:'soccer'});
  const zone = rect(150, 190).map(([x, z]) => P([x + 6, z])); EXC.push({p: zone}); REPL.push(zone);
  V.soccer.walkP = P([-28, -20]); V.soccer.walkF = P([34, 10]); })();
// Replay room and capture rack: GPS of the rack- and replay-room survey photos, inside Mizzou Arena
(() => { const [x, z] = toXZ(38.93269, -92.33372); V.rack.x = x; V.rack.z = z; })();
