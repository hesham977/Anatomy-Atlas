import sys; sys.path.insert(0,'/home/claude/ss')
from net import *; import time,cv2
A=np.load('/home/claude/vh/g_ph.npy',mmap_mode='r'); z0,y0,x0=20,34,194
im=A[z0:z0+192,y0:y0+256,x0:x0+192].astype(np.float32); V=im@np.array([.2,.5,.3],np.float32)
T=time.time(); P=seg(V); print(time.time()-T); L=P.argmax(0).astype(np.uint8); np.save('/home/claude/ss/m_lab.npy',L)
for o in (LB,sorted(LB)): 
    print({o[i]:(int((L==i).sum()),[int(q.mean()) for q in np.where(L==i)]) for i in range(1,32) if (L==i).any()})
rng=np.random.RandomState(3); C=rng.randint(60,255,(32,3)); C[0]=0
def ov(a,l): return np.where((l>0)[...,None],a*.45+C[l]*.55,a)
r=[]
for z in (50,70,85,100,115,130,145,160): r.append(np.hstack([im[z],ov(im[z],L[z])]))
r=[np.hstack(r[i:i+4]) for i in (0,4)]; cv2.imwrite('/tmp/b.jpg',np.vstack(r))
c=[np.hstack([im[:,:,96],ov(im[:,:,96],L[:,:,96])]),np.hstack([im[:,110],ov(im[:,110],L[:,110])])]; cv2.imwrite('/tmp/c.jpg',np.hstack(c))
