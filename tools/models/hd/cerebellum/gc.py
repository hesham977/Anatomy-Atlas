import numpy as np, maxflow, scipy.ndimage as nd, time
z=np.load('vol.npz'); a=z['a'].astype('f4'); h=float(z['h']); lo=z['lo']; O=np.load('lab0.npz')['O']; print(a.shape,a.min(),a.max(),a.mean(),O.shape)
G={1:1,2:1,3:2,4:2,5:3,7:3,6:3,8:4,10:4,9:4,11:5,13:5,12:5,14:6,16:6,15:6,17:7,19:7,18:7,20:8,22:8,21:8,23:9,25:9,24:9,26:10,28:10,27:10}
o=np.zeros_like(O); 
for k,v in G.items(): o[O==k]=v
# full resolution: thin gaps must not be lost, so take the minimum of tissue in 2x2x2
s=[n//2*2 for n in a.shape]; b=a[:s[0],:s[1],:s[2]]; b=b.reshape(s[0]//2,2,s[1]//2,2,s[2]//2,2); mn=b.min((1,3,5)); me=b.mean((1,3,5)); o=o[:mn.shape[0],:mn.shape[1],:mn.shape[2]]
T=me>.35; print('tissue',T.sum())
D=np.zeros((11,)+T.shape,'f2')
for l in range(1,11): D[l]=np.minimum(nd.distance_transform_edt(o!=l)*2*h,14)
D[:,~T]=0
w=np.where(T,.05+me**2*np.where(mn<.5,.3,1),0).astype('f4')
def pair(ax):
    sl=[slice(None)]*3; s2=[slice(None)]*3; sl[ax]=slice(0,-1); s2[ax]=slice(1,None); r=np.zeros_like(w); r[tuple(sl)]=np.minimum(w[tuple(sl)],w[tuple(s2)]); return r
W=[pair(i) for i in range(3)]; lam=.55; un=lambda l: (D[l].astype('f4')/3.0)**1.5*.055
L=np.argmin(D[1:],0)+1; L[~T]=0
def energy(L): return sum(un(l)[(L==l)].sum() for l in range(1,11))+lam*sum((W[i][tuple(slice(0,-1) if j==i else slice(None) for j in range(3))]*(np.diff(L,axis=i)!=0)).sum() for i in range(3))
print(energy(L)); SX=[np.zeros((3,3,3)) for _ in range(3)]
for i in range(3): SX[i][tuple(2 if j==i else 1 for j in range(3))]=1
for it in range(2):
    for l in range(1,11):       # swap moves between neighbours in the order of the lobules, two at a time
        for m in ([l+1] if l<10 else [])+([l+2] if l<9 else [])+([1] if l==10 else []):
            M=(L==l)|(L==m)
            if not (L==l).any() or not (L==m).any(): continue
            bx=np.argwhere(M); q=tuple(slice(max(0,p-1),r+2) for p,r in zip(bx.min(0),bx.max(0))); Mq=M[q]; g=maxflow.Graph[float](); n=g.add_grid_nodes(Mq.shape)
            for i in range(3):
                e=lam*W[i][q]*Mq*np.roll(np.pad(Mq,[(0,1) if j==i else (0,0) for j in range(3)]),-1,axis=i)[tuple(slice(0,-1) if j==i else slice(None) for j in range(3))]; g.add_grid_edges(n,e,structure=SX[i],symmetric=True)
            g.add_grid_tedges(n,np.where(Mq,un(m)[q],0),np.where(Mq,un(l)[q],0)); g.maxflow(); S=g.get_grid_segments(n); Lq=L[q]; Lq[Mq]=np.where(S[Mq],m,l)
    print(it,energy(L),time.process_time(),np.bincount(L.ravel()),flush=True)
ix=nd.distance_transform_edt(L==0,return_distances=False,return_indices=True); np.savez_compressed('lab2.npz',W=L[tuple(ix)].astype('u1'))
