import json, math, re, zlib, cv2, numpy as np
LAT0, LON0 = 34.360, -89.539; KX = math.cos(LAT0*math.pi/180)*111320; KZ = 110574
L=[l.rstrip('\n').split('|') for l in open('/home/claude/college_campus_maps/data/olemiss-osm.txt')]
pts=lambda g:[tuple(map(float,p.split(','))) for p in g.split()]

LA0,LO0,LA1,LO1=34.3670,-89.5525,34.3528,-89.5240
inbb=lambda lo,la: LO0<=lo<=LO1 and LA1<=la<=LA0
_L=[]
for k,m,n,g in L:
    P=pts(g)
    if k=='H':
        seg=[]
        for p in P:
            if inbb(*p): seg.append(p)
            else:
                if len(seg)>1: _L.append((k,m,n,' '.join('%f,%f'%q for q in seg)))
                seg=[]
        if len(seg)>1: _L.append((k,m,n,' '.join('%f,%f'%q for q in seg)))
    else:
        cx=sum(p[0] for p in P)/len(P); cy=sum(p[1] for p in P)/len(P)
        if inbb(cx,cy): _L.append((k,m,n,g))
L=_L
# ---------- streets
MAJ={'primary','secondary','tertiary','trunk','primary_link','secondary_link'}
S=[]
for k,m,n,g in L:
    if k!='H': continue
    S.append({'n':n,'m':1 if m in MAJ else 0,'p':[[round(a,6),round(b,6)] for a,b in pts(g)]})
# one label per name: keep the label on the longest way of each name
def ln(s): P=s['p']; return sum(math.hypot((P[i+1][0]-P[i][0])*KX,(P[i+1][1]-P[i][1])*KZ) for i in range(len(P)-1))
best={}
for i,s in enumerate(S):
    if s['n'] and (s['n'] not in best or ln(s)>ln(S[best[s['n']]])): best[s['n']]=i
for i,s in enumerate(S):
    if not s['n'] or best[s['n']]!=i or ln(s)<120: s['nl']=1
NM=lambda n:n
LM=[]
cen={}
for k,m,n,g in L:
    if k=='B' and n: P=pts(g); cen.setdefault(n,(sum(p[1] for p in P)/len(P),sum(p[0] for p in P)/len(P)))
def lm(name,label,a,kk='b'): la,lo=cen[name]; LM.append({'n':label,'a':a,'lat':round(la,5),'lon':round(lo,5),'k':kk})
lm('Grove Pavillion','The Grove','Tailgating lawn')
for k,m,n,g in L:
    if k=='B' and n=='Vaught-Hemingway Stadium': P=pts(g); LM.append({'n':n,'a':'Football · landmark','lat':round(sum(p[1] for p in P)/len(P),5),'lon':round(sum(p[0] for p in P)/len(P),5),'k':'b'})
OL=[]
for k,m,n,g in L:
    if k!='L': continue
    f=m.split(';'); kind=f[0]
    if kind not in ('pitch','track'): continue
    OL.append({'k':kind,'s':f[1] if len(f)>1 else '','n':n,'p':[[round(a,6),round(b,6)] for a,b in pts(g)]})
open('/home/claude/site_olm/streets.js','w').write('// OpenStreetMap streets (lon, lat).\nconst STREETS = '+json.dumps(S,separators=(',',':'))+';\nconst LANDMARKS = '+json.dumps(LM)+';\nconst OSM_L = '+json.dumps(OL,separators=(',',':'))+';\n')
# ---------- buildings
x0,z0,x1,z1=map(float,open('/home/claude/olm/ge/bbox.txt').read().split())
im=cv2.imread('/home/claude/olm/ge/main.png'); H,W=im.shape[:2]; mw=(x1-x0)/W
WALLS=['#cfc6b5','#e8e2d6','#d7cbb6','#b9a58a','#a9b3b8','#b5654f','#a85a45','#c8b08a','#ddd6c8','#bb7258','#9c5443']
TAG={'Pavilion at Ole Miss':'P','Gillom Sports Center':'G','Vaught-Hemingway Stadium':'D'}
out=[]; tagged={}
for k,m,n,g in L:
    if k!='B': continue
    f=(m.split(';')+['','','',''])[:4]; typ,lev,hgt=f[0],f[1],f[2]
    P=pts(g); ring=' '.join('%.6f,%.6f'%p for p in P)
    if n in TAG and TAG[n] not in tagged: tagged[TAG[n]]=1; out.append(TAG[n]+ring); continue
    if n in ('Oxford-University Stadium',): continue
    px=np.array([[((lo-LON0)*KX-x0)/mw,(-(la-LAT0)*KZ-z0)/mw] for lo,la in P],np.int32)
    area=abs(cv2.contourArea(px.astype(np.float32)))*mw*mw
    hsh=zlib.crc32(ring.encode())
    try: h=float(re.findall(r'[\d.]+',hgt)[0])
    except: h=0
    if not h:
        try: h=float(lev)*3.6+1.2
        except: h=0
    if not h:
        if typ in ('house','detached','residential','semidetached_house','yes') and area<260: h=6.2+(hsh%20)/10
        elif typ in ('garage','garages','shed','roof','carport','hut'): h=3.2
        elif typ=='apartments' or typ=='dormitory': h=11+(hsh%5)*1.2
        elif typ=='parking_garage': h=12
        else: h=min(24, 7+math.sqrt(area)/5+(hsh%4))
    msk=np.zeros((H,W),np.uint8); cv2.fillPoly(msk,[px],1); er=cv2.erode(msk,np.ones((3,3),np.uint8))
    sel=er if er.sum()>3 else msk
    if sel.sum()==0: rc='#b4b4b0'
    else:
        c=np.median(im[sel>0],0); c=np.clip(c*1.08+6,0,255); rc='#%02x%02x%02x'%(int(c[2]),int(c[1]),int(c[0]))
    wc=WALLS[hsh%len(WALLS)] if typ not in ('house','detached') else ['#e8e2d6','#ddd6c8','#b5654f','#cfc6b5','#a9b3b8'][hsh%5]
    out.append('%.1f|%s|%s|%s'%(h,rc,wc,ring))
open('/home/claude/site_olm/buildings.js','w').write('// Building footprints: OpenStreetMap. Each entry: height m | roof colour sampled from Google Earth | wall colour | lon,lat ring. P = SJB Pavilion, G = Gillom Center, D = Vaught-Hemingway Stadium.\nconst BLD = [\n'+',\n'.join(json.dumps(r) for r in out)+'\n];\n')
print(len(S),sum(1 for s in S if not s.get('nl')),len(OL),len(out),tagged)
