# keeps the carried outlines within a few mm of the hand-drawn ones (blended between key photographs).  clip.py b module mm z...
import sys,importlib; sys.path.insert(0,'/home/claude/arm'); from prop import *; import prop
b,mod,R=sys.argv[1],sys.argv[2],float(sys.argv[3]); setup(b); k=importlib.import_module(mod); d=dict(np.load(mod+'.npz')); L=d['L']; n=[str(x) for x in d['n']]; Z=sorted(k.K); z0=int(d['z0'])
def sd(z,c,o):
    p=k.K[z].get(c); m=np.zeros(L.shape[1:],np.uint8)
    if not p: return None
    for q in (p if isinstance(p[0],list) else [p]): cv2.fillPoly(m,[np.int32([[(x-o[0])*2,(y-o[1])*2] for x,y in q])],1)
    return cv2.distanceTransform(m,2,5)-cv2.distanceTransform(1-m,2,5)
for i in range(len(L)):
    z=z0+i; a=max([q for q in Z if q<=z],default=Z[0]); c=min([q for q in Z if q>=z],default=Z[-1]); t=0 if a==c else (z-a)/(c-a); o=d['o'][i]
    for v in range(1,len(n)):
        m=L[i]==v
        if n[v]=='FTE':      # tendons are not red: the drawn outline itself is used
            A,B=sd(a,n[v],o),sd(c,n[v],o); D=A if B is None else B if A is None else A*(1-t)+B*t; L[i][m]=0
            if D is not None: L[i][(D>0)&(L[i]==0)]=v
            continue
        if not m.any(): continue
        A,B=sd(a,n[v],o),sd(c,n[v],o)
        D=A if B is None else B if A is None else A*(1-t)+B*t
        if D is None: L[i][m]=0; continue
        w=m&(D>-2*R)
        q=cv2.morphologyEx(w.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); L[i][m&(q==0)]=0
d['L']=L; np.savez_compressed(mod+'.npz',**d); r=[]
for z in map(int,sys.argv[4:]): i=z-z0; r.append(prop.show(crop(z,d['o'][i],k.WH),L[i],n,None,1.0)); cv2.putText(r[-1],str(z),(8,20),0,.6,(0,255,255),2)
r+=[np.zeros_like(r[0])]*(-len(r)%4); cv2.imwrite('/tmp/v.jpg',np.vstack([np.hstack(r[i:i+4]) for i in range(0,len(r),4)]))
