from base import *
from scipy.interpolate import CubicSpline
def spl(p,n):
    p=np.array(p,float); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p[:,:3],axis=0),axis=1))]; u=np.linspace(0,s[-1],n); return CubicSpline(s,p)(u) if len(p)>2 else np.stack([np.interp(u,s,p[:,i]) for i in range(p.shape[1])],1)
def band(pts,wdir=(1,0,0),n=36,m=44,ridge=.1,k=None):
    """flat ligament along pts [x,y,z,width,thickness]; wdir: direction of the width; fine ridges run along it"""
    q=spl(pts,n); T=np.gradient(q[:,:3],axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True); W=np.array(wdir,float); W=np.broadcast_to(W,(n,3)); W=W-T*(W*T).sum(1,keepdims=True); W=W/np.linalg.norm(W,axis=1,keepdims=True); N=np.cross(T,W); a=np.linspace(0,2*np.pi,m,endpoint=False); ca,sa=np.cos(a),np.sin(a); e=.42; X=np.sign(ca)*np.abs(ca)**e; Y=np.sign(sa)*np.abs(sa)**e
    k=k or 9; R=1+ridge*np.sin(X*np.pi*k)*4*np.minimum(1,np.abs(sa)*2); V=(q[:,None,:3]+W[:,None]*(X[None,:,None]*q[:,3,None,None]/2)+N[:,None]*((Y*R)[None,:,None]*q[:,4,None,None]/2)).reshape(-1,3); F=[]
    for i in range(n-1):
        for j in range(m): A,B=i*m+j,i*m+(j+1)%m; F+=[(A,B,A+m),(B,B+m,A+m)]
    c0=len(V); V=np.vstack([V,q[0,:3],q[-1,:3]])
    for j in range(m): F+=[(c0,(j+1)%m,j),(c0+1,(n-1)*m+j,(n-1)*m+(j+1)%m)]
    z=trimesh.Trimesh(V,np.array(F),process=False); z.volume<0 and z.invert(); return z
def sheet2(lo,hi,th=1.,n=70,m=16,bulge=(0,0,0)):
    """membrane between two border lines"""
    A,B=spl(lo,n),spl(hi,n); t=np.linspace(0,1,m)[:,None,None]; P=A[None]*(1-t)+B[None]*t+np.array(bulge)*(4*t*(1-t)); du=np.gradient(P,axis=1); dv=np.gradient(P,axis=0); N=np.cross(du,dv); N/=np.linalg.norm(N,axis=2,keepdims=True)+1e-9; h=th/2*(1+.18*np.sin(np.arange(n)*1.25))[None,:,None]; V=np.vstack([(P+N*h).reshape(-1,3),(P-N*h).reshape(-1,3)]); F=[]; o=n*m
    I=lambda i,j:i*n+j
    for i in range(m-1):
        for j in range(n-1): a,b,c,d=I(i,j),I(i,j+1),I(i+1,j),I(i+1,j+1); F+=[(a,b,c),(b,d,c),(a+o,c+o,b+o),(b+o,c+o,d+o)]
    ed=[I(0,j) for j in range(n)]+[I(i,n-1) for i in range(1,m)]+[I(m-1,j) for j in range(n-2,-1,-1)]+[I(i,0) for i in range(m-2,0,-1)]
    for a,b in zip(ed,ed[1:]+ed[:1]): F+=[(a,a+o,b),(b,a+o,b+o)]
    z=trimesh.Trimesh(V,np.array(F),process=False); z.fix_normals(); z.volume<0 and z.invert(); return z
def patch(A,B,gap,box=None,face=-.3):
    """the surfaces of A and B that look at each other across a joint"""
    o=[]
    for P,Q in((A,B),(B,A)):
        d,i=cKDTree(Q.triangles_center).query(P.triangles_center); f=np.einsum('ij,ij->i',P.face_normals,Q.face_normals[i])<face; k=(d<gap)&f
        if box is not None: c=P.triangles_center; k&=((c>box[0])&(c<box[1])).all(1)
        o.append(k)
    return o
def capsule(pts,r,h=.45,tris=9000,cut=None):
    """soft sleeve round a set of points"""
    lo,hi=pts.min(0)-r-2*h,pts.max(0)+r+2*h; g=sdf.Grid(lo,hi,h); X=np.stack(np.meshgrid(*[lo[i]+np.arange(g.n[i])*h for i in range(3)],indexing='ij'),-1); d=cKDTree(pts).query(X.reshape(-1,3))[0].reshape(g.n)-r
    from scipy.ndimage import gaussian_filter
    z=g.mesh(gaussian_filter(d,1.8),tris); return max(z.split(only_watertight=False),key=lambda c:len(c.faces))
