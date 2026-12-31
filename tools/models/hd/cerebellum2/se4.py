import numpy as np,heapq;from scipy.spatial import cKDTree;from scipy.sparse import coo_matrix
from se1b import surf
from numba import njit
_,t=surf('ser/cerebmap20/surf/rh.pial');z=np.load('ser/s1.npz');V,n,A=z['V'],z['n'],z['A'];N0=len(V)
ver=np.zeros(N0,'u1')
for i,x in enumerate(('ant','int','post')):
    ver[np.loadtxt(f'ser/rh-{x}vermis.label',skiprows=2,usecols=0,dtype=int)]=i+1
vis=A>.012
for _ in range(3): vis[t[vis[t].any(1)].ravel()]=1
f=t[vis[t].all(1)];u,ix=np.unique(f,return_inverse=True);F=ix.reshape(-1,3).astype('i4');V=V[u];n=n[u];A=A[u];ver=ver[u];print('kept',len(V),len(F))
o=np.load('ser/old.npz');X=o['X'];L=o['L']
G={'l14':1,'cen':1,'ling':1,'l5':2,'l6':3,'decl':3,'cr1':4,'cr2':5,'l7b':6,'l8a':7,'l8b':8,'ton':9,'uvu':9,'floc':10,'nod':10,'ped':11,'culm':0,'fotu':0,'pyr':0}
g=np.array([G[a] for a in L]);T=cKDTree(X)
S=np.zeros(len(V),'i4');c=np.where(A>.12)[0];d,i=T.query(V[c],k=48,distance_upper_bound=3.2,workers=2);ok=i<len(X);gi=np.where(ok,g[np.minimum(i,len(X)-1)],-1);gm=gi.max(1);same=((gi==gm[:,None])|(gi<0)).all(1)&ok[:,:20].all(1)&(gm>0);S[c[same]]=gm[same];
xs=np.abs(V[:,0]-.3)
for l in (1,2,3,4):
    oth=np.isin(g,[k for k in (1,2,3,4) if k!=l]);q=np.where((S==l)&(xs>13))[0];dd=cKDTree(X[oth]).query(V[q],distance_upper_bound=20,workers=2)[0];S[q[dd<(9 if l>2 else 30)]]=0
print('seeds',np.bincount(S))
ad=coo_matrix((np.ones(len(F)*6,'i1'),(np.r_[F[:,0],F[:,1],F[:,2],F[:,1],F[:,2],F[:,0]],np.r_[F[:,1],F[:,2],F[:,0],F[:,0],F[:,1],F[:,2]])),shape=(len(V),)*2).tocsr()
# smooth the light a little so that single vertices do not open a groove
As=A.copy();dg=np.asarray(ad.astype('f4').sum(1)).ravel()
for _ in range(4): As=.5*As+.5*(ad.astype('f4')@As)/np.maximum(dg,1)
def flood(S,H,mask=None):
    L=S.copy();Q=[(H[i],i) for i in np.where(S>0)[0]];heapq.heapify(Q);ip,ic=ad.indptr.tolist(),ad.indices.tolist();h=H.tolist();Ll=L.tolist();mk=None if mask is None else mask.tolist()
    while Q:
        a,i=heapq.heappop(Q);l=Ll[i]
        for j in ic[ip[i]:ip[i+1]]:
            if Ll[j]==0 and (mk is None or mk[j]): Ll[j]=l;heapq.heappush(Q,(max(a,h[j]),j))
    return np.array(Ll)
B=flood(S,1-As);print('lob',np.bincount(B))
B[B==0]=g[T.query(V[B==0])[1]]
# the vermis: borders of the authors; its parts by the lobules
lab=np.array(['','l14','l5','l6','cr1','cr2','l7b','l8a','l8b','ton','floc','ped'],'U4')[B]
W=ver>0;s2=np.zeros(len(V),'i4');q={'ling':1,'cen':2,'culm':3};gg=np.array([q.get(a,0) for a in L]);m=np.where(W&(B<=2)&(A>.1))[0];d,i=T.query(V[m],k=30,distance_upper_bound=2.6);ok=i<len(X);gi=np.where(ok,gg[np.minimum(i,len(X)-1)],-1);gm=gi.max(1);sm=((gi==gm[:,None])|(gi<0)).all(1)&ok[:,:12].all(1)&(gm>0);s2[m[sm]]=gm[sm];b2=flood(s2,1-As,W&(B<=2));lab=lab.astype('U4')
for k,v in {1:'ling',2:'cen',3:'culm',0:'culm'}.items(): lab[W&(B<=2)&(b2==k)]=v
lab[W&(B==3)]='decl';lab[W&(B>=4)&(B<=6)]='fotu';lab[W&((B==7)|(B==8))]='pyr';lab[W&(B==9)]='uvu';lab[W&(B==10)]='nod'
print(dict(zip(*np.unique(lab,return_counts=True))),[(k,dict(zip(*np.unique(lab[ver==k],return_counts=True)))) for k in (1,2,3)])
np.savez('ser/s2.npz',V=V,F=F,n=n,A=A,lab=lab,ver=ver,B=B)
