import json, os
from PIL import Image, ImageOps
G = json.load(open('/home/claude/miz/gps.json'))
byt = {(g['folder'], g['title']): fid for fid, g in G.items()}
# install photos carry no GPS: placed at the venue they belong to
SOC = (38.93592, -92.33981); SOC_ST = (38.93590, -92.34040); HEA = (38.93431, -92.33060); RACK = (38.93269, -92.33372)
P = [  # (drive folder, title), venue, folder label, caption, placed position (when no usable GPS)
 (('Camera Positions','Cam 1a.jpg'),'soccer','Soccer cameras','Cam 1 on its black post at the track fence, under the floodlight tower.',SOC),
 (('Camera Positions','Cam 2a.jpg'),'soccer','Soccer cameras','Cam 2 close up: the pole bracket, the CAT-6 drop and the junction box on the post.',SOC),
 (('Camera Positions','Cam 3.jpg'),'soccer','Soccer cameras','Cam 3 on a plate bracket at the top of the stand, looking across the track to the pitch.',SOC),
 (('Camera Positions','Cam 4a.jpg'),'soccer','Soccer cameras','Cam 4 on the next bracket along the top of the stand.',SOC),
 (('Camera Positions','Cam 5a.jpg'),'soccer','Soccer cameras','Cam 5 on the top rail of the stand, looking down over the track and pitch; its junction box is on the rail below.',SOC),
 (('Camera Positions','Cam 6a.jpg'),'soccer','Soccer cameras','Cam 6 on a black post on the grass, with its junction box on the post.',SOC),
 (('Pitchside Location','Pitchside 1.jpg'),'soccer','Pitchside','The pitchside position: from the halfway line across the track to the main stand and press box.',SOC),
 (('Switch Location','Soccer Switch 1.jpg'),'soccer','Soccer switches','The way to the soccer switch: the concourse behind the stand (the “ZOU” banner); the switch room is the black door.',SOC_ST),
 (('Switch Location','Soccer Switch 2.jpg'),'soccer','Soccer switches','Inside: the storage room under the stand, with the switch enclosure on the left wall.',SOC_ST),
 (('Volleyball','IMG_5136.JPG'),'hearnes','Volleyball switches','Room 12 (Mechanical), off the Hearnes concourse: the main volleyball switch is in here.',None),
 (('Switch Location','Main Switch 1.jpg'),'hearnes','Volleyball switches','Room 12 open: the switch is on the back wall.',HEA),
 (('Switch Location','Main Switch 2.jpg'),'hearnes','Volleyball switches','The main volleyball switch on the plywood backboard in room 12.',HEA),
 (('Table Client','Client Location.jpg'),'hearnes','Volleyball storage','Where the client kit is stored between matches.',HEA),
 (('Table Client','Rolling Case Location.jpg'),'hearnes','Volleyball storage','The storage room for the rolling case and the client kit.',HEA),
 (('Volleyball','IMG_5156.JPG'),'hearnes','Volleyball','The Hearnes court during the floor install, from the end line.',None),
 (('Basketball','IMG_5160.JPG'),'mizarena','Basketball','Mizzou Arena from the baseline: the court and the lower bowl.',None),
 (('Basketball','IMG_5161.JPG'),'mizarena','Basketball','The corner by the tunnel, with the baseline table area.',None),
 (('Rack Room','IMG_5023.JPG'),'rack','Getting there','Room 31, Broadcast Engineering, in the Mizzou Arena service corridor.',None),
 (('Rack Room','IMG_5030.JPG'),'rack','Getting there','Room 37, Event Power, along the same corridor.',None),
 (('Replay Room','Capture Rack 1.jpg'),'rack','Capture rack','The way in: the Main Telephone/Data room.',RACK),
 (('Replay Room','Capture Rack 3.jpg'),'rack','Capture rack','The Hawk-Eye capture rack, front: fiber shelves at the top, the servers below.',RACK),
 (('Replay Room','Capture Rack 4.jpg'),'rack','Capture rack','The capture servers in the rack.',RACK),
 (('Replay Room','Capture Rack 6.jpg'),'rack','Capture rack','Back of the rack: the camera and network cabling.',RACK),
 (('Replay Room','Capture Rack 7.jpg'),'rack','Capture rack','Back of the rack: the server connections.',RACK),
 (('Replay Room','IMG_5157.JPG'),'rack','Replay room','Room 38, Event Hospitality: the room used for replay.',None),
 (('Replay Room','Replay Room 1.jpg'),'rack','Replay room','The door to room 38.',RACK),
 (('Replay Room','Replay Room 2.jpg'),'rack','Replay room','The replay room: six Instant Replay review stations on one table.',RACK),
 (('Baseball','IMG_5062.JPG'),'box','Baseball','Room 304, Broadcast, at Taylor Stadium.',None),
 (('Baseball','IMG_5070.JPG'),'box','Getting there','From the concourse under the stand out to the field, by the third-base side.',None),
 (('Baseball','IMG_5080.JPG'),'box','Baseball','The home dugout and the grandstand.',None),
 (('Baseball','IMG_5090.JPG'),'box','Baseball','The press box roof line, with the existing house cameras on their brackets.',None),
 (('Softball','IMG_5105.JPG'),'sb','Softball','The press-box level walkway, Hearnes Center behind.',None),
 (('Softball','IMG_5120.JPG'),'sb','Softball','Under the press box, at the main entrance.',None),
 (('Softball','IMG_5135.JPG'),'sb','Softball','From the outfield: the left-field wall and the light tower, Hearnes Center behind.',None),
]
out = []; os.makedirs('/home/claude/site_miz/p', exist_ok=True)
for (fold, title), venue, folder, cap, place in P:
    fid = byt[(fold, title)]; g = G[fid]
    key = (fold[:3] + '_' + title.rsplit('.', 1)[0]).replace(' & ', '_').replace(' - ', '_').replace(' ', '_')
    im = ImageOps.exif_transpose(Image.open('/home/claude/miz/raw/%s.jpg' % fid)).convert('RGB')
    b = im.copy(); b.thumbnail((1600, 1600)); b.save('/home/claude/site_miz/p/%s.jpg' % key, quality=80)
    t = im.copy(); t.thumbnail((360, 360)); t.save('/home/claude/site_miz/p/%s_t.jpg' % key, quality=72)
    r = {'n': title.rsplit('.', 1)[0], 'id': fid, 'venue': venue, 'folder': folder, 'cap': cap, 'src': 'p/%s.jpg' % key, 't': 'p/%s_t.jpg' % key, 'dt': g.get('dt') or '', 'model': g.get('model') or ''}
    if place: r.update(plat=place[0], plon=place[1])
    else: r.update(lat=round(g['lat'], 6), lon=round(g['lon'], 6), dir=round(g['dir'], 1) if g.get('dir') is not None else None)
    out.append(r)
json.dump(out, open('/home/claude/miz/photos.json', 'w'), ensure_ascii=False)
from collections import Counter
print(len(out), Counter(r['venue'] for r in out), sum('lat' in r for r in out))
