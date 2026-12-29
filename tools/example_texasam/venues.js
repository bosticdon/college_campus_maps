// Reed Arena: volleyball and basketball. Rounded-square bowl under a white roof, tilted about 20 degrees off east-west; the OSM footprint also takes in the south-east annex, drawn as a plain block (Esri imagery, Vivid Jan 2026).
// Volleyball cameras from the 2023 survey: floor pylons, net-pole cams and four block cams hung under the ribbon board. Positions are approximate.
(() => { const c = [-262, 14], ang = -0.35;
  const F = rot(sup(60, 52, 40, 4), c[0], c[1], ang); REPL.push(FOOT.R); EXC.push({p: FOOT.R});
  prism(rot([[20,40],[90,40],[90,95],[20,95]], c[0], c[1], ang), 0, 14, hex('#d8d4ca'), hex('#e9e8e4'));
  arena('reed', F, {c, ang, L: 58, W: 50, h: 30, rise: 4, roof: 'oct', inset: .8, roofC: '#eeeeea', edgeC: '#cfd0ce', wall: '#cbbfa8', court: 'vb',
    bowl0: [16, 11], bowl1: [50, 43], rows: 24, rake: 14, upper: 12, up: 6, board: true,
    vbc: [[-6, 6.4, 1, 'Sideline near'], [6, -6.4, 1, 'Sideline far'], [-9.9, 5.6, 1, 'Left end line'], [-3, 6.4, 1, 'Left attack line'], [9.9, 5.6, 1, 'Right end line'], [3, 6.4, 1, 'Right attack line'],
          [0, 5.5, 2.6, 'Net near'], [0, -5.5, 2.6, 'Net far'], [-6, 4, 24, 'Left block near (ribbon board)'], [-6, -4, 24, 'Left block far (ribbon board)'], [6, 4, 24, 'Right block near (ribbon board)'], [6, -4, 24, 'Right block far (ribbon board)']]}); })();
// Olsen Field at Blue Bell Park: baseball. Home plate on the south side under the roofed grandstand (sections 104 to 110), field opens north toward Kyle Field (Esri imagery)
(() => { const home = [198.8, 54.6], a = -1.554;
  diamond(home[0], home[1], a, {base:27.43, fence:118, mound:18.44, tw:30, id:'olsen', allDirt:false, dc:'#a5553a'});
  const fc = [home[0] + Math.cos(a)*45, home[1] + Math.sin(a)*45];
  const front = rot(arc(22, Math.PI*.55, Math.PI*1.45, 16), home[0], home[1], a);
  const {topY} = standAuto(front, fc, {D:24, NR:22, mid:10, roof:.6, rc:'#c9cbcc', c1:'#2f5a4a', c2:'#284d3f'});
  FEAT.push({n:'Press box', y:topY + 9, p:rot([[-44, 0]], home[0], home[1], a)[0], v:'olsen'}, {n:'Cams 2-6 under the roof (sec. 104-110)', y:topY + 3, p:rot([[-30, 12]], home[0], home[1], a)[0], v:'olsen'});
  const zone = rot([[-60,-80],[140,-80],[140,80],[-60,80]], home[0], home[1], a); EXC.push({p: zone}); REPL.push(zone);
  V.olsen.x = home[0] + Math.cos(a)*40; V.olsen.z = home[1] + Math.sin(a)*40; V.olsen.walkP = rot([[-14, 0]], home[0], home[1], a)[0]; V.olsen.walkF = home; })();
// Davis Diamond: softball. Home plate on the south side by the brick press-box building, field opens north (Esri imagery)
(() => { const home = [-235.4, 368.8], a = -1.571;
  diamond(home[0], home[1], a, {base:18.29, fence:62, mound:13.11, tw:24, id:'davis', allDirt:false, dc:'#b4553a'});
  const fc = [home[0] + Math.cos(a)*30, home[1] + Math.sin(a)*30];
  const front = rot(arc(14, Math.PI*.58, Math.PI*1.42, 14), home[0], home[1], a);
  const {topY} = standAuto(front, fc, {D:14, NR:14, gap:1.4, roof:.6, rc:'#8c9196', c1:'#500000', c2:'#5f1010'});
  prism(rot([[-34,-14],[-24,-14],[-24,14],[-34,14]], home[0], home[1], a), 0, 12, hex('#b5654f'), hex('#8c9196'));
  FEAT.push({n:'Press box (Cams 2, 3, 5, 6 on its pillars)', y:topY + 9, p:rot([[-29, 0]], home[0], home[1], a)[0], v:'davis'});
  const zone = rot([[-45,-55],[80,-55],[80,55],[-45,55]], home[0], home[1], a); EXC.push({p: zone}); REPL.push(zone);
  V.davis.x = home[0] + Math.cos(a)*22; V.davis.z = home[1] + Math.sin(a)*22; V.davis.walkP = rot([[-10, 0]], home[0], home[1], a)[0]; V.davis.walkF = home; })();
// Ellis Field: soccer. Pitch runs north-west to south-east; Ellis Field Stands (primary, IT closet underneath) on the north-east touchline, Bill Moore Stands on the south-west (Esri imagery)
(() => { const [cx, cz] = [-81, 219], a = 0.906, ca = Math.cos(a), sa = Math.sin(a), P = ([x, z]) => [cx + z*ca - x*sa, cz + z*sa + x*ca];
  V.ellis.x = cx; V.ellis.z = cz;
  prism(rect(76, 116).map(P), 0, .3, C.grass2); prism(rect(68, 105).map(P), .3, .5, C.grass);
  for (let k = -5; k < 5; k++) if (k % 2 === 0) prism([[-34,k*10.5],[34,k*10.5],[34,(k+1)*10.5],[-34,(k+1)*10.5]].map(P), .5, .55, hex('#6fb562'));
  const Wl = [1,1,1,.9]; loop(rect(68, 105).map(P), .7, Wl); { const A = P([-34, 0]), B = P([34, 0]); line([A[0],.7,A[1]], [B[0],.7,B[1]], Wl); }
  loop(arc(9.15, 0, Math.PI*2, 28).slice(0,-1).map(P), .7, Wl);
  for (const sg of [-1, 1]) { loop([[-20.15,sg*52.5],[20.15,sg*52.5],[20.15,sg*(52.5-16.5)],[-20.15,sg*(52.5-16.5)]].map(P), .7, Wl);
    loop([[-9.16,sg*52.5],[9.16,sg*52.5],[9.16,sg*(52.5-5.5)],[-9.16,sg*(52.5-5.5)]].map(P), .7, Wl);
    prism(rect(7.32, 2).map(p => P([p[0], sg*53.5 + p[1]])), .5, 2.44, hex('#f4f4ee')); }
  let tE = 0, tW = 0;
  for (const sx of [-1, 1]) { const {topY} = standAuto([[sx*39, -38], [sx*39, 0], [sx*39, 38]].map(P), [cx, cz], {D:11, NR:12, gap:1.2, roof:sx < 0 ? .6 : 0, rc:'#8c9196', c1:'#500000', c2:'#5f1010', wc:'#d8cdb6'}); if (sx < 0) tE = topY; else tW = topY; }
  for (const [x, z] of [[-45,-58],[-45,58],[45,-58],[45,58]]) { const q = P([x, z]); tower(q[0], q[1], 30, a + Math.PI/2); }
  FEAT.push({n:'Ellis Field Stands (IT closet underneath)', y:tE + 6, p:P([-48, 0]), v:'ellis'}, {n:'Bill Moore Stands', y:tW + 4, p:P([48, 0]), v:'ellis'}, {n:'Review station (midfield, near side)', y:3, p:P([-36, 0]), v:'ellis'});
  const zone = rect(120, 140).map(P); EXC.push({p: zone}); REPL.push(zone);
  V.ellis.walkP = P([-30, -15]); V.ellis.walkF = P([10, 10]); })();
// Kyle Field (landmark): a stepped bowl in place of its single OSM block, field running north-east to south-west
(() => { const [ix, iz] = [298.5, -429.5], a = 0.897, N = 20, R = (pts, cx, cz) => rot(pts, cx, cz, a);
  let prev = R(sup(66, 34, 56, 6), ix, iz);
  for (let r = 1; r <= N; r++) { const t = r/N, q = R(sup(66 + 100*t, 34 + 110*t, 56, 6 - 2.5*t), ix, iz); ring(q, prev, 0, 2 + 50*t, hex(r % 2 ? '#c4bfb5' : '#b1aca2'), hex(r % 2 ? '#d0cbc1' : '#bdb8ae')); prev = q; }
  prism(R(rect(110, 49), ix, iz), 0, .4, C.grass); for (const sg of [-1, 1]) prism(R(rect(9, 49).map(([u, v]) => [u + sg*50, v]), ix, iz), .4, .45, hex('#500000'));
  EXC.push({p: R(sup(170, 148, 40, 4), ix, iz)}); })();
// Capture rack (12th Man Productions, rack 63) and replay room (interview-room closet): both at the south end of Kyle Field (GPS of the Jan 2026 rack photo; the 2023 survey GPS falls on the field)
(() => { const [x, z] = toXZ(30.60889, -96.33990); V.rack.x = x; V.rack.z = z; })();
