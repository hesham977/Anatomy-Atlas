import sys;sys.path.insert(0,'/tmp/w99');from mdl import dec;import numpy as np;from scipy.spatial import cKDTree
H,R,_=dec('/home/claude/n1/ana/data-les/model-cbhd.bin.gz');print([(k,len(v)) for k,v,_,_ in R])
S=[(k,v) for k,v,_,_ in R if not k.startswith('f_')];X=np.vstack([v for _,v in S]);L=np.concatenate([[k]*len(v) for k,v in S])
z=np.load('ser/s1.npz');V=z['V'];A=z['A'];G=V[A>.5];print(G.min(0),G.max(0),X.min(0),X.max(0))
import itertools
best=[]
for p in itertools.permutations(range(3)):
    for s in itertools.product((1,-1),repeat=3):
        Y=X[:,p]*s;a=(G.max(0)-G.min(0)).max()/(Y.max(0)-Y.min(0)).max();c=(G.max(0)+G.min(0))/2-a*(Y.max(0)+Y.min(0))/2;Y=Y*a+c
        d=cKDTree(G[::40]).query(Y[::60])[0].mean();best.append((d,p,s,a,c.round(2).tolist()))
best.sort(key=lambda q:q[0]);print(best[:3]);d,p,s,a,c=best[0];np.savez('ser/old.npz',X=X[:,p]*s*a+c,L=L.astype('U4'))
print(cKDTree(G[::4]).query(X[::60][:,p]*s*a+c)[0].mean())
