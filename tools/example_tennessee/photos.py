import json, os
from PIL import Image, ImageOps
G = json.load(open('/home/claude/utk/gps.json'))
byt = {(g['folder'], g['title']): fid for fid, g in G.items()}
TBA = (35.9511, -83.9253); RACK = (35.95063, -83.92617); BOX = (35.94882, -83.92944); SB = (35.9457, -83.93477); SOCR = (35.94575, -83.93339)
VD, VS, SD = 'Volleyball Documentation', 'Volleyball', 'Soccer Documentation'
P = [
 ((VD,'Cam SLN.jpg'),'tba','Volleyball cameras','Sideline near pylon camera, at the edge of the court by the scorer’s table side.',TBA),
 ((VD,'Cam SLF.jpg'),'tba','Volleyball cameras','Sideline far pylon camera, on the checkerboard end of the floor.',TBA),
 ((VD,'Cam LEL.jpg'),'tba','Volleyball cameras','Left end line pylon camera.',TBA),
 ((VD,'Cam LAL.jpg'),'tba','Volleyball cameras','Left attack line pylon camera, next to the scorer’s table.',TBA),
 ((VD,'Cam REL.jpg'),'tba','Volleyball cameras','Right end line pylon camera.',TBA),
 ((VD,'Cam RAL.jpg'),'tba','Volleyball cameras','Right attack line pylon camera.',TBA),
 ((VD,'Cam NN.jpg'),'tba','Volleyball cameras','Net near camera, on the Hawk-Eye net mount.',TBA),
 ((VD,'Cam NF.jpg'),'tba','Volleyball cameras','Net far camera, on the far net pole.',TBA),
 ((VS,'TBACAM1A.jpg'),'tba','Volleyball cameras','Block camera spot: the rail under the ribbon board.',TBA),
 ((VS,'TBACAM3-LOCATION.jpg'),'tba','Volleyball cameras','View from a block camera position under the ribbon board.',TBA),
 ((VD,'Switch 1a.jpg'),'tba','Volleyball switches','Switch 1: the tunnel on the replay-table side.',TBA),
 ((VD,'Switch 2a.jpg'),'tba','Volleyball switches','Switch 2: the tunnel on the far side.',TBA),
 ((VD,'Switch 3a.jpg'),'tba','Volleyball switches','Switch 3, for the high cameras: up behind sections 120 to 122.',TBA),
 ((VS,'TBAFiberConnections.jpg'),'tba','Volleyball switches','Fiber connections at the arena patch panel.',TBA),
 ((VS,'TBASouthSideFiber.jpg'),'tba','Getting there','The south-side service corridor where the fiber runs.',TBA),
 ((VD,'Storage Location.jpg'),'tba','Getting there','Where the volleyball kit is stored, off the arena tunnel.',TBA),
 (('Basketball','IMG_4624.JPG'),'tba','2023 site survey','Basketball: cable holes in the wall under the seats, with the floor cable cover.',None),
 (('Basketball','IMG_4628.JPG'),'tba','2023 site survey','Basketball: the courtside bench side of the floor.',None),
 (('Install Photos','IMG_5575.HEIC'),'rack','Replay room','The replay room after the install: six Video Review screens at three stations.',None),
 (('Replay Room','IMG_4606.JPG'),'rack','Replay room','The replay room before the install, with the sound booth that was removed for the stations.',None),
 (('Replay Room','IMG_4607.JPG'),'rack','Replay room','The production room in the Hand Digital Studio, before the install.',None),
 (('Rack Room','UT rack entrance.png'),'rack','Getting there','The way in to the rack room.',RACK),
 (('Rack Room','IMG_4602.JPG'),'rack','Capture rack','The rack room door, through the production studio.',None),
 (('Rack Room','IMG_4601.JPG'),'rack','Capture rack','The first rack space inside the rack room door.',None),
 (('Rack Room','IMG_4600.JPG'),'rack','Capture rack','The rack room: the Hawk-Eye rack goes in the first space inside.',None),
 (('Rack Room','IMG_4599.JPG'),'rack','Capture rack','The existing racks in the rack room.',None),
 (('Rack Room','IMG_4604.JPG'),'rack','Capture rack','Rack row with the pull-out console.',None),
 (('Rack Room','IMG_4605.JPG'),'rack','Capture rack','Looking down the rack room aisle.',None),
 (('Pre-renovation','IMG_4608.JPG'),'box','2023 site survey','Baseball fiber box (before the stadium renovation).',None),
 (('Pre-renovation','IMG_4612.JPG'),'box','2023 site survey','Baseball: pole behind the net, a candidate camera spot (before the renovation).',None),
 (('Pre-renovation','IMG_4616.JPG'),'box','2023 site survey','Baseball: camera mount under the press-box roof (before the renovation).',None),
 (('Pre-renovation','IMG_4620.JPG'),'box','2023 site survey','Baseball: cable drop inside the press box (before the renovation).',None),
 (('Softball','IMG_4661.JPG'),'sb','2023 site survey','Softball: the field-side fiber box, looking back at the press box.',SB),
 (('Softball','IMG_4666.JPG'),'sb','2023 site survey','Softball: the enclosure on the wall by the stairs.',SB),
 (('Softball','IMG_4671.JPG'),'sb','2023 site survey','Softball: the IT closet on the lower concourse.',None),
 (('Softball','IMG_4676.JPG'),'sb','2023 site survey','Softball: camera spot under the canopy, looking toward Regal Soccer Stadium.',None),
 (('Softball','IMG_4681.JPG'),'sb','2023 site survey','Softball: the press box over section D.',None),
 ((SD,'SOC Venue.JPG'),'soccer','Soccer cameras','Regal Soccer Stadium from the pitch.',None),
 ((SD,'SOC Cam 1 Placement.JPG'),'soccer','Soccer cameras','Soccer Cam 1 on its pole bracket.',None),
 ((SD,'SOC Cam 2.JPG'),'soccer','Soccer cameras','Soccer Cam 2, on a light pole at the penalty box.',None),
 ((SD,'SOC Cam 5 Location.JPG'),'soccer','Soccer cameras','Soccer Cam 5, on a light pole at the other penalty box.',None),
 ((SD,'SOC Cam 6 Position.JPG'),'soccer','Soccer cameras','Soccer Cam 6 on its goal-line pole.',None),
 (('Install Photos','IMG_5580.JPG'),'soccer','Review station','The soccer review monitor (SEC Video Review screen).',SOCR),
 (('Install Photos','IMG_5588.HEIC'),'soccer','Review station','Power and network at the review monitor.',None),
 (('Soccer','IMG_4633.JPG'),'soccer','2023 site survey','Soccer: the fiber cabinet at the stadium.',None),
 (('Soccer','IMG_4650.JPG'),'soccer','2023 site survey','Soccer: the press-level fiber enclosure.',None),
]
out = []; os.makedirs('/home/claude/site_utk/p', exist_ok=True)
for (fold, title), venue, folder, cap, place in P:
    fid = byt[(fold if fold not in (VD, VS, SD) else fold, title)]; g = G[fid]
    key = (fold[:3] + '_' + title.rsplit('.', 1)[0]).replace(' & ', '_').replace(' + ', '_').replace('+','_').replace(' - ', '_').replace('(','').replace(')','').replace('.','_').replace(' ', '_')
    im = ImageOps.exif_transpose(Image.open([f for f in ('/home/claude/utk/raw/%s.jpg' % fid, '/home/claude/utk/raw/%s.png' % fid) if __import__('os').path.exists(f)][0])).convert('RGB')
    b = im.copy(); b.thumbnail((1600, 1600)); b.save('/home/claude/site_utk/p/%s.jpg' % key, quality=80)
    t = im.copy(); t.thumbnail((360, 360)); t.save('/home/claude/site_utk/p/%s_t.jpg' % key, quality=72)
    r = {'n': title.rsplit('.', 1)[0], 'id': fid, 'venue': venue, 'folder': folder, 'cap': cap, 'src': 'p/%s.jpg' % key, 't': 'p/%s_t.jpg' % key, 'dt': g.get('dt') or '', 'model': g.get('model') or ''}
    if place: r.update(plat=place[0], plon=place[1])
    else: r.update(lat=round(g['lat'], 6), lon=round(g['lon'], 6), dir=round(g['dir'], 1) if g.get('dir') is not None else None)
    out.append(r)
json.dump(out, open('/home/claude/utk/photos.json', 'w'), ensure_ascii=False)
from collections import Counter
print(len(out), Counter(r['venue'] for r in out), sum('lat' in r for r in out))
