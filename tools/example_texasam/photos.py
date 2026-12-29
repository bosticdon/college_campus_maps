import json, os
from PIL import Image, ImageOps
G = json.load(open('/home/claude/tam/gps.json'))
byt = {(g['folder'], g['title']): fid for fid, g in G.items()}
REED = (30.60568, -96.34630); OLSEN = (30.60540, -96.34130); DAVIS = (30.60270, -96.34600); ELLIS = (30.60400, -96.34430); RACK = (30.60889, -96.33990); REPLAY = (30.60944, -96.33917)
J, I, S = 'Jan26', 'Install', 'Survey'
P = [
 ((I,'IMG_8320.JPG'),'reed','Volleyball cameras','A pylon camera at the edge of the volleyball court.',None),
 ((I,'IMG_2102.HEIC'),'reed','Volleyball cameras','A block camera hung under the ribbon board.',None),
 ((S+'/Volleyball','IMG_9502.HEIC'),'reed','2023 site survey','The ribbon board above section 128, where the block cameras hang.',REED),
 ((S+'/Volleyball','IMG_9505.HEIC'),'reed','2023 site survey','Looking up at the ribbon board from the lower bowl.',REED),
 ((S+'/Volleyball','IMG_3902.HEIC'),'reed','Review station','The scorer’s table at Reed Arena, with the review station monitor.',None),
 ((I,'IMG_2014.jpg'),'reed','Volleyball connections','Fiber panel "Hawkeye (1-2)": 6-strand single-mode fiber to the catwalk.',REED),
 ((J,'BB Cam 1.JPG'),'olsen','Baseball cameras','Cam 1 on its pole above the grandstand, seen from outside.',None),
 ((J,'BB Cam 2.JPG'),'olsen','Baseball cameras','Cam 2 under the grandstand roof by sections 109-110.',None),
 ((J,'BB Cams 2 & 3.JPG'),'olsen','Baseball cameras','Cams 2 and 3 under the roof at sections 109-110.',None),
 ((J,'BB Cams 5 & 6.JPG'),'olsen','Baseball cameras','Cams 5 and 6 under the roof at sections 104-105.',None),
 ((J,'BB Cam 4 Updated Location.JPG'),'olsen','Baseball cameras','Cam 4 in its updated spot behind home plate.',None),
 ((J,'IMG_0071.JPG'),'olsen','Baseball cameras','A camera mount on the roof beam beside a venue dome camera.',None),
 ((J,'IMG_0107.JPG'),'olsen','2026 site visit','Olsen Field from behind the third-base dugout, Kyle Field beyond.',None),
 ((I,'TAMU BSB Swith Cam 1.jpg'),'olsen','Baseball switch','HEI Switch 2, the camera switch for Cam 1.',OLSEN),
 ((I,'TAMU BSB RRA 1.jpg'),'olsen','Getting there','The Leo Goertz Gateway: the way in to the review area from outside.',OLSEN),
 ((I,'TAMU BSB Cams 5&6.jpg'),'olsen','Baseball cameras','Cams 5 and 6 after the 2024 install.',OLSEN),
 ((J,'SB Cams 2 & 3.JPG'),'davis','Softball cameras','Cams 2 and 3 on top of the brick pillar by the press box.',None),
 ((J,'SB Cams 5 & 6.JPG'),'davis','Softball cameras','Cams 5 and 6 on the brick pillar on the press-box level.',None),
 ((J,'SB Switch.JPG'),'davis','Softball switch','The broadcast-booth rack that holds the softball camera switch.',None),
 ((J,'Softball RRA.JPG'),'davis','Review station','The SEC Video Review screen in the umpire room.',DAVIS),
 ((I,'IMG_2121.HEIC'),'ellis','Soccer connections','Fiber box at field level behind the goal net.',None),
 ((I,'IMG_8353.JPG'),'ellis','Soccer cameras','A pair of cameras under the stand roof, looking over Ellis Field.',None),
 ((I,'IMG_5091.jpg'),'ellis','Soccer cameras','The 10 ft pole in line with the goal line, before its camera went on.',ELLIS),
 ((I,'IMG_5199.jpg'),'ellis','Soccer connections','Power for the camera switch: 30 A twist-lock outlet under the stands.',ELLIS),
 ((S+'/Rack Room','IMG_3949.HEIC'),'rack','Capture rack','Rack row in 12th Man Productions (2023 survey).',None),
 ((S+'/Rack Room','IMG_3948.HEIC'),'rack','Capture rack','Fiber panels and their venue labels in the rack room.',None),
 ((J,'Rack Drawer.JPG'),'rack','Capture rack','The drawer in the Hawk-Eye rack with spare cables.',RACK),
 ((I,'IMG_2074.jpg'),'rack','Capture rack','Rack fiber panel: HEI SOC (J 1-8) to Ellis Field, HEI REED (J 9-12) to Reed Arena.',RACK),
 ((S+'/Replay Room','IMG_3950.HEIC'),'rack','Replay room','The pedestal racks in the interview-room closet (2023 survey).',None),
 ((S+'/Replay Room','IMG_3953.HEIC'),'rack','Replay room','Power and video panel in the replay-room rack.',None),
 ((J,'Replay Room.JPG'),'rack','Replay room','The replay room: three stations along the wall.',None),
 ((J,'Replay Room Switch.JPG'),'rack','Replay room','The replay-room switch in the pedestal racks.',None),
]
out = []; os.makedirs('/home/claude/site_tam/p', exist_ok=True)
for (fold, title), venue, folder, cap, place in P:
    fid = byt[(fold, title)]; g = G[fid]
    key = (venue + '_' + title.rsplit('.', 1)[0]).replace('&', '_').replace(' - ', '_').replace('(','').replace(')','').replace('.','_').strip().replace(' ', '_').replace('__','_')
    im = ImageOps.exif_transpose(Image.open([f for f in ('/home/claude/tam/raw/%s.jpg' % fid, '/home/claude/tam/raw/%s.png' % fid) if os.path.exists(f)][0])).convert('RGB')
    bb = im.copy(); bb.thumbnail((1600, 1600)); bb.save('/home/claude/site_tam/p/%s.jpg' % key, quality=80)
    t = im.copy(); t.thumbnail((360, 360)); t.save('/home/claude/site_tam/p/%s_t.jpg' % key, quality=72)
    r = {'n': title.rsplit('.', 1)[0].strip(), 'id': fid, 'venue': venue, 'folder': folder, 'cap': cap, 'src': 'p/%s.jpg' % key, 't': 'p/%s_t.jpg' % key, 'dt': g.get('dt') or '', 'model': g.get('model') or ''}
    if place or 'lat' not in g: place = place or {'reed':REED,'olsen':OLSEN,'davis':DAVIS,'ellis':ELLIS,'rack':RACK}[venue]; r.update(plat=place[0], plon=place[1])
    else: r.update(lat=round(g['lat'], 6), lon=round(g['lon'], 6), dir=round(g['dir'], 1) if g.get('dir') is not None else None)
    out.append(r)
json.dump(out, open('/home/claude/tam/photos.json', 'w'), ensure_ascii=False)
from collections import Counter
print(len(out), Counter(r['venue'] for r in out), sum('lat' in r for r in out))
