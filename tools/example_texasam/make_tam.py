import re
s = open('/home/claude/site_uky/index.src.html').read()
def R(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:100]); s = s.replace(a, b)
R('<title>Kentucky campus map</title>', '<title>Texas A&amp;M campus map</title>')
s = re.sub(r'<meta name="claude:search" content="[^"]*">', '<meta name="claude:search" content="A 3D campus map of Texas A&amp;M University in College Station with street names and landmarks, showing the venues where Hawk-Eye runs replay for basketball, volleyball, baseball, softball and soccer. Orange pins mark the on-site hardware photos.">', s)
R('aria-label="3D map of the University of Kentucky campus venues"', 'aria-label="3D map of the Texas A&amp;M campus venues"')
R('<h1>Kentucky campus map</h1>', '<h1>Texas A&amp;M campus map</h1>')
i = s.index('const VENUES = ['); j = s.index('];', i) + 2
s = s[:i] + """const VENUES = [
 {id:'reed', name:'Reed Arena', kind:'Volleyball · basketball', sports:['Volleyball','Basketball'], lat:30.60568, lon:-96.34630,
  intro:'Reed Arena: home of Aggie volleyball and basketball, on Olsen Boulevard on the west side of Wellborn Road. The roof lifts off when you fly in. The volleyball court shows the cameras from the 2023 survey: floor pylons, two net-pole cams and four block cams hung under the ribbon board; their exact spots are approximate. The review station sits at the scorer’s table (section 121), and the fiber runs up to the catwalk and back to the rack in 12th Man Productions, room 062.',
  visit:[['Street','730 Olsen Blvd'],['Review station','Scorer’s table, section 121'],['Switches','Three switches; fiber via room 062, 12th Man Productions']]},
 {id:'olsen', name:'Olsen Field at Blue Bell Park', kind:'Baseball', sports:['Baseball'], lat:30.60540, lon:-96.34130, label:'Olsen Field',
  intro:'Olsen Field at Blue Bell Park: home of Aggie baseball, between Reed Arena and Wellborn Road. Home plate is on the south side under the roofed grandstand and the field opens north toward Kyle Field. Cams 2 to 6 hang under the grandstand roof around sections 104 to 110 (Cam 4 moved behind home plate in January 2026). The camera switch is in the press box and the IT closet is on the first-base line.',
  visit:[['Street','301 Olsen Blvd'],['Review area','Umpire locker room, first-base tunnel'],['Switch','Press box (IT closet on the first-base line)']]},
 {id:'davis', name:'Davis Diamond', kind:'Softball', sports:['Softball'], lat:30.60270, lon:-96.34600,
  intro:'Davis Diamond: home of Aggie softball, on Penberthy Boulevard south of Reed Arena. Home plate is on the south side by the brick press-box building and the field opens north. Cams 2, 3, 5 and 6 sit in pairs on top of the brick pillars on the press-box level; the camera switch is in the broadcast-booth rack (IT closet 106).',
  visit:[['Street','851 Penberthy Blvd'],['Review area','Umpire locker room, 101B/101C'],['Switch','Broadcast-booth rack, IT closet 106']]},
 {id:'ellis', name:'Ellis Field', kind:'Soccer', sports:['Soccer'], lat:30.60400, lon:-96.34430,
  intro:'Ellis Field: home of Aggie soccer, on Tom Chandler Drive next to Davis Diamond. The pitch runs north-west to south-east, with Ellis Field Stands (primary, IT closet underneath) on the north-east side and Bill Moore Stands on the south-west. Two cameras sit on 10 ft poles in line with the goal lines and four on the stand beams; the review station is at midfield on the near side between the benches.',
  visit:[['Street','369 Tom Chandler Dr'],['Review station','Midfield, near side between the benches'],['Switch','IT closet under the primary stands (rack mount)']]},
 {id:'rack', name:'Replay room & capture rack', kind:'Capture rack', sports:['Capture rack'], lat:30.60889, lon:-96.33990,
  intro:'The capture rack is rack 63 in 12th Man Productions at Kyle Field: through the hallway beyond the production studios. The replay room is in the football interview room, in the closet at the far end, and runs soccer and non-conference baseball and softball. Both sit at the south end of the stadium; the pin is placed by the GPS of the January 2026 rack photo.',
  visit:[['Building','Kyle Field, 12th Man Productions'],['Rack','Rack 63, hallway beyond the production studios'],['Replay room','Interview-room closet, far end']]}
];""" + s[j:]
R('const LAT0 = 38.033, LON0 = -84.502,', 'const LAT0 = 30.6060, LON0 = -96.3435,')
i = s.index('// ---------- Kentucky venues ----------'); j = s.index('// soft ground shadow:')
s = s[:i] + open('/home/claude/tam/scripts/helpers.js').read() + open('/home/claude/tam/scripts/venues.js').read() + s[j:]
R("const stemH = p => ({rupp:40, memorial:30}[p.venue] || 18);", "const stemH = p => ({reed:40, rack:62}[p.venue] || 18);")
R("(v.id === 'proud' || v.id === 'cropp' || v.id === 'bell' ? '12px' : '-100%')", "(v.id === 'rack' || v.id === 'ellis' ? '12px' : '-100%')")
R("(walk && !near(v.x, v.z, 700)) || (false)", "(walk && !near(v.x, v.z, 700)) || (v.id === 'rack' && cam.dist > 1500 && sel !== 'rack')")
R("const R0 = {rupp:95, memorial:70}[id] || 90;", "const R0 = {reed:95, rack:40}[id] || 90;")
R("dist: {rupp:230, memorial:170, proud:340, cropp:240, bell:300}[sel] || 440", "dist: {reed:330, olsen:360, davis:250, ellis:300, rack:420}[sel] || 440")
R("esc(p.folder) + ' / UK</dd>", "esc(p.folder) + ' / Texas A&M</dd>")
s = re.sub(r"\{id:null, k:'Start here', h:'Kentucky athletics, from above', p:'.*?'\},",
  "{id:null, k:'Start here', h:'Texas A&M athletics, from above', p:'All the Hawk-Eye venues sit west of Kyle Field, across Wellborn Road. Reed Arena (volleyball and basketball) and Olsen Field at Blue Bell Park (baseball) stand side by side on Olsen Boulevard; Davis Diamond (softball) and Ellis Field (soccer) are just south. The capture rack and the replay room are inside Kyle Field, at its south end.'},", s, flags=re.S)
R("sp = {soccer:'bell', volleyball:'memorial', basketball:'rupp', baseball:'proud', softball:'cropp'}", "sp = {soccer:'ellis', volleyball:'reed', basketball:'reed', baseball:'olsen', softball:'davis'}")
R("{tx:cx - 40, ty:0, tz:cz + 300, dist:2500, yaw:.42, pitch:.9}", "{tx:cx + 20, ty:0, tz:cz + 60, dist:2200, yaw:.35, pitch:.95}")
left = [m.group(0) for m in re.finditer(r".{0,50}(?:rupp|memorial|proud|cropp|bell\b|Kentucky|Kroger|Rupp|\bUK\b).{0,30}", s)]
print(left)
assert not [m for m in re.finditer(r'Austin|Gregory|Disch|Longhorn|Myers', s)], [m.group(0) for m in re.finditer(r'.{40}(?:Austin|Gregory|Disch|Longhorn|Myers).{20}', s)][:5]
open('/home/claude/site_tam/index.src.html', 'w').write(s); print('ok', len(s))
