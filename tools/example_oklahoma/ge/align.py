import cv2, numpy as np, math
LAT0, LON0 = 35.197, -97.444; KX = math.cos(LAT0*math.pi/180)*111320; KZ = 110574
toXZ = lambda la, lo: ((lo-LON0)*KX, -(la-LAT0)*KZ)
x0,z0,x1,z1=map(float,open('bbox.txt').read().split()); M=cv2.imread('main.png',0); mw=(x1-x0)/M.shape[1]
C={'c_mc':(35.2083,-97.4426),'c_box':(35.1906,-97.4464),'c_sb':(35.1914,-97.4418),'c_soc':(35.1886,-97.4492)}
s=cv2.SIFT_create()
for n,(la,lo) in C.items():
    A=cv2.imread(n+'.jpg',0); mask=np.zeros_like(A); mask[70:540,10:730]=255
    cx,cz=toXZ(la,lo); px,pz=(cx-x0)/mw,(cz-z0)/mw; r=400
    X0,Y0=int(px-r),int(pz-r); B=M[max(Y0,0):Y0+2*r,max(X0,0):X0+2*r]; B=cv2.resize(B,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC)
    ka,da=s.detectAndCompute(A,mask); kb,db=s.detectAndCompute(B,None)
    m=cv2.BFMatcher().knnMatch(da,db,k=2); g=[x for x,y in m if x.distance<.75*y.distance]
    src=np.float32([ka[x.queryIdx].pt for x in g]); dst=np.float32([kb[x.trainIdx].pt for x in g])/2+[max(X0,0),max(Y0,0)]
    T,inl=cv2.estimateAffinePartial2D(src,dst,ransacReprojThreshold=3)
    sc=math.hypot(T[0,0],T[1,0])*mw; rot=math.degrees(math.atan2(T[1,0],T[0,0]))
    c=T@[400,302,1]; wx,wz=x0+c[0]*mw,z0+c[1]*mw
    print(n,'matches',int(inl.sum()),'/',len(g),'scale %.4f rot %.2f offset %.1f %.1f'%(sc,rot,wx-cx,wz-cz))
