import json, os
from PIL import Image, ImageOps
G = json.load(open('/home/claude/msu/gps.json'))
L = {f['id']: f for f in json.load(open('/home/claude/msu/list.json'))}
byt = {(g['folder'], g['title']): fid for fid, g in G.items()}
NG = (33.45451, -88.79666); BSB_SW = (33.46245, -88.79514)
P = [  # (drive folder, title), venue, folder label, caption, placed position (when no usable GPS)
 (('Camera Positions','Cam 1 - Left Block Near.jpg'),'ng','Volleyball cameras','MSST CAM 1, left block near: rigged high on a bracket on the gym column.',NG),
 (('Camera Positions','Cam 2 - Left Block Far.jpg'),'ng','Volleyball cameras','MSST CAM 2, left block far, on its column bracket.',NG),
 (('Camera Positions','Cam 3 - Left End Line.jpg'),'ng','Volleyball cameras','CAM 3, left end line: floor pylon behind the end line.',NG),
 (('Camera Positions','Cam 4 - Left Attack Line.jpg'),'ng','Volleyball cameras','CAM 4, left attack line: floor pylon at the sideline.',NG),
 (('Camera Positions','Cam 5 - Right Attack Line.jpg'),'ng','Volleyball cameras','CAM 5, right attack line: floor pylon at the sideline.',NG),
 (('Camera Positions','Cam 6 - Right End Line.jpg'),'ng','Volleyball cameras','CAM 6, right end line: floor pylon behind the end line.',NG),
 (('Camera Positions','Cam 7 - Right Block Far.jpg'),'ng','Volleyball cameras','MSST CAM 7, right block far, on a column bracket above the court.',NG),
 (('Camera Positions','Cam 8 - Right Block Near.jpg'),'ng','Volleyball cameras','MSST CAM 8, right block near, on its column bracket.',NG),
 (('Camera Positions','Cam 9 - Sideline Far.jpg'),'ng','Volleyball cameras','CAM 9, sideline far: floor pylon on the “HAIL” lettering, with the CAT-6 run to it.',NG),
 (('Camera Positions','Cam 10 - Sideline Near.jpg'),'ng','Volleyball cameras','CAM 10, sideline near: floor pylon on the “STATE” lettering.',NG),
 (('Camera Positions','Cam 11 - Net Far.jpg'),'ng','Volleyball cameras','MSST-CAM 11, net far: on the pole mount at the top of the net standard.',NG),
 (('Camera Positions','Cam 12 - Net Near.jpg'),'ng','Volleyball cameras','MSST-CAM 12, net near, on the other net standard.',NG),
 (('Switch Locations','Switch 1.jpg'),'ng','Volleyball switches','HEI Switch 2 on the rack: the Netgear AV switch and the fiber shelf, with the camera runs coming in.',NG),
 (('Switch Locations','Switch 2a.jpg'),'ng','Volleyball switches','HEI VB Switch 2 on the floor at the bleacher wall, fed by fiber from the Corning box on the wall.',NG),
 (('Switch Locations','Switch 3a.jpg'),'ng','Volleyball switches','The scorer’s-table end: switch 3 and the client stations, with the wall boxes under the rail.',NG),
 (('Switch Locations','Fiber from Venue to Rack.jpg'),'ng','Volleyball switches','The fiber from the venue to the rack, patched on the fiber shelf.',NG),
 (('Case Storage','Storage 1.jpg'),'ng','Volleyball storage','The way to the case storage: through the exit tunnel under the stands.',NG),
 (('Basketball','BB Table.JPG'),'hump','Basketball','The scorer’s table at Humphrey Coliseum, with the review control panel.',None),
 (('Baseball','BSB To RRA From Field.JPG'),'box','Getting there','From the field: the door under the stands (section 110) to the replay review area.',None),
 (('Baseball','BSB RRA.JPG'),'box','Review area','Room 1440, Game Operations / Replay (authorized personnel only).',None),
 (('Baseball','BSB Switch Room.JPG'),'box','Baseball switches','Room 3530, Communications: the baseball switch room.',None),
 (('Baseball','BSB Switch.JPG'),'box','Baseball switches','The baseball rack in room 3530: Netgear switch on top of the Cisco switches. Its GPS was off, so it is placed at the switch room.',BSB_SW),
 (('Baseball','BSB Cam 1.JPG'),'box','Baseball cameras','Cam 1 under the press-box roof canopy.',None),
 (('Baseball','BSB Cam 3.JPG'),'box','Baseball cameras','Cam 3 on the roof steel, beside the house cameras.',None),
 (('Softball','SB Cam 1.JPG'),'sb','Softball cameras','Cam 1 on a backstop net pole.',None),
 (('Softball','SB Cam 4.JPG'),'sb','Softball cameras','Cam 4 above the Nusz Park sign on the roof edge.',None),
 (('Softball','SB To Switch.JPG'),'sb','Getting there','Room 106 (Concessions / Fire Riser): the way to the softball switch.',None),
 (('Softball','SB RRA.JPG'),'sb','Review area','The review area under the stands: fiber and cable tray coming in through the wall.',None),
 (('Softball','SB RRA Switch.JPG'),'sb','Review area','The softball review area, with the SEC Clear-Com headsets and the Hawk-Eye case.',None),
 (('Soccer','Soccer JBT Location.JPG'),'soccer','Soccer switches','Where the soccer junction box is: by the field house, along the touchline.',None),
 (('Soccer','Soccer JBT.JPG'),'soccer','Soccer switches','The soccer junction box, open: the fiber patch inside.',None),
 (('Soccer','Soccer Switch.JPG'),'soccer','Soccer switches','The soccer rack: HawkEye Soccer fiber labels on the Corning shelf and the switch below.',None),
 (('Rack Room','Facility Entrance to Rack and Replay Room.JPG'),'rack','Getting there','The loading dock at Humphrey Coliseum: the door to the rack and replay rooms.',None),
 (('Rack Room','Entrance to Replay Room.JPG'),'rack','Getting there','Inside the dock: the door to the replay room.',None),
 (('Replay Room','Replay Room.JPG'),'rack','Replay room','The replay room: review stations with headsets.',None),
 (('Rack Room','Rack Room Entrance.JPG'),'rack','Capture rack','The way into the rack room.',None),
 (('Rack Room','Front of Rack.JPG'),'rack','Capture rack','Front of the rack: Netgear switches, Haivision Makito encoders and the SEC-MSST viewer PCs.',None),
 (('Rack Room','Back of Rack.JPG'),'rack','Capture rack','Back of the rack: the capture servers and their cabling.',None),
]
out = []; os.makedirs('/home/claude/site_msu/p', exist_ok=True)
for (fold, title), venue, folder, cap, place in P:
    fid = byt[(fold, title)]; g = G[fid]
    key = (fold[:3] + '_' + title.rsplit('.', 1)[0]).replace(' & ', '_').replace(' - ', '_').replace(' ', '_')
    im = ImageOps.exif_transpose(Image.open('/home/claude/msu/raw/%s.jpg' % fid)).convert('RGB')
    b = im.copy(); b.thumbnail((1600, 1600)); b.save('/home/claude/site_msu/p/%s.jpg' % key, quality=80)
    t = im.copy(); t.thumbnail((360, 360)); t.save('/home/claude/site_msu/p/%s_t.jpg' % key, quality=72)
    r = {'n': title.rsplit('.', 1)[0], 'id': fid, 'venue': venue, 'folder': folder, 'cap': cap, 'src': 'p/%s.jpg' % key, 't': 'p/%s_t.jpg' % key, 'dt': g.get('dt') or '', 'model': g.get('model') or ''}
    if place: r.update(plat=place[0], plon=place[1])
    else: r.update(lat=round(g['lat'], 6), lon=round(g['lon'], 6), dir=round(g['dir'], 1) if g.get('dir') is not None else None)
    out.append(r)
json.dump(out, open('/home/claude/msu/photos.json', 'w'), ensure_ascii=False)
from collections import Counter
print(len(out), Counter(r['venue'] for r in out), sum('lat' in r for r in out))
