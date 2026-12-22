import json, os
from PIL import Image, ImageOps
G = json.load(open('/home/claude/oku/gps.json'))
L = {f['id']: f for f in json.load(open('/home/claude/oku/list.json'))}
byt = {(g['folder'], g['title']): fid for fid, g in G.items()}
MC = (35.20818, -97.44246); SOC = (35.18859, -97.44886); STAD = (35.20558, -97.44310)
VB = {1:'left block near',2:'left block far',3:'left end line',4:'left attack line',5:'right attack line',6:'right end line',7:'right block far',8:'right block near',9:'sideline far',10:'sideline near',11:'net far',12:'net near'}
HIGH = {1:'on a bracket high on the bleacher rail',2:'on a bracket high on the bleacher rail',7:'rigged high by the championship banners',8:'rigged high by the end wall',11:'on the top of the net post',12:'on the top of the net post'}
P = []
for n in range(1, 13):
    t = [g['title'] for g in G.values() if g['folder'] == 'VB Camera Location' and g['title'].startswith('Camera %d - ' % n)][0]
    P.append((('VB Camera Location', t), 'mc', 'Volleyball cameras', 'Cam %d, %s: %s.' % (n, VB[n], HIGH.get(n, 'floor pylon at the court edge')), MC))
P += [
 (('VB Switch','Switch 1a.jpg'),'mc','Volleyball switches','The switch spot under the pull-out bleachers by the scorer’s table, with the Hawk-Eye case behind the curtain.',MC),
 (('VB Switch','Switch 2a.jpg'),'mc','Volleyball switches','The other switch spot, behind the bleachers at the far end of the court.',MC),
 (('VB Switch','Table Client VB.jpg'),'mc','Volleyball switches','The “Bleachers East Wall” fiber box the table client patches into.',MC),
 (('VB Capture Rack Conn','1.jpg'),'mc','Getting there','McCasland lobby: the will-call corner and the doors through to the court.',MC),
 (('VB Capture Rack Conn','3.jpg'),'mc','Getting there','Court level under the video board: the corridor and locker-room doors by the scorer’s table.',MC),
]
for n in range(1, 7):
    P.append((('SOC Camera Location', 'Camera %d.jpg' % n), 'soccer', 'Soccer cameras', 'Soccer Cam %d%s.' % (n, ' on its pole at the corner of the pitch' if n in (1, 6) else ' under the canopy of the team bench building'), SOC))
P += [
 (('SOC Pitchside','IMG_1735.jpg'),'soccer','Soccer review kit','The two team bench buildings on the north touchline, halfway line in front.',SOC),
 (('SOC Pitchside','IMG_1740.jpg'),'soccer','Soccer review kit','Inside the bench building: the Hawk-Eye Pelican case stored next to the fiber drop on the wall.',SOC),
 (('Access Pics','1.jpg'),'rack','Getting there','Gate 2 at Memorial Stadium, next to the media will-call window: the way in to the replay and rack rooms.',STAD),
 (('Access Pics','5 (Capture Rack).jpg'),'rack','Capture rack','Room 2030, Equipment Room: the capture rack.',STAD),
 (('Install Rack/Replay','IMG_1682.jpg'),'rack','Capture rack','The capture rack in the Equipment Room: FortiGate firewall and the AT&T fiber shelves above the UPS.',STAD),
 (('Install Rack/Replay','IMG_1689.jpg'),'rack','Capture rack','The rack cabinet, door open, in the Equipment Room.',STAD),
 (('Access Pics','7 (Replay Room).jpg'),'rack','Replay room','The Office Stations room: the replay review stations are in the cubicles.',STAD),
 (('Access Pics','8.jpg'),'rack','Replay room','A replay review station in the Office Stations room.',STAD),
 (('Rack Room','IMG_4934.JPG'),'rack','2023 site survey','The SoonerVision control room racks seen on the 2023 site survey.',None),
 (('Rack Room','IMG_4936.JPG'),'rack','2023 site survey','Fiber into the house racks, from the 2023 site survey.',None),
 (('Replay Room','IMG_4938.JPG'),'rack','2023 site survey','The replay workstation on the 2023 site survey.',None),
 (('Basketball','IMG_5002.JPG'),'lnc','Basketball','Courtside at the Lloyd Noble Center: the house racks and floor boxes by the scorer’s table end (2023 site survey).',None),
 (('Baseball','IMG_4972.JPG'),'box','Baseball','L. Dale Mitchell Park from the infield: the grandstand and press box behind home plate.',None),
 (('Baseball','IMG_4966.JPG'),'box','Baseball cameras','A camera on the press-box rail under “University of Oklahoma”.',None),
 (('Baseball','IMG_4954.JPG'),'box','Baseball cameras','A camera on the stair rail at the end of the grandstand, by the backstop net.',None),
 (('Baseball','IMG_4958.JPG'),'box','Baseball cameras','The matching camera on the other end of the grandstand.',None),
 (('Baseball','IMG_4962.JPG'),'box','Baseball cameras','Under the grandstand roof by section 103: the camera brackets on the roof steel.',None),
]
out = []; os.makedirs('/home/claude/site_oku/p', exist_ok=True)
for (fold, title), venue, folder, cap, place in P:
    fid = byt[(fold, title)]; g = G[fid]
    key = (fold[:3] + '_' + title.rsplit('.', 1)[0]).replace(' & ', '_').replace(' - ', '_').replace(' ', '_')
    im = ImageOps.exif_transpose(Image.open('/home/claude/oku/raw/%s.jpg' % fid)).convert('RGB')
    b = im.copy(); b.thumbnail((1600, 1600)); b.save('/home/claude/site_oku/p/%s.jpg' % key, quality=80)
    t = im.copy(); t.thumbnail((360, 360)); t.save('/home/claude/site_oku/p/%s_t.jpg' % key, quality=72)
    r = {'n': title.rsplit('.', 1)[0], 'id': fid, 'venue': venue, 'folder': folder, 'cap': cap, 'src': 'p/%s.jpg' % key, 't': 'p/%s_t.jpg' % key, 'dt': g.get('dt') or '', 'model': g.get('model') or ''}
    if place: r.update(plat=place[0], plon=place[1])
    else: r.update(lat=round(g['lat'], 6), lon=round(g['lon'], 6), dir=round(g['dir'], 1) if g.get('dir') is not None else None)
    out.append(r)
json.dump(out, open('/home/claude/oku/photos.json', 'w'), ensure_ascii=False)
from collections import Counter
print(len(out), Counter(r['venue'] for r in out), sum('lat' in r for r in out))
