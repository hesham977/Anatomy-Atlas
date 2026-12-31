import numpy as np,time;from ao import *;from se1b import surf
p,t=surf('ser/cerebmap20/surf/rh.pial');w,_=surf('ser/cerebmap20/surf/rh.white');k=.38*1.01;V=(.62*p+.38*w)*k;del p,w
fn=np.cross(V[t[:,1]]-V[t[:,0]],V[t[:,2]]-V[t[:,0]]);n=np.zeros_like(V)
for i in range(3):
    for d in range(3): n[:,d]+=np.bincount(t[:,i],fn[:,d],len(V)).astype('f4')
n/=np.linalg.norm(n,axis=1)[:,None]+1e-9;T=time.time()
A=bake(V,t,n,140,1000,bias=.22);print(time.time()-T,np.percentile(A,[5,25,50,75,95]))
np.savez('ser/s1.npz',V=V.astype('f4'),n=n.astype('f4'),A=A.astype('f4'))
