"""Packs the second brain stem with measured light (python3 stem2.py; python3 pack2.py)."""
import sys;sys.path[:0]=['/tmp/w99','/tmp/w99/mri']
import numpy as np,trimesh,pickle
from pk import pack,anchors
from ao import bake
z=np.load('/tmp/w99/mri/st2_lab.npz');V,F,lab=z['V'].astype(float),z['F'].astype(int),z['lab'].astype(object);n=pickle.load(open('/tmp/w99/mri/st2_n.pkl','rb'))
# smooth the borders of the labels: majority of the neighbours, a few times
m=trimesh.Trimesh(V,F,process=False);ad=m.face_adjacency;K=sorted(set(lab));ix=np.array([K.index(a) for a in lab]);thin={K.index(k) for k in('stm','apo','hyt','vat') if k in K}
for _ in range(10):
    C=np.zeros((len(F),len(K)),'i2');C[np.arange(len(F)),ix]+=1;np.add.at(C,(ad[:,0],ix[ad[:,1]]),1);np.add.at(C,(ad[:,1],ix[ad[:,0]]),1);b=C.argmax(1);w=C.max(1)>=3;w&=~np.isin(ix,list(thin));ix=np.where(w,b,ix)
lab=np.array(K,object)[ix];N=np.array(m.vertex_normals)
P=[]
for k in K:
    f=F[lab==k];u,i=np.unique(f,return_inverse=True);P.append([k,V[u],i.reshape(-1,3),N[u]])
def join(L):
    o=0;v=[];f=[]
    for a,b in L: v.append(np.array(a));f.append(np.array(b)+o);o+=len(a)
    v=np.vstack(v);f=np.vstack(f);t=trimesh.Trimesh(v,f,process=False);return v,f,np.array(t.vertex_normals)
for q,L in n['N'].items(): P.append([q,*join(L)])
for q in('vel','pin'): P.append([q,*join([n[q]])])
av=np.vstack([p[1] for p in P]);an=np.vstack([p[3] for p in P]);o=np.cumsum([0]+[len(p[1]) for p in P]);af=np.vstack([p[2]+o[i] for i,p in enumerate(P)])
A=bake(av,af,an,n=150,res=800);A=np.clip(A,0,1)
# a second, small-scale light: the grooves between fibres
from scipy.sparse import coo_matrix
e=np.vstack([af[:,[0,1]],af[:,[1,2]],af[:,[2,0]]]);G=coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),shape=(len(av),)*2).tocsr();G=((G+G.T)>0).astype(float);dg=np.maximum(G.sum(1).A1 if hasattr(G.sum(1),'A1') else np.asarray(G.sum(1)).ravel(),1)
s=av.copy()
for _ in range(14): s=.5*s+.5*(G@s)/dg[:,None]
cv=((s-av)*an).sum(1);body=np.arange(len(av))<o[len(K)];cv=np.clip(cv/.16,-1,1.3)*body;A=np.clip(A*1.12-.36*np.maximum(cv,0)+.10*np.maximum(-cv,0),.05,1)
lo,hi=av.min(0),av.max(0);c=(lo+hi)/2;S=28/(hi-lo).max()
P=[(p[0],(p[1]-c)*S,p[2],p[3],A[o[i]:o[i+1]]) for i,p in enumerate(P)]
at=anchors(P,[(0,2),(180,14),(90,4),(-90,4),(35,12),(180,28),(0,-40),(180,50)]);print({k:len(a) for k,a in at.items()})
pack('/home/claude/n1/ana/data-les/model-stnew.bin.gz',P,at)
