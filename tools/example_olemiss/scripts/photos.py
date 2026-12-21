import json, os
from PIL import Image, ImageOps
G = json.load(open('/home/claude/olm/gps.json'))
L = {f['title']: f['id'] for f in json.load(open('/home/claude/olm/list.json')) if 'folder' not in f['mimeType']}
byt = {g['title']: fid for fid, g in G.items()}
SOC_STAND = (34.35823, -89.54672)
P = [  # drive title, venue, folder label, caption, placed position (when no GPS)
 ('VB Floor JBT Scorers Table.JPG','gillom','Volleyball switches','The floor box at the scorer’s table: switch, patch panel, power and the CAT-6 runs to the court cameras.',None),
 ('VB JBT.JPG','gillom','Volleyball switches','The “Network Floor West” junction panel in the bleacher wall, with the CAT-6 patched in and the Daktronics controller on top.',None),
 ('VB Left End Line Camera 3.JPG','gillom','Volleyball cameras','Left end-line camera position, on the floor in front of section 4.',None),
 ('VB Left Attack Line Camera 4.JPG','gillom','Volleyball cameras','Left attack-line camera position in front of section 3, with the CAT-6 run along the floor.',None),
 ('VB Right Attack Line Camera 5.JPG','gillom','Volleyball cameras','Right attack-line camera position in front of section 4.',None),
 ('VB Right End Line Camera 6.JPG','gillom','Volleyball cameras','Right end-line camera position at the court edge by the “REBELS” end, sections 6 to 8 behind.',None),
 ('VB Sideline Far Camera 9.JPG','gillom','Volleyball cameras','Far-sideline camera position by the glass entry doors under the scoreboard.',None),
 ('VB Sideline Near Camera 10.JPG','gillom','Volleyball cameras','Near-sideline camera position by the wall vent next to the ball carts.',None),
 ('VB Storage Area.JPG','gillom','Volleyball storage','The storage space under the stairs, where truss pieces and pads are kept.',None),
 ('Softball Facility.JPG','sb','Getting there','The front of the Ole Miss Softball Stadium (opened 2025), from the road on the south side.',None),
 ('SB Press Box Entrance.JPG','sb','Getting there','Door 108 on the concourse: press box, authorized personnel only (badge reader on the right).',None),
 ('Softball switch 1','sb','Softball switches','The softball switch: Netgear AV Line switch with the fiber uplink, above the Viking ringdown units.',None),
 ('SB Field.JPG','sb','Softball cameras','The field from the grandstand behind home plate.',None),
 ('SB Camera 1.JPG','sb','Softball cameras','Cam 1 on a canopy column of the grandstand, facing the field.',None),
 ('SB Camera 2 & 3.JPG','sb','Softball cameras','Cams 2 and 3 on a canopy column, looking out to the outfield and scoreboard.',None),
 ('SB Camera 3 & 4.JPG','sb','Softball cameras','Cams 3 and 4 on the column by the press-box corner.',None),
 ('SB Camera 4.JPG','sb','Softball cameras','Cam 4 under the canopy by the press-box windows.',None),
 ('SB Camera 5 & 6.JPG','sb','Softball cameras','Cams 5 and 6 on a canopy column on the first-base side.',None),
 ('SOC JBT','soccer','Soccer switches','The soccer junction box: house patch panels (HE RRA audio and video), the Aruba switch and the fiber. No GPS on this one; placed at the stand.',SOC_STAND),
 ('SOC GL Camera Strorage Area.JPG','soccer','Soccer storage','Goal-line camera housings stored by the desk between games.',None),
 ('SOC GL Cam Storage Spot.JPG','soccer','Soccer storage','The same goal-line camera storage spot, beside the shelving.',None),
 ('SOC Replay Case.JPG','rack','Soccer review kit','The soccer replay case, open: the review monitor and its stand.',None),
 ('RRA Case.JPG','rack','Soccer review kit','The replay review area (RRA) case with the monitor lifted, showing the fiber and network inside.',None),
 ('Soccer RR Case Storage in Replay Room.JPG','rack','Soccer review kit','Where the soccer review case is kept, closed, in the replay room.',None),
 ('RR and Rack Room Parking Lot.JPG','rack','Getting there','The parking lot outside the replay and rack rooms, with Vaught-Hemingway Stadium behind.',None),
 ('Loading Dock at RR and Rack Room Facilty.JPG','rack','Getting there','The loading dock under the building, next to the replay and rack rooms.',None),
 ('Facility Entrance to RR and Rack Room.JPG','rack','Getting there','The way in: the “Security check-in · all event level access” door by the loading dock.',None),
 ('RR and Rack Room Entrance 2.JPG','rack','Getting there','The same entrance from the loading-dock side.',None),
 ('Replay Room Entrance.JPG','rack','Replay room','Room 030, Security / Check-in: the replay room door.',None),
 ('Replay Room Full.JPG','rack','Replay room','The replay room: review stations along the window, wall screens and the fire panel.',None),
 ('Replay Room Monitors.JPG','rack','Replay room','The review stations with their touchscreens and control pads.',None),
 ('Replay Room Storage.JPG','rack','Replay room','The other end of the replay room, with the shelving and a Pelican case.',None),
 ('Rack Room Entrance.JPG','rack','Capture rack','The Telecom room, where the capture rack is.',None),
 ('Front of Rack.JPG','rack','Capture rack','Front of the rack: FortiGate 80F, the fiber panel with the venue labels, MultiDyne converters and the SEC-MISS servers.',None),
 ('Rack Fiber Labels.JPG','rack','Capture rack','The fiber panel labels for each venue (softball, volleyball, baseball and the rest) above the MultiDyne converters.',None),
 ('Front of Rack KVM.JPG','rack','Capture rack','The rack KVM drawer pulled out, with the capture servers below.',None),
 ('Rack Switch.JPG','rack','Capture rack','The Netgear M4300 switches with the capture, viewer and camera-net cables labelled.',None),
 ('Back of Rack.JPG','rack','Capture rack','The back of the rack.',None),
 ('IMG_3198.JPG','box','Baseball cameras','A Hawk-Eye camera on the press-box level at Swayze Field.',None),
 ('IMG_3206.JPG','box','Baseball cameras','Two Hawk-Eye cameras under the press-box overhang.',None),
 ('IMG_3202.JPG','box','Baseball switches','The baseball rack in the game-ops room: Cisco switch and router, fiber panel and patch panel.',None),
]
out = []
os.makedirs('/home/claude/site_olm/p', exist_ok=True)
for title, venue, folder, cap, place in P:
    fid = byt[title]; g = G[fid]
    key = title.rsplit('.', 1)[0].replace(' & ', '_').replace(' ', '_')
    im = ImageOps.exif_transpose(Image.open('/home/claude/olm/raw/%s.jpg' % fid)).convert('RGB')
    b = im.copy(); b.thumbnail((1600, 1600)); b.save('/home/claude/site_olm/p/%s.jpg' % key, quality=80)
    t = im.copy(); t.thumbnail((360, 360)); t.save('/home/claude/site_olm/p/%s_t.jpg' % key, quality=72)
    r = {'n': title.rsplit('.', 1)[0], 'id': L[title], 'venue': venue, 'folder': folder, 'cap': cap, 'src': 'p/%s.jpg' % key, 't': 'p/%s_t.jpg' % key, 'dt': g.get('dt') or '', 'model': g.get('model') or ''}
    if place: r.update(plat=place[0], plon=place[1])
    else: r.update(lat=round(g['lat'], 6), lon=round(g['lon'], 6), dir=round(g['dir'], 1) if g.get('dir') is not None else None)
    out.append(r)
json.dump(out, open('/home/claude/olm/photos.json', 'w'), ensure_ascii=False)
from collections import Counter
print(len(out), Counter(r['venue'] for r in out))
