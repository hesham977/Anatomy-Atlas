# small library of implicit solids (millimetres, body axes: x left +, y up, z front) -> meshes
import numpy as np,sys
from scipy.spatial import cKDTree
from skimage import measure
import trimesh
def curve(P,n=60):
    P=np.asarray(P,float)
    if len(P)==2: t=np.linspace(0,1,n)[:,None]; return P[0]*(1-t)+P[1]*t
    Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); out=[]; m=len(P)-1
    for u in np.linspace(0,m-1e-9,n*4):
        i=int(u); f=u-i; a,b,c,d=Q[i:i+4]; out.append(.5*((2*b)+(-a+c)*f+(2*a-5*b+4*c-d)*f*f+(-a+3*b-3*c+d)*f**3))
    out=np.array(out); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(out,axis=0),axis=1))]; s=np.linspace(0,L[-1],n); return np.stack([np.interp(s,L,out[:,i]) for i in range(out.shape[1])],1)
def along(P,vals,n=60):     # radius given at the control points -> samples of curve(P,n)
    P=np.asarray(P,float); C=curve(P,n); V=np.asarray(vals,float)
    if V.ndim==0 or len(V)==1: return np.full(n,float(V))
    if len(V)!=len(P): return np.interp(np.linspace(0,1,n),np.linspace(0,1,len(V)),V)
    L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]; k=[np.linalg.norm(C-p,axis=1).argmin() for p in P]; k=np.maximum.accumulate(k); return np.interp(np.arange(n),k,V)
class S:                    # solid: function of an (n,3) array, bounding box
    def __init__(s,f,lo,hi): s.f=f; s.lo=np.array(lo,float); s.hi=np.array(hi,float)
    def __call__(s,p): return s.f(p)
    def __or__(a,b): return S(lambda p:np.minimum(a(p),b(p)),np.minimum(a.lo,b.lo),np.maximum(a.hi,b.hi))
    def __and__(a,b): return S(lambda p:np.maximum(a(p),b(p)),np.maximum(a.lo,b.lo),np.minimum(a.hi,b.hi))
    def __sub__(a,b): return S(lambda p:np.maximum(a(p),-b(p)),a.lo,a.hi)
    def grow(a,d): return S(lambda p:a(p)-d,a.lo-d,a.hi+d)
    def shell(a,t): return a-a.grow(-t)
    def out(a,t): return a.grow(t)-a
    def mir(a): return S(lambda p:a(p*[-1,1,1]),[-a.hi[0],a.lo[1],a.lo[2]],[-a.lo[0],a.hi[1],a.hi[2]])
    def move(a,d): d=np.array(d,float); return S(lambda p:a(p-d),a.lo+d,a.hi+d)
BIG=1e4
def half(n,d): n=np.array(n,float); d=d/np.linalg.norm(n); n=n/np.linalg.norm(n); return S(lambda p:p@n-d,[-BIG]*3,[BIG]*3)        # keeps p.n < d
def smin(a,b,k): return S(lambda p:(lambda x,y:np.minimum(x,y)-np.maximum(k-np.abs(x-y),0)**2/(4*k))(a(p),b(p)),np.minimum(a.lo,b.lo)-k*.3,np.maximum(a.hi,b.hi)+k*.3)
def ell(c,r,R=None):         # ellipsoid, R = rows of local axes
    c=np.array(c,float); r=np.array(r,float); R=np.eye(3) if R is None else np.array(R,float); e=np.abs(R.T*r).max(1)*1.0; e=np.sqrt(((R.T*r)**2).sum(1))
    def f(p):
        q=(p-c)@R.T; k0=np.linalg.norm(q/r,axis=1); k1=np.linalg.norm(q/r**2,axis=1); return k0*(k0-1)/np.maximum(k1,1e-6)
    return S(f,c-e,c+e)
def tube(P,r,n=80,flat=None,up=None):   # round tube with changing radius; flat=(k,axis): thinner along an axis by the factor k
    C=curve(P,n); r=along(P,r,n) if not np.isscalar(r) else np.full(n,float(r)); D=C.copy()
    if flat: k,ax=flat; ax=np.array(ax,float); ax/=np.linalg.norm(ax); st=lambda p:p+np.outer(p@ax,ax)*(1/k-1)
    else: st=lambda p:p
    C2=st(C); m=max(1,int(np.ceil(np.linalg.norm(np.diff(C2,axis=0),axis=1).max()/.35))); t=np.linspace(0,n-1,(n-1)*m+1); F=np.stack([np.interp(t,np.arange(n),C2[:,i]) for i in range(3)],1); fr=np.interp(t,np.arange(n),r); T=cKDTree(F)
    vary=np.ptp(fr)>1e-6
    def f(p):
        q=st(p); d,i=T.query(q)
        if not vary: return (d-fr[i])*(flat[0]**.5 if flat else 1)
        dd,ii=T.query(q,k=[1,8,24]); return (dd-fr[np.minimum(ii,len(fr)-1)]).min(1)*(flat[0]**.5 if flat else 1)
    e=r.max(); return S(f,C.min(0)-e,C.max(0)+e)
def loft(P,A,B,side,n=120):  # flattened tube: half width A along 'side', half thickness B across it; rounded ends
    C=curve(P,n); a=along(P,A,n); b=along(P,B,n); T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; side=np.array(side,float); U=side-T*(T@side)[:,None]; U/=np.linalg.norm(U,axis=1)[:,None]; N=np.cross(T,U); K=cKDTree(C); L=np.linalg.norm(np.diff(C,axis=0),axis=1).sum()
    def f(p):
        # nearest station by projection
        d,i=K.query(p,k=6); q=p[:,None]-C[i]; h=np.abs((q*T[i]).sum(2)); j=h.argmin(1); r=np.arange(len(p)); i=i[r,j]; q=q[r,j]; x=(q*U[i]).sum(1); y=(q*N[i]).sum(1); z=(q*T[i]).sum(1); aa=np.maximum(a[i],.05); bb=np.maximum(b[i],.05)
        e=np.where((i==0)|(i==n-1),z,0); m=np.minimum(aa,bb); k=np.sqrt((x/aa)**2+(y/bb)**2+(e/m)**2); g=np.sqrt((x/aa**2)**2+(y/bb**2)**2+(e/m**2)**2); return k*(k-1)/np.maximum(g,1e-6)
    e=max(a.max(),b.max()); return S(f,C.min(0)-e,C.max(0)+e)
def slab(poly,x0,x1,ax=0,sm=0):   # polygon in the other two axes, extruded along ax
    import cv2
    P=np.asarray(poly,float); 
    if sm: P=curve(np.vstack([P,P[:1]]),sm)
    o=[i for i in range(3) if i!=ax]; lo2=P.min(0)-8; hi2=P.max(0)+8; k=4; W,H=((hi2-lo2)*k).astype(int)+2; im=np.zeros((H,W),np.uint8); cv2.fillPoly(im,[np.round((P-lo2)*k).astype(np.int32)],255)
    D=(cv2.distanceTransform(255-im,cv2.DIST_L2,5)-cv2.distanceTransform(im,cv2.DIST_L2,5))/k; D=cv2.GaussianBlur(D,(0,0),1.2)
    from scipy.ndimage import map_coordinates
    def f(p): q=(p[:,o]-lo2)*k; d=map_coordinates(D,[q[:,1],q[:,0]],order=1,mode='nearest'); return np.maximum(d,np.maximum(x0-p[:,ax],p[:,ax]-x1))
    lo=np.zeros(3);hi=np.zeros(3); lo[ax]=x0;hi[ax]=x1; lo[o]=P.min(0);hi[o]=P.max(0); return S(f,lo,hi)
def union(*L):
    r=L[0]
    for q in L[1:]: r=r|q
    return r
def solid(s,h=.6,faces=6000,box=None,keep=True):  # marching cubes
    lo=s.lo-2*h; hi=s.hi+2*h
    if box: lo=np.maximum(lo,np.array(box[0])-h*1.5); hi=np.minimum(hi,np.array(box[1])+h*1.5)
    n=np.maximum(np.ceil((hi-lo)/h).astype(int)+1,3); ax=[lo[i]+np.arange(n[i])*h for i in range(3)]
    # coarse pass: only blocks near the surface are evaluated finely
    B=6; nb=[int(np.ceil(m/B)) for m in n]; g=np.full([b*B for b in nb],50.,np.float32); cx=[lo[i]+(np.arange(nb[i])*B+(B-1)/2)*h for i in range(3)]
    G=np.stack(np.meshgrid(*cx,indexing='ij'),-1).reshape(-1,3); v=np.concatenate([s(G[i:i+200000]) for i in range(0,len(G),200000)]).reshape(nb); R=B*h*1.75
    g=np.repeat(np.repeat(np.repeat(np.clip(v,-50,50).astype(np.float32),B,0),B,1),B,2); near=np.argwhere(np.abs(v)<R); off=np.stack(np.meshgrid(*[np.arange(B)]*3,indexing='ij'),-1).reshape(-1,3)
    for i in range(0,len(near),1500):
        b=near[i:i+1500]; I=(b[:,None]*B+off[None]).reshape(-1,3); g[tuple(I.T)]=s(lo+I*h)
    if g.min()>=0:
        import traceback; print('EMPTY',''.join(traceback.format_stack()[-3:-1])[-260:]); return np.zeros((3,3)),np.array([[0,1,2]])
    V,F,_,_=measure.marching_cubes(np.pad(g,1,constant_values=50.),0.0); V=(V-1)*h+lo
    t=trimesh.Trimesh(V,F[:,::-1],process=True)
    if t.volume<0: t.invert()
    if len(t.faces)>faces:
        import fast_simplification as fs
        a,b=fs.simplify(np.asarray(t.vertices,np.float32),np.asarray(t.faces),target_count=faces); t=trimesh.Trimesh(a,b,process=True)
    return np.asarray(t.vertices,float),np.asarray(t.faces)
def pipe(P,r,n=60,k=8):     # light tube mesh for vessels, ducts and coils
    C=curve(P,n) if n else np.asarray(P,float); n=len(C); r=along(P,r,n) if not np.isscalar(r) else np.full(n,float(r)); T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-9; u=np.cross(T[0],[.3,.5,.81]); u/=np.linalg.norm(u); V=[];F=[]; th=np.linspace(0,2*np.pi,k,endpoint=False)
    for i in range(n): u=u-T[i]*(u@T[i]); u/=np.linalg.norm(u); w=np.cross(T[i],u); V.append(C[i]+r[i]*(np.cos(th)[:,None]*u+np.sin(th)[:,None]*w))
    V=np.vstack(V)
    for i in range(n-1):
        for j in range(k): a=i*k+j;b=i*k+(j+1)%k; F+=[[a,b,b+k],[a,b+k,a+k]]
    c=len(V); V=np.vstack([V,C[0]-T[0]*r[0]*.5,C[-1]+T[-1]*r[-1]*.5])
    for j in range(k): F+=[[c,(j+1)%k,j],[c+1,(n-1)*k+j,(n-1)*k+(j+1)%k]]
    return V,np.array(F)
def join(L):
    o=0;V=[];F=[]
    for v,f in L: V.append(v);F.append(f+o);o+=len(v)
    return np.vstack(V),np.vstack(F)
def sheet(A,B,nu=40,nv=10,th=.8,bulge=None):  # thin double-sided membrane between two curves
    a=curve(A,nu); b=curve(B,nu); t=np.linspace(0,1,nv)[:,None,None]; G=a[None]*(1-t)+b[None]*t
    if bulge is not None: G=G+np.sin(np.pi*t)*np.asarray(bulge)
    du=np.gradient(G,axis=1);dv=np.gradient(G,axis=0); N=np.cross(du,dv); N/=np.linalg.norm(N,axis=2)[:,:,None]+1e-9; V=np.vstack([(G+N*th/2).reshape(-1,3),(G-N*th/2).reshape(-1,3)]); m=nu*nv; F=[]
    for i in range(nv-1):
        for j in range(nu-1): p=i*nu+j; F+=[[p,p+1,p+nu+1],[p,p+nu+1,p+nu],[m+p,m+p+nu+1,m+p+1],[m+p,m+p+nu,m+p+nu+1]]
    e=[(j,j+1) for j in range(nu-1)]+[((i+1)*nu-1,(i+2)*nu-1) for i in range(nv-1)]+[((nv-1)*nu+j+1,(nv-1)*nu+j) for j in range(nu-1)][::-1]+[((i+1)*nu,i*nu) for i in range(nv-1)][::-1]
    for p,q in e: F+=[[p,m+q,q],[p,m+p,m+q]]
    return V,np.array(F)
