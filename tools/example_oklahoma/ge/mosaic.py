import numpy as np, cv2, math
LAT0, LON0 = 35.197, -97.444; KX = math.cos(LAT0*math.pi/180)*111320; KZ = 110574
toXZ = lambda la, lo: ((lo-LON0)*KX, -(la-LAT0)*KZ)
T={'t11': (35.2075, -97.448, 1.533), 't12': (35.2075, -97.4405, 1.533), 'u11': (35.2037, -97.448, 1.533), 'u12': (35.2037, -97.4405, 1.533), 't21': (35.2, -97.448, 1.533), 't22': (35.2, -97.4405, 1.533), 'u21': (35.1962, -97.448, 1.533), 'u22': (35.1962, -97.4405, 1.533), 't31': (35.1925, -97.448, 1.533), 't32': (35.1925, -97.4405, 1.533), 'u31': (35.189, -97.448, 1.533), 'u32': (35.189, -97.4405, 1.533), 't41': (35.1855, -97.448, 1.533), 't42': (35.1855, -97.4405, 1.533)}
BB=(35.2110,-97.4525,35.1840,-97.4360); N=(858,1706)
x0,z0=toXZ(BB[0],BB[1]); x1,z1=toXZ(BB[2],BB[3])
gx=x0+(np.arange(N[0])+.5)*(x1-x0)/N[0]; gz=z0+(np.arange(N[1])+.5)*(z1-z0)/N[1]; GX,GZ=np.meshgrid(gx,gz)
acc=np.zeros((N[1],N[0],3),np.float32); w=np.zeros((N[1],N[0]),np.float32)
for t,(la,lo,s) in T.items():
    im=cv2.imread(t+'.jpg').astype(np.float32); cx,cz=toXZ(la,lo)
    px=(400+(GX-cx)/s).astype(np.float32); py=(300+(GZ-cz)/s).astype(np.float32)
    ok=(px>=1)&(px<724)&(py>=64)&(py<548)&~((px<380)&(py<68))&~((px<460)&(py>538))&~((px>470)&(px<660)&(py>556))
    wt=ok*(1/(1+((px-370)/360)**2+((py-300)/230)**2))
    smp=cv2.remap(im,px,py,cv2.INTER_LINEAR); b=wt>w; acc[b]=smp[b]; w[b]=wt[b]
print('uncovered',(w==0).mean())
cv2.imwrite('main.png',acc.astype(np.uint8))
open('bbox.txt','w').write('%f %f %f %f'%(x0,z0,x1,z1))
# overlay OSM to check alignment
L=[l.rstrip('\n').split('|') for l in open('/home/claude/college_campus_maps/data/oklahoma-osm.txt')]
mw=(x1-x0)/N[0]; o=acc.astype(np.uint8).copy()
for k,m,n,g in L:
    P=np.array([[((lo-LON0)*KX-x0)/mw,(-(la-LAT0)*KZ-z0)/mw] for lo,la in (map(float,p.split(',')) for p in g.split())],np.int32)
    cv2.polylines(o,[P],k!='H',(0,255,255) if k=='B' else (255,0,255),1)
cv2.imwrite('ov.jpg',o)
