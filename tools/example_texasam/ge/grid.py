import cv2, json, math, numpy as np, sys
LAT0, LON0 = 30.6060, -96.3435; KX = math.cos(LAT0*math.pi/180)*111320; KZ = 110574
def w2p(n,x,z):
    j=json.load(open(n+'.json')); la=-z/KZ+LAT0; lo=x/KX+LON0; Z=j['z']
    px=((lo+180)/360*2**Z-j['X0'])*256; py=((1-math.log(math.tan(math.radians(la))+1/math.cos(math.radians(la)))/math.pi)/2*2**Z-j['Y0'])*256; return px,py
def p2w(n,px,py):
    j=json.load(open(n+'.json')); Z=j['z']; X=px/256+j['X0']; Y=py/256+j['Y0']
    lo=X/2**Z*360-180; la=math.degrees(math.atan(math.sinh(math.pi*(1-2*Y/2**Z)))); return (lo-LON0)*KX, -(la-LAT0)*KZ
if __name__=='__main__':
    n=sys.argv[1]; im=cv2.imread(n+'.jpg'); H,W=im.shape[:2]
    x0,z0=p2w(n,0,0); x1,z1=p2w(n,W,H)
    for gx in range(int(x0//20)*20,int(x1)+1,20):
        a=w2p(n,gx,z0); cv2.line(im,(int(a[0]),0),(int(a[0]),H),(0,255,255) if gx%100==0 else (0,160,160),1)
        if gx%100==0: cv2.putText(im,str(gx),(int(a[0])+3,30),0,1,(0,255,255),2)
    for gz in range(int(z0//20)*20,int(z1)+1,20):
        a=w2p(n,x0,gz); cv2.line(im,(0,int(a[1])),(W,int(a[1])),(0,255,255) if gz%100==0 else (0,160,160),1)
        if gz%100==0: cv2.putText(im,str(gz),(5,int(a[1])-5),0,1,(0,255,255),2)
    cv2.imwrite('g_'+n+'.jpg',cv2.resize(im,None,fx=.55,fy=.55))
