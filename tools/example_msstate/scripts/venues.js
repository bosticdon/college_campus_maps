// Humphrey Coliseum: men's and women's basketball. Walls on the OSM footprint, grey dome roof (Google Earth)
(() => {
  arena('hump', FOOT.P, {c: toXZ(33.46150, -88.79392), ang: 0, L: 44, W: 44, h: 18, rise: 8, roof: 'oct', inset: .62, roofC: '#9ea3a8', edgeC: '#7f858b', wall: '#c9c2b4', court: 'bb',
    bowl0: [18, 12], bowl1: [44, 38], rows: 22, rake: 13, upper: 0, board: true}); })();
// Newell-Grissom Building: volleyball ("Starkvegas"). Arched trusses over the court; court shown with the 12 Hawk-Eye cameras (MSST CAM 1 to 12) from the SEC volleyball camera plan
(() => {
  arena('ng', FOOT.G, {c: toXZ(33.45451, -88.79666), ang: -1.438, L: 30, W: 25, h: 9, rise: 7, roof: 'barrel', roofC: '#d9dbdc', wall: '#b9876a', court: 'vb',
    bowl0: [12.5, 8.5], bowl1: [24, 19], rows: 12, rake: 6, upper: 0, board: true,
    vbc: [[-11.6,4.6,1.5,'10 · Sideline near'],[-9,7.4,1.5,'3 · Left end line'],[-3,-6.8,1.5,'4 · Left attack line'],[3,-6.8,1.5,'5 · Right attack line'],[9,-6.5,1.5,'6 · Right end line'],[11,-4.5,1.5,'9 · Sideline far'],
          [-12.5,-1.7,8,'2 · Left block far'],[-12.5,1.9,8,'1 · Left block near'],[12.8,-1.7,8,'7 · Right block far'],[12.8,2,8,'8 · Right block near'],[0,-5.5,2.9,'11 · Net far'],[0,5.5,2.9,'12 · Net near']]}); })();
// Davis Wade Stadium at Scott Field: football (no Hawk-Eye replay), drawn simply as a landmark along the line of the field
(() => { const [cx, cz] = toXZ(33.45645, -88.79340), t = Math.PI/2 - 1.431, az = [Math.cos(t), Math.sin(t)], ax = [-Math.sin(t), Math.cos(t)];
  const P = ([u, v]) => [cx + u*ax[0] + v*az[0], cz + u*ax[1] + v*az[1]];
  prism(rect(62, 132).map(P), 0, .5, hex('#7fb070'));
  { const W = [1,1,1,.9]; for (let k = -5; k <= 5; k++) { const a = P([-24.4, k*9.14]), b = P([24.4, k*9.14]); line([a[0],.55,a[1]], [b[0],.55,b[1]], W); }
    for (const sg of [-1, 1]) prism([[-24.4,sg*45.7],[24.4,sg*45.7],[24.4,sg*54.8],[-24.4,sg*54.8]].map(P), .5, .56, hex('#660000')); }
  let prev = sup(36, 70).map(P);
  [[58,86,12],[84,104,26],[106,120,40]].forEach(([a, b, h], k) => { const q = sup(a, b).map(P); ring(q, prev, 0, h, hex(k % 2 ? '#b9b6ad' : '#c8c5bc'), hex('#d6d3ca')); prev = q; });
  { const O = sup(106.5, 120.5).map(P); MK = 1; for (let i = 0; i < O.length; i++) { const a = O[i], b = O[(i+1)%O.length]; quad([b[0],0,b[1]], [a[0],0,a[1]], [a[0],40.4,a[1]], [b[0],40.4,b[1]], hex('#c9c4b8')); } MK = 0; SOLID.push(O); EXC.push({p: O}); }
  loop(prev, 40.2, [.1,.1,.1,.2]); })();
// Dudy Noble Field, Polk-DeMent Stadium: baseball. Home plate on the south-west, field opens north-east, grandstand wrapped behind home (traced from Google Earth)
(() => { const GE = IMG(33.4625, -88.7943, .4103, -.2, -1.4);
  const wallPx = [[322,-40],[420,-25],[520,-5],[575,40],[592,120],[592,200],[586,262]];
  const surfPx = [[330,262],[315,200],[315,100], ...wallPx, [570,272],[450,272]];
  const {home, ctr} = tracedField(GE, [346,240], -.735, surfPx, wallPx, {base:27.43, fence:110, mound:18.44, tw:30, id:'box', lines:[100, 100]});
  const {topY} = standAuto([[300,60],[300,150],[305,250],[330,285],[420,292],[500,278]].map(GE), ctr, {D:24, NR:20, mid:10, roof:.45, c1:'#5d1725', c2:'#4c1220', cr:'#660000', rc:'#8f98a8'});
  FEAT.push({n:'Press box', y:topY + 10, p:GE([250, 260]), v:'box'}, {n:'Grandstand', y:topY + 5, p:GE([270, 330]), v:'box'});
  for (const p of [[300,-20],[620,30],[640,280],[230,60]]) { const P = GE(p); tower(P[0], P[1], 34, Math.atan2(home[1] - P[1], home[0] - P[0]) + Math.PI/2); }
  const zone = [[220,-60],[650,-60],[650,345],[220,345]].map(GE); EXC.push({p: zone}); REPL.push(zone);
  const c = GE([470, 120]); V.box.x = c[0]; V.box.z = c[1]; V.box.walkP = GE([480, 140]); V.box.walkF = home; })();
// Nusz Park: softball. Home plate on the south-west, field opens north-east, cameras on the backstop net poles and the scoreboard building
(() => { const GE = IMG(33.4662, -88.7932, .4182, .7, -.4);
  const wallPx = [[395,118],[440,103],[520,98],[570,123],[595,165],[600,210],[590,238]];
  const surfPx = [[430,276],[400,232],[392,150], ...wallPx, [575,252],[500,272]];
  const {home, ctr} = tracedField(GE, [448,258], -.983, surfPx, wallPx, {base:18.29, fence:66, mound:13.11, tw:24, id:'sb', lines:[62, 62], allDirt:false, dc:'#c9743f'});
  const {topY} = standAuto([[392,215],[405,252],[438,280],[480,286],[522,276]].map(GE), ctr, {D:12, NR:11, gap:1.4, roof:.7, rc:'#dfe1e2', c1:'#5d1725', c2:'#4c1220'});
  FEAT.push({n:'Grandstand & press box', y:topY + 6, p:GE([450, 300]), v:'sb'}, {n:'Softball facility', y:12, p:GE([345, 190]), v:'sb'});
  for (const p of [[385,95],[610,110],[620,245],[380,270]]) { const P = GE(p); tower(P[0], P[1], 24, Math.atan2(home[1] - P[1], home[0] - P[0]) + Math.PI/2); }
  const zone = [[370,80],[630,80],[630,320],[370,320]].map(GE); EXC.push({p: zone}); REPL.push(zone);
  const c = GE([520, 180]); V.sb.x = c[0]; V.sb.z = c[1]; V.sb.walkP = GE([530, 190]); V.sb.walkF = home; })();
// MSU Soccer Field: pitch runs roughly east-west (traced from Google Earth), small stand and press box on the south touchline, field house at the east end
(() => { const GE = IMG(33.4595, -88.7955, .4097, -.5, .4), [cx, cz] = GE([318, 200]), a = .23, ca = Math.cos(a), sa = Math.sin(a), P = ([x, z]) => [cx + z*ca - x*sa, cz + z*sa + x*ca];
  V.soccer.x = cx; V.soccer.z = cz;
  prism(rect(74, 116).map(P), 0, .3, C.grass2); prism(rect(64, 104).map(P), .3, .5, C.grass);
  for (let k = -5; k < 5; k++) if (k % 2 === 0) prism([[-32,k*10.4],[32,k*10.4],[32,(k+1)*10.4],[-32,(k+1)*10.4]].map(P), .5, .55, hex('#6fb562'));
  loop(rect(74, 116).map(P), 2.2, [.15,.15,.15,.55]);
  const Wl = [1,1,1,.9]; loop(rect(64, 104).map(P), .7, Wl); { const A = P([-32, 0]), B = P([32, 0]); line([A[0],.7,A[1]], [B[0],.7,B[1]], Wl); }
  loop(arc(9.15, 0, Math.PI*2, 28).slice(0,-1).map(P), .7, Wl);
  for (const sg of [-1, 1]) { loop([[-20.15,sg*52],[20.15,sg*52],[20.15,sg*(52-16.5)],[-20.15,sg*(52-16.5)]].map(P), .7, Wl);
    loop([[-9.16,sg*52],[9.16,sg*52],[9.16,sg*(52-5.5)],[-9.16,sg*(52-5.5)]].map(P), .7, Wl);
    prism(rect(7.32, 2).map(p => P([p[0], sg*53 + p[1]])), .5, 2.44, hex('#f4f4ee')); }
  const {topY} = standAuto([[40, -30], [40, 0], [40, 30]].map(P), [cx, cz], {D:8, NR:8, gap:1.2, roof:.8, rc:'#dfe1e2', c1:'#5d1725', c2:'#4c1220'});
  prism(rect(6, 12).map(([x, z]) => P([50 + x, z])), topY, topY + 4, hex('#d8d2c6'), hex('#e6e7e8'));
  for (const z of [-8, 8]) prism(rect(3, 10).map(([x, w]) => P([-39 + x, z + w])), 0, 2.8, hex('#d8d2c6'), hex('#660000'));
  for (const [x, z] of [[-44,-56],[-44,56],[44,-56],[44,56]]) { const q = P([x, z]); tower(q[0], q[1], 26, a + Math.PI/2); }
  FEAT.push({n:'Team benches', y:4, p:P([-40, 8]), v:'soccer'}, {n:'Press box', y:topY + 6, p:P([50, 0]), v:'soccer'});
  const zone = rect(120, 140).map(([x, z]) => P([x + 6, z])); EXC.push({p: zone}); REPL.push(zone);
  V.soccer.walkP = P([-28, -20]); V.soccer.walkF = P([34, 10]); })();
// Replay room and capture rack: GPS of the rack-room photos, on the north side of Humphrey Coliseum
(() => { const [x, z] = toXZ(33.46203, -88.79357); V.rack.x = x; V.rack.z = z; })();
