import numpy as np, cv2, math, json
LAT0, LON0 = 36.1440, -86.8080; KX = math.cos(LAT0*math.pi/180)*111320; KZ = 110574
toXZ = lambda la, lo: ((lo-LON0)*KX, -(la-LAT0)*KZ)
BB=(36.1505,-86.8170,36.1375,-86.7990); MPP=1.0
x0,z0=toXZ(BB[0],BB[1]); x1,z1=toXZ(BB[2],BB[3]); N=(int((x1-x0)/MPP),int((z1-z0)/MPP))
M=cv2.imread('main.jpg'); j=json.load(open('main.json')); z=j['z']; X0,Y0=j['X0'],j['Y0']
def merc(la,lo):
    x=(lo+180)/360*2**z; y=(1-np.log(np.tan(np.radians(la))+1/np.cos(np.radians(la)))/np.pi)/2*2**z
    return (x-X0)*256,(y-Y0)*256
gx=x0+(np.arange(N[0])+.5)*(x1-x0)/N[0]; gz=z0+(np.arange(N[1])+.5)*(z1-z0)/N[1]; GX,GZ=np.meshgrid(gx,gz)
LO=GX/KX+LON0; LA=-GZ/KZ+LAT0; px,py=merc(LA,LO)
out=cv2.remap(M,px.astype(np.float32),py.astype(np.float32),cv2.INTER_LINEAR)
cv2.imwrite('main.png',out); open('bbox.txt','w').write('%f %f %f %f'%(x0,z0,x1,z1)); print(N, px.min(),px.max(),py.min(),py.max(),M.shape)
L=[l.rstrip('\n').split('|') for l in open('/home/claude/college_campus_maps/data/vanderbilt-osm.txt')]
mw=(x1-x0)/N[0]; o=out.copy()
for k,m,n,g in L:
    P=np.array([[((lo-LON0)*KX-x0)/mw,(-(la-LAT0)*KZ-z0)/mw] for lo,la in (map(float,p.split(',')) for p in g.split())],np.int32)
    if k in 'BL': cv2.polylines(o,[P],k!='H',(0,255,255) if k=='B' else (255,0,255),1)
cv2.imwrite('ov.jpg',cv2.resize(o,None,fx=.5,fy=.5))
