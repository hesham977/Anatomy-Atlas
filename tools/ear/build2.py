import numpy as np,cv2
from scipy import ndimage as N
from build1 import D,Dinv,O
v=np.load('mic.npy',mmap_mode='r'); m0=np.load('m0.npy'); l,n=N.label(m0); b=np.bincount(l.ravel()); b[0]=0; m=l==b.argmax()
m=np.pad(m,8); st=N.generate_binary_structure(3,1); m=N.binary_closing(m,st,iterations=4)[8:-8,8:-8,8:-8]; m=np.stack([N.binary_fill_holes(a) for a in m]); m=np.stack([N.binary_fill_holes(m[:,i]) for i in range(m.shape[1])],1)
np.save('spec.npy',m)  # .15 mm, index*0.15
s=np.array(v[:,1::3,1::3]).astype(np.int16); s=N.uniform_filter(s,(1,2,2,1)); sat=s[...,0]-s[...,2]; br=s.max(-1)
E=np.load('lab2.npy'); idx=[np.clip(np.rint((np.arange(m.shape[i])*.15-O[2-i])/.125).astype(int),0,E.shape[i]-1) for i in range(3)]; e=E[np.ix_(*idx)]
P=np.stack(np.meshgrid(*[np.arange(k)*.15 for k in m.shape],indexing='ij')[::-1],-1); q=D(P)
air=N.binary_erosion(m,iterations=2)&(sat<44)&(br>135)&(e!=9)&(e!=12)&(e==0)
# seed: tympanic cavity medial of the drum
seed=D(np.array([24.5,24.0,34.0])); air=N.binary_opening(air,st); 
for er in (0,1,2):
    a=N.binary_erosion(air,iterations=er) if er else air; l,n=N.label(a); d=np.linalg.norm(q-seed,axis=-1); d[~a]=99; k=l.ravel()[d.argmin()]; c=l==k; np.save(f'c{er}.npy',c); print('erosion',er,'mm3',round(c.sum()*.15**3),'bbox',q[c].min(0).round(1),q[c].max(0).round(1), 'all',round(a.sum()*.15**3))
np.save('air.npy',air); np.save('sat.npy',sat.astype(np.int16)); 
T=[]
for z in (18,22,26,28,30,32,34,36,38,41,44,47):
    k=int(z/.15); im=np.array(v[k])[::2,::2,::-1].copy(); a=cv2.resize(np.load('c0.npy',mmap_mode='r')[k].astype(np.uint8),(396,396),interpolation=0); im[a>0]=im[a>0]//2+np.array([110,60,0],np.uint8); cv2.putText(im,str(z),(5,25),0,.8,(0,255,0),2); T.append(im[40:360,30:370])
cv2.imwrite('m.jpg',np.vstack([np.hstack(T[i:i+4]) for i in (0,4,8)]))
