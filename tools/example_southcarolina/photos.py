import json, os
from PIL import Image, ImageOps
G = json.load(open('/home/claude/scu/gps.json'))
byt = {(g['folder'], g['title']): fid for fid, g in G.items()}
CVC = (33.99274, -81.03317); BOX = (33.98614, -81.04295); SB = (33.98483, -81.02178); SOC = (33.98794, -81.02479); RACK = (33.99368, -81.03325)
P = [
 (('VB','IMG_5065.jpeg'),'cvc','Getting there','Room 107, South Carolina Volleyball, inside the volleyball center.',CVC),
 (('VB','IMG_5067.jpeg'),'cvc','Getting there','The doors through to the court.',CVC),
 (('VB','IMG_5063.jpeg'),'cvc','Volleyball kit','The room where the Hawk-Eye case is kept.',CVC),
 (('VB','IMG_5061.jpeg'),'cvc','Volleyball switches','The wall cabinet beside the “CAROLINA” board.',CVC),
 (('VB','IMG_5062.jpeg'),'cvc','Volleyball switches','The switch inside the wall cabinet.',CVC),
 (('VB','IMG_5058.jpeg'),'cvc','Volleyball switches','The Netgear AV switch for the volleyball cameras.',CVC),
 (('VB','IMG_5060.jpeg'),'rack','Capture rack','The equipment racks in the rack room.',RACK),
 (('VB survey','IMG_4482.JPG'),'cvc','2023 site survey','The fiber box at the volleyball center, from the 2023 site survey.',None),
 (('Rack','IMG_5182.jpeg'),'rack','Capture rack','RACK-946: the fiber patch panels, labelled for baseball, soccer, switch, audio and video.',RACK),
 (('RR','RR 1.jpeg'),'rack','Replay room','Room 163, the replay room, marked HAWKEYE.',RACK),
 (('RR','RR 2.jpeg'),'rack','Replay room','The badge reader on the replay-room door.',RACK),
 (('RR','RR 3.jpeg'),'rack','Replay room','Inside the replay room.',RACK),
 (('BSB cam','Cam 1.0.jpg'),'box','Baseball cameras','Baseball Cam 1, on the brick pier between the two canopies.',BOX),
 (('BSB cam','Cam 2+3.jpg'),'box','Baseball cameras','Cams 2 and 3, under the corner of the press-box deck.',BOX),
 (('BSB cam','Cam 6.jpg'),'box','Baseball cameras','Baseball Cam 6.',BOX),
 (('BSB sw','Switch 2.0.jpeg'),'box','Baseball switches','The switch location: room 221, Press Box.',BOX),
 (('BSB RRA','1. RRA Location (1st Base).jpeg'),'box','Review spot','The review spot by the first-base dugout.',BOX),
 (('SB cam','Cam 2+3 (1).jpeg'),'sb','Softball cameras','Softball Cams 2 and 3, under the concourse either side of a column.',SB),
 (('SB RRA','RRA Location 1.jpeg'),'sb','Review spot','The review spot by the dugout, with the YakkerTech camera on the post.',SB),
 (('?','IMG_4431.JPG'),'sb','2023 site survey','The upper concourse at Beckham Field, from the 2023 site survey.',None),
 (('SOC cam','Cam 1.0.jpeg'),'soccer','Soccer cameras','Soccer Cam 1, on its own pole.',SOC),
 (('SOC cam','Switch Location 0.jpeg'),'soccer','Soccer switches','Stone Stadium from the seats: the switch is in the press-box building, cameras on the roof deck.',SOC),
 (('SOC survey','IMG_4450.JPG'),'soccer','2023 site survey','The Stone Stadium press box, from the 2023 site survey.',None),
]
out = []; os.makedirs('/home/claude/site_scu/p', exist_ok=True)
for (fold, title), venue, folder, cap, place in P:
    fid = byt[(fold, title)]; g = G[fid]
    key = (fold.replace('?','Bal')[:3] + '_' + title.rsplit('.', 1)[0]).replace(' & ', '_').replace(' + ', '_').replace('+','_').replace(' - ', '_').replace('(','').replace(')','').replace('.','_').replace(' ', '_')
    im = ImageOps.exif_transpose(Image.open('/home/claude/scu/raw/%s.jpg' % fid)).convert('RGB')
    b = im.copy(); b.thumbnail((1600, 1600)); b.save('/home/claude/site_scu/p/%s.jpg' % key, quality=80)
    t = im.copy(); t.thumbnail((360, 360)); t.save('/home/claude/site_scu/p/%s_t.jpg' % key, quality=72)
    r = {'n': title.rsplit('.', 1)[0], 'id': fid, 'venue': venue, 'folder': folder, 'cap': cap, 'src': 'p/%s.jpg' % key, 't': 'p/%s_t.jpg' % key, 'dt': g.get('dt') or '', 'model': g.get('model') or ''}
    if place: r.update(plat=place[0], plon=place[1])
    else: r.update(lat=round(g['lat'], 6), lon=round(g['lon'], 6), dir=round(g['dir'], 1) if g.get('dir') is not None else None)
    out.append(r)
json.dump(out, open('/home/claude/scu/photos.json', 'w'), ensure_ascii=False)
from collections import Counter
print(len(out), Counter(r['venue'] for r in out), sum('lat' in r for r in out))
