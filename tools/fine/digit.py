"""Fibrous pulleys, digital synovial sheaths and extensor expansions of the fingers and toes, drawn on the tendons and bones of the model (right side, male, mm).
A cross-section is taken every 0.6 mm along the digit; the band is the outline that wraps the flexor tendons between the two plantar (palmar) margins of the bone."""
import sys,re,pickle,numpy as np,trimesh
sys.path.insert(0,'/home/claude/lm'); from lm import X,raw
from scipy.ndimage import gaussian_filter1d as gf
from scipy.spatial import ConvexHull,cKDTree
import os; os.chdir('/home/claude/fine'); M={x['n']:x for x in X}
def G(*n):
    L=[trimesh.Trimesh(*raw(x),process=True) for x in X if x['n'] in n and x['s'] in('skeletal','muscular','muscular_z')]; assert L,n; return trimesh.util.concatenate(L)
OR=['first','second','third','fourth','fifth']; TOE=['big toe','second toe','third toe','fourth toe','little toe']; FIN=['thumb','index finger','middle finger','ring finger','little finger']
norm=lambda v:v/np.linalg.norm(v,axis=-1,keepdims=True)
_g={}
def muscle(n):
    if n not in _g: _g[n]=G('Right '+n)
    return _g[n]
def pc(b): v=b.vertices; w,u=np.linalg.eigh(np.cov((v-v.mean(0)).T)); return u[:,2]
class Digit:
    def __init__(s,foot,k):
        N=TOE if foot else FIN; s.foot=foot;s.k=k;s.name=N[k]
        s.B=[G(f'Right {OR[k]} {"metatarsal" if foot else "metacarpal"} bone'),G(f'Proximal phalanx of right {N[k]}')]+([G(f'Middle phalanx of right {N[k]}')] if k else [])+[G(f'Distal phalanx of right {N[k]}')]
        if foot: F=['flexor hallucis longus'] if k==0 else ['flexor digitorum longus','flexor digitorum brevis']; E=['extensor hallucis longus'] if k==0 else ['extensor digitorum longus','extensor digitorum brevis']
        else: F=['flexor pollicis longus'] if k==0 else ['flexor digitorum profundus','flexor digitorum superficialis']; E=['extensor pollicis longus'] if k==0 else ['extensor digitorum']+(['extensor indicis'] if k==1 else ['extensor digiti minimi'] if k==4 else [])
        s.S=s.B+([trimesh.Trimesh(*raw(x),process=True) for x in X if x['id'] in ('FJ3372','FJ3376')] if foot and k==0 else [])
        s.F=[muscle(n) for n in F]; s.E=[muscle(n) for n in E]
        # axis: base and head of every bone
        P=[];s.J=[]                                       # J: arc-length of the joints
        dirs=s.B[-1].vertices.mean(0)-s.B[0].vertices.mean(0)
        for b in s.B:
            u=pc(b); u=u*np.sign(u@dirs); v=b.vertices; t=v@u; lo,hi=np.quantile(t,[.02,.98]); L=hi-lo; P.append([v[t<lo+.12*L].mean(0),v[t>hi-.12*L].mean(0)]); dirs=u
        s.P=P; W=[P[0][0]*.3+P[0][1]*.7]; 
        for i in range(len(P)): W+= [P[i][1]] if i==0 else [P[i][0],P[i][1]]
        W=np.array(W); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(W,axis=0),axis=1))]; n=int(d[-1]/.6)+1; q=np.linspace(0,d[-1],n); C=np.c_[[np.interp(q,d,W[:,i]) for i in range(3)]].T
        C=np.c_[[gf(C[:,i],5,mode='nearest') for i in range(3)]].T; s.C=C; s.q=q; s.ds=q[1]; s.T=norm(np.gradient(C,axis=0)); s.d=d
        # stations: joints and bone ends
        s.mtp=(d[1]+d[2])/2; s.j=[s.mtp]+[(d[2*i+1]+d[2*i+2])/2 for i in range(1,len(P)-1)]; s.ends=[(d[2*i],d[2*i+1]) for i in range(1,len(P))]      # (base, head) of each phalanx
        # plantar direction from the tendon centres
        cen=[]
        for c,t in zip(C,s.T):
            p=s.sec(s.F,c,t,13 if foot else 14); cen.append(p.mean(0) if len(p) else [np.nan]*3)
        cen=np.array(cen); ok=~np.isnan(cen[:,0]); 
        for i in range(3): cen[:,i]=np.interp(q,q[ok],cen[ok,i])
        s.ok=ok; V=cen-C; V=V-(V*s.T).sum(1)[:,None]*s.T; V=norm(np.c_[[gf(norm(V)[:,i],12,mode='nearest') for i in range(3)]].T); V=norm(V-(V*s.T).sum(1)[:,None]*s.T); s.V=V; s.M=np.cross(s.T,V); s.cen=cen
        s.ft=[];s.bn=[];s.et=[]
        for i in range(n):
            s.ft.append(s.to2(i,s.sec(s.F,C[i],s.T[i],13,V[i]))); s.bn.append(s.to2(i,s.sec(s.S,C[i],s.T[i],14))); s.et.append(s.to2(i,s.sec(s.E,C[i],s.T[i],12,-V[i])))
    def sec(s,L,c,t,r,side=None):
        out=[]
        for m in L:
            e=trimesh.intersections.mesh_plane(m,t,c)
            if len(e)==0: continue
            p=e.reshape(-1,3); p=p[np.linalg.norm(p-c,axis=1)<r]
            if side is not None and len(p): p=p[((p-c)@side)>-1.5]
            if len(p): out.append(p)
        if not out: return np.zeros((0,3))
        p=np.vstack(out)
        if side is not None or True:                       # the neighbour's tendon is further to the side
            m=np.cross(t,np.array([0,1.,0])) if s.foot else None
            if m is not None: m=norm(m); p=p[np.abs((p-c)@m)<6.5]
        return p
    def to2(s,i,p): 
        if not len(p): return np.zeros((0,2))
        e=p-s.C[i]; q=np.c_[e@s.M[i],e@s.V[i]]; return q[np.abs(q[:,0])<(7.5 if s.k==0 else 6.2 if s.foot else 8)]
    def at(s,q): return int(np.clip(round(q/s.ds),0,len(s.C)-1))
    # ---- outlines, each a table (station, 40 points, 2)
    def ushape(s,gap):
        n=len(s.C); U=np.full((n,40,2),np.nan)
        for i in range(n):
            f=s.ft[i]; b=s.bn[i]
            if len(f)<4 or np.ptp(f,axis=0).min()<.35 or len(b)<6: continue
            h=f[ConvexHull(f,qhull_options='QJ').vertices]; a=np.linspace(0,2*np.pi,16,endpoint=False); o=(h[:,None]+gap*np.c_[np.cos(a),np.sin(a)][None]).reshape(-1,2)
            L=b[np.argmax(-b[:,0]*1.0+b[:,1]*.9)]; R=b[np.argmax(b[:,0]*1.0+b[:,1]*.9)]
            P=np.vstack([o,L,R]); k=ConvexHull(P).vertices; H=P[k]                    # counter-clockwise
            # the outline from L to R over the plantar (+v) side
            iL=np.argmin(np.linalg.norm(H-L,axis=1)); iR=np.argmin(np.linalg.norm(H-R,axis=1)); r=np.roll(np.arange(len(H)),-iR); w=H[r]; iL=int(np.argmin(np.linalg.norm(w-L,axis=1))); w=w[:iL+1]
            if np.linalg.norm(w[0]-R)>.3: w=np.vstack([R,w])
            if np.linalg.norm(w[-1]-L)>.3: w=np.vstack([w,L])
            d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(w,axis=0),axis=1))]
            if d[-1]<3: continue
            U[i]=np.c_[np.interp(np.linspace(0,d[-1],40),d,w[:,0]),np.interp(np.linspace(0,d[-1],40),d,w[:,1])]
        return s.fill(U,2.2)
    def fill(s,U,sg):
        n=len(U); ok=~np.isnan(U[:,0,0]); x=np.arange(n); O=np.empty_like(U)
        for a in range(U.shape[1]):
            for c in range(2): O[:,a,c]=gf(np.interp(x,x[ok],U[ok,a,c]),sg,mode='nearest')
        return O
    def ring(s,gap,m=24):
        """closed outline round the flexor tendons, for the synovial sheath"""
        n=len(s.C); U=np.full((n,m,2),np.nan)
        a=np.linspace(0,2*np.pi,m,endpoint=False); D=np.c_[np.cos(a),np.sin(a)]
        for i in range(n):
            f=s.ft[i]
            if len(f)<4: continue
            c=(f.min(0)+f.max(0))/2; h=(f-c); r=(h@D.T).max(0)+gap; U[i]=c+D*r[:,None]*np.clip(1,.0,1)
        return s.fill(U,2.5)
    def off(s,q):
        """angle of the extensor tendon from the dorsal midline, smoothed"""
        if not hasattr(s,'_of'):
            a=np.full(len(s.C),np.nan)
            for i,e in enumerate(s.et):
                e=e[e[:,1]<0] if len(e) else e
                if len(e)>3: a[i]=np.degrees(np.arctan2(e[:,0].mean(),-e[:,1].mean()))
            x=np.arange(len(a)); ok=~np.isnan(a); s._of=gf(np.clip(np.interp(x,x[ok],a[ok]),-35,35),6,mode='nearest')
        return float(np.interp(q/s.ds,np.arange(len(s._of)),s._of))
    def p3(s,i,q):                                      # fractional station
        i=np.clip(i,0,len(s.C)-1.001); a=np.floor(i).astype(int); w=(i-a)[...,None]; f=lambda Z:Z[a]*(1-w)+Z[a+1]*w
        return f(s.C)+f(s.M)*q[...,:1]+f(s.V)*q[...,1:]
def solid(O,I):
    """closed shell between two grids (n, m, 3): outer, inner and rim, each with its own points so that the edges stay crisp"""
    n,m,_=O.shape; id_=np.arange(n*m).reshape(n,m); N=n*m; a,b,c,d=id_[:-1,:-1].ravel(),id_[:-1,1:].ravel(),id_[1:,1:].ravel(),id_[1:,:-1].ravel()
    o,i=O.reshape(-1,3),I.reshape(-1,3); F=[np.c_[a,b,c],np.c_[a,c,d],np.c_[a+N,c+N,b+N],np.c_[a+N,d+N,c+N]]
    rim=np.r_[id_[0,:],id_[1:,-1],id_[-1,-2::-1],id_[-2:0:-1,0]]; r=len(rim); v=np.vstack([o,i,o[rim],i[rim]]); k=np.arange(r); k2=np.roll(k,-1); A,Bi=2*N+k,2*N+r+k; A2,B2=2*N+k2,2*N+r+k2; F+=[np.c_[A,Bi,A2],np.c_[A2,Bi,B2]]
    f=np.vstack(F); vol=np.einsum('ij,ij->i',v[f[:,0]],np.cross(v[f[:,1]],v[f[:,2]])).sum(); return v,(f if vol>0 else f[:,::-1])
def outn(O,c):                                         # outward normals of a grid, away from the points c (n,3)
    du=np.gradient(O,axis=1); dv=np.gradient(O,axis=0); n=norm(np.cross(du,dv)+1e-9); s=np.sign(((O-c[:,None])*n).sum(-1)); return n*np.where(np.median(s)>=0,1,-1)
def band(D,U,q0,q1,th=.45,lift=.0):
    U=U[:,np.linspace(0,U.shape[1]-1,22).round().astype(int)]; n=max(5,int((q1-q0)/.8)); i=np.linspace(q0,q1,n)/D.ds; W=np.clip(i,0,len(U)-1.001); a=W.astype(int); w=(W-a)[:,None,None]; u=U[a]*(1-w)+U[a+1]*w
    g=D.p3(np.repeat(i[:,None],u.shape[1],1),u); c=D.p3(i,u.mean(1)); N=outn(g,c); e=np.minimum(np.linspace(0,1,n),np.linspace(1,0,n)); t=th*np.clip(e*8,.35,1)[:,None,None]; return solid(g+N*(lift+t),g+N*lift)
def strip(D,U,q0,q1,w=1.1,th=.35):
    """one limb of a cruciform pulley: from one margin at q0 to the other at q1"""
    m=U.shape[1]; x=np.linspace(0,1,30); c=q0+(q1-q0)*x; G=[]
    for o in np.linspace(-w/2,w/2,3):
        i=np.clip((c+o)/D.ds,0,len(U)-1.001); a=i.astype(int); f=(i-a)[:,None]; y=x*(m-1); b=np.minimum(y.astype(int),m-2); g=(y-b)[:,None]; u=(U[a,b]*(1-f)+U[a+1,b]*f)*(1-g)+(U[a,b+1]*(1-f)+U[a+1,b+1]*f)*g; G.append(D.p3(i,u))
    G=np.array(G); cc=D.p3(np.full(3,(q0+q1)/2/D.ds),np.repeat(U[int((q0+q1)/2/D.ds)].mean(0)[None],3,0)); N=outn(G,cc); return solid(G+N*th,G)
def join(*L):
    V=[];F=[];n=0
    for v,f in L: V.append(v);F.append(f+n);n+=len(v)
    return np.vstack(V),np.vstack(F)
def tubeg(P,C0,C1):                                    # closed tube from rings (n,m,3)
    n,m,_=P.shape; v=np.vstack([P.reshape(-1,3),C0,C1]); i=np.arange(n-1)[:,None]*m; j=np.arange(m); k=(j+1)%m; a=(i+j).ravel(); b=(i+k).ravel(); f=np.vstack([np.c_[a,b,a+m],np.c_[b,b+m,a+m],np.c_[k,j,np.full(m,n*m)],np.c_[(n-1)*m+j,(n-1)*m+k,np.full(m,n*m+1)]]); vol=np.einsum('ij,ij->i',v[f[:,0]],np.cross(v[f[:,1]],v[f[:,2]])).sum(); return v,(f if vol>0 else f[:,::-1])
def sheath(D,q0,q1,gap=.3):
    R=D.ring(gap); n=int((q1-q0)/1.1)+2; i=np.linspace(q0,q1,n)/D.ds; a=np.clip(i,0,len(R)-1.001).astype(int); w=(np.clip(i,0,len(R)-1.001)-a)[:,None,None]; u=R[a]*(1-w)+R[a+1]*w; c=u.mean(1,keepdims=True); e=np.minimum(np.arange(n),np.arange(n)[::-1])/3; k=np.sqrt(np.clip(1-(1-np.clip(e,0,1))**2,.02,1))[:,None,None]; u=c+(u-c)*k
    g=D.p3(np.repeat(i[:,None],u.shape[1],1),u); return tubeg(g,g[0].mean(0),g[-1].mean(0))
def dorsal(D,phi,q0,q1,gap,th=.4,follow=0,m=26):
    """a sheet on the back of the digit; phi(x)->(from, to) half-angles in degrees from the dorsal midline, x in 0..1"""
    n=max(7,int((q1-q0)/1.0)); q=np.linspace(q0,q1,n); G=np.zeros((n,m,3)); R=getattr(D,'_dr',None)
    if R is None:
        an=np.radians(np.arange(-130,131,5)); T_=np.full((len(D.C),len(an)),np.nan)
        for i in range(len(D.C)):
            b=D.bn[i]; e=D.et[i]
            if len(b)<6: continue
            pts=np.vstack([b,e[e[:,1]<1]]) if len(e) else b
            if len(e)==0 or True:
                h=pts[ConvexHull(pts,qhull_options='QJ').vertices]; h=np.vstack([h,h[:1]]); w=np.linspace(0,1,12)[:,None,None]; h=(h[:-1]*(1-w)+h[1:]*w).reshape(-1,2)
                ang=np.arctan2(h[:,0],-h[:,1]); r=np.linalg.norm(h,axis=1); o=np.argsort(ang); T_[i]=np.interp(an,ang[o],r[o],period=2*np.pi)
        ok=~np.isnan(T_[:,0]); x=np.arange(len(T_)); 
        for a in range(len(an)): T_[:,a]=np.interp(x,x[ok],T_[ok,a])
        T_=gf(gf(T_,3,axis=0,mode='nearest'),1.2,axis=1); D._dr=R=(an,T_)
    an,T_=R
    for j in range(n):
        x=j/(n-1); a0,a1=phi(x); z=D.off(q[j])*follow; a0+=z; a1+=z; a=np.radians(np.linspace(a0,a1,m)); i=min(q[j]/D.ds,len(T_)-1.001); f=i-int(i); r=np.interp(a,an,T_[int(i)]*(1-f)+T_[int(i)+1]*f)+gap; G[j]=D.p3(np.full(m,i),np.c_[np.sin(a)*r,-np.cos(a)*r])
    c=D.p3(q/D.ds,np.zeros((n,2))); N=outn(G,c); e=np.minimum(np.linspace(0,1,m),np.linspace(1,0,m)); t=(th*np.clip(e*8,.35,1))[None,:,None]; return solid(G+N*t,G)
