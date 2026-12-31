import sys,json,re,numpy as np,trimesh,itertools,pickle
sys.path.insert(0,'/tmp/w99')
from mdl import dec
from scipy.spatial import cKDTree
A='/home/claude/n1/ana/';U='/mnt/user-data/uploads/GitHub/_bones_tmp/'
S={'humerus':('humerus','humerus'),'femur':('femur','femur'),'tibia':('tibia','tibia'),'fibula':('fibula','fibula'),'radius':('radius','radius'),'ulna':('ulna','ulna'),'clavicle':('clavicle','clavicle'),'scapula':('scapula','scapula'),'hip':('hip','pelvic_bone'),'sacrum':('sacrum','sacrum'),'atlas':('atlas','atlas_c1_vertebra'),'axis':('axis','axis_c2_vertebra'),'c4':('c4','cervical_vertebra_c3_or_c4'),'t5':('t8','thoracic_vertebra_t5_or_t6')}
MK=json.load(open(A+'data-les/marks-male.json'))
def base(k):
    H,L,_=dec(A+f'data-les/plates/{k}.bin.gz');V=np.vstack([p[1] for p in L if p[0]!='occ']);o=0;F=[]
    for p in L:
        if p[0]=='occ': continue
        F.append(p[2]+o);o+=len(p[1])
    return H,trimesh.Trimesh(V,np.vstack(F),process=True)
def samp(m,n,seed=0):
    np.random.seed(seed);p,f=trimesh.sample.sample_surface(m,n,seed=seed);return np.array(p),np.array(m.face_normals[f])
def icp(P,NP,Q,NQ,T,R,s,t,it):   # moves P (scan) on Q (atlas)
    for i in range(it):
        X=s*P@R.T+t;d,j=T.query(X,workers=4);ok=(NP@R.T*NQ[j]).sum(1)>.2;lim=np.quantile(d[ok],.9) if ok.sum()>50 else 1e9;ok&=d<=lim
        if ok.sum()<50: return R,s,t,1e9
        a,b=P[ok],Q[j[ok]];ca,cb=a.mean(0),b.mean(0);a0,b0=a-ca,b-cb;u,sv,vt=np.linalg.svd(b0.T@a0);D=np.diag([1,1,np.linalg.det(u@vt)]);R=u@D@vt;s=float(np.clip((sv*np.diag(D)).sum()/(a0**2).sum(),.85,1.22));t=cb-s*R@ca
    X=s*P@R.T+t;d,j=T.query(X);e=np.sqrt((np.minimum(d,np.quantile(d,.95))**2).mean());n=(NP@R.T*NQ[j]).sum(1).mean();return R,s,t,e+(1-n)*2
if __name__=='__main__':
  for k in (sys.argv[1:] or S):
    b,f=S[k];H,Mb=base(b);z=np.load('humerus_src.npz' if k=='humerus' else U+f+'.npz');V,F=z['v'].astype(float),z['f'];m=trimesh.Trimesh(V,F,process=False)
    cs=m.split(only_watertight=False);c0=max(cs,key=lambda c:len(c.faces));print(k,'parts',len(cs),len(c0.faces),'scan size',np.round(np.ptp(V,axis=0),1),'atlas',np.round(np.ptp(Mb.vertices,axis=0),1),end=' ');m=c0
    Q,NQ=samp(Mb,6000);T=cKDTree(Q);best=[]
    def pca(P): c=P.mean(0);w,v=np.linalg.eigh(np.cov((P-c).T));return c,v[:,::-1],np.sqrt(w[::-1])
    cq,vq,wq=pca(Q)
    if np.linalg.det(vq)<0: vq[:,2]*=-1
    for mir in(1,-1):
        P,NP=samp(m,2500,1);P=P*[mir,1,1];NP=NP*[mir,1,1];cp,vp,wp=pca(P)
        if np.linalg.det(vp)<0: vp[:,2]*=-1
        s0=wq[0]/wp[0]
        G=[np.array(p)[:, None]*0 for p in ()]
        for pm in itertools.permutations(range(3)):
            for sg in itertools.product((1,-1),repeat=3):
                X=np.zeros((3,3));X[range(3),pm]=sg
                if np.linalg.det(X)<0: continue
                if k not in('axis','atlas','c4','t5','sacrum','hip','scapula') and pm!=(0,1,2): 
                    if pm[0]!=0: continue
                R=vq@X@vp.T;s=np.sqrt((wq**2).sum()/(wp**2).sum());r=icp(P[::5],NP[::5],Q,NQ,T,R,s,cq-s*R@cp,14);best.append((r[3],mir)+r[:3])
        if wq[1]/wq[2]<1.6 and wq[0]/wq[1]>3:       # long bones: turn about the axis
            for a in np.arange(0,2*np.pi,np.pi/6):
                for up in(1,-1):
                    X=np.array([[up,0,0],[0,np.cos(a),-np.sin(a)*up],[0,np.sin(a),np.cos(a)*up]]);R=vq@X@vp.T
                    if np.linalg.det(R)<0: continue
                    s=wq[0]/wp[0];r=icp(P[::5],NP[::5],Q,NQ,T,R,s,cq-s*R@cp,14);best.append((r[3],mir)+r[:3])
    best.sort(key=lambda x:x[0]);out=[]
    for mir in(1,-1):
        P,NP=samp(m,6000,2);P=P*[mir,1,1];NP=NP*[mir,1,1];o=[icp(P,NP,Q,NQ,T,*x[2:],40) for x in [y for y in best if y[1]==mir][:9]];o=min(o,key=lambda x:x[3]);out.append((o[3],mir)+o[:3])
    out.sort(key=lambda x:x[0]);print('err',[(round(x[0],2),x[1],round(x[3],3)) for x in out],flush=True)
    pickle.dump(dict(out=out,H=H,comp=(np.array(m.vertices),np.array(m.faces))),open(f'{k}.pkl','wb'))
