import numpy as np,cv2
from scipy import ndimage as N
v=np.load('mic.npy',mmap_mode='r'); L=np.load('lab.npy'); O=np.array([-17.3069,-7.3702,-.1107])
# specimen mask on .15 mm grid (z,y,x)
s=np.array(v[:,1::3,1::3]).astype(np.int16); sat=s[...,0]-s[...,2]; dark=s.max(-1)<150
holder=np.hypot(*(np.mgrid[0:264,0:264]-132+.0))
print('sat pct',np.percentile(sat,[5,25,50,75,95]))
m=(sat>30)|((s.max(-1)<175)&(holder<118)[None])
m=N.binary_opening(m,iterations=1); np.save('m0.npy',m)
l,n=N.label(m); c=np.bincount(l.ravel()); c[0]=0; print(n,sorted(c)[-5:]); m=l==c.argmax()
print('bbox mm',[(a.min()*.15,a.max()*.15) for a in np.nonzero(m)])
t=[]
for zmm in (3,8,14,20,26,30,33,36,39,43,46,49):
    k=int(zmm/.15); a=s[k].astype(np.uint8)[:,:,::-1].copy(); cs,_=cv2.findContours(m[k].astype(np.uint8),0,2); cv2.drawContours(a,cs,-1,(0,0,255),1); t.append(a)
cv2.imwrite('m.jpg',cv2.resize(np.vstack([np.hstack(t[:6]),np.hstack(t[6:])]),None,fx=1.2,fy=1.2))
