import sys; sys.path.insert(0,'/home/claude/arm'); import importlib; from prop import *; from run import ids
def carry(k,out):
    K=k.K; N=ids(K); I={v:i for i,v in enumerate(N)}; B=[I[b] for b in k.BONE if b in I]; Z=sorted(K); L={}; 
    off=lambda z: tuple(np.array([np.interp(z,Z,[k.O[q][j] for q in Z]) for j in (0,1)]))
    A={z:crop(z,off(z),k.WH) for z in range(Z[0],Z[-1]+1)}; bad=[z for z in A if A[z].mean()<8]
    for z in bad: A[z]=A[min((q for q in A if q not in bad),key=lambda q:abs(q-z))]
    for z in Z: L[z]=smooth(key(z,K[z],k.O[z],k.WH,I,B)[1])
    for a,b in zip(Z,Z[1:]):
        F={a:L[a]}; R={b:L[b]}
        for z in range(a+1,b): F[z]=step(F[z-1],A[z-1],A[z])
        for z in range(b-1,a,-1): R[z]=step(R[z+1],A[z+1],A[z])
        for z in range(a+1,b):
            t=(z-a)/(b-a); f,r=F[z],R[z]; s=[]; vs=np.union1d(np.unique(f),np.unique(r)); 
            D=lambda m: cv2.distanceTransform(m.astype(np.uint8),2,3)-cv2.distanceTransform(1-m.astype(np.uint8),2,3)
            for v in vs: 
                p=[D(q==v) if (q==v).any() else None for q in (f,r)]; far=np.full(f.shape,-12.,np.float32); s.append((1-t)*np.clip(p[0] if p[0] is not None else far,-12,12)+t*np.clip(p[1] if p[1] is not None else far,-12,12))
            s=np.stack(s); o=np.sort(s,0); w=vs[s.argmax(0)]; sure=(o[-1]-o[-2])>4; mk=np.where(sure,w,0).astype(np.uint16)
            for v in vs[1:]:
                if (w==v).sum()>40 and not (mk==v).any(): mk[E_((w==v).astype(np.uint8),1)>0]=v
            L[z]=smooth(snap(A[z],mk,B))
    EXT=getattr(k,'EXT',0); z=Z[-1]      # a little beyond the last key, as long as the picture still agrees
    for q in range(z+1,z+EXT+1):
        A[q]=crop(q,off(q) if q<=z else k.O[z],k.WH); L[q]=smooth(snap(A[q],np.where(sum((E_((step(L[q-1],A[q-1],A[q])==v).astype(np.uint8),2)>0)*1 for v in np.unique(L[q-1])[1:])>0,step(L[q-1],A[q-1],A[q]),0).astype(np.uint16),B))
    z=z+EXT
    np.savez_compressed(out,L=np.stack([L[z] for z in range(Z[0],z+1)]),z0=Z[0],o=np.array([off(z) for z in range(Z[0],z+1)]),n=N); return A,L,N,off
if __name__=='__main__':
    k=importlib.import_module(sys.argv[1]); setup(sys.argv[1][5]); A,L,N,off=carry(k,f'/home/claude/arm/{sys.argv[1]}.npz'); r=[]
    for z in map(int,sys.argv[2:]): e=show(A[z],L[z],N,None,2 if k.WH[0]<200 else 1.6); cv2.putText(e,str(z),(6,22),0,.7,(0,255,255),2); r.append(e)
    c=4 if k.WH[0]<200 else 2
    while len(r)%c: r.append(r[0]*0)
    cv2.imwrite('/tmp/v.jpg',np.vstack([np.hstack(r[i:i+c]) for i in range(0,len(r),c)]),[1,86])
