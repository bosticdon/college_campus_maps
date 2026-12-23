import numpy as np, cv2, math, json
LAT0, LON0 = 33.990, -81.032; KX = math.cos(LAT0*math.pi/180)*111320; KZ = 110574
toXZ = lambda la, lo: ((lo-LON0)*KX, -(la-LAT0)*KZ)
BB=(33.9989,-81.0455,33.9811,-81.0185); MPP=1.5
x0,z0=toXZ(BB[0],BB[1]); x1,z1=toXZ(BB[2],BB[3]); N=(int((x1-x0)/MPP),int((z1-z0)/MPP))
# stitch the two mercator halves (z17)
mn=cv2.imread('main_n.jpg'); ms=cv2.imread('main_s.jpg'); jn=json.load(open('main_n.json')); js=json.load(open('main_s.json'))
H=(js['Y0']-jn['Y0'])*256+ms.shape[0]; M=np.zeros((H,mn.shape[1],3),np.uint8); M[:mn.shape[0]]=mn; M[(js['Y0']-jn['Y0'])*256:]=ms
z=17; X0,Y0=jn['X0'],jn['Y0']
def merc(la,lo):
    x=(lo+180)/360*2**z; y=(1-np.log(np.tan(np.radians(la))+1/np.cos(np.radians(la)))/np.pi)/2*2**z
    return (x-X0)*256,(y-Y0)*256
gx=x0+(np.arange(N[0])+.5)*(x1-x0)/N[0]; gz=z0+(np.arange(N[1])+.5)*(z1-z0)/N[1]; GX,GZ=np.meshgrid(gx,gz)
LO=GX/KX+LON0; LA=-GZ/KZ+LAT0; px,py=merc(LA,LO)
out=cv2.remap(M,px.astype(np.float32),py.astype(np.float32),cv2.INTER_AREA if False else cv2.INTER_LINEAR)
cv2.imwrite('main.png',out); open('bbox.txt','w').write('%f %f %f %f'%(x0,z0,x1,z1)); print(N)
L=[l.rstrip('\n').split('|') for l in open('/home/claude/college_campus_maps/data/southcarolina-osm.txt')]
mw=(x1-x0)/N[0]; o=out.copy()
for k,m,n,g in L:
    P=np.array([[((lo-LON0)*KX-x0)/mw,(-(la-LAT0)*KZ-z0)/mw] for lo,la in (map(float,p.split(',')) for p in g.split())],np.int32)
    cv2.polylines(o,[P],k!='H',(0,255,255) if k=='B' else (255,0,255),1)
cv2.imwrite('ov.jpg',cv2.resize(o,None,fx=.6,fy=.6))
