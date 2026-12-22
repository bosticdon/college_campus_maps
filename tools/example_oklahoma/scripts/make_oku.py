import re
s = open('/home/claude/site_uky/index.src.html').read()
def R(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:100]); s = s.replace(a, b)
R('<title>Kentucky campus map</title>', '<title>Oklahoma campus map</title>')
s = re.sub(r'<meta name="claude:search" content="[^"]*">', '<meta name="claude:search" content="A 3D campus map of the University of Oklahoma in Norman with street names and landmarks, showing the venues where Hawk-Eye runs replay for basketball, volleyball, baseball, softball and soccer. Orange pins mark the on-site hardware photos.">', s)
R('aria-label="3D map of the University of Kentucky campus venues"', 'aria-label="3D map of the Oklahoma campus venues"')
R('<h1>Kentucky campus map</h1>', '<h1>Oklahoma campus map</h1>')
i = s.index('const VENUES = ['); j = s.index('];', i) + 2
s = s[:i] + """const VENUES = [
 {id:'mc', name:'McCasland Field House', kind:'Volleyball', sports:['Volleyball'], lat:35.20818, lon:-97.44246, label:'McCasland Field House',
  intro:'McCasland Field House: home of Oklahoma volleyball, just north of Memorial Stadium. The roof lifts off when you fly in. The court is set up for volleyball with the 12 Hawk-Eye cameras, numbered as in the install photos: four up high on brackets, six floor pylons and two on the net posts. Positions follow the SEC volleyball camera plan. The install photos have no GPS, so they are pinned at the building.',
  visit:[['Street','Kuhlman Ct, north of the stadium'],['Switches','Under the pull-out bleachers by the scorer’s table, and at the far end'],['Fiber','“Bleachers East Wall” box']]},
 {id:'lnc', name:'Lloyd Noble Center', kind:'Basketball', sports:['Basketball'], lat:35.18736, lon:-97.44416,
  intro:'The Lloyd Noble Center: home of men’s and women’s basketball, on the south campus surrounded by parking. The roof lifts off when you fly in. The only photo here is from the 2023 site survey.',
  visit:[['Street','Jenkins Ave and Imhoff Rd'],['Next to','John Crain Field to the west, the ballparks to the north'],['Photos','2023 site survey only']]},
 {id:'box', name:'L. Dale Mitchell Park', kind:'Baseball', sports:['Baseball'], lat:35.19052, lon:-97.44640,
  intro:'L. Dale Mitchell Park at Kimrey Family Stadium: home of baseball, on the south campus north of the Lloyd Noble Center. Home plate sits on the south-west and the field opens north-east. The cameras are on the grandstand rails and roof steel either side of the press box.',
  visit:[['Street','Jenkins Ave'],['Cameras','Grandstand rails and roof steel, both ends of the press box'],['Photos','2023 site survey']]},
 {id:'sb', name:'Love’s Field', kind:'Softball', sports:['Softball'], lat:35.19089, lon:-97.44222,
  intro:'Love’s Field: home of softball, opened in 2024 just east of the baseball park. Home plate sits on the south-east corner and the field opens north-west. There are no softball install photos in Drive yet.',
  visit:[['Street','Jenkins Ave and Constitution St'],['Next to','L. Dale Mitchell Park, just west'],['Photos','None yet']]},
 {id:'soccer', name:'John Crain Field', kind:'Soccer', sports:['Soccer'], lat:35.18859, lon:-97.44886,
  intro:'John Crain Field: home of soccer, on the south campus west of the Lloyd Noble Center. The pitch runs east to west, with the two team bench buildings on the north touchline. Four of the six cameras sit under the bench-building canopies and two are on poles at the corners; the Hawk-Eye case is kept inside a bench building.',
  visit:[['Street','Imhoff Rd'],['Case','Inside the bench building, by the fiber drop'],['Next to','Lloyd Noble Center, just east']]},
 {id:'rack', name:'Replay room & capture rack', kind:'Capture rack', sports:['Capture rack'], lat:35.20558, lon:-97.44310,
  intro:'The replay room and the capture rack, inside Gaylord Family-Oklahoma Memorial Stadium. Go in at Gate 2, next to the media will-call window. The rack is in room 2030 (Equipment Room) and the review stations are in the Office Stations room. The pin uses the GPS of the 2023 site-survey photos.',
  visit:[['Way in','Gate 2, by media will-call'],['Rooms','2030 Equipment Room (rack) and Office Stations (replay)'],['Location','By photo GPS']]}
];""" + s[j:]
R('const LAT0 = 38.033, LON0 = -84.502,', 'const LAT0 = 35.197, LON0 = -97.444,')
i = s.index('// ---------- Kentucky venues ----------'); j = s.index('// soft ground shadow:')
s = s[:i] + open('/home/claude/oku/scripts/helpers.js').read() + open('/home/claude/oku/scripts/venues.js').read() + s[j:]
R("const stemH = p => ({rupp:40, memorial:30}[p.venue] || 18);", "const stemH = p => ({lnc:30, mc:20, rack:30}[p.venue] || 18);")
R("(v.id === 'proud' || v.id === 'cropp' || v.id === 'bell' ? '12px' : '-100%')", "(v.id === 'mc' || v.id === 'sb' || v.id === 'soccer' || v.id === 'rack' ? '12px' : '-100%')")
R("(walk && !near(v.x, v.z, 700)) || (false)", "(walk && !near(v.x, v.z, 700)) || (v.id === 'rack' && cam.dist > 1500 && sel !== 'rack')")
R("const R0 = {rupp:95, memorial:70}[id] || 90;", "const R0 = {lnc:95, mc:60, rack:30}[id] || 90;")
R("dist: {rupp:230, memorial:170, proud:340, cropp:240, bell:300}[sel] || 440", "dist: {lnc:300, mc:200, box:340, sb:240, soccer:300, rack:300}[sel] || 440")
R("esc(p.folder) + ' / UK</dd>", "esc(p.folder) + ' / Oklahoma</dd>")
s = re.sub(r"\{id:null, k:'Start here', h:'Kentucky athletics, from above', p:'.*?'\},",
  "{id:null, k:'Start here', h:'Oklahoma athletics, from above', p:'The Hawk-Eye venues sit in two groups about 2 km apart. On the main campus are Memorial Stadium (with the replay room and capture rack) and McCasland Field House (volleyball) just north of it. On the south campus are the Lloyd Noble Center (basketball), L. Dale Mitchell Park (baseball), Love’s Field (softball) and John Crain Field (soccer), all within a few minutes’ walk.'},", s, flags=re.S)
R("sp = {soccer:'bell', volleyball:'memorial', basketball:'rupp', baseball:'proud', softball:'cropp'}", "sp = {soccer:'soccer', volleyball:'mc', basketball:'lnc', baseball:'box', softball:'sb'}")
R("{tx:cx - 40, ty:0, tz:cz + 300, dist:2500, yaw:.42, pitch:.9}", "{tx:cx - 30, ty:0, tz:cz + 30, dist:3600, yaw:.25, pitch:.95}")
left = [m.group(0) for m in re.finditer(r".{0,50}(?:rupp|memorial|proud|cropp|bell\b|Kentucky|Kroger|Rupp|\bUK\b).{0,30}", s)]
print(left)
assert not [m for m in re.finditer(r'Mississippi State|Starkville|Newell|hump', s)], [m.group(0) for m in re.finditer(r'.{40}(?:Mississippi State|Starkville|Newell|hump).{20}', s)][:5]
open('/home/claude/site_oku/index.src.html', 'w').write(s); print('ok', len(s))
