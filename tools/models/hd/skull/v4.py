from a1 import *
from canals import *
import scipy.ndimage as nd,fast_simplification as fs
from skimage.measure import marching_cubes
z=np.load('sdf.npz');S=z['S'].astype('f4');lo=z['lo'];h=float(z['h']);S=S[:,:int((1637-lo[1])/h)]
for k in C:
    p,r,L=C[k]
    for l in lines(k):
        a=np.array(l);b0=np.maximum(((a.min(0)-r-2.5-lo)/h).astype(int),0);b1=np.minimum(((a.max(0)+r+2.5-lo)/h).astype(int)+1,S.shape);g=np.stack(np.meshgrid(*[lo[i]+(np.arange(b0[i],b1[i])+.5)*h for i in range(3)],indexing='ij'),-1)
        d=np.min([seg(g,l[i],l[i+1]) for i in range(len(l)-1)],0)-r;sl=tuple(slice(x,y) for x,y in zip(b0,b1));s=S[sl];kk=.7;e=np.clip(.5+.5*(d-s)/kk,0,1);S[sl]=d*(1-e)+s*e-kk*e*(1-e)
g=np.pad(S,2,constant_values=-3.);v,f,_,_=marching_cubes(g,0.);v=v*h+lo-2*h+h/2;v,f=fs.simplify(v.astype('f4'),f.astype('i8'),1-330000/len(f),agg=4);m=trimesh.Trimesh(v,f,process=True)
q=sorted(m.split(only_watertight=False),key=lambda x:-len(x.faces));print([len(x.faces) for x in q[:8]]);m=trimesh.util.concatenate([x for x in q if len(x.faces)>1500])
if m.volume<0:m.invert()
trimesh.smoothing.filter_taubin(m,lamb=.5,nu=.53,iterations=8)
V,F=np.array(m.vertices),np.array(m.faces);G=V[F].mean(1);lab=np.full(len(F),'bone',object);best=np.full(len(F),.55)
for k in C:
    d=dist(G,k);w=(d<best);lab[w]=k;best[w]=d[w]
T=(S[:,:int((1628-lo[1])/h)]>0).any(1);H2,_n=nd.label(~T);big=H2==H2[int((MID-lo[0])/h),int((-40-lo[2])/h)];E=nd.distance_transform_edt(~big)*h
ix=((G[:,[0,2]]-lo[[0,2]])/h).astype(int);lab[(E[ix[:,0],ix[:,1]]<.9)&(lab=='bone')&(G[:,1]<1580)]='fm'
X=np.abs(G[:,0]-MID);Y=G[:,1];Zz=G[:,2];nr=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);nr/=np.linalg.norm(nr,axis=1)[:,None]+1e-9;b=lambda:lab=='bone'
for x,y,q in((12,8,'ac'),(0,4,'hf'),(0,-4,'ds'),(4,-4,'ds'),(0,-92,'iop'),(0,52,'cg')): print(q,x,y,[round(float(lo[1]+kk*h),1) for kk in np.flatnonzero(np.diff(np.r_[0,(S[int((MID+x-lo[0])/h),:,int((y-lo[2])/h)]>0).astype(int),0]))])
lab[b()&(X<2.3)&(Zz>38)&(Zz<63)&(Y>1602)&(Y<1622)]='cg'
lab[b()&(X>7)&(X<17)&(Zz>3)&(Zz<13.5)&(Y>1605.5)&(Y<1617)]='acl'
lab[b()&(X<9.5)&(Zz>-8)&(Zz<0)&(Y>1602.6)&(Y<1614)]='dse'
lab[b()&(X<7)&(Zz>-1)&(Zz<11.5)&(Y>1596)&(Y<1604.3)&(nr[:,1]>-.2)]='hyf'
lab[b()&(X<9.5)&(Zz>-27)&(Zz<-3)&(Y>1562)&(Y<=1602.6)&(nr[:,1]>.12)&(nr[:,2]<.2)]='cli'
lab[b()&(np.hypot(G[:,0]-MID,Zz+91)<6)&(Y>1578)&(Y<1600)&((nr[:,2]>.1)|(nr[:,1]>.3))]='iop'
lab[(G[:,1]>1636)&(lab=='bone')]='cut'
np.savez('base1.npz',V=V,F=F,lab=lab.astype(str));import collections;print(collections.Counter(lab))
import colorsys
K=list(C);col={k:np.array(colorsys.hsv_to_rgb((i*.618)%1,.75,1))*255 for i,k in enumerate(K)};col['bone']=np.array([235,225,205.]);col.update(fm=np.array([120,190,120.]),cg=np.array([240,205,120.]),acl=np.array([240,180,140.]),dse=np.array([200,190,240.]),hyf=np.array([240,170,190.]),cli=np.array([190,215,235.]),iop=np.array([235,200,150.]));col['cut']=np.array([200,150,120.])
Cc=np.zeros((len(V),3));Cc[F.ravel()]=np.repeat(np.array([col[a] for a in lab]),3,0);np.savez('b1c.npz',V=V,F=F,C=Cc)
