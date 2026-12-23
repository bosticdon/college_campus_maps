import numpy as np, cv2, math, json, base64
LAT0, LON0 = 33.990, -81.032; KX = math.cos(LAT0*math.pi/180)*111320; KZ = 110574
x0,z0,x1,z1=map(float,open('bbox.txt').read().split())
im=cv2.imread('main.png'); Hh,Ww=im.shape[:2]; mw=(x1-x0)/Ww
L=[l.rstrip('\n').split('|') for l in open('/home/claude/college_campus_maps/data/southcarolina-osm.txt')]
def px(g): return np.array([[((lo-LON0)*KX-x0)/mw, (-(la-LAT0)*KZ-z0)/mw] for lo,la in (map(float,p.split(',')) for p in g.split())],np.int32)
bld=np.zeros((Hh,Ww),np.uint8); park=np.zeros_like(bld); road=np.zeros_like(bld); pitch=np.zeros_like(bld)
for k,m,n,g in L:
    P=px(g)
    if k=='B': cv2.fillPoly(bld,[P],1)
    elif k=='P': cv2.fillPoly(park,[P],1)
    elif k=='H': cv2.polylines(road,[P],False,1,int(9/mw))
    elif k=='L' and m.startswith('pitch'): cv2.fillPoly(pitch,[P],1)
# stylised ground: smooth, posterise to 28 colours, lift brightness, warm winter lawns toward green
sm=cv2.bilateralFilter(im,9,40,7); sm=cv2.medianBlur(sm,5)
Z=sm.reshape(-1,3).astype(np.float32); _,lab,cen=cv2.kmeans(Z[::7].copy(),28,None,(cv2.TERM_CRITERIA_EPS+cv2.TERM_CRITERIA_MAX_ITER,30,1),3,cv2.KMEANS_PP_CENTERS)
d=((Z[:,None,:]-cen[None])**2).sum(2); q=cen[d.argmin(1)].reshape(im.shape)
hsv=cv2.cvtColor(np.clip(q,0,255).astype(np.uint8),cv2.COLOR_BGR2HSV).astype(np.float32)
h,s,v=hsv[...,0],hsv[...,1],hsv[...,2]
lawn=(h>=9)&(h<=30)&(s>35)&(v>95)&(bld==0)&(park==0)
h[lawn]=h[lawn]*.3+44*.7; s[lawn]=np.minimum(255,s[lawn]*1.1)
v=np.minimum(255,v*1.12+8); hsv=np.stack([h,s,v],-1)
out=cv2.cvtColor(hsv.astype(np.uint8),cv2.COLOR_HSV2BGR).astype(np.float32)
# keep OSM paved areas a clean asphalt grey and pitches a clean green
out[park>0]=out[park>0]*.35+np.array([150,150,147])*.65
out[road>0]=out[road>0]*.3+np.array([128,128,126])*.7
out[pitch>0]=out[pitch>0]*.4+np.array([96,170,108])*.6
cv2.imwrite('/home/claude/site_scu/g/main.png',cv2.resize(np.clip(out,0,255).astype(np.uint8),(2048,2048),interpolation=cv2.INTER_CUBIC),[cv2.IMWRITE_PNG_COMPRESSION,9])
# trees: textured, darker-than-surroundings areas not on buildings, roads or lots (4 m cells)
g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32); m=cv2.blur(g,(5,5)); tex=np.sqrt(np.maximum(cv2.blur(g*g,(5,5))-m*m,0)); tex=cv2.blur(tex,(5,5))
hs=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); dark=g < cv2.blur(g,(41,41))+4
free=(cv2.dilate(bld,np.ones((5,5)))==0)&(park==0)&(road==0)&(pitch==0)
tm=((tex>12)&dark&(hs[...,1]>28)&free).astype(np.float32)
mw4,mh4=int((x1-x0)/4),int((z1-z0)/4); small=cv2.resize(tm,(mw4,mh4),interpolation=cv2.INTER_AREA)>.45
bits=np.packbits(small.flatten())
# tree tones from the real canopy colour (8 m cells): winter campus is mostly bare brown with evergreen patches
TP=np.array([[52,96,58],[70,122,66],[96,142,78],[120,136,70],[176,150,64],[178,104,52],[128,74,52]],np.float32)
tw,th=int((x1-x0)/8),int((z1-z0)/8); rgb=im[...,::-1].astype(np.float32)
cy=np.arange(Hh)*th//Hh; cx=np.arange(Ww)*tw//Ww; cell=cy[:,None]*tw+cx[None,:]; can=tm>0
sums=np.zeros((tw*th,3)); cnt=np.zeros(tw*th); np.add.at(sums,cell[can],rgb[can]); np.add.at(cnt,cell[can],1)
mean=sums/np.maximum(cnt,1)[:,None]; gm=mean.mean(1,keepdims=True); mean=np.clip(gm+(mean-gm)*2.0,0,255)
ti=((mean[:,None,:]-TP[None])**2).sum(2).argmin(1); tc=''.join('.' if cnt[i]<4 else str(ti[i]) for i in range(tw*th))
js='const LC = '+json.dumps([{'img':'g/main.png','bb':[round(x0,1),round(z0,1),round(x1,1),round(z1,1)],'mw':mw4,'mh':mh4,'bits':base64.b64encode(bits.tobytes()).decode(),'tw':tw,'th':th,'tc':tc}])+';\n'
open('/home/claude/site_scu/landcover.js','w').write(js)
print('tree cover',small.mean(),{k:tc.count(str(k)) for k in range(7)})
