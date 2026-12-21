// SJB Pavilion: men's and women's basketball. Walls on the OSM footprint, red roof traced from Google Earth
(() => { const GE = IMG(34.3628, -89.5350, .3843, -.3, 1.0);
  arena('pav', FOOT.P, {c: GE([190, 268]), ang: .454, L: 46, W: 46, h: 26, rise: 2, roof: 'oct', inset: .9, roofC: '#b5463f', edgeC: '#8f3a34', wall: '#cfd2d4', court: 'bb',
    bowl0: [19, 12.5], bowl1: [42, 36], rows: 22, rake: 15, upper: 0, board: true}); })();
// Gillom Athletics Performance Center: volleyball. Long red-roofed hall; court shown with the 12 Hawk-Eye cameras from the SEC volleyball camera plan
(() => {
  arena('gillom', FOOT.G, {c: toXZ(34.358253, -89.545105), ang: 1.4, L: 44, W: 26, h: 12, rise: 4, roof: 'gable', roofC: '#b5463f', wall: '#c9b9a0', court: 'vb',
    bowl0: [12.5, 8.5], bowl1: [22, 13], rows: 10, rake: 5, upper: 0, board: false,
    vbc: [[-11.6,4.6,1.5,'12 · Sideline near'],[-9,7.4,1.5,'16 · Left end line'],[-3,-6.8,1.5,'17 · Left attack line'],[3,-6.8,1.5,'18 · Right attack line'],[9,-6.5,1.5,'19 · Right end line'],[11,-4.5,1.5,'15 · Sideline far'],
          [-12.5,-1.7,8,'14 · Left block far'],[-12.5,1.9,8,'13 · Left block near'],[12.8,-1.7,8,'20 · Right block far'],[12.8,2,8,'21 · Right block near'],[0,-5.5,2.9,'22 · Net far'],[0,5.5,2.9,'23 · Net near']]}); })();
// Vaught-Hemingway Stadium: football (no Hawk-Eye replay), drawn simply as a landmark, turned to the line of the field
(() => { const GE = IMG(34.3628, -89.5350, .3843, -.3, 1.0), [cx, cz] = toXZ(34.36198, -89.53415), t = Math.atan2(240, 150), az = [Math.cos(t), Math.sin(t)], ax = [-Math.sin(t), Math.cos(t)];
  const P = ([u, v]) => [cx + u*ax[0] + v*az[0], cz + u*ax[1] + v*az[1]];
  prism(rect(62, 132).map(P), 0, .5, hex('#7fb070'));
  { const W = [1,1,1,.9]; for (let k = -5; k <= 5; k++) { const a = P([-24.4, k*9.14]), b = P([24.4, k*9.14]); line([a[0],.55,a[1]], [b[0],.55,b[1]], W); }
    for (const sg of [-1, 1]) prism([[-24.4,sg*45.7],[24.4,sg*45.7],[24.4,sg*54.8],[-24.4,sg*54.8]].map(P), .5, .56, hex('#ce1126')); }
  let prev = sup(36, 70).map(P);
  [[58,86,12],[84,106,28],[108,124,44]].forEach(([a, b, h], k) => { const q = sup(a, b).map(P); ring(q, prev, 0, h, hex(k % 2 ? '#b9b6ad' : '#c8c5bc'), hex('#d6d3ca')); prev = q; });
  { const O = sup(108.5, 124.5).map(P); MK = 1; for (let i = 0; i < O.length; i++) { const a = O[i], b = O[(i+1)%O.length]; quad([b[0],0,b[1]], [a[0],0,a[1]], [a[0],44.4,a[1]], [b[0],44.4,b[1]], hex('#c9c4b8')); } MK = 0; SOLID.push(O); EXC.push({p: O}); }
  loop(prev, 44.2, [.1,.1,.1,.2]); })();
// Oxford-University Stadium, Swayze Field: baseball. Home plate on the south-west side, field opens north-east (traced from Google Earth)
(() => { const GE = IMG(34.3623, -89.5298, .3829, -.7, .4);
  const wallPx = [[508,162],[560,152],[640,160],[700,182],[745,215],[770,262],[780,330],[778,412]];
  const surfPx = [[540,436],[500,428],[484,395],[486,300],[494,175], ...wallPx, [760,425],[660,432]];
  const {home, ctr} = tracedField(GE, [517,415], -.785, surfPx, wallPx, {base:27.43, fence:110, mound:18.44, tw:30, id:'box', lines:[98, 98]});
  const {topY} = standAuto([[480,175],[474,260],[470,350],[478,428],[520,446],[620,448],[740,440]].map(GE), ctr, {D:22, NR:18, mid:9, roof:.45, c1:'#14213d', c2:'#0f1a33', cr:'#ce1126', rc:'#e6e7e8'});
  FEAT.push({n:'Press box', y:topY + 10, p:GE([430, 360]), v:'box'}, {n:'Grandstand', y:topY + 5, p:GE([440, 470]), v:'box'});
  for (const p of [[470,110],[790,130],[800,450],[380,560]]) { const P = GE(p); tower(P[0], P[1], 34, Math.atan2(home[1] - P[1], home[0] - P[0]) + Math.PI/2); }
  const zone = [[380,100],[800,100],[800,580],[380,580]].map(GE); EXC.push({p: zone}); REPL.push(zone);
  const c = GE([640, 300]); V.box.x = c[0]; V.box.z = c[1]; V.box.walkP = GE([650, 320]); V.box.walkF = home; })();
// Ole Miss Softball Stadium (opened 2025): home plate on the south-west corner, field opens north-east, L-shaped grandstand and red-roofed building behind home (traced from 2025 satellite imagery; Google Earth still shows the old field)
(() => { const GE = IMG(34.3594, -89.5455, .2465, 0, 0);
  const wallPx = [[403,55],[540,52],[600,62],[640,85],[662,120],[672,170],[674,250],[672,322]];
  const surfPx = [[410,326],[398,250],[398,150], ...wallPx, [600,328],[500,328]];
  const {home, ctr} = tracedField(GE, [414,308], -.785, surfPx, wallPx, {base:18.29, fence:66, mound:13.11, tw:24, id:'sb', lines:[62, 62], allDirt:false, dc:'#c9743f'});
  const {topY} = standAuto([[398,150],[396,230],[400,312],[425,336],[500,336],[570,336]].map(GE), ctr, {D:10, NR:10, gap:1.2, roof:.7, rc:'#b5463f', c1:'#14213d', c2:'#0f1a33'});
  prism([[298,195],[345,195],[345,330],[420,385],[535,385],[535,432],[365,432],[298,365]].map(GE), 0, 10, hex('#b8a48a'), hex('#b5463f'));
  prism([[328,52],[395,52],[395,133],[328,133]].map(GE), 0, 9, hex('#b8a48a'), hex('#b5463f'));
  FEAT.push({n:'Grandstand & press box', y:topY + 6, p:GE([360, 300]), v:'sb'}, {n:'Stadium entrance', y:12, p:GE([300, 420]), v:'sb'});
  for (const p of [[395,40],[690,90],[690,340],[300,150]]) { const P = GE(p); tower(P[0], P[1], 24, Math.atan2(home[1] - P[1], home[0] - P[0]) + Math.PI/2); }
  const zone = [[270,30],[700,30],[700,440],[270,440]].map(GE); EXC.push({p: zone}); REPL.push(zone);
  const c = GE([540, 190]); V.sb.x = c[0]; V.sb.z = c[1]; V.sb.walkP = GE([560, 210]); V.sb.walkF = home; })();
// Ole Miss Soccer Stadium: pitch runs roughly north-south behind the Gillom Center, stand on the west touchline (OSM pitch)
(() => { const [cx, cz] = toXZ(34.358234, -89.5463), a = 1.428, ca = Math.cos(a), sa = Math.sin(a), P = ([x, z]) => [cx + z*ca - x*sa, cz + z*sa + x*ca];
  V.soccer.x = cx; V.soccer.z = cz;
  prism(rect(76, 116).map(P), 0, .3, C.grass2); prism(rect(64, 104).map(P), .3, .5, C.grass);
  for (let k = -5; k < 5; k++) if (k % 2 === 0) prism([[-32,k*10.4],[32,k*10.4],[32,(k+1)*10.4],[-32,(k+1)*10.4]].map(P), .5, .55, hex('#6fb562'));
  loop(rect(76, 116).map(P), 2.2, [.15,.15,.15,.55]);
  const Wl = [1,1,1,.9]; loop(rect(64, 104).map(P), .7, Wl); { const A = P([-32, 0]), B = P([32, 0]); line([A[0],.7,A[1]], [B[0],.7,B[1]], Wl); }
  loop(arc(9.15, 0, Math.PI*2, 28).slice(0,-1).map(P), .7, Wl);
  for (const sg of [-1, 1]) { loop([[-20.15,sg*52],[20.15,sg*52],[20.15,sg*(52-16.5)],[-20.15,sg*(52-16.5)]].map(P), .7, Wl);
    loop([[-9.16,sg*52],[9.16,sg*52],[9.16,sg*(52-5.5)],[-9.16,sg*(52-5.5)]].map(P), .7, Wl);
    prism(rect(7.32, 2).map(p => P([p[0], sg*53 + p[1]])), .5, 2.44, hex('#f4f4ee')); }
  const {topY} = standAuto([[40, -30], [40, 0], [40, 30]].map(P), [cx, cz], {D:10, NR:10, gap:1.2, roof:.8, rc:'#dfe1e2', c1:'#14213d', c2:'#0f1a33'});
  prism(rect(6, 14).map(([x, z]) => P([54 + x, z])), topY, topY + 4, hex('#d8d2c6'), hex('#e6e7e8'));
  for (const z of [-8, 8]) prism(rect(3, 10).map(([x, w]) => P([-40 + x, z + w])), 0, 2.8, hex('#d8d2c6'), hex('#ce1126'));
  for (const [x, z] of [[-46,-56],[-46,56],[46,-56],[46,56]]) { const q = P([x, z]); tower(q[0], q[1], 26, a + Math.PI/2); }
  FEAT.push({n:'Team benches', y:4, p:P([-41, 8]), v:'soccer'}, {n:'Press box', y:topY + 6, p:P([54, 0]), v:'soccer'});
  const zone = rect(120, 130).map(([x, z]) => P([x + 6, z])); EXC.push({p: zone}); REPL.push(zone);
  V.soccer.walkP = P([-30, -20]); V.soccer.walkF = P([34, 10]); })();
// Replay room and capture rack: GPS of the rack-room photos, under the west side of Vaught-Hemingway Stadium
(() => { const [x, z] = toXZ(34.36198, -89.53600); V.rack.x = x; V.rack.z = z; })();
