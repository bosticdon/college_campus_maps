import json, os
from PIL import Image, ImageOps
G = json.load(open('/home/claude/utx/gps.json'))
byt = {g['title']: fid for fid, g in G.items()}
GRE = (30.28400, -97.73650); MOODY = (30.28094, -97.73065); DFF = (30.27975, -97.72640); MCC = (30.28080, -97.72490); MYERS = (30.28250, -97.73000); RACK = (30.28459, -97.73348)
P = [
 ('Whole Court.HEIC','gre','Volleyball cameras','The volleyball court in Gregory Gym, from the balcony.',None),
 ('Near Sideline  .HEIC','gre','Volleyball cameras','Near sideline pylon camera.',None),
 ('Far Sideline.HEIC','gre','Volleyball cameras','Far sideline pylon camera.',None),
 ('Left Attack Line.HEIC','gre','Volleyball cameras','Left attack line pylon camera.',None),
 ('Right Attack Line.HEIC','gre','Volleyball cameras','Right attack line pylon camera.',None),
 ('Left Endline 2.png','gre','Volleyball cameras','Left end line pylon camera.',None),
 ('Right Endline.HEIC','gre','Volleyball cameras','Right end line pylon camera.',None),
 ('Net Cam Near.HEIC','gre','Volleyball cameras','Net camera, near side.',None),
 ('Net Cam Far.HEIC','gre','Volleyball cameras','Net camera, far side.',None),
 ('Right block cams.jpg','gre','Volleyball cameras','Right block camera (CAM-7) on the balcony rail, looking down on the court.',GRE),
 ('Left Block Touch Far.HEIC','gre','Volleyball cameras','Left block-touch camera, far side: the ceiling mount.',None),
 ('Switches.HEIC','gre','Volleyball rack','The camera switches in the volleyball rack.',None),
 ('VB Rack Wide.HEIC','gre','Volleyball rack','The volleyball rack, in the storage area off the court.',None),
 ('VB Patch Panel Editted.png','gre','Volleyball rack','Volleyball fiber panel: ports 73-74 cam switch 1, 75-76 cam switch 2, 77-78 table client.',GRE),
 ('IMG_4727.JPG','gre','2023 site survey','Gregory Gym: the stands and video board (2023 survey).',None),
 ('IMG_5173.HEIC','moody','Basketball connections','The court-bench floor box at Moody Center.',None),
 ('IMG_5175.HEIC','moody','Basketball connections','Inside the court-bench box: video and data connections.',None),
 ('IMG_5172.HEIC','moody','Basketball connections','Fiber and the Hawk-Eye converter at the court-bench box.',None),
 ('IMG_5176.HEIC','moody','Basketball connections','The converter beside the floor box.',None),
 ('IMG_5177.HEIC','moody','Review station','The basketball review station monitor.',None),
 ('IMG_4284.HEIC','dff','Getting there','Press-box corridor: the first door on the right leads to the operator station and switch.',DFF),
 ('IMG_4281.HEIC','dff','Getting there','The entrance to the press box.',DFF),
 ('IMG_4294.HEIC','dff','Review station','The SEC Video Review screen for baseball.',DFF),
 ('IMG_4287.HEIC','dff','Baseball switch','The camera switch on the wall.',DFF),
 ('IMG_4291.HEIC','dff','Baseball switch','Fiber into the camera switch.',DFF),
 ('IMG_4277.HEIC','dff','Baseball cameras','Camera positions under the grandstand roof (circled).',DFF),
 ('IMG_0128.JPG','dff','Baseball switch','Fiber enclosure DFF 1.124, run to the TV-truck enclosure (Jan 2026).',DFF),
 ('IMG_4810.JPG','dff','2023 site survey','Disch-Falk from the press-box level (2023 survey).',None),
 ('IMG_4800.JPG','dff','2023 site survey','The grandstand roof and suites from the field (2023 survey).',None),
 ('TEX SB Cam 1.jpg','mcc','Softball cameras','Softball Cam 1 on its pole above the rail.',MCC),
 ('TEX SB Cams 2&3.jpg','mcc','Softball cameras','Mounts for Cams 2 and 3 on the rail by section 103, looking toward Disch-Falk.',MCC),
 ('TEX SB Cam 4.jpg','mcc','Softball cameras','Cam 4 under the press-box overhang, beside the broadcast cameras.',MCC),
 ('TEX SB Cams 5&6.jpg','mcc','Softball cameras','Mounts for Cams 5 and 6.',MCC),
 ('TEX SB RRA 1.jpg','mcc','Review station','The replay review area at field level, by the dugout under the grandstand.',MCC),
 ('TEX SB RRA 3.jpg','mcc','Review station','The door by the review area: umpire lounge, room 1.114.',MCC),
 ('IMG_0117.JPG','mcc','Softball switch','The wall-mounted switch rack (Jan 2026).',None),
 ('IMG_4785.JPG','mcc','2023 site survey','McCombs Field from home plate (2023 survey).',None),
 ('Cam 2.HEIC','myers','Soccer cameras','Soccer Cam 2 on the stand rail.',None),
 ('Cam 5 & 6.HEIC','myers','Soccer cameras','Cams 5 and 6 on their light-pole spots.',None),
 ('Left Midfield.HEIC','myers','Soccer cameras','Left midfield camera position, top of the stand.',None),
 ('Right Midfield.HEIC','myers','Soccer cameras','Right midfield camera position, top of the stand.',None),
 ('Soccer Pres Box editted.png','myers','Soccer switches','Press box: the cam switch and the replay client switch.',MYERS),
 ('Soccer Preds Box Fibre Editted.png','myers','Soccer switches','Press-box fiber panel: cam switch on 109-110, replay client switch on 111-112.',MYERS),
 ('Soccer RR1.jpg','myers','Review station','Soccer replay station RR1 in the press box.',MYERS),
 ('IMG_4765.JPG','myers','2023 site survey','Mike A. Myers Stadium from the stands (2023 survey).',None),
 ('IMG_4735.JPG','myers','2023 site survey','The east stands and the press box (2023 survey).',None),
 ('Rack Front.HEIC','rack','Capture rack','The capture rack, front.',None),
 ('Rack Back.HEIC','rack','Capture rack','The capture rack, back.',None),
 ('IMG_8911.HEIC','rack','Capture rack','The capture rack with the door open.',None),
 ('Rack Patch Panel - Outside Editted.png','rack','Capture rack','Rack fiber panel: runs to Gregory (volleyball), soccer and Moody (basketball).',RACK),
 ('Rack Patch Panel Inside editted.png','rack','Capture rack','Inside the rack: the AT&T handoff, the firewall and the volleyball, soccer and basketball fiber.',RACK),
 ('IMG_0121.JPG','rack','Capture rack','The capture rack in January 2026, with the volleyball and baseball switch fibers.',None),
 ('Replay Room - RR2 & RR3.HEIC','rack','Replay room','Replay stations RR2 and RR3.',None),
]
CROP = {'Replay Room - RR2 & RR3.HEIC': (0, 0, 1, .62), 'Rack Patch Panel - Outside Editted.png': (0, .36, 1, 1)}
out = []; os.makedirs('/home/claude/site_utx/p', exist_ok=True)
for title, venue, folder, cap, place in P:
    fid = byt[title]; g = G[fid]
    key = (venue + '_' + title.rsplit('.', 1)[0]).replace('&', '_').replace(' - ', '_').replace('(','').replace(')','').replace('.','_').strip().replace(' ', '_').replace('__','_')
    im = ImageOps.exif_transpose(Image.open([f for f in ('/home/claude/utx/raw/%s.jpg' % fid, '/home/claude/utx/raw/%s.png' % fid) if os.path.exists(f)][0])).convert('RGB')
    if title in CROP: a,b,c,d = CROP[title]; W,H = im.size; im = im.crop((int(a*W),int(b*H),int(c*W),int(d*H)))
    bb = im.copy(); bb.thumbnail((1600, 1600)); bb.save('/home/claude/site_utx/p/%s.jpg' % key, quality=80)
    t = im.copy(); t.thumbnail((360, 360)); t.save('/home/claude/site_utx/p/%s_t.jpg' % key, quality=72)
    r = {'n': title.rsplit('.', 1)[0].strip(), 'id': fid, 'venue': venue, 'folder': folder, 'cap': cap, 'src': 'p/%s.jpg' % key, 't': 'p/%s_t.jpg' % key, 'dt': g.get('dt') or '', 'model': g.get('model') or ''}
    if place or 'lat' not in g: place = place or {'gre':GRE,'moody':MOODY,'dff':DFF,'mcc':MCC,'myers':MYERS,'rack':RACK}[venue]; r.update(plat=place[0], plon=place[1])
    else: r.update(lat=round(g['lat'], 6), lon=round(g['lon'], 6), dir=round(g['dir'], 1) if g.get('dir') is not None else None)
    out.append(r)
json.dump(out, open('/home/claude/utx/photos.json', 'w'), ensure_ascii=False)
from collections import Counter
print(len(out), Counter(r['venue'] for r in out), sum('lat' in r for r in out))
