import json, os
from PIL import Image, ImageOps
G = json.load(open('/home/claude/van/gps.json'))
byt = {(g['folder'], g['title']): fid for fid, g in G.items()}
MEM = (36.14460, -86.80750); HAWK = (36.14325, -86.80808); SOC = (36.14146, -86.80773); RACK = (36.14445, -86.80772)
V25, I = "Summer '25 Site Visit", 'Install Photos'
P = [
 ((V25+'/Volleyball','VB Court Full.JPG'),'mem','Volleyball cameras','Memorial Gym from the upper seats, with the end-stage benches and the video board.',None),
 ((V25+'/Volleyball','IMG_1791.HEIC'),'mem','Volleyball cameras','The court with the volleyball floor down.',None),
 ((V25+'/Volleyball','VB Far Side Switch.JPG'),'mem','Volleyball connections','Far-side switch: the "Hawkeye" wall plate under the raised floor.',None),
 ((V25+'/Volleyball','VB Table Client.JPG'),'mem','Review station','The table client box under the scorer’s table.',None),
 ((V25+'/Volleyball','IMG_1795.HEIC'),'mem','Review station','Fiber and power under the scorer’s table.',None),
 ((V25+'/Volleyball','IMG_1793.HEIC'),'mem','Volleyball connections','Fiber patching for the court cameras.',None),
 ((V25+'/Volleyball','Volleyball Storage.HEIC'),'mem','Getting there','Where the volleyball kit cases are stored.',MEM),
 ((I,'IMG_5549.HEIC'),'mem','Review station','The basketball review station on the scorer’s table.',None),
 ((I,'IMG_5548.HEIC'),'mem','Review station','The review station from the side, with its cabling.',None),
 ((I,'IMG_5547.HEIC'),'mem','Review station','The SEC Video Review screen.',None),
 ((I,'IMG_5550.HEIC'),'mem','Review station','The review station at the courtside table.',None),
 ((I,'IMG_5552.HEIC'),'mem','Review station','Looking along the courtside table.',None),
 ((V25+'/Baseball','BB Cam 1.JPG'),'hawk','Baseball cameras','Cam 1 on the pillar under the grandstand roof.',None),
 ((V25+'/Baseball','BB Cam 2&3.JPG'),'hawk','Baseball cameras','Cams 2 and 3 on the same pillar, beside the TrackMan unit.',None),
 ((V25+'/Baseball','BB Cam 4.JPG'),'hawk','Baseball cameras','Cam 4 on the roof edge above the "Commodores" sign.',None),
 ((V25+'/Baseball','BB Cam 5&6.JPG'),'hawk','Baseball cameras','Cams 5 and 6 on the brick pier at the end of the stands.',None),
 ((V25+'/Baseball','BB RRA Area.JPG'),'hawk','Review station','The review screen and rack in the replay review area.',None),
 ((V25+'/Baseball','BB To RRA.JPG'),'hawk','Getting there','The way to the review area: 106 Team Room.',HAWK),
 ((I+'/Soccer','IMG_5279.HEIC'),'soccer','Soccer cameras','A camera pair on the rail looking over the pitch.',None),
 ((I+'/Soccer','IMG_5274.HEIC'),'soccer','Soccer cameras','A camera on its pole above the stands.',None),
 ((I+'/Soccer','IMG_5305.HEIC'),'soccer','Soccer cameras','A pole-mounted camera at the edge of the complex.',None),
 ((I+'/Soccer','IMG_5252.HEIC'),'soccer','Soccer cameras','A camera bracket on a light pole.',None),
 ((I+'/Soccer','IMG_5244.HEIC'),'soccer','Soccer cameras','A pole bracket at the top of the stand.',None),
 ((I+'/Soccer','IMG_5538.HEIC'),'soccer','Soccer connections','A fiber converter on a pole.',None),
 ((I+'/Soccer','IMG_5310.HEIC'),'soccer','Soccer connections','Soccer fiber patching on its way back to the rack.',None),
 ((V25+'/Soccer','SOC RRA Area.JPG'),'soccer','Review station','The soccer review area: the canopy by the field.',None),
 ((V25+'/Soccer','SOC RRA JBT.JPG'),'soccer','Review station','The junction box beside the review area (video on 7, audio on 9-10).',None),
 ((I,'IMG_5545.HEIC'),'rack','Capture rack','The capture rack with its fiber trays.',None),
 ((V25+'/Rack Room','Rack.JPG'),'rack','Capture rack','The capture rack servers.',None),
 ((V25+'/Rack Room','Back of rack.JPG'),'rack','Capture rack','The back of the rack and the video router.',None),
 ((I+'/Soccer','IMG_5263.HEIC'),'rack','Capture rack','The rack row in the control room.',None),
 ((I+'/Soccer','IMG_5322.HEIC'),'rack','Capture rack','The rack row from the end.',None),
 ((V25+'/Replay Room','Replay Room.JPG'),'rack','Replay room','The replay room: stations along the wall.',None),
 ((I+'/Replay Room','IMG_5287.HEIC'),'rack','Replay room','Two replay stations after the install.',None),
 ((I+'/Replay Room','IMG_5323.HEIC'),'rack','Replay room','A replay station.',None),
]
CROP = {'BB To RRA.JPG': (.37, 0, 1, 1), 'SOC RRA Area.JPG': (0, 0, .9, 1), 'BB RRA Area.JPG': (.15, 0, .92, 1)}
out = []; os.makedirs('/home/claude/site_van/p', exist_ok=True)
for (fold, title), venue, folder, cap, place in P:
    fid = byt[(fold, title)]; g = G[fid]
    key = (venue + '_' + title.rsplit('.', 1)[0]).replace('&', '_').replace(' - ', '_').replace('(','').replace(')','').replace('.','_').strip().replace(' ', '_').replace('__','_')
    im = ImageOps.exif_transpose(Image.open('/home/claude/van/raw/%s.jpg' % fid)).convert('RGB')
    if title in CROP: a,b,c,d = CROP[title]; W,H = im.size; im = im.crop((int(a*W),int(b*H),int(c*W),int(d*H)))
    bb = im.copy(); bb.thumbnail((1600, 1600)); bb.save('/home/claude/site_van/p/%s.jpg' % key, quality=80)
    t = im.copy(); t.thumbnail((360, 360)); t.save('/home/claude/site_van/p/%s_t.jpg' % key, quality=72)
    r = {'n': title.rsplit('.', 1)[0].strip(), 'id': fid, 'venue': venue, 'folder': folder, 'cap': cap, 'src': 'p/%s.jpg' % key, 't': 'p/%s_t.jpg' % key, 'dt': g.get('dt') or '', 'model': g.get('model') or ''}
    if place or 'lat' not in g: place = place or {'mem':MEM,'hawk':HAWK,'soccer':SOC,'rack':RACK}[venue]; r.update(plat=place[0], plon=place[1])
    else: r.update(lat=round(g['lat'], 6), lon=round(g['lon'], 6), dir=round(g['dir'], 1) if g.get('dir') is not None else None)
    out.append(r)
json.dump(out, open('/home/claude/van/photos.json', 'w'), ensure_ascii=False)
from collections import Counter
print(len(out), Counter(r['venue'] for r in out), sum('lat' in r for r in out))
