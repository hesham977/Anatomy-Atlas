# after build3: nerves inside the internal acoustic meatus (seen on the photographs), a tighter vestibule, large air cells -> lab4.npy, airlab2.npy
import numpy as np
from scipy import ndimage as N
from scipy.spatial import cKDTree
from build1 import D,O
E=np.load('lab3.npy'); v=np.load('mic.npy',mmap_mode='r'); st=N.generate_binary_structure(3,1)
# centres read on the enlarged photographs: slice -> (x, y) in pixels of .05 mm
FAC={256:(476,359),259:(464,361),262:(444,359),265:(428,365),268:(428,366),271:(420,366),274:(409,369),277:(402,372),280:(395,371),283:(390,375),286:(379,378),289:(374,380),290:(372,382),298:(358,390),304:(344,397)}
VES={256:(414,378),259:(405,380),262:(395,380),265:(395,378),268:(383,384),271:(376,383),274:(368,386),277:(360,388),280:(357,389),283:(352,392),286:(344,393),290:(340,397),294:(337,401),302:(322,412),308:(314,413),314:(306,413)}
COC={265:(424,432),268:(416,427),271:(411,423),274:(395,424),277:(395,416),280:(383,420),283:(368,418),286:(360,414),290:(351,411),294:(343,413),302:(324,417),308:(314,415),314:(306,414)}
def path(C,h=.12):
    k=np.array(sorted(C)); p=np.array([(*C[i],i) for i in k],float)*[.05,.05,.15]; s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; u=np.arange(0,s[-1],h); return N.gaussian_filter1d(np.stack([np.interp(u,s,p[:,i]) for i in range(3)],1),2,axis=0,mode='nearest')
lum=E==6; i=np.argwhere(lum); p=i[:,::-1]*.125+O; d=lambda C: cKDTree(path(C)).query(p)[0]
dens=N.gaussian_filter(np.array(v[230:346]).astype(np.float32).min(-1),(.6,2.5,2.5)); 
q=np.stack([p[:,2]/.15-230,p[:,1]/.05,p[:,0]/.05]); val=N.map_coordinates(dens,q,order=1,mode='nearest'); z=p[:,2]
inner=N.distance_transform_edt(lum)[tuple(i.T)]*.125; out=np.zeros(len(p),np.uint8); dk=np.zeros(len(p),bool)
for a in np.arange(41.7,48.6,.125):   # fluid is pale, nerve is dark
    s=np.abs(z-a)<.063
    if s.sum()<50: continue
    m=s&(inner>.45); pale=np.percentile(val[m],80); dk|=m&(val<pale-14)
df,dv,dc=d(FAC),d(VES),d(COC); med=z>=42.9
near=np.stack([df-.42,np.minimum(dv,dc)-.75],1).argmin(1)
out[dk&med&(near==0)&(df<.75)&(z<46.)]=7; out[dk&med&(near==1)]=24
lat=~med; f=lat&(df<.36); ve=lat&(dv<.40)&~f; co=lat&(dc<.42)&~f&~ve; dd=dk&lat; out[f]=7; out[ve]=26; out[co]=25
e2=dd&(out==0); w=np.stack([df,dv,dc],1).argmin(1); ok=np.stack([df,dv,dc],1).min(1)<.75; out[e2&ok]=np.array([7,26,25])[w[e2&ok]]
F=E.copy(); g=np.zeros(E.shape,np.uint8); g[tuple(i.T)]=out
for k in (24,25,26):
    b=N.binary_closing(g==k,st,iterations=2)&lum&((g==0)|(g==k)); b=N.binary_opening(b,st); l,n=N.label(b); s=np.bincount(l.ravel()); s[0]=0; b=l==s.argmax(); print(k,'vox',b.sum(),'pieces',n); F[b]=k
b=N.binary_closing((g==7)|(E==7),st,iterations=2)&(((lum)&((g==0)|(g==7)))|(E==7)); l,n=N.label(b); s=np.bincount(l.ravel()); s[0]=0; print('facial pieces',sorted(s)[-3:]); F[(l==s.argmax())]=7
# vestibule: what a ball of 1 mm cannot fill goes to the nearest canal (its ampulla or end)
ve_=E==20; core=N.distance_transform_edt(N.binary_closing(ve_|(E==2)|np.isin(E,(14,15,16,17)),st,iterations=1))*.125; op=N.distance_transform_edt(core<1.0)*.125<=1.05; b=ve_&op; l,n=N.label(b); s=np.bincount(l.ravel()); s[0]=0; b=l==s.argmax(); rest=np.argwhere(ve_&~b); T=[(k,cKDTree(np.argwhere(E==k))) for k in (14,15,16,17,2)]; T.append((20,cKDTree(np.argwhere(b)[::3]))); w=np.stack([t.query(rest)[0] for _,t in T],1); w[:,5]+=1.5; F[tuple(rest.T)]=np.array([k for k,_ in T])[w.argmin(1)]
for k in (14,15,16,17,20,2,24,25,26,7,6):
    x=D(np.argwhere(F==k)[:,::-1]*.125+O); u=np.linalg.svd(x-x.mean(0),full_matrices=False)[2]; print(k,len(x),'extent',np.ptp((x-x.mean(0))@u.T,axis=0).round(1),'centre',x.mean(0).round(1))
np.save('lab4.npy',F)
air=np.load('air.npy')&~np.load('c0.npy'); A=np.load('airlab.npy'); l,n=N.label(air&(A==0)); s=np.bincount(l.ravel()); s[0]=0
for t in ((-5.8,-7.6,-13.5),(-18.3,-4.9,-15.7),(2.5,-6.2,-9.3),(3.3,-10.1,-1.8),(15.1,5.8,.5),(-23.3,8.9,-.2)):
    for k in np.argsort(s)[::-1][:14]:
        c=D(np.argwhere(l==k)[:,::-1]*.15).mean(0)
        if np.linalg.norm(c-t)<.4: A[l==k]=3; print('cell',t,round(s[k]*.15**3))
np.save('airlab2.npy',A)
