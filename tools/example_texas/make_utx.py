import re
s = open('/home/claude/site_uky/index.src.html').read()
def R(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:100]); s = s.replace(a, b)
R('<title>Kentucky campus map</title>', '<title>Texas campus map</title>')
s = re.sub(r'<meta name="claude:search" content="[^"]*">', '<meta name="claude:search" content="A 3D campus map of the University of Texas at Austin with street names and landmarks, showing the venues where Hawk-Eye runs replay for basketball, volleyball, baseball, softball and soccer. Orange pins mark the on-site hardware photos.">', s)
R('aria-label="3D map of the University of Kentucky campus venues"', 'aria-label="3D map of the Texas campus venues"')
R('<h1>Kentucky campus map</h1>', '<h1>Texas campus map</h1>')
i = s.index('const VENUES = ['); j = s.index('];', i) + 2
s = s[:i] + """const VENUES = [
 {id:'gre', name:'Gregory Gymnasium', kind:'Volleyball', sports:['Volleyball'], lat:30.28400, lon:-97.73650, label:'Gregory Gym',
  intro:'Gregory Gymnasium: home of Texas volleyball, on Speedway in the middle of campus. The roof lifts off when you fly in. The court shows the cameras from the 2024 install: floor pylons, two net cams, block cams on the balcony rail (CAM-7 is the right block cam) and a ceiling block-touch cam; their exact spots are approximate. The volleyball rack and its switches sit in the storage area off the court.',
  visit:[['Street','2101 Speedway'],['Rack','Storage area off the court'],['Fiber','Panel ports 73 to 78 (cam switches 1 and 2, table client)']]},
 {id:'moody', name:'Moody Center', kind:'Basketball', sports:['Basketball'], lat:30.28094, lon:-97.73065,
  intro:'Moody Center: home of Texas basketball since 2022, on Robert Dedman Drive at the east edge of campus, next to I-35. The roof lifts off when you fly in. The Hawk-Eye converter sits at the court-bench floor box, and the basketball fiber runs back to the capture rack in DKR stadium.',
  visit:[['Street','2001 Robert Dedman Dr'],['Connections','Court-bench floor box'],['Fiber','Rack panel, Moody - BB ports']]},
 {id:'dff', name:'UFCU Disch-Falk Field', kind:'Baseball', sports:['Baseball'], lat:30.27975, lon:-97.72640,
  intro:'UFCU Disch-Falk Field: home of Texas baseball, across I-35 on Martin Luther King Jr Boulevard. Home plate is in the south-west corner under the roofed grandstand and the field opens north-east; the surface is artificial turf. The operator station and camera switch are in the press box (first door on the right off the press-box corridor), and the cameras sit under the grandstand roof.',
  visit:[['Street','1300 E Martin Luther King Jr Blvd'],['Operator station','Press box, first door on the right'],['Fiber','Enclosure DFF 1.124 to the TV-truck enclosure']]},
 {id:'mcc', name:'McCombs Field', kind:'Softball', sports:['Softball'], lat:30.28080, lon:-97.72490, label:'Red & Charline McCombs Field',
  intro:'Red and Charline McCombs Field: home of Texas softball, just north-east of Disch-Falk on Comal Street. Home plate is in the south-west corner by the grandstand and press box, and the field opens north-east. Cams 1, 2, 3, 5 and 6 sit on poles along the top rail of the stands, Cam 4 is under the press-box overhang, and the replay review area is at field level by the dugout.',
  visit:[['Street','2001 Comal St'],['Review area','Field level by the dugout, next to the umpire lounge (1.114)'],['Switch','Wall-mounted rack']]},
 {id:'myers', name:'Mike A. Myers Stadium', kind:'Soccer', sports:['Soccer'], lat:30.28250, lon:-97.73000,
  intro:'Mike A. Myers Stadium: home of Texas soccer (and track), between DKR stadium and Moody Center on Clyde Littlefield Drive. The pitch sits inside the running track with long stands on both touchlines. The cameras sit on the stand rails, at the midfield spots on top of the stands and on light-pole spots; the cam switch, the replay client switch and replay station RR1 are in the press box.',
  visit:[['Street','707 Clyde Littlefield Dr'],['Switches','Press box (fiber ports 109 to 112)'],['Review station','RR1, press box']]},
 {id:'rack', name:'Replay room & capture rack', kind:'Capture rack', sports:['Capture rack'], lat:30.28459, lon:-97.73348,
  intro:'The capture rack and the replay room (stations RR2 and RR3) are on the west side of Darrell K Royal-Texas Memorial Stadium, at its north end. Fiber runs from the rack to Gregory Gym (volleyball), Myers Stadium (soccer), Moody Center (basketball) and Disch-Falk (baseball), and the AT&T handoff comes in here. The pin is placed by the GPS of the 2024 rack and replay-room photos; the room number is not recorded in Drive yet.',
  visit:[['Building','DKR stadium, west side (north end)'],['Rack','Fiber panels for every venue, AT&T handoff'],['Replay room','Stations RR2 and RR3']]}
];""" + s[j:]
R('const LAT0 = 38.033, LON0 = -84.502,', 'const LAT0 = 30.2825, LON0 = -97.7310,')
i = s.index('// ---------- Kentucky venues ----------'); j = s.index('// soft ground shadow:')
s = s[:i] + open('/home/claude/utx/scripts/helpers.js').read() + open('/home/claude/utx/scripts/venues.js').read() + s[j:]
R("const stemH = p => ({rupp:40, memorial:30}[p.venue] || 18);", "const stemH = p => ({moody:40, gre:28, rack:34}[p.venue] || 18);")
R("(v.id === 'proud' || v.id === 'cropp' || v.id === 'bell' ? '12px' : '-100%')", "(v.id === 'rack' || v.id === 'mcc' ? '12px' : '-100%')")
R("(walk && !near(v.x, v.z, 700)) || (false)", "(walk && !near(v.x, v.z, 700)) || (v.id === 'rack' && cam.dist > 1500 && sel !== 'rack')")
R("const R0 = {rupp:95, memorial:70}[id] || 90;", "const R0 = {moody:90, gre:50, rack:30}[id] || 90;")
R("dist: {rupp:230, memorial:170, proud:340, cropp:240, bell:300}[sel] || 440", "dist: {gre:260, moody:300, dff:340, mcc:240, myers:340, rack:260}[sel] || 440")
R("esc(p.folder) + ' / UK</dd>", "esc(p.folder) + ' / Texas</dd>")
s = re.sub(r"\{id:null, k:'Start here', h:'Kentucky athletics, from above', p:'.*?'\},",
  "{id:null, k:'Start here', h:'Texas athletics, from above', p:'Gregory Gym (volleyball) is in the middle of campus on Speedway. Darrell K Royal-Texas Memorial Stadium, with the capture rack and the replay room on its west side, is a few minutes east. Mike A. Myers Stadium (soccer) and Moody Center (basketball) sit just east of DKR, by I-35. Across the highway on Martin Luther King Jr Boulevard are UFCU Disch-Falk Field (baseball) and McCombs Field (softball).'},", s, flags=re.S)
R("sp = {soccer:'bell', volleyball:'memorial', basketball:'rupp', baseball:'proud', softball:'cropp'}", "sp = {soccer:'myers', volleyball:'gre', basketball:'moody', baseball:'dff', softball:'mcc'}")
R("{tx:cx - 40, ty:0, tz:cz + 300, dist:2500, yaw:.42, pitch:.9}", "{tx:cx + 10, ty:0, tz:cz + 40, dist:2300, yaw:.35, pitch:.95}")
left = [m.group(0) for m in re.finditer(r".{0,50}(?:rupp|memorial|proud|cropp|bell\b|Kentucky|Kroger|Rupp|\bUK\b).{0,30}", s)]
print(left)
assert not [m for m in re.finditer(r'Tennessee|Neyland|Thompson-Boling|Knoxville', s)], [m.group(0) for m in re.finditer(r'.{40}(?:Tennessee|Neyland|Thompson-Boling|Knoxville).{20}', s)][:5]
open('/home/claude/site_utx/index.src.html', 'w').write(s); print('ok', len(s))
