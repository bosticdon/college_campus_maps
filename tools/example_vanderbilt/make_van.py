import re
s = open('/home/claude/site_uky/index.src.html').read()
def R(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:100]); s = s.replace(a, b)
R('<title>Kentucky campus map</title>', '<title>Vanderbilt campus map</title>')
s = re.sub(r'<meta name="claude:search" content="[^"]*">', '<meta name="claude:search" content="A 3D campus map of Vanderbilt University in Nashville with street names and landmarks, showing the venues where Hawk-Eye runs replay for basketball, volleyball, baseball and soccer. Orange pins mark the on-site hardware photos.">', s)
R('aria-label="3D map of the University of Kentucky campus venues"', 'aria-label="3D map of the Vanderbilt campus venues"')
R('<h1>Kentucky campus map</h1>', '<h1>Vanderbilt campus map</h1>')
i = s.index('const VENUES = ['); j = s.index('];', i) + 2
s = s[:i] + """const VENUES = [
 {id:'mem', name:'Memorial Gymnasium', kind:'Volleyball · basketball', sports:['Volleyball','Basketball'], lat:36.14460, lon:-86.80750, label:'Memorial Gym',
  intro:'Memorial Gymnasium: home of Commodore basketball and volleyball, on 25th Avenue South next to Hawkins Field. The roof lifts off when you fly in. The court is raised, so the far-side switch and the "Hawkeye" wall plate sit under the floor edge; the table client and the review station are at the scorer’s table. The volleyball court shows the default pylon and net camera set; the exact spots are approximate. The capture rack and the replay room are in the same building.',
  visit:[['Street','2581 Jess Neely Dr'],['Review station','Scorer’s table'],['Switch','Far side, under the raised floor']]},
 {id:'hawk', name:'Hawkins Field', kind:'Baseball', sports:['Baseball'], lat:36.14325, lon:-86.80808,
  intro:'Hawkins Field: home of Commodore baseball, between FirstBank Stadium and Memorial Gym. Home plate is in the south-west corner under the grandstand roof and the field opens north-east. Cams 1 to 3 share a pillar under the roof, Cam 4 sits on the roof edge above the "Commodores" sign and Cams 5 and 6 are on the brick pier at the end of the stands. The review area is through 106 Team Room.',
  visit:[['Street','25th Ave South'],['Review area','Through 106 Team Room'],['Cameras','Cams 1-3 on the pillar, 4 on the roof edge, 5-6 on the brick pier']]},
 {id:'soccer', name:'Vanderbilt Soccer Complex', kind:'Soccer', sports:['Soccer'], lat:36.14160, lon:-86.80871, label:'Soccer/Lacrosse Complex',
  intro:'The Vanderbilt Soccer/Lacrosse Complex: home of Commodore soccer, on Natchez Trace south of McGugin Center. The pitch runs north to south with the grandstand on the west touchline. The cameras sit on poles and the stand rail; the review area is under the black canopy on the east side, with the junction box beside it (video on port 7, audio on 9 and 10).',
  visit:[['Street','Natchez Trace'],['Review area','Canopy, east touchline'],['Junction box','Beside the canopy (video 7, audio 9-10)']]},
 {id:'rack', name:'Replay room & capture rack', kind:'Capture rack', sports:['Capture rack'], lat:36.14445, lon:-86.80772,
  intro:'The capture rack is in Control Room 107 in Memorial Gymnasium, through Video Engineering (room 007) and the control room. The replay room with its stations is next door on the same side of the building. The pin is placed by the GPS of the 2024 install and 2025 site-visit photos.',
  visit:[['Building','Memorial Gymnasium, west side'],['Rack','Control Room 107 (through Video Engineering 007)'],['Replay room','Next to the control room']]}
];""" + s[j:]
R('const LAT0 = 38.033, LON0 = -84.502,', 'const LAT0 = 36.1440, LON0 = -86.8080,')
i = s.index('// ---------- Kentucky venues ----------'); j = s.index('// soft ground shadow:')
s = s[:i] + open('/home/claude/van/scripts/helpers.js').read() + open('/home/claude/van/scripts/venues.js').read() + s[j:]
R("const stemH = p => ({rupp:40, memorial:30}[p.venue] || 18);", "const stemH = p => ({mem:36, rack:30}[p.venue] || 18);")
R("(v.id === 'proud' || v.id === 'cropp' || v.id === 'bell' ? '12px' : '-100%')", "(v.id === 'rack' ? '12px' : '-100%')")
R("(walk && !near(v.x, v.z, 700)) || (false)", "(walk && !near(v.x, v.z, 700)) || (v.id === 'rack' && cam.dist > 1500 && sel !== 'rack')")
R("const R0 = {rupp:95, memorial:70}[id] || 90;", "const R0 = {mem:80, rack:30}[id] || 90;")
R("dist: {rupp:230, memorial:170, proud:340, cropp:240, bell:300}[sel] || 440", "dist: {mem:260, hawk:320, soccer:300, rack:240}[sel] || 440")
R("esc(p.folder) + ' / UK</dd>", "esc(p.folder) + ' / Vanderbilt</dd>")
s = re.sub(r"\{id:null, k:'Start here', h:'Kentucky athletics, from above', p:'.*?'\},",
  "{id:null, k:'Start here', h:'Vanderbilt athletics, from above', p:'All the Hawk-Eye venues are packed into the athletics corner of campus off West End Avenue. Memorial Gymnasium (basketball and volleyball) also holds the capture rack and the replay room. Hawkins Field (baseball) sits right beside it, with FirstBank Stadium just west. The Soccer/Lacrosse Complex is a short walk south, past McGugin Center. Vanderbilt has no softball team.'},", s, flags=re.S)
R("sp = {soccer:'bell', volleyball:'memorial', basketball:'rupp', baseball:'proud', softball:'cropp'}", "sp = {soccer:'soccer', volleyball:'mem', basketball:'mem', baseball:'hawk', softball:'hawk'}")
R("{tx:cx - 40, ty:0, tz:cz + 300, dist:2500, yaw:.42, pitch:.9}", "{tx:cx - 20, ty:0, tz:cz + 40, dist:1500, yaw:.35, pitch:.95}")
left = [m.group(0) for m in re.finditer(r".{0,50}(?:rupp|memorial|proud|cropp|bell\b|Kentucky|Kroger|Rupp|\bUK\b).{0,30}", s)]
print(left)
assert not [m for m in re.finditer(r'Tennessee|Neyland|Thompson-Boling|Knoxville', s)], [m.group(0) for m in re.finditer(r'.{40}(?:Tennessee|Neyland|Thompson-Boling|Knoxville).{20}', s)][:5]
open('/home/claude/site_van/index.src.html', 'w').write(s); print('ok', len(s))
