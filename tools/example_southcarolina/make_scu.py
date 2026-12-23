import re
s = open('/home/claude/site_uky/index.src.html').read()
def R(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:100]); s = s.replace(a, b)
R('<title>Kentucky campus map</title>', '<title>South Carolina campus map</title>')
s = re.sub(r'<meta name="claude:search" content="[^"]*">', '<meta name="claude:search" content="A 3D campus map of the University of South Carolina in Columbia with street names and landmarks, showing the venues where Hawk-Eye runs replay for basketball, volleyball, baseball, softball and soccer. Orange pins mark the on-site hardware photos.">', s)
R('aria-label="3D map of the University of Kentucky campus venues"', 'aria-label="3D map of the South Carolina campus venues"')
R('<h1>Kentucky campus map</h1>', '<h1>South Carolina campus map</h1>')
i = s.index('const VENUES = ['); j = s.index('];', i) + 2
s = s[:i] + """const VENUES = [
 {id:'cvc', name:'Carolina Volleyball Center', kind:'Volleyball', sports:['Volleyball'], lat:33.99274, lon:-81.03317, label:'Carolina Volleyball Center',
  intro:'The Carolina Volleyball Center: home of Gamecock volleyball, on Blossom Street right next to the Carolina Coliseum. The roof lifts off when you fly in. The court shows the default pylon and net camera set. The install photos have no GPS, so they are pinned at the building; the 2023 survey shot of the fiber box is placed by its GPS.',
  visit:[['Street','1051 Blossom St; fans enter on Park St'],['Next to','Carolina Coliseum, just north'],['Rooms','Room 107 (South Carolina Volleyball) and the switch cabinet off the court']]},
 {id:'cla', name:'Colonial Life Arena', kind:'Basketball', sports:['Basketball'], lat:33.99469, lon:-81.03698,
  intro:'Colonial Life Arena: home of men’s and women’s basketball, at Lincoln and Greene Streets on the west side of campus. The roof lifts off when you fly in. There are no basketball install photos in Drive yet.',
  visit:[['Street','801 Lincoln St'],['Next to','Carolina Volleyball Center, about 400 m east'],['Photos','None yet']]},
 {id:'box', name:'Founders Park', kind:'Baseball', sports:['Baseball'], lat:33.98614, lon:-81.04295,
  intro:'Founders Park: home of baseball, in the Vista south-west of campus by the Congaree. Home plate is on the south side and the field opens north. Cameras hang under the press-box deck and on the roof structure; the review spot is by the first-base dugout.',
  visit:[['Street','431 Williams St'],['Review spot','First-base dugout'],['Switch','Room 221, press box level']]},
 {id:'sb', name:'Beckham Field', kind:'Softball', sports:['Softball'], lat:33.98483, lon:-81.02178,
  intro:'Carolina Softball Stadium at Beckham Field: home of softball, on the south-east of campus beside the tennis centre and the track. Home plate is on the north side under the elevated press box and the field opens south. The review spot is by the dugout next to the YakkerTech camera.',
  visit:[['Street','Marion St and Blossom St'],['Cameras','Under the concourse canopy, beside the press box'],['Review spot','By the dugout']]},
 {id:'soccer', name:'Stone Stadium', kind:'Soccer', sports:['Soccer'], lat:33.98794, lon:-81.02479,
  intro:'Eugene E. Stone III Stadium: home of soccer, on Marion Street south of the Blatt PE Center. The pitch runs roughly north to south, with the seats and the press-box building on the west touchline. Cameras sit on poles and on the press-box roof deck.',
  visit:[['Street','Marion St, by the railway'],['Press box','Room 221, up the stairs behind the seats'],['Cameras','Poles at the corners and the press-box roof']]},
 {id:'rack', name:'Replay room & capture rack', kind:'Capture rack', sports:['Capture rack'], lat:33.99368, lon:-81.03325,
  intro:'The replay room (room 163, marked HAWKEYE, badge reader on the door) and the capture rack (RACK-946, with fiber from baseball, soccer and the volleyball switches). Drive does not say which building they are in, so this pin sits at the Carolina Coliseum beside the volleyball center. Please confirm the building.',
  visit:[['Replay room','Room 163, HID badge reader'],['Rack','RACK-946'],['Location','Not confirmed']]}
];""" + s[j:]
R('const LAT0 = 38.033, LON0 = -84.502,', 'const LAT0 = 33.990, LON0 = -81.032,')
i = s.index('// ---------- Kentucky venues ----------'); j = s.index('// soft ground shadow:')
s = s[:i] + open('/home/claude/scu/scripts/helpers.js').read() + open('/home/claude/scu/scripts/venues.js').read() + s[j:]
R("const stemH = p => ({rupp:40, memorial:30}[p.venue] || 18);", "const stemH = p => ({cla:32, cvc:20, rack:30}[p.venue] || 18);")
R("(v.id === 'proud' || v.id === 'cropp' || v.id === 'bell' ? '12px' : '-100%')", "(v.id === 'cvc' || v.id === 'sb' || v.id === 'soccer' || v.id === 'rack' ? '12px' : '-100%')")
R("(walk && !near(v.x, v.z, 700)) || (false)", "(walk && !near(v.x, v.z, 700)) || (v.id === 'rack' && cam.dist > 1500 && sel !== 'rack')")
R("const R0 = {rupp:95, memorial:70}[id] || 90;", "const R0 = {cla:100, cvc:60, rack:30}[id] || 90;")
R("dist: {rupp:230, memorial:170, proud:340, cropp:240, bell:300}[sel] || 440", "dist: {cla:320, cvc:200, box:340, sb:240, soccer:300, rack:260}[sel] || 440")
R("esc(p.folder) + ' / UK</dd>", "esc(p.folder) + ' / South Carolina</dd>")
s = re.sub(r"\{id:null, k:'Start here', h:'Kentucky athletics, from above', p:'.*?'\},",
  "{id:null, k:'Start here', h:'South Carolina athletics, from above', p:'The Hawk-Eye venues are spread across Columbia in three groups. To the north, the Carolina Volleyball Center and Colonial Life Arena (basketball) sit a few minutes apart on Blossom and Lincoln Streets. Founders Park (baseball) is down in the Vista to the south-west. Stone Stadium (soccer) and Beckham Field (softball) are on the south-east side, about 300 m apart. Williams-Brice Stadium is further south, off this map.'},", s, flags=re.S)
R("sp = {soccer:'bell', volleyball:'memorial', basketball:'rupp', baseball:'proud', softball:'cropp'}", "sp = {soccer:'soccer', volleyball:'cvc', basketball:'cla', baseball:'box', softball:'sb'}")
R("{tx:cx - 40, ty:0, tz:cz + 300, dist:2500, yaw:.42, pitch:.9}", "{tx:cx - 30, ty:0, tz:cz + 30, dist:3600, yaw:.25, pitch:.95}")
left = [m.group(0) for m in re.finditer(r".{0,50}(?:rupp|memorial|proud|cropp|bell\b|Kentucky|Kroger|Rupp|\bUK\b).{0,30}", s)]
print(left)
assert not [m for m in re.finditer(r'Oklahoma|Norman|McCasland|Lloyd', s)], [m.group(0) for m in re.finditer(r'.{40}(?:Oklahoma|Norman|McCasland|Lloyd).{20}', s)][:5]
open('/home/claude/site_scu/index.src.html', 'w').write(s); print('ok', len(s))
