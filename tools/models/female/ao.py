import numpy as np
from numba import njit,prange
@njit(cache=True)
def raster(P,F,W,H):
    Z=np.full((H,W),-1e9,np.float32)
    for k in range(len(F)):
        a,b,c=F[k,0],F[k,1],F[k,2];x0,y0,z0=P[a,0],P[a,1],P[a,2];x1,y1,z1=P[b,0],P[b,1],P[b,2];x2,y2,z2=P[c,0],P[c,1],P[c,2]
        d=(x1-x0)*(y2-y0)-(x2-x0)*(y1-y0)
        X0=max(0,int(np.ceil(min(x0,x1,x2)-.5)));X1=min(W-1,int(np.floor(max(x0,x1,x2)+.5)));Y0=max(0,int(np.ceil(min(y0,y1,y2)-.5)));Y1=min(H-1,int(np.floor(max(y0,y1,y2)+.5)))
        if abs(d)<1e-9: continue
        for y in range(Y0,Y1+1):
            for x in range(X0,X1+1):
                u=((x-x0)*(y2-y0)-(x2-x0)*(y-y0))/d;v=((x1-x0)*(y-y0)-(x-x0)*(y1-y0))/d
                if u>=-.02 and v>=-.02 and u+v<=1.02:
                    z=z0+u*(z1-z0)+v*(z2-z0)
                    if z>Z[y,x]: Z[y,x]=z
    return Z
@njit(cache=True)
def vis(P,Z,n,bias,A,Wt,far):
    H,W=Z.shape
    for i in range(len(P)):
        if n[i]<=0: continue
        x=P[i,0];y=P[i,1];X=int(x+.5);Y=int(y+.5);Wt[i]+=n[i]
        if X<0 or Y<0 or X>=W or Y>=H: A[i]+=n[i];continue
        dz=Z[Y,X]-P[i,2]
        if dz<bias: A[i]+=n[i]
        elif far>0 and dz>far: A[i]+=n[i]*.8
def dirs(n):
    i=np.arange(n)+.5;ph=np.arccos(1-2*i/n);th=np.pi*(1+5**.5)*i;return np.c_[np.cos(th)*np.sin(ph),np.sin(th)*np.sin(ph),np.cos(ph)]
def bake(V,F,N,n=160,res=900,bias=None,far=0,off=0,occF=None,occV=None):
    V=np.asarray(V,'f8');F=np.asarray(F,'i8');N=np.asarray(N,'f8');A=np.zeros(len(V));Wt=np.zeros(len(V));R=np.ptp(V,0).max();h=R*1.05/res;bias=bias or 1.6*h
    OV=V if occV is None else occV;OF=F if occF is None else occF
    for d in dirs(n):
        a=np.array([0,0,1.]) if abs(d[2])<.9 else np.array([1.,0,0]);r=np.cross(a,d);r/=np.linalg.norm(r);u=np.cross(d,r);B=np.c_[r,u,d]
        Q=OV@B;lo=Q[:,:2].min(0);Q=np.c_[(Q[:,:2]-lo)/h+1,Q[:,2]].astype('f4');wh=np.ceil(Q[:,:2].max(0)).astype(int)+2;Z=raster(Q,OF,wh[0],wh[1])
        P=(V+N*off)@B;P=np.c_[(P[:,:2]-lo)/h+1,P[:,2]].astype('f4');vis(P,Z,(N@d).astype('f4'),bias,A,Wt,far)
    return A/np.maximum(Wt,1e-6)
