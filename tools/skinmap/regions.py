"""Regions of the body surface: the skin of both bodies takes the region of the nearest Z-Anatomy region patch (CC BY-SA 4.0), left and right alike."""
import sys,json,re,pickle,numpy as np,trimesh,cv2,os; sys.path[:0]=['/home/claude/w/Anatomy-Atlas/tools/skinmap','/home/claude/dm','/home/claude/lm']
import build as B
from scipy.spatial import cKDTree
D='/home/claude/dm/'; Z=pickle.load(open('/home/claude/lm/zr.pkl','rb')); M=np.load('/home/claude/att/zM.npy')
MAIN='''Frontal region|Parietal region|Occipital region|Temporal region|Auricular region|Mastoid region|Orbital region|Infra-orbital region|Nasal region|Oral region|Mental region|Buccal region|Zygomatic region|Parotideomasseteric region
Submental triangle|Submandibular triangle|Carotid triangle|Muscular triangle|Sternocleidomastoid region|Lateral region of neck|Posterior region of neck
Presternal region|Pectoral region|Mammary region|Inframammary region|Lateral region of thorax|Hypochondriac region|Epigastric region|Umbilical region|Lateral region of abdomen|Inguinal region|Hypogastric region|Vertebral region|Interscapular region|Scapular region|Infrascapular region|Lumbar region|Sacral region|Anal region|Urogenital region
Deltoid region|Anterior region of arm|Posterior region of arm|Anterior region of elbow|Posterior region of elbow|Anterior region of forearm|Posterior region of forearm|Anterior region of wrist|Posterior region of wrist|Palm|Dorsum of hand|Palmar surfaces of digits of hand|Dorsal surfaces of digits of hand
Gluteal region|Hip region|Anterior region of thigh|Posterior region of thigh|Anterior region of knee|Posterior region of knee|Anterior region of leg|Posterior region of leg|Anterior region of ankle|Lateral retromalleolar region|Medial retromalleolar region|Heel region|Dorsum of foot|Sole|Plantar surfaces of digits of foot|Dorsal surfaces of digits of foot'''.replace('\n','|').split('|')
OVER='Infraclavicular fossa|Lesser supraclavicular fossa|Femoral triangle|Cubital fossa|Triangle of auscultation'.split('|')
RL=MAIN+OVER
NW=.022   # how much the direction of the surface counts, in metres
_z=np.load('/home/claude/att/zpairs.npz'); from scipy.interpolate import RBFInterpolator; _k=_z['e']<60
REST=RBFInterpolator(_z['P'][_k],_z['Q'][_k]-np.c_[_z['P'][_k],np.ones(_k.sum())]@M,neighbors=40,kernel='linear',smoothing=.02*np.ptp(_z['P'][:,2]))   # what the straight fit leaves over, e.g. the pose of the foot
SK=trimesh.load(D+'outer.ply'); SKT=cKDTree(SK.triangles_center)
def mesh(n):
    v,f,_=Z[n+'.l']; v=(np.c_[v,np.ones(len(v))]@M+REST(v))/1000; q=trimesh.Trimesh(v,f,process=True); return q
OUTW=[]; OUTS=1 if SK.volume>0 else -1
def field():
    P=[];K=[];N=[]
    for i,n in enumerate(RL):
        m=mesh(n); a,fi=trimesh.sample.sample_surface(m,int(min(60000,max(4000,m.area*2.2e6))),seed=1); b=m.face_normals[fi].copy(); w,j=SKT.query(a); b*=np.sign((SK.face_normals[j]*b).sum(1).mean()); flip=a[:,0].mean()<0; a=a.copy(); a[:,0]=np.abs(a[:,0]); b[:,0]*=-1 if flip else 1; P.append(a);K+=[i]*len(a);N.append(b); OUTW.append((n,flip))
    P=np.vstack(P);K=np.array(K);k=K<len(MAIN); P=np.hstack([P,np.vstack(N)*NW]); t0=cKDTree(P[k]);k0=K[k];t1=cKDTree(P[~k]);k1=K[~k]
    def fn(Q,Nn):
        Nn=Nn/np.maximum(np.linalg.norm(Nn,axis=1,keepdims=True),1e-9); Q=np.hstack([Q,Nn*NW])
        d0,j0=t0.query(Q); d1,j1=t1.query(Q); return np.where(d1<np.maximum(d0*1.15,0)+.0012,k1[j1],k0[j0]),d0
    return fn
def fem():
    """female skin -> male space, by the bones that are the same in both bodies"""
    from scipy.interpolate import RBFInterpolator
    import lm; from fem import fi,rf,mi,MAP,W,raw
    A=[];C=[]
    for n,x in mi.items():
        h=fi.get('H_'+x['id'])
        if h and not re.search('tooth|disc',n): a,b=raw(x)[0],rf(h)[0]; j=np.linspace(0,len(a)-1,14).astype(int); A.append(b[j]);C.append(a[j])
    F={(q['t'],q['b']):np.array(q['p'])*1000 for q in json.load(open(W+'data-les/marks-female.json'))}; V={v:k for k,L in MAP.items() for v in L}
    Mk={}
    for n in MAP:
        for t,p in lm.old(n): Mk[(t,n)]=p
    for (t,b),p in F.items():
        if b in V and (t,V[b]) in Mk: q=Mk[(t,V[b])]; A.append(p[None]);C.append(q[None])
    A=np.vstack(A);C=np.vstack(C)
    for s in (0,1):      # both halves
        pass
    A=np.vstack([A,A*[-1,1,1]]);C=np.vstack([C,C*[-1,1,1]]); _,u=np.unique(np.round(A/4),axis=0,return_index=True); print('pairs',len(u)); r=RBFInterpolator(A[u]/1000,C[u]/1000,neighbors=80,kernel='linear',smoothing=1e-4); return r
def run(sx):
    m=trimesh.load((D+'f/' if sx=='f' else D)+'outer.ply',process=True); m.merge_vertices(digits_vertex=6); trimesh.repair.fill_holes(m); V,F=trimesh.remesh.subdivide_to_size(m.vertices,m.faces,.010); m=trimesh.Trimesh(V,F,process=True); fn=field(); T=fem() if sx=='f' else (lambda P:P)
    from scipy.interpolate import NearestNDInterpolator
    if sx=='f':                       # the warp is smooth: computed once at the corners, carried between them
        V0=np.array(m.vertices); W0=T(V0)-V0; kt=cKDTree(V0)
        def T(P): d,j=kt.query(P,k=4); w=1/(d+1e-6); return P+(W0[j]*w[...,None]).sum(1)/w.sum(1)[:,None]
    if sx=='f':                       # the breast is the mammary region, the skin under it the inframammary region
        Y=np.array(m.vertices); k=(np.abs(Y[:,0])>.05)&(np.abs(Y[:,0])<.16)&(Y[:,1]>1.12)&(Y[:,1]<1.30); nip=Y[k][Y[k][:,2].argmax()]*[1,1,1]; nip[0]=abs(nip[0]); print('nipple',nip.round(3)); ch={RL.index(x) for x in ('Pectoral region','Mammary region','Inframammary region','Lateral region of thorax','Epigastric region','Hypochondriac region')}
    def g(P,N):
        L=g0(P,N)
        if sx=='f':
            W=P.copy(); W[:,0]=np.abs(W[:,0]); q=np.linalg.norm((W-nip)*[1,1,.8],axis=1); c=np.isin(L,list(ch)); a=c&(q<.068); L=L.copy(); L[c&(L==RL.index('Mammary region'))]=RL.index('Pectoral region'); u=c&(W[:,1]<nip[1]-.03)&(L==RL.index('Lateral region of thorax'))&(W[:,0]<nip[0]+.02); L[a]=RL.index('Mammary region')
            L[c&~a&(W[:,1]<nip[1])&(q<.098)&(W[:,0]>.03)]=RL.index('Inframammary region'); L[c&~a&(W[:,1]>=nip[1])&(L==RL.index('Inframammary region'))]=RL.index('Pectoral region')
        return L
    def g0(P,N): Q=T(P).copy(); N=N.copy(); N[Q[:,0]<0,0]*=-1; Q[:,0]=np.abs(Q[:,0]); return fn(Q,N)[0]
    V,N,F,C=B.cut(np.array(m.vertices),np.array(m.vertex_normals),np.array(m.faces),[],g); m=trimesh.Trimesh(V,F,process=False); L=B.clean(m,C[0],160); print(sx,len(F),{RL[i]:round(m.area_faces[L==i].sum()*1e4) for i in np.unique(L)},'missing',[RL[i] for i in range(len(RL)) if i not in set(L)]); return m,L
if __name__=='__main__':
    from rd import render; import colorsys
    for sx in sys.argv[1:]:
        m,L=run(sx); B.DL=RL; B.NL=['-']; B.pack('r'+sx,m,np.array([RL[i] for i in L]),np.array(['-']*len(L)))
        col=np.array([[int(255*v) for v in colorsys.hls_to_rgb((i*.381966)%1,.62,.6)] for i in range(len(RL))],float); cv2.imwrite(f'/tmp/reg{sx}.jpg',np.hstack([render(m,col[L],v,1000) for v in 'fbl']))
