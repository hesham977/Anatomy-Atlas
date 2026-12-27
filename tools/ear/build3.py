import numpy as np,trimesh,sys,glob,fast_simplification as fs
from scipy import ndimage as N
from skimage.measure import marching_cubes
from build1 import D,Dinv,O
sys.path.insert(0,'/home/claude/w/Anatomy-Atlas/tools/models'); from sdf import pack
U='/mnt/user-data/uploads/ZETA/07_3D_Models/'
E=np.load('lab2.npy'); st=N.generate_binary_structure(3,1)
def simp(m,n):
    if len(m.faces)<=n: return m
    v,f=fs.simplify(m.vertices.astype(np.float32),m.faces.astype(np.int32),target_reduction=1-n/len(m.faces),agg=4); m=trimesh.Trimesh(v,f,process=True); return m
def mc(b,n,sig=.8,step=.125,org=O,lev=.5,keep=1,smooth=0):
    a=np.argwhere(b); lo=np.maximum(a.min(0)-6,0); hi=a.max(0)+7; w=N.gaussian_filter(np.pad(b[lo[0]:hi[0],lo[1]:hi[1],lo[2]:hi[2]].astype(np.float32),3),sig); v,f,_,_=marching_cubes(w,lev); v=(v-3+lo)[:,::-1]*step+org; m=trimesh.Trimesh(D(v),f[:,::-1],process=True)
    if keep: 
        c=m.split(only_watertight=False); A=max(len(x.faces) for x in c); m=trimesh.util.concatenate([x for x in c if len(x.faces)>=max(60,A*(.02 if keep==1 else .0))])
    if smooth: trimesh.smoothing.filter_taubin(m,iterations=smooth)
    if m.volume<0: m.invert()
    return simp(m,n)
def ply(k,n=99999):
    m=trimesh.load(glob.glob(U+k+'*')[0],process=True); m.vertices=D(m.vertices); 
    if m.volume<0: m.invert()
    return simp(m,n)
P={}
P['mal']=ply('03');P['inc']=ply('04');P['sta']=ply('05');P['fac']=ply('06');P['chor']=ply('07');P['cvn']=ply('08');P['drum']=ply('09');P['eac']=ply('10');P['ica']=ply('12');P['st']=ply('01')
# vestibule and scala vestibuli: cut across the narrow place between them
i=np.argwhere(E==20); q=D(i[:,::-1]*.125+O); a=np.array([3.1,1.5,-1.4]); b=np.array([5.5,-1.3,2.6]); t=(q-a)@(b-a)/((b-a)@(b-a)); print('profile',np.histogram(t,np.arange(-1,2,.1))); np.save('t.npy',t)
cut=.55; F=E.copy(); F[tuple(i[t>=cut].T)]=2
np.save('lab3.npy',F)
for k,l in (('acan',14),('pcan',15),('lcan',16),('crus',17),('vest',20),('sv',2)):
    b=F==l; g=N.binary_dilation(b,st,iterations=1)&np.isin(F,(14,15,16,17,20,2)); P[k]=mc(b|g if k in('acan','pcan','lcan','crus') else b,16000,.8)
# middle ear
sp=np.array([0,0,0.]); c0=np.load('c0.npy'); ai=np.argwhere(c0); q=D(ai[:,::-1]*.15); inc=P['inc'].vertices; zt=inc[:,2].min(); print('incus tip Z',zt,inc[inc[:,2].argmin()])
ant=(q[:,2]<zt-.3)&(q[:,1]>.5)&(q[:,0]<3); A=np.zeros(c0.shape,np.uint8); A[tuple(ai.T)]=np.where(ant,2,np.where((q[:,2]<zt-.3)&~ant,3,1))
air=np.load('air.npy')&~c0; spec=np.load('spec.npy'); rim=~N.binary_erosion(spec,iterations=6); l,n=N.label(air); sz=np.bincount(l.ravel()); tou=np.bincount(l.ravel(),weights=rim.ravel()); ok=(sz>25)&(sz<9000)&(tou<sz*.25); ok[0]=False; big=[(int(k),int(sz[k]),D(np.array(N.center_of_mass(l==k))[::-1]*.15).round(1).tolist(),round(tou[k]/sz[k],2)) for k in np.argsort(sz)[-12:] if k]; print(big)
A[ok[l]&(A==0)]=3; np.save('airlab.npy',A)
Z0=np.zeros(3)
P['tymp']=mc(A==1,26000,.7,.15,Z0); P['antr']=mc(A==2,16000,.7,.15,Z0); P['cells']=mc(A==3,60000,.6,.15,Z0,keep=2)
# dura: the inner face of the cast that lies on the bone
bone=E==9; du=E==12; nearb=N.binary_dilation(N.binary_opening(bone,iterations=1),st,iterations=5); sh=du&nearb; sh=N.binary_closing(sh,st,iterations=3)&du; P['dura']=mc(sh,60000,.9)
b2=bone[:474,:578,:640].astype(np.float32); b2=b2.reshape(237,2,289,2,320,2).mean((1,3,5)); b2=N.gaussian_filter(np.pad(b2,2),.55); v,f,_,_=marching_cubes(b2,.42); v=((v-2)*2+.5)[:,::-1]*.125+O; m=trimesh.Trimesh(D(v),f[:,::-1],process=True); c=m.split(only_watertight=False); print('bone comps',len(c),sorted([len(x.faces) for x in c])[-5:]); A_=max(len(x.faces) for x in c); m=trimesh.util.concatenate([x for x in c if len(x.faces)>400]); 
if m.volume<0: m.invert()
P['bone']=simp(m,420000)
import pickle; pickle.dump(P,open('P.pkl','wb'))
for k,m in P.items(): print(k,len(m.faces),m.bounds.round(1).tolist())
