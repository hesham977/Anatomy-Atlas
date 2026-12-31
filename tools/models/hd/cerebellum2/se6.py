import numpy as np;from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import dijkstra;from scipy.spatial import cKDTree;import heapq
from rn import *
z=dict(np.load('ser/s2.npz'));V,F,n,A,lab,ver,B=[z[k] for k in ('V','F','n','A','lab','ver','B')]
f=np.array([0,-.35,1.]);f/=np.linalg.norm(f);u=np.array([0,1.,0]);u-=f*(u@f);u/=np.linalg.norm(u);r=np.cross(u,f);P=np.c_[V@r,V@u,V@f];lo=P[:,:2].min(0);sc=(900-8)/(P[:,:2].max(0)-lo).max();H=int((P[:,1].max()-lo[1])*sc+8);px=(P[:,0]-lo[0])*sc+4;py=H-4-(P[:,1]-lo[1])*sc
def pick(x,y,rad=9):
    m=np.where((np.hypot(px-(x-900),py-y)<rad)&(A>.02))[0];zt=P[m,2].max();m=m[P[m,2]>zt-4];return m[A[m].argmin()]
E=np.r_[F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]];ln=np.linalg.norm(V[E[:,0]]-V[E[:,1]],axis=1)
G0=coo_matrix((np.ones(len(E)*2),(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),shape=(len(V),)*2).tocsr();G0.data[:]=1;dg=np.asarray(G0.sum(1)).ravel()
As=A.copy()
for _ in range(3): As=.5*As+.5*(G0@As)/np.maximum(dg,1)
a=(As[E[:,0]]+As[E[:,1]])/2;c=ln*(.12+np.minimum(a/.32,1.6)**2*4);G=coo_matrix((np.r_[c,c],(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),shape=(len(V),)*2).tocsr()
def path(pts):
    o=[]
    for s,e in zip(pts,pts[1:]):
        d,p=dijkstra(G,indices=s,return_predecessors=True);q=[e]
        while q[-1]!=s: q.append(p[q[-1]])
        o+=q[::-1]
    return np.array(o)
W=ver>0
# medial ends: the groove at the side of the vermis between culmen and declive, and between declive and folium
def med(a_,b_,side):
    m=np.isin(lab,a_)&W;k=np.isin(lab,b_)&W;T=cKDTree(V[k]);i=np.where(m)[0];d=T.query(V[i])[0];i=i[d<.8];x=V[i,0]*side;i=i[x>np.quantile(x,.8)];return i[A[i].argmin()]
import sys
R={};L_=-1 if V[pick(1100,300),0]<0 else 1
R['priL']=path([med(['culm'],['decl'],L_),pick(1003,118)]);R['priR']=path([med(['culm'],['decl'],-L_),pick(1607,58)])
k_=(900-8)/(1300-8);pk=lambda x,y:pick(900+(x-4)*k_+4,(y-4)*k_+4,8)
R['psuL']=path([pk(x,y) for x,y in ((590,705),(470,690),(330,650),(215,560),(155,440),(140,300),(150,235))]);R['psuR']=path([pk(x,y) for x,y in ((722,712),(830,705),(960,670),(1090,610),(1155,480),(1180,370),(1140,260),(1085,170))])
C=np.full((len(V),3),215.)*np.clip(.12+1.15*A[:,None],0,1.1)
for k,q in R.items():
    nb=q
    for _ in range(3): nb=np.unique(np.r_[nb,G0[nb].indices])
    C[nb]=[255,30,30] if k[:3]=='pri' else [255,255,0]
np.savez('ser/pth.npz',**R)
