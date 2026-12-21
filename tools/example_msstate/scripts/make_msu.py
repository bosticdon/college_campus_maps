import re
s = open('/home/claude/site_uky/index.src.html').read()
def R(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:100]); s = s.replace(a, b)
R('<title>Kentucky campus map</title>', '<title>Mississippi State campus map</title>')
s = re.sub(r'<meta name="claude:search" content="[^"]*">', '<meta name="claude:search" content="A 3D campus map of Mississippi State University in Starkville with street names and landmarks, showing the venues where Hawk-Eye runs replay for basketball, volleyball, baseball, softball and soccer. Orange pins mark the on-site hardware photos.">', s)
R('aria-label="3D map of the University of Kentucky campus venues"', 'aria-label="3D map of the Mississippi State campus venues"')
R('<h1>Kentucky campus map</h1>', '<h1>Mississippi State campus map</h1>')
i = s.index('const VENUES = ['); j = s.index('];', i) + 2
s = s[:i] + """const VENUES = [
 {id:'ng', name:'Newell-Grissom Building', kind:'Volleyball', sports:['Volleyball'], lat:33.45451, lon:-88.79666,
  intro:'Newell-Grissom, “Starkvegas”: home of Mississippi State volleyball, on the south side of campus near Davis Wade Stadium. The roof lifts off when you fly in. The court is set up for volleyball with the 12 Hawk-Eye cameras, numbered MSST CAM 1 to 12 as in the install photos: four block cameras on column brackets up high, six floor pylons and two net cameras. Positions follow the SEC volleyball camera plan. The volleyball photos have no GPS, so they are pinned at the building.',
  visit:[['Street','Old Bully Blvd'],['Switches','HEI VB Switch 2 at the bleacher wall; switch 3 at the scorer’s table'],['Storage','Through the exit tunnel under the stands']]},
 {id:'hump', name:'Humphrey Coliseum', kind:'Basketball', sports:['Basketball'], lat:33.46150, lon:-88.79392,
  intro:'“The Hump”: home of men’s and women’s basketball, right beside Dudy Noble Field. The roof lifts off when you fly in. The replay and rack rooms are inside the coliseum, reached from the loading dock on its north side.',
  visit:[['Street','Coliseum Blvd'],['Next to','Dudy Noble Field, just north'],['Replay room','Through the loading dock on the north side']]},
 {id:'box', name:'Dudy Noble Field', kind:'Baseball', sports:['Baseball'], lat:33.46307, lon:-88.79407,
  intro:'Dudy Noble Field at Polk-DeMent Stadium: home of baseball. Home plate sits on the south-west side and the field opens north-east, with the grandstand wrapped behind home. The Hawk-Eye cameras are on the steel under the press-box roof; the switch is in room 3530 (Communications) and the review area is room 1440 (Game Operations / Replay), reached from the field through the door by section 110.',
  visit:[['Street','Adkinson Plaza, by Humphrey Coliseum'],['Switch','Room 3530, Communications'],['Review area','Room 1440, Game Operations / Replay']]},
 {id:'sb', name:'Nusz Park', kind:'Softball', sports:['Softball'], lat:33.46650, lon:-88.79300,
  intro:'Nusz Park: home of softball, at the north end of the athletics area by the track and tennis center. Home plate sits on the south-west and the field opens north-east. The Hawk-Eye cameras are on the backstop net poles and the roof edge; the switch is reached through room 106, and the review area is under the stands.',
  visit:[['Street','Lakeview Dr'],['Switch','Through room 106 (Concessions / Fire Riser)'],['Next to','MSU tennis center and the track complex']]},
 {id:'soccer', name:'MSU Soccer Field', kind:'Soccer', sports:['Soccer'], lat:33.45982, lon:-88.79580,
  intro:'Home of soccer, just south-west of Humphrey Coliseum across Coliseum Blvd. The pitch runs roughly east to west, with the field house at the east end. The junction box is on the field-house side along the touchline.',
  visit:[['Street','Coliseum Blvd'],['Junction box','By the field house, along the touchline'],['Next to','Humphrey Coliseum, just north-east']]},
 {id:'rack', name:'Replay room & capture rack', kind:'Capture rack', sports:['Capture rack'], lat:33.46203, lon:-88.79357,
  intro:'The replay room and the capture rack, inside Humphrey Coliseum. The pin uses the GPS of the rack-room photos. Go in through the loading dock on the north side; the replay room and the rack room are next to each other inside.',
  visit:[['Way in','Loading dock, north side of Humphrey Coliseum'],['Holds','Capture servers, Haivision encoders, SEC-MSST viewers'],['Location','By photo GPS']]}
];""" + s[j:]
R('const LAT0 = 38.033, LON0 = -84.502,', 'const LAT0 = 33.460, LON0 = -88.795,')
i = s.index('// ---------- Kentucky venues ----------'); j = s.index('// soft ground shadow:')
s = s[:i] + open('/home/claude/msu/scripts/helpers.js').read() + open('/home/claude/msu/scripts/venues.js').read() + s[j:]
R("const stemH = p => ({rupp:40, memorial:30}[p.venue] || 18);", "const stemH = p => ({hump:30, ng:20, rack:30}[p.venue] || 18);")
R("(v.id === 'proud' || v.id === 'cropp' || v.id === 'bell' ? '12px' : '-100%')", "(v.id === 'ng' || v.id === 'sb' || v.id === 'soccer' || v.id === 'rack' ? '12px' : '-100%')")
R("(walk && !near(v.x, v.z, 700)) || (false)", "(walk && !near(v.x, v.z, 700)) || (v.id === 'rack' && cam.dist > 1500 && sel !== 'rack')")
R("const R0 = {rupp:95, memorial:70}[id] || 90;", "const R0 = {hump:95, ng:60, rack:30}[id] || 90;")
R("dist: {rupp:230, memorial:170, proud:340, cropp:240, bell:300}[sel] || 440", "dist: {hump:280, ng:190, box:340, sb:240, soccer:300, rack:260}[sel] || 440")
R("esc(p.folder) + ' / UK</dd>", "esc(p.folder) + ' / Mississippi State</dd>")
s = re.sub(r"\{id:null, k:'Start here', h:'Kentucky athletics, from above', p:'.*?'\},",
  "{id:null, k:'Start here', h:'Mississippi State athletics, from above', p:'Most of the Hawk-Eye venues sit together on the north side of campus: Humphrey Coliseum (basketball, plus the replay room and capture rack), Dudy Noble Field right beside it, Nusz Park a short walk north and the soccer field just south-west. Newell-Grissom (volleyball) is on the south side, near Davis Wade Stadium.'},", s, flags=re.S)
R("sp = {soccer:'bell', volleyball:'memorial', basketball:'rupp', baseball:'proud', softball:'cropp'}", "sp = {soccer:'soccer', volleyball:'ng', basketball:'hump', baseball:'box', softball:'sb'}")
R("{tx:cx - 40, ty:0, tz:cz + 300, dist:2500, yaw:.42, pitch:.9}", "{tx:cx - 30, ty:0, tz:cz + 40, dist:2300, yaw:.2, pitch:.9}")
left = [m.group(0) for m in re.finditer(r".{0,50}(?:rupp|memorial|proud|cropp|bell\b|Kentucky|Kroger|Rupp|\bUK\b).{0,30}", s)]
print(left)
assert not [m for m in re.finditer(r'Ole Miss|Gillom|gillom|Oxford', s)], [m.group(0) for m in re.finditer(r'.{40}(?:Ole Miss|Gillom|gillom|Oxford).{20}', s)][:5]
open('/home/claude/site_msu/index.src.html', 'w').write(s); print('ok', len(s))
