import re
s = open('/home/claude/site_uky/index.src.html').read()
def R(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:100]); s = s.replace(a, b)
R('<title>Kentucky campus map</title>', '<title>Missouri campus map</title>')
s = re.sub(r'<meta name="claude:search" content="[^"]*">', '<meta name="claude:search" content="A 3D campus map of the University of Missouri in Columbia with street names and landmarks, showing the venues where Hawk-Eye runs replay for basketball, volleyball, baseball, softball and soccer. Orange pins mark the on-site hardware photos.">', s)
R('aria-label="3D map of the University of Kentucky campus venues"', 'aria-label="3D map of the University of Missouri campus venues"')
R('<h1>Kentucky campus map</h1>', '<h1>Missouri campus map</h1>')
i = s.index('const VENUES = ['); j = s.index('];', i) + 2
s = s[:i] + """const VENUES = [
 {id:'hearnes', name:'Hearnes Center', kind:'Volleyball', sports:['Volleyball'], lat:38.93431, lon:-92.33060,
  intro:'Hearnes Center: home of Mizzou volleyball, on the east side of the athletics area next to the softball stadium. The roof lifts off when you fly in. The court is shown with the standard Hawk-Eye volleyball camera set (floor pylons and net cameras). The main switch is in room 12 (Mechanical), off the concourse. The install photos have no GPS, so they are pinned at the building.',
  visit:[['Street','Mick Deaver Memorial Dr'],['Switch','Room 12, Mechanical'],['Next to','Mizzou Softball Stadium, just east']]},
 {id:'mizarena', name:'Mizzou Arena', kind:'Basketball', sports:['Basketball'], lat:38.93250, lon:-92.33385,
  intro:'Mizzou Arena: home of men’s and women’s basketball, south of Memorial Stadium across the parking lots. The roof lifts off when you fly in. The replay room and the capture rack are both inside the arena, along the service corridor.',
  visit:[['Street','Mick Deaver Memorial Dr'],['Replay room','Room 38, service corridor'],['Capture rack','Main Telephone/Data room']]},
 {id:'box', name:'Taylor Stadium', kind:'Baseball', sports:['Baseball'], lat:38.93592, lon:-92.33838,
  intro:'Taylor Stadium at Simmons Field: home of baseball, on the west side of the athletics area between Walton Stadium and the Devine Pavilion. Home plate sits on the south-west and the field opens north-east, with the grandstand along the third-base side. Room 304 (Broadcast) is in the stadium building.',
  visit:[['Street','Research Park Dr'],['Broadcast room','Room 304'],['Next to','Walton Stadium, just west']]},
 {id:'sb', name:'Mizzou Softball Stadium', kind:'Softball', sports:['Softball'], lat:38.93417, lon:-92.32865,
  intro:'Mizzou Softball Stadium (opened 2017): home of softball, at the east end of the athletics area beside Hearnes Center. Home plate sits on the south and the field opens north. The press box sits on top of the grandstand behind home.',
  visit:[['Street','E Stadium Blvd / Mick Deaver Memorial Dr'],['Press box','Above the main entrance, behind home'],['Next to','Hearnes Center, just west']]},
 {id:'soccer', name:'Audrey J. Walton Stadium', kind:'Soccer', sports:['Soccer'], lat:38.93592, lon:-92.33981,
  intro:'Audrey J. Walton Stadium: home of soccer, on the pitch inside the athletics track at the west end of the athletics area. The pitch runs north to south, with the main stand and press box on the west side. The pitch got a new natural-grass surface in 2026. Cameras are on posts at the track fence and on brackets at the top of the stands; the switch is in the storage room under the main stand, reached from the concourse behind it.',
  visit:[['Street','Research Park Dr'],['Switch','Storage room under the main stand'],['Next to','Taylor Stadium, just east']]},
 {id:'rack', name:'Replay room & capture rack', kind:'Capture rack', sports:['Capture rack'], lat:38.93269, lon:-92.33372,
  intro:'The replay room and the capture rack, inside Mizzou Arena. The pin uses the GPS of the survey photos taken in the service corridor. The capture rack is in the Main Telephone/Data room; the replay room is room 38 (Event Hospitality), along the same corridor as Broadcast Engineering (31) and Event Power (37).',
  visit:[['Way in','Mizzou Arena service corridor'],['Replay room','Room 38, Event Hospitality'],['Location','By photo GPS']]}
];""" + s[j:]
R('const LAT0 = 38.033, LON0 = -84.502,', 'const LAT0 = 38.934, LON0 = -92.334,')
i = s.index('// ---------- Kentucky venues ----------'); j = s.index('// soft ground shadow:')
s = s[:i] + open('/home/claude/miz/scripts/helpers.js').read() + open('/home/claude/miz/scripts/venues.js').read() + s[j:]
R("const stemH = p => ({rupp:40, memorial:30}[p.venue] || 18);", "const stemH = p => ({mizarena:34, hearnes:30, rack:34}[p.venue] || 18);")
R("(v.id === 'proud' || v.id === 'cropp' || v.id === 'bell' ? '12px' : '-100%')", "(v.id === 'mizarena' || v.id === 'sb' || v.id === 'soccer' ? '12px' : '-100%')")
R("(walk && !near(v.x, v.z, 700)) || (false)", "(walk && !near(v.x, v.z, 700)) || (v.id === 'rack' && cam.dist > 1500 && sel !== 'rack')")
R("const R0 = {rupp:95, memorial:70}[id] || 90;", "const R0 = {mizarena:110, hearnes:100, rack:30}[id] || 90;")
R("dist: {rupp:230, memorial:170, proud:340, cropp:240, bell:300}[sel] || 440", "dist: {mizarena:320, hearnes:300, box:340, sb:260, soccer:320, rack:280}[sel] || 440")
R("esc(p.folder) + ' / UK</dd>", "esc(p.folder) + ' / Missouri</dd>")
s = re.sub(r"\{id:null, k:'Start here', h:'Kentucky athletics, from above', p:'.*?'\},",
  "{id:null, k:'Start here', h:'Mizzou athletics, from above', p:'All the Hawk-Eye venues sit together in the athletics area around Memorial Stadium: Walton Stadium (soccer) and Taylor Stadium (baseball) side by side on the west, Hearnes Center (volleyball) and the softball stadium on the east, and Mizzou Arena (basketball, plus the replay room and capture rack) to the south.'},", s, flags=re.S)
R("sp = {soccer:'bell', volleyball:'memorial', basketball:'rupp', baseball:'proud', softball:'cropp'}", "sp = {soccer:'soccer', volleyball:'hearnes', basketball:'mizarena', baseball:'box', softball:'sb'}")
R("{tx:cx - 40, ty:0, tz:cz + 300, dist:2500, yaw:.42, pitch:.9}", "{tx:cx, ty:0, tz:cz + 60, dist:2100, yaw:-.35, pitch:.9}")
left = [m.group(0) for m in re.finditer(r".{0,50}(?:rupp|memorial\b|proud|cropp|bell\b|Kentucky|Kroger|Rupp|\bUK\b).{0,30}", s)]
print(left)
assert not [m for m in re.finditer(r'Ole Miss|Gillom|gillom|Oxford|Starkville|Humphrey|Nusz|Dudy', s)]
open('/home/claude/site_miz/index.src.html', 'w').write(s); print('ok', len(s))
