import re
s = open('/home/claude/site_uky/index.src.html').read()
def R(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:100]); s = s.replace(a, b)
R('<title>Kentucky campus map</title>', '<title>Tennessee campus map</title>')
s = re.sub(r'<meta name="claude:search" content="[^"]*">', '<meta name="claude:search" content="A 3D campus map of the University of Tennessee in Knoxville with street names and landmarks, showing the venues where Hawk-Eye runs replay for basketball, volleyball, baseball, softball and soccer. Orange pins mark the on-site hardware photos.">', s)
R('aria-label="3D map of the University of Kentucky campus venues"', 'aria-label="3D map of the Tennessee campus venues"')
R('<h1>Kentucky campus map</h1>', '<h1>Tennessee campus map</h1>')
i = s.index('const VENUES = ['); j = s.index('];', i) + 2
s = s[:i] + """const VENUES = [
 {id:'tba', name:'Food City Center', kind:'Volleyball · basketball', sports:['Volleyball','Basketball'], lat:35.9511, lon:-83.9253, label:'Food City Center (Thompson-Boling)',
  intro:'Food City Center at Thompson-Boling Arena: home of Lady Vols volleyball and Vols basketball, on Phillip Fulmer Way by the river. The roof lifts off when you fly in. The volleyball court shows the 12 cameras from the survey (floor pylons, two net cams and four block cams under the ribbon board at sections 113 and 129); their exact spots are approximate. The review station is at the scorer’s table and the switches sit in the tunnel on the replay-table side.',
  visit:[['Street','1600 Phillip Fulmer Way'],['Review station','Scorer’s table'],['Switches','Tunnel, replay-table side (Switch 1 rack-mounted, 2 and 3 on the wall)']]},
 {id:'box', name:'Lindsey Nelson Stadium', kind:'Baseball', sports:['Baseball'], lat:35.94882, lon:-83.92944,
  intro:'Lindsey Nelson Stadium: home of Vols baseball, just south-west of the arena. Home plate is on the north side under the rebuilt grandstand and the field opens south toward the rail yard. The survey photos are from 2023, before the renovation, so some mounts and rooms may have moved. The review spot is behind the first-base dugout.',
  visit:[['Street','1511 Pat Head Summitt St'],['Review spot','Behind the first-base dugout'],['Switch','IT closet on the first-base line']]},
 {id:'sb', name:'Sherri Parker Lee Stadium', kind:'Softball', sports:['Softball'], lat:35.9457, lon:-83.93477,
  intro:'Sherri Parker Lee Stadium: home of Lady Vols softball, on Stephenson Drive by the rail line, next to Regal Soccer Stadium. Home plate is in the south-east corner under the green-roofed press box and the field opens north-west. Cameras go on the light and flag poles; the switch is in the box by camera 4 in the middle of the press-box level.',
  visit:[['Street','2323 Stephenson Dr'],['Review station','Third-base line, IT/storage closet'],['Switch','IT closet, lower concourse section D']]},
 {id:'soccer', name:'Regal Soccer Stadium', kind:'Soccer', sports:['Soccer'], lat:35.94585, lon:-83.93307,
  intro:'Regal Soccer Stadium: home of Lady Vols soccer, beside the softball stadium. The pitch runs north to south with the seats and the green-roofed stadium building on the west touchline. Six cameras: poles at the goal lines, light poles at the penalty boxes and two on the front of the building.',
  visit:[['Street','2317 Stephenson Dr'],['Review station','Midfield, near side between the benches'],['Switch','Ground level, left end of the stand (workout area)']]},
 {id:'rack', name:'Replay room & capture rack', kind:'Capture rack', sports:['Capture rack'], lat:35.95063, lon:-83.92617,
  intro:'The capture rack and the replay room are both in the Ray & Lucy Hand Digital Studio at Thompson-Boling Arena: the rack room is through the production studio, and the replay room is the production room inside the studio, with three stations along the wall. Soccer and non-conference baseball and softball are run from here. The pin sits at the south-west corner of the arena; the 2023 survey photos are placed by their GPS, just outside.',
  visit:[['Building','Hand Digital Studio, 1551 Lake Loudoun Blvd'],['Rack room','Through the production studio'],['Replay room','Production room, stations on the wall left of the door']]}
];""" + s[j:]
R('const LAT0 = 38.033, LON0 = -84.502,', 'const LAT0 = 35.949, LON0 = -83.929,')
i = s.index('// ---------- Kentucky venues ----------'); j = s.index('// soft ground shadow:')
s = s[:i] + open('/home/claude/utk/scripts/helpers.js').read() + open('/home/claude/utk/scripts/venues.js').read() + s[j:]
R("const stemH = p => ({rupp:40, memorial:30}[p.venue] || 18);", "const stemH = p => ({tba:40, rack:30}[p.venue] || 18);")
R("(v.id === 'proud' || v.id === 'cropp' || v.id === 'bell' ? '12px' : '-100%')", "(v.id === 'rack' || v.id === 'sb' ? '12px' : '-100%')")
R("(walk && !near(v.x, v.z, 700)) || (false)", "(walk && !near(v.x, v.z, 700)) || (v.id === 'rack' && cam.dist > 1500 && sel !== 'rack')")
R("const R0 = {rupp:95, memorial:70}[id] || 90;", "const R0 = {tba:110, rack:30}[id] || 90;")
R("dist: {rupp:230, memorial:170, proud:340, cropp:240, bell:300}[sel] || 440", "dist: {tba:330, box:340, sb:240, soccer:300, rack:260}[sel] || 440")
R("esc(p.folder) + ' / UK</dd>", "esc(p.folder) + ' / Tennessee</dd>")
s = re.sub(r"\{id:null, k:'Start here', h:'Kentucky athletics, from above', p:'.*?'\},",
  "{id:null, k:'Start here', h:'Tennessee athletics, from above', p:'All the Hawk-Eye venues sit along the Tennessee River on the south side of campus. Food City Center (Thompson-Boling Arena) hosts volleyball and basketball, and also holds the capture rack and the replay room in the Hand Digital Studio. Lindsey Nelson Stadium (baseball) is a few minutes west. Sherri Parker Lee Stadium (softball) and Regal Soccer Stadium sit side by side on Stephenson Drive, across the rail line to the south-west. Neyland Stadium is just north of the arena.'},", s, flags=re.S)
R("sp = {soccer:'bell', volleyball:'memorial', basketball:'rupp', baseball:'proud', softball:'cropp'}", "sp = {soccer:'soccer', volleyball:'tba', basketball:'tba', baseball:'box', softball:'sb'}")
R("{tx:cx - 40, ty:0, tz:cz + 300, dist:2500, yaw:.42, pitch:.9}", "{tx:cx - 30, ty:0, tz:cz + 20, dist:2600, yaw:.35, pitch:.95}")
left = [m.group(0) for m in re.finditer(r".{0,50}(?:rupp|memorial|proud|cropp|bell\b|Kentucky|Kroger|Rupp|\bUK\b).{0,30}", s)]
print(left)
assert not [m for m in re.finditer(r'Carolina|Gamecock|Columbia|Colonial', s)], [m.group(0) for m in re.finditer(r'.{40}(?:Carolina|Gamecock|Columbia|Colonial).{20}', s)][:5]
open('/home/claude/site_utk/index.src.html', 'w').write(s); print('ok', len(s))
