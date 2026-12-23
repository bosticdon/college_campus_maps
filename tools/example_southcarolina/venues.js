// Colonial Life Arena: men's and women's basketball. Octagonal arena on the OSM footprint, flat white roof (Esri imagery)
(() => {
  arena('cla', FOOT.P, {c: [-495, -531], ang: 0, L: 60, W: 52, h: 26, rise: 4, roof: 'oct', inset: .88, roofC: '#e9e8e4', edgeC: '#cfcdc7', wall: '#b9a58a', court: 'bb',
    bowl0: [18, 12], bowl1: [52, 44], rows: 26, rake: 15, upper: 10, up: 12, board: true}); })();
// Carolina Volleyball Center: volleyball. Brick hall next to Carolina Coliseum, flat roof; court with the default pylon/net camera set
(() => {
  arena('cvc', FOOT.G, {c: [-111, -308], ang: Math.PI/2, L: 30, W: 22, h: 11, rise: 1.5, roof: 'oct', inset: .9, roofC: '#7d6c58', edgeC: '#6a5c4a', wall: '#a35a45', court: 'vb',
    bowl0: [12.5, 8.5], bowl1: [20, 15], rows: 8, rake: 5, upper: 0, board: false}); })();
// Founders Park: baseball. Home plate on the south, field opens north; grandstand wraps behind home under the dark roof (traced from Esri imagery)
(() => { const home = [-1004.5, 444.6], a = -1.323;
  diamond(home[0], home[1], a, {base:27.43, fence:118, mound:18.44, tw:30, id:'box', allDirt:false, dc:'#9a5a3a'});
  const fc = [home[0] + Math.cos(a)*45, home[1] + Math.sin(a)*45];
  const {topY} = standAuto([[-1036,345],[-1031.5,385.4],[-1022.5,421.3],[-1011.3,448.2],[-1002.3,454.9],[-982,454.9],[-955,443.7],[-930.2,423.5]], fc, {D:16, NR:14, mid:7, roof:.5, rc:'#3a2a24', c1:'#73000a', c2:'#5c0008'});
  FEAT.push({n:'Press box', y:topY + 8, p:[-1009, 462], v:'box'}, {n:'Grandstand', y:topY + 4, p:[-1040, 400], v:'box'});
  for (const p of [[-1062,300],[-905,318],[-1060,470],[-912,468]]) tower(p[0], p[1], 34, Math.atan2(home[1] - p[1], home[0] - p[0]) + Math.PI/2);
  const zone = [[-1080,285],[-885,285],[-885,520],[-1080,520]]; EXC.push({p: zone}); REPL.push(zone);
  V.box.x = -985; V.box.z = 392; V.box.walkP = [-1000, 430]; V.box.walkF = home; })();
// Carolina Softball Stadium at Beckham Field: softball. Home plate on the north, field opens south; grandstand and press box behind home (Esri imagery)
(() => { const home = [941, 548.9], a = 1.501;
  diamond(home[0], home[1], a, {base:18.29, fence:64, mound:13.11, tw:24, id:'sb', allDirt:false, dc:'#c08a52'});
  const fc = [home[0] + Math.cos(a)*30, home[1] + Math.sin(a)*30];
  const {topY} = standAuto([[909.8,560.9],[918.8,545.3],[932.1,536.4],[950,536.4],[967.9,543.1],[983.5,556.5],[987.9,574.3]], fc, {D:11, NR:10, gap:1.4, roof:.7, rc:'#6b6f75', c1:'#73000a', c2:'#5c0008'});
  prism([[920,515],[946,515],[946,530],[920,530]], 0, 10, hex('#c9c2b4'), hex('#6b6f75'));
  FEAT.push({n:'Press box & suites', y:topY + 8, p:[932, 523], v:'sb'}, {n:'Grandstand', y:topY + 4, p:[985, 560], v:'sb'});
  for (const p of [[898,522],[992,522],[895,632],[995,632]]) tower(p[0], p[1], 24, Math.atan2(home[1] - p[1], home[0] - p[0]) + Math.PI/2);
  const zone = [[870,500],[1010,500],[1010,642],[870,642]]; EXC.push({p: zone}); REPL.push(zone);
  V.sb.x = 945; V.sb.z = 587; V.sb.walkP = [945, 560]; V.sb.walkF = [945, 610]; })();
// Eugene E. Stone III Stadium: soccer. Pitch runs NNE-SSW; seats and the press-box building on the west touchline (Esri imagery)
(() => { const [cx, cz] = [653, 247], a = 1.225, ca = Math.cos(a), sa = Math.sin(a), P = ([x, z]) => [cx + z*ca - x*sa, cz + z*sa + x*ca];
  V.soccer.x = cx; V.soccer.z = cz;
  prism(rect(76, 116).map(P), 0, .3, C.grass2); prism(rect(64, 104).map(P), .3, .5, C.grass);
  for (let k = -5; k < 5; k++) if (k % 2 === 0) prism([[-32,k*10.4],[32,k*10.4],[32,(k+1)*10.4],[-32,(k+1)*10.4]].map(P), .5, .55, hex('#6fb562'));
  loop(rect(76, 116).map(P), 2.2, [.15,.15,.15,.55]);
  const Wl = [1,1,1,.9]; loop(rect(64, 104).map(P), .7, Wl); { const A = P([-32, 0]), B = P([32, 0]); line([A[0],.7,A[1]], [B[0],.7,B[1]], Wl); }
  loop(arc(9.15, 0, Math.PI*2, 28).slice(0,-1).map(P), .7, Wl);
  for (const sg of [-1, 1]) { loop([[-20.15,sg*52],[20.15,sg*52],[20.15,sg*(52-16.5)],[-20.15,sg*(52-16.5)]].map(P), .7, Wl);
    loop([[-9.16,sg*52],[9.16,sg*52],[9.16,sg*(52-5.5)],[-9.16,sg*(52-5.5)]].map(P), .7, Wl);
    prism(rect(7.32, 2).map(p => P([p[0], sg*53 + p[1]])), .5, 2.44, hex('#f4f4ee')); }
  const {topY} = standAuto([[40, -40], [40, 0], [40, 40]].map(P), [cx, cz], {D:10, NR:9, gap:1.2, roof:0, rc:'#2b2b2d', c1:'#a3121c', c2:'#8a0f17'});
  prism([[52,-45],[62,-45],[62,45],[52,45]].map(P), 0, 9, hex('#26262a'), hex('#3a3a3e'));
  for (const [x, z] of [[-46,-56],[-46,56],[46,-60],[46,60]]) { const q = P([x, z]); tower(q[0], q[1], 26, a + Math.PI/2); }
  FEAT.push({n:'Press box (Stone Stadium building)', y:12, p:P([57, 0]), v:'soccer'}, {n:'Seats', y:topY + 4, p:P([44, -20]), v:'soccer'});
  const zone = rect(130, 150).map(([x, z]) => P([x, z])); EXC.push({p: zone}); REPL.push(zone);
  V.soccer.walkP = P([28, -20]); V.soccer.walkF = P([-30, 10]); })();
// Replay room and capture rack: building not recorded in Drive; pinned at Carolina Coliseum, beside the volleyball center
(() => { const [x, z] = toXZ(33.99368, -81.03325); V.rack.x = x; V.rack.z = z; })();
