"""Packs the two models: openings of the skull with their contents (skfor) and the dural venous sinuses (dursin)."""
from a1 import *
from canals import *
import pickle
sys.path.append('/tmp/w99/mri')
from pk import pack,anchors
from ao import bake
from scipy.spatial import cKDTree
z=np.load('base1.npz');V,F,lab=z['V'],z['F'],z['lab'].astype(object)
H,L,_=dec(P+'attach/skull.bin.gz');c=np.array(H['c']);vv=np.vstack([p[1] for p in L if p[0]!='occ'])+c;o=0;ff=[]
for p in L:
    if p[0]!='occ': ff.append(p[2]+o);o+=len(p[1])
m=trimesh.Trimesh(np.round(vv,2),np.vstack(ff),process=True);cs=[x for x in m.split(only_watertight=False) if len(x.faces)>500]
nm='fac fac tem tem fac fac fac occ sph fac fac fac fac eth fac fac fac fac par par fro'.split();assert len(nm)==len(cs)
pt=np.vstack([x.vertices for x in cs]);il=np.concatenate([np.full(len(x.vertices),i) for i,x in enumerate(cs)]);G=V[F].mean(1);_,q=cKDTree(pt).query(G,workers=4);bn=np.array(nm,object)[il[q]]
ad=trimesh.Trimesh(V,F,process=False).face_adjacency
def smooth(lab,only,n=12):
    K=sorted(set(lab));ix=np.array([K.index(a) for a in lab]);ok=np.isin(ix,[K.index(k) for k in only if k in K])
    for _ in range(n):
        C_=np.zeros((len(ix),len(K)),'i2');C_[np.arange(len(ix)),ix]+=1;np.add.at(C_,(ad[:,0],ix[ad[:,1]]),1);np.add.at(C_,(ad[:,1],ix[ad[:,0]]),1);b=C_.argmax(1);w=ok&(C_.max(1)>=3)&ok[np.arange(len(ix))]&np.isin(b,np.flatnonzero(np.isin(K,only)));ix=np.where(w,b,ix)
    return np.array(K,object)[ix]
BN=['fac','tem','occ','sph','eth','par','fro']
la=lab.copy();la[la=='bone']=bn[la=='bone'];la=smooth(la,BN);la[la=='lpf']='gpf'
lb=lab.copy();lb[~np.isin(lb,['cut'])]=bn[~np.isin(lb,['cut'])];lb=smooth(lb,BN)
N=np.array(trimesh.Trimesh(V,F,process=False).vertex_normals)
def parts(lab): 
    r=[]
    for k in dict.fromkeys(lab.tolist()):
        f=F[lab==k];u,i=np.unique(f,return_inverse=True);r.append((k,V[u],i.reshape(-1,3),N[u]))
    return r
def smv(v,f,sub=0):
    t=trimesh.Trimesh(v,f,process=False)
    if sub: t=trimesh.remesh.subdivide_loop(t.vertices,t.faces,sub);t=trimesh.Trimesh(*t[:2],process=False)
    return np.array(t.vertices),np.array(t.faces),np.array(t.vertex_normals)
sd=np.load('sdf.npz');Sf=sd['S'];slo=sd['lo'];sh=float(sd['h'])
def bone_at(P):
    g=((np.asarray(P)-slo)/sh).astype(int);ok=((g>=0)&(g<np.array(Sf.shape))).all(1);r=np.zeros(len(g),bool);r[ok]=Sf[tuple(g[ok].T)]>0
    return r
def mouth(k):          # the middle of the opening on both of its ends: [point, direction out of the bone]
    r=C[k][1];L=lines(k,1);L=[L[len(L)//2]] if k in('ova','sof','crib') else L[:1];l=np.array(L[0]);t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(l,axis=0),axis=1))];u=np.arange(0,t[-1],.25);p=np.c_[[np.interp(u,t,l[:,i]) for i in range(3)]].T;T=np.gradient(p,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];w=[]
    for a,d in zip(p,T):
        x=np.cross(d,[0,1,.1]);x=np.cross(d,[1,0,0]) if np.linalg.norm(x)<.3 else x;x/=np.linalg.norm(x);y=np.cross(d,x);an=np.arange(16)*np.pi/8;w.append(bone_at(a+(r+1.1)*(np.cos(an)[:,None]*x+np.sin(an)[:,None]*y)).mean())
    w=np.array(w);i=np.flatnonzero(w>.55);i=i if len(i) else np.array([len(p)//2]);o=[(p[i[0]]-T[i[0]]*1.1,-T[i[0]])]
    if k=='jug': return [(np.array([MID+26,1576.4,-29.4]),np.array([-.2,.9,-.4])),(np.array([MID+28.4,1562,-24.8]),np.array([0,-1.,0]))]
    if k=='sof': return [(np.array([MID+20.5,1606.4,16.6]),np.array([-.1,.35,-.93])),(np.array([MID+21,1606,26.5]),np.array([.1,0,1.]))]
    if k=='crib': return [(np.array([MID+3.4,1601.6,50.]),np.array([0,1.,0]))]
    if k=='hia': return [(np.array([MID+32.4,1595,-13.6]),np.array([0,.9,.43]))]
    if k=='iam': return [(np.array([MID+20.8,1588.5,-23.8]),np.array([-.75,.35,-.55]))]
    if k not in('sty','caec','hia'): o.append((p[i[-1]]+T[i[-1]]*1.1,T[i[-1]]))
    if k=='sty': o=[(p[i[0]],-T[i[0]])]
    return o
def go(id,PP,views,left=(),hide=()):
    av=np.vstack([p[1] for p in PP if p[0] not in hide]);an=np.vstack([p[3] for p in PP if p[0] not in hide]);o=0;af=[]
    for p in PP:
        if p[0] in hide: continue
        af.append(p[2]+o);o+=len(p[1])
    A=bake(av,np.vstack(af),an,n=170,res=1100);A=np.clip(A,0,1)
    if CN and left:
        nb=sum(len(p[1]) for p in PP if p[0] not in CN);ab=np.vstack([f for p,f in zip(PP,af) if p[0] not in CN]);A[:nb]=np.clip(bake(av[:nb],ab,an[:nb],n=170,res=1100),0,1)
    lo,hi=av.min(0),av.max(0);c=(lo+hi)/2;c[0]=MID;s=28/(hi-lo).max();o=0;R=[]
    for p in PP:
        if p[0] in hide: a=np.ones(len(p[1]))
        else: a=np.clip(A[o:o+len(p[1])]*1.1,.04,1);o+=len(p[1])
        R.append((p[0],(p[1]-c)*s,p[2],p[3],a))
    AP=[]
    for p in R:
        f=p[2]
        if p[0] in left: f=f[p[1][f][:,:,0].mean(1)>0.05]
        AP.append((p[0],p[1],f,p[3]))
    for h in hide: AP=[(k,v,(f if k!=h else f[:1]),n) for k,v,f,n in AP]
    at=anchors(AP,views);
    if left:
        from pk import idr
        VV=np.vstack([p[1] for p in AP if p[0] not in CN]);oo=np.cumsum([0]+[len(p[1]) for p in AP if p[0] not in CN]);FF=np.vstack([p[2]+oo[i] for i,p in enumerate([p for p in R if p[0] not in CN])]).astype('i8');I1=np.ones(len(FF),'i8')
        for k in C:
            if k!='lpf': at[k]=[]
        for az,el in views:
            a,b=np.radians(az),np.radians(el);d=np.array([np.sin(a)*np.cos(b),np.sin(b),np.cos(a)*np.cos(b)]);r=np.array([np.cos(a),0,-np.sin(a)]);u=np.cross(d,r);PP_=np.c_[VV@r,VV@u,VV@d];l0=PP_[:,:2].min(0);hh=np.ptp(PP_[:,:2],0).max()/900;Q=np.c_[(PP_[:,:2]-l0)/hh+2,PP_[:,2]];Z,_o=idr(Q,FF,I1,int(np.ptp(PP_[:,0])/hh)+5,int(np.ptp(PP_[:,1])/hh)+5)
            for k in C:
                if k=='lpf': continue
                for x,dr in mouth(k):
                    if (k in('inc','gpf','iof') and el>0 and k!='iof') or dr@d<.05: continue
                    q_=(np.array(x)-c)*s;X,Y=int((q_@r-l0[0])/hh+2.5),int((q_@u-l0[1])/hh+2.5)
                    if 0<=X<Z.shape[1] and 0<=Y<Z.shape[0] and Z[Y,X]<=q_@d+.14: at[k].append([round(float(t),2) for t in (*q_,*d)]);break
        at['fm']=[[round(float(t),2) for t in (*((np.array([MID,1567,-40.6])-c)*s),np.sin(np.radians(a))*np.cos(np.radians(e)),np.sin(np.radians(e)),np.cos(np.radians(a))*np.cos(np.radians(e)))] for a,e in views if abs(e)>28]
    for h in hide: q_=[p for p in R if p[0]==h];at.update(anchors(q_,views))
    print({k:len(a) for k,a in at.items()});print('range',R[0][1].min(0),s,c);pack(f'/home/claude/n1/ana/data-les/model-{id}.bin.gz',R,at)
V1=[(180,79),(180,64),(205,48),(0,-80),(0,6),(150,45),(0,-55),(180,30),(-60,-30),(195,20)]
V2=[(180,79),(212,42),(180,60),(90,14),(180,26),(150,42),(-90,14),(0,30)]
CN=[]
OP=[k for k in C if C[k][0]]
CT_=pickle.load(open('cont.pkl','rb'));CN=list(CT_)
if 'a' in sys.argv[1]: go('skfor',parts(la)+[(k,)+smv(*vf) for k,vf in CT_.items()],V1,left=OP)
D=pickle.load(open('sin.pkl','rb'));f_=D.pop('falx');t_=D.pop('tent');D['occ2']=D.pop('occ')
if 'b' in sys.argv[1]: go('dursin',parts(lb)+[(k,)+smv(*vf) for k,vf in D.items()]+[('falx',)+smv(*f_),('tent',)+smv(*t_)],V2,hide=('falx','tent'))
