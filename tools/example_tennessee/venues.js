// Food City Center at Thompson-Boling Arena: volleyball and basketball. Octagonal arena on the OSM footprint, light hipped roof (Esri imagery, Oct 2025).
// Volleyball cameras from the 2024 survey: floor pylons, net cams and four block cams under the ribbon board (sections 113 and 129). Positions are approximate.
(() => {
  arena('tba', FOOT.P, {c: [333, -232], ang: Math.PI/2, L: 70, W: 62, h: 32, rise: 5, roof: 'oct', inset: .72, roofC: '#d9dad8', edgeC: '#b9bbbb', wall: '#c8c2b6', court: 'vb',
    bowl0: [16, 11], bowl1: [52, 44], rows: 26, rake: 15, upper: 14, up: 14, board: true,
    vbc: [[-6, 6.4, 1, 'Sideline near'], [6, -6.4, 1, 'Sideline far'], [-9.9, 5.6, 1, 'Left end line'], [-3, 6.4, 1, 'Left attack line'], [9.9, 5.6, 1, 'Right end line'], [3, 6.4, 1, 'Right attack line'],
          [0, 5.5, 2.6, 'Net near'], [0, -5.5, 2.6, 'Net far'], [-24, 4, 12, 'Left block near (sec. 129)'], [-24, -4, 12, 'Left block far (sec. 129)'], [24, 4, 12, 'Right block near (sec. 113)'], [24, -4, 12, 'Right block far (sec. 113)']]}); })();
// Lindsey Nelson Stadium: baseball. Home plate on the north under the rebuilt grandstand, field opens south toward the rail yard (Esri imagery, Oct 2025)
(() => { const home = [-42.2, -46.9], a = 1.55;
  diamond(home[0], home[1], a, {base:27.43, fence:118, mound:18.44, tw:30, id:'box', allDirt:false, dc:'#9a5a3a'});
  const fc = [home[0] + Math.cos(a)*45, home[1] + Math.sin(a)*45];
  const {topY} = standAuto([[-93.5,-16.2],[-71.7,-40.4],[-43.5,-59.2],[-15.2,-44.7],[19.6,-9.6]], fc, {D:18, NR:16, mid:8, roof:.5, rc:'#2f3034', c1:'#3a3a3d', c2:'#2e2e31'});
  FEAT.push({n:'Press box', y:topY + 8, p:[-43, -74], v:'box'}, {n:'Grandstand', y:topY + 4, p:[-85, -35], v:'box'});
  for (const p of [[-130,-40],[45,-35],[-120,70],[40,75]]) tower(p[0], p[1], 34, Math.atan2(home[1] - p[1], home[0] - p[0]) + Math.PI/2);
  const zone = [[-150,-95],[70,-95],[70,100],[-150,100]]; EXC.push({p: zone}); REPL.push(zone);
  V.box.x = -40; V.box.z = 20; V.box.walkP = [-42, -30]; V.box.walkF = home; })();
// Sherri Parker Lee Stadium: softball. Home plate in the south-east corner, field opens north-west; grandstand and press box behind home (Esri imagery)
(() => { const home = [-515, 383.8], a = -2.19;
  diamond(home[0], home[1], a, {base:18.29, fence:64, mound:13.11, tw:24, id:'sb', allDirt:false, dc:'#b4553a'});
  const fc = [home[0] + Math.cos(a)*30, home[1] + Math.sin(a)*30];
  const {topY} = standAuto([[-545.7,394.7],[-504.3,390.4],[-487,368.5],[-481.3,342.2]], fc, {D:11, NR:10, gap:1.4, roof:.7, rc:'#3f8f7a', c1:'#ff8200', c2:'#e07000'});
  prism([[-528,398],[-502,398],[-502,410],[-528,410]], 0, 11, hex('#b5654f'), hex('#3f8f7a'));
  FEAT.push({n:'Press box (green roof)', y:topY + 9, p:[-515, 404], v:'sb'}, {n:'Grandstand', y:topY + 4, p:[-484, 360], v:'sb'});
  for (const p of [[-570,395],[-470,395],[-580,320],[-470,315]]) tower(p[0], p[1], 24, Math.atan2(home[1] - p[1], home[0] - p[0]) + Math.PI/2);
  const zone = [[-610,305],[-450,305],[-450,420],[-610,420]]; EXC.push({p: zone}); REPL.push(zone);
  V.sb.x = -530; V.sb.z = 360; V.sb.walkP = [-512, 375]; V.sb.walkF = [-540, 345]; })();
// Regal Soccer Stadium: soccer. Pitch runs north-south; seats and the green-roofed stadium building on the west touchline (Esri imagery)
(() => { const [cx, cz] = [-366.5, 348.8], a = 1.477, ca = Math.cos(a), sa = Math.sin(a), P = ([x, z]) => [cx + z*ca - x*sa, cz + z*sa + x*ca];
  V.soccer.x = cx; V.soccer.z = cz;
  prism(rect(76, 116).map(P), 0, .3, C.grass2); prism(rect(64, 104).map(P), .3, .5, C.grass);
  for (let k = -5; k < 5; k++) if (k % 2 === 0) prism([[-32,k*10.4],[32,k*10.4],[32,(k+1)*10.4],[-32,(k+1)*10.4]].map(P), .5, .55, hex('#6fb562'));
  loop(rect(76, 116).map(P), 2.2, [.15,.15,.15,.55]);
  const Wl = [1,1,1,.9]; loop(rect(64, 104).map(P), .7, Wl); { const A = P([-32, 0]), B = P([32, 0]); line([A[0],.7,A[1]], [B[0],.7,B[1]], Wl); }
  loop(arc(9.15, 0, Math.PI*2, 28).slice(0,-1).map(P), .7, Wl);
  for (const sg of [-1, 1]) { loop([[-20.15,sg*52],[20.15,sg*52],[20.15,sg*(52-16.5)],[-20.15,sg*(52-16.5)]].map(P), .7, Wl);
    loop([[-9.16,sg*52],[9.16,sg*52],[9.16,sg*(52-5.5)],[-9.16,sg*(52-5.5)]].map(P), .7, Wl);
    prism(rect(7.32, 2).map(p => P([p[0], sg*53 + p[1]])), .5, 2.44, hex('#f4f4ee')); }
  const {topY} = standAuto([[40, -45], [40, 0], [40, 45]].map(P), [cx, cz], {D:14, NR:12, gap:1.2, roof:0, rc:'#2b2b2d', c1:'#b8b8b2', c2:'#a5a59f'});
  prism([[57,-30],[72,-30],[72,30],[57,30]].map(P), 0, 13, hex('#b5654f'), hex('#3f8f7a'));
  for (const [x, z] of [[-40,-56],[-40,56],[40,-58],[40,58]]) { const q = P([x, z]); tower(q[0], q[1], 26, a + Math.PI/2); }
  FEAT.push({n:'Regal Soccer Stadium building', y:16, p:P([64, 0]), v:'soccer'}, {n:'Seats', y:topY + 4, p:P([46, -20]), v:'soccer'});
  const zone = rect(130, 150).map(([x, z]) => P([x, z])); EXC.push({p: zone}); REPL.push(zone);
  V.soccer.walkP = P([28, -20]); V.soccer.walkF = P([-30, 10]); })();
// Replay room and capture rack: Ray & Lucy Hand Digital Studio, Thompson-Boling Arena (survey GPS of the rack and replay-room photos)
(() => { const [x, z] = toXZ(35.95063, -83.92617); V.rack.x = x; V.rack.z = z; })();
