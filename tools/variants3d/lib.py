import sys,re,numpy as np
sys.path.insert(0,'/home/claude/ana'); from geo import Body
from scipy.spatial import cKDTree
from scipy.interpolate import PchipInterpolator,CubicSpline
B=Body('data'); PT=B.m['parts']
def ids(r,s=None): return [p['id'] for p in PT if re.search(r,p['n'],re.I) and (not s or re.search(s,p['s']))]
def weld(v,f):
    k,i,j=np.unique(np.round(v,4),axis=0,return_index=True,return_inverse=True); f=j.ravel()[f]; f=f[(f[:,0]!=f[:,1])&(f[:,1]!=f[:,2])&(f[:,0]!=f[:,2])]; return v[i],f
def nrm(v,f):
    n=np.zeros_like(v); c=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]])
    for k in range(3): np.add.at(n,f[:,k],c)
    return n/np.maximum(np.linalg.norm(n,axis=1),1e-12)[:,None]
_c={}
def M(i):
    if i not in _c: v,f=weld(*B.mesh(i)); _c[i]=(v,f)
    return _c[i]
class Obs:                                             # signed distance to a dense cloud of surface points
    def __init__(s,L):
        P=[];N=[];s.w=[]
        for i in L:
            v,f=M(i) if isinstance(i,str) else i[1:]; n=nrm(v,f); a=v[f]; fn=np.cross(a[:,1]-a[:,0],a[:,2]-a[:,0]); ar=np.linalg.norm(fn,axis=1); fn=fn/np.maximum(ar,1e-12)[:,None]
            vol=np.einsum('ij,ij->i',a[:,0],np.cross(a[:,1],a[:,2])).sum(); sg=1 if vol>0 else -1
            e=np.linalg.norm(a-a[:,[1,2,0]],axis=2).max(1); Q=[];R=[]
            for d,m in((1,e<.3),(3,(e>=.3)&(e<.9)),(7,e>=.9)):
                A=a[m]; F=fn[m]
                for x in range(d+1):
                    for y in range(d+1-x):
                        b=np.array([x,y,d-x-y],float)/d*.96+.0133; Q.append(np.einsum('j,ijk->ik',b,A)); R.append(F)
            Q=np.vstack(Q); P.append(Q); N.append(np.vstack(R)*sg); s.w+= [i if isinstance(i,str) else i[0]]*len(Q)
        s.P=np.vstack(P); s.N=np.vstack(N); s.T=cKDTree(s.P); s.w=np.array(s.w)
    def sd(s,q,k=6):
        d,j=s.T.query(q,k=k); e=q[:,None]-s.P[j]; g=np.sign(np.einsum('ijk,ijk->i',e,s.N[j])); o=j[:,0]; dv=e[:,0]/np.maximum(d[:,:1],1e-9); return d[:,0]*np.where(g==0,1,g),dv*np.where(g==0,1,g)[:,None],s.w[o]
def path(P,n=60,r=None):
    P=np.array(P,float); t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1)**.7)]; u=CubicSpline(t,P)(np.linspace(0,t[-1],n*4)); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(u,axis=0),axis=1))]; s=np.linspace(0,d[-1],n); C=np.c_[[np.interp(s,d,u[:,k]) for k in range(3)]].T
    if r is None: return C
    r=np.atleast_1d(r); q=np.linspace(0,1,len(r)) if len(r)>1 else None; R=PchipInterpolator(q,r)(np.linspace(0,1,n)) if q is not None else np.full(n,r[0]); return C,R
def relax(C,R,O,gap=.04,it=150,ends=3,sm=.25,flat=None):
    C=C.copy(); n=len(C); w=np.clip(np.minimum(np.arange(n),np.arange(n)[::-1])/ends,0,1); w[w<1]=w[w<1]**2*.0+0; Z=C.copy()
    for k in range(it):
        d,g,_=O.sd(C); p=np.maximum(R+gap-d,0); C=C+(p*w)[:,None]*g*.6
        L=np.zeros_like(C); L[1:-1]=(C[:-2]+C[2:])/2-C[1:-1]; C=C+sm*L*w[:,None]*(1 if k<it-15 else .3)
    return C
def tube(C,R,seg=20,ab=None,cap=True):                    # ab: (scale along a fixed direction, direction)
    C=np.asarray(C,float); n=len(C); R=np.broadcast_to(R,n).astype(float)
    if cap:                                                # round ends
        t0=C[0]-C[1]; t0/=np.linalg.norm(t0); t1=C[-1]-C[-2]; t1/=np.linalg.norm(t1); a=np.linspace(0,np.pi/2,6)[1:]
        C=np.vstack([[C[0]+t0*R[0]*np.sin(x) for x in a[::-1]],C,[C[-1]+t1*R[-1]*np.sin(x) for x in a]]); R=np.r_[R[0]*np.maximum(np.cos(a[::-1]),1e-3),R,R[-1]*np.maximum(np.cos(a),1e-3)]; n=len(C)
    T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; u=np.cross(T[0],[0,0,1.]); u=u if np.linalg.norm(u)>.2 else np.cross(T[0],[1.,0,0]); V=[]; th=np.linspace(0,2*np.pi,seg,endpoint=False)
    for i in range(n):
        u=u-T[i]*(u@T[i]); u/=np.linalg.norm(u); w=np.cross(T[i],u); r=np.outer(np.cos(th),u)+np.outer(np.sin(th),w)
        if ab is not None: d=np.array(ab[1],float); d=d-T[i]*(d@T[i]); d/=max(np.linalg.norm(d),1e-6); r=r+np.outer(r@d,d)*(ab[0]-1)
        V.append(C[i]+r*R[i])
    i=np.arange(n-1)[:,None]*seg; j=np.arange(seg); k=(j+1)%seg; a=(i+j).ravel(); b=(i+k).ravel(); f=np.vstack([np.c_[a,b,a+seg],np.c_[b,b+seg,a+seg]]); v=np.vstack(V); v=np.vstack([v,C[0],C[-1]]); m=len(v)
    f=np.vstack([f,np.c_[k,j,np.full(seg,m-2)],np.c_[(n-1)*seg+j,(n-1)*seg+k,np.full(seg,m-1)]]); vol=np.einsum('ij,ij->i',v[f[:,0]],np.cross(v[f[:,1]],v[f[:,2]])).sum(); return v,(f if vol>0 else f[:,::-1])
def cut(i,keep):                                         # the part of an existing mesh where keep(v) > 0
    v,f=M(i) if isinstance(i,str) else i; k=keep(v)>0; g=f[k[f].all(1)]; u,j=np.unique(g,return_inverse=True); return v[u],j.reshape(-1,3)
def join(*L):
    V=[];F=[];n=0
    for v,f in L: V.append(v);F.append(f+n);n+=len(v)
    return np.vstack(V),np.vstack(F)
def rep(name,v,O,r=None):
    d,_,w=O.sd(v); b=d<-.02
    if b.any():
        import collections; print('  !',name,'%.2f'%d.min(),{(B.P[k]['n'] if k in B.P else k):(int(c),round(float(d[w==k].min()),2),np.round(v[(w==k)][d[w==k].argmin()],1).tolist()) for k,c in collections.Counter(w[b]).items()})
    else: print('  ok',name,'min %.2f'%d.min(),w[d.argmin()])

def smo(C,s):                                            # smooth centre line, ends fixed
    from scipy.ndimage import gaussian_filter1d
    return C[0]+0*C+(lambda L:gaussian_filter1d(np.vstack([2*C[0]-C[1:40][::-1],C,2*C[-1]-C[-40:-1][::-1]]),s,axis=0)[39:39+len(C)]-C[0])(0)
