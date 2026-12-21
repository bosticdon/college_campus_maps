import re
s = open('/home/claude/site_uky/index.src.html').read()
def R(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:100]); s = s.replace(a, b)
R('<title>Kentucky campus map</title>', '<title>Ole Miss campus map</title>')
s = re.sub(r'<meta name="claude:search" content="[^"]*">', '<meta name="claude:search" content="A 3D campus map of the University of Mississippi in Oxford with street names and landmarks, showing the venues where Hawk-Eye runs replay for basketball, volleyball, baseball, softball and soccer. Orange pins mark the on-site hardware photos.">', s)
R('aria-label="3D map of the University of Kentucky campus venues"', 'aria-label="3D map of the Ole Miss campus venues"')
R('<h1>Kentucky campus map</h1>', '<h1>Ole Miss campus map</h1>')
i = s.index('const VENUES = ['); j = s.index('];', i) + 2
s = s[:i] + """const VENUES = [
 {id:'gillom', name:'Gillom Athletics Performance Center', kind:'Volleyball', sports:['Volleyball'], lat:34.35826, lon:-89.54511,
  intro:'The Gillom Center: home of Ole Miss volleyball, on Hathorn Road next to the soccer stadium. The roof lifts off when you fly in. The court is set up for volleyball, with the 12 Hawk-Eye cameras placed from the SEC volleyball camera plan: six floor pylons, two net cameras and four block cameras rigged up high. The camera numbers come from the plan; the install photos number the Gillom floor positions 3 to 10. The CAT-6 comes up through the floor box at the scorer’s table and the “Network Floor West” panel in the bleacher wall.',
  visit:[['Street','Hathorn Rd, next to the soccer stadium and the softball stadium'],['Switch','Floor box at the scorer’s table, and the panel in the bleacher wall'],['Storage','Under the stairs']]},
 {id:'pav', name:'SJB Pavilion', kind:'Basketball', sports:['Basketball'], lat:34.36320, lon:-89.53583,
  intro:'The Sandy and John Black Pavilion: home of men’s and women’s basketball, beside Vaught-Hemingway Stadium. The roof lifts off when you fly in. There are no Pavilion install photos in Drive yet.',
  visit:[['Street','All-American Dr'],['Next to','Vaught-Hemingway Stadium and the Pavilion parking garage'],['Replay room','Short walk south-west (see Replay room & capture rack)']]},
 {id:'box', name:'Swayze Field', kind:'Baseball', sports:['Baseball'], lat:34.36235, lon:-89.52955,
  intro:'Oxford-University Stadium at Swayze Field: home of baseball, on the east side of campus. Home plate sits on the south-west side and the field opens north-east. The Hawk-Eye cameras are on the press-box level behind home plate, and the baseball rack is in the game-ops room.',
  visit:[['Street','Hill Dr, east of the stadium area'],['Cameras','Press-box level, behind home plate'],['Switch','Game-ops room']]},
 {id:'sb', name:'Ole Miss Softball Stadium', kind:'Softball', sports:['Softball'], lat:34.35970, lon:-89.54520,
  intro:'Home of softball, opened in 2025, on the north side of Hathorn Road across from the Gillom Center. Home plate sits on the south-west corner and the field opens north-east. The Hawk-Eye cameras are on the canopy columns of the grandstand (Cams 1 to 6), and the press box is through door 108 on the concourse (badge access).',
  visit:[['Street','Hathorn Rd'],['Press box','Door 108 on the concourse, authorized personnel only'],['Next to','Gillom Center and the soccer stadium, across the road']]},
 {id:'soccer', name:'Ole Miss Soccer Stadium', kind:'Soccer', sports:['Soccer'], lat:34.35823, lon:-89.54630,
  intro:'Home of soccer, directly behind the Gillom Center. The pitch runs roughly north to south with the stand and press box on the west touchline. The soccer review case is kept in the replay room, and the goal-line camera housings are stored at the stadium between games.',
  visit:[['Street','Hathorn Rd'],['Next to','Gillom Center, just east'],['Review case','Kept in the replay room']]},
 {id:'rack', name:'Replay room & capture rack', kind:'Capture rack', sports:['Capture rack'], lat:34.36186, lon:-89.53609,
  intro:'The replay room and the capture rack. The pin uses the GPS of the rack-room photos, by the loading dock west of Vaught-Hemingway Stadium. Go in through the “Security check-in · all event level access” door: the replay room is room 030, and the rack is in the Telecom room.',
  visit:[['Way in','Security check-in door by the loading dock'],['Rooms','030 (replay room) and the Telecom room (rack)'],['Location','By photo GPS']]}
];""" + s[j:]
R('const LAT0 = 38.033, LON0 = -84.502,', 'const LAT0 = 34.360, LON0 = -89.539,')
i = s.index('// ---------- Kentucky venues ----------'); j = s.index('// soft ground shadow:')
s = s[:i] + open('/home/claude/olm/scripts/helpers.js').read() + open('/home/claude/olm/scripts/venues.js').read() + s[j:]
R("const stemH = p => ({rupp:40, memorial:30}[p.venue] || 18);", "const stemH = p => ({pav:34, gillom:22, rack:30}[p.venue] || 18);")
R("(v.id === 'proud' || v.id === 'cropp' || v.id === 'bell' ? '12px' : '-100%')", "(v.id === 'gillom' || v.id === 'sb' || v.id === 'soccer' || v.id === 'rack' ? '12px' : '-100%')")
R("(walk && !near(v.x, v.z, 700)) || (false)", "(walk && !near(v.x, v.z, 700)) || (v.id === 'rack' && cam.dist > 1500 && sel !== 'rack')")
R("const R0 = {rupp:95, memorial:70}[id] || 90;", "const R0 = {pav:95, gillom:80, rack:30}[id] || 90;")
R("dist: {rupp:230, memorial:170, proud:340, cropp:240, bell:300}[sel] || 440", "dist: {pav:260, gillom:200, box:340, sb:240, soccer:300, rack:260}[sel] || 440")
R("esc(p.folder) + ' / UK</dd>", "esc(p.folder) + ' / Ole Miss</dd>")
s = re.sub(r"\{id:null, k:'Start here', h:'Kentucky athletics, from above', p:'.*?'\},",
  "{id:null, k:'Start here', h:'Ole Miss athletics, from above', p:'The Hawk-Eye venues sit in two groups about a mile apart. On Hathorn Road to the south-west are the Gillom Center (volleyball), the soccer stadium behind it and the new softball stadium across the road. To the north-east are the SJB Pavilion and the replay room by Vaught-Hemingway Stadium, with Swayze Field a short walk east.'},", s, flags=re.S)
R("sp = {soccer:'bell', volleyball:'memorial', basketball:'rupp', baseball:'proud', softball:'cropp'}", "sp = {soccer:'soccer', volleyball:'gillom', basketball:'pav', baseball:'box', softball:'sb'}")
R("{tx:cx - 40, ty:0, tz:cz + 300, dist:2500, yaw:.42, pitch:.9}", "{tx:cx - 190, ty:0, tz:cz + 20, dist:2600, yaw:.2, pitch:.9}")
left = [m.group(0) for m in re.finditer(r".{0,50}(?:rupp|memorial|proud|cropp|bell\b|Kentucky|Kroger|Rupp|\bUK\b).{0,30}", s)]
print(left)
assert not [m for m in re.finditer(r'LSU|Tiger|pmac|Maravich', s)], [m.group(0) for m in re.finditer(r'.{40}(?:LSU|Tiger|pmac|Maravich).{20}', s)][:5]
open('/home/claude/site_olm/index.src.html', 'w').write(s); print('ok', len(s))
