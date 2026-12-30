from parts import *
from scipy.ndimage import gaussian_filter1d as gf
def hit(m,o,d,far=False):
    """first (or last) point where rays meet m; nan where they miss"""
    o=np.atleast_2d(np.array(o,float)); D=np.tile(np.array(d,float),(len(o),1)); P,ri,_=m.ray.intersects_location(o,D,multiple_hits=True); r=np.full((len(o),3),np.nan); t=np.einsum('ij,ij->i',P-o[ri],D[ri])
    for i in range(len(o)):
        q=ri==i
        if q.any(): r[i]=P[q][(np.argmax if far else np.argmin)(t[q])]
    return r
def fill(a):
    a=a.copy(); i=np.arange(len(a)); ok=np.isfinite(a)
    if ok.sum()<2: return a
    a[~ok]=np.interp(i[~ok],i[ok],a[ok]); return a
def skin(P,th):
    """thin plate over a grid of points [i][j]"""
    m,n=P.shape[:2]; du=np.gradient(P,axis=1);dv=np.gradient(P,axis=0); N=np.cross(du,dv); N/=np.linalg.norm(N,axis=2,keepdims=True)+1e-9; h=(np.asarray(th)*np.ones(n)/2*(1+.15*np.sin(np.arange(n)*1.3)))[None,:,None]; V=np.vstack([(P+N*h).reshape(-1,3),(P-N*h).reshape(-1,3)]); o=m*n; F=[]; I=lambda i,j:i*n+j
    for i in range(m-1):
        for j in range(n-1): a,b,c,d=I(i,j),I(i,j+1),I(i+1,j),I(i+1,j+1); F+=[(a,b,c),(b,d,c),(a+o,c+o,b+o),(b+o,c+o,d+o)]
    ed=[I(0,j) for j in range(n)]+[I(i,n-1) for i in range(1,m)]+[I(m-1,j) for j in range(n-2,-1,-1)]+[I(i,0) for i in range(m-2,0,-1)]
    for a,b in zip(ed,ed[1:]+ed[:1]): F+=[(a,a+o,b),(b,a+o,b+o)]
    z=trimesh.Trimesh(V,np.array(F),process=False); z.fix_normals(); z.volume<0 and z.invert(); return z
def unit(g,a,b,disc,wa,wp,wf,gap,r,itl,ssl):
    A,B=fine(g,a),fine(g,b); D=sdf.join(raw('^Intervertebral disc of '+disc)); O={}; X0=-.7; ALLB=sdf.join([A,B,D]); lo=np.minimum(A.bounds[0],B.bounds[0]); hi=np.maximum(A.bounds[1],B.bounds[1])
    # canal: behind the bodies in the midline
    body=[m for m in(A,B)]; cz=[]
    for m in body:
        ys=np.linspace(m.bounds[0][1]+3,m.bounds[1][1]-1,60); f=hit(m,[(X0,y,hi[2]+20) for y in ys],(0,0,-1)); cz.append(np.nanmax(f[:,2]))
    bz=D.bounds; canal=bz[0][2]-{'cerv':5,'thor':6,'lumb':7}[g]; yb=[]
    for m in body:
        ys=np.linspace(m.bounds[0][1]-2,m.bounds[1][1]+2,90); f=hit(m,[(X0,y,canal) for y in ys],(0,0,1)); ok=np.isfinite(f[:,2]); yb.append((ys[ok].min(),ys[ok].max()))
    y0,y1=yb[1][0]+1.6,yb[0][1]-1.2; ys=np.linspace(y0,y1,46); n=26
    def plate(w,front,th,off):
        P=np.zeros((len(ys),n,3))
        for i,y in enumerate(ys):
            W=w(y); xs=X0+np.linspace(-W,W,n); f=hit(ALLB,[(x,y,hi[2]+20 if front else canal) for x in xs],(0,0,-1) if front else (0,0,1)); z=fill(f[:,2]); P[i]=np.stack([xs,np.full(n,y),z],1)
        z=P[:,:,2]; z=np.array([fill(c) for c in z.T]).T; z=np.maximum(gf(z,3,axis=0),z) if front else np.minimum(gf(z,3,axis=0),z); z=gf(gf(z,1.6,axis=0),2,axis=1); P[:,:,2]=z+(off if front else -off); return skin(P,th)
    ym=D.vertices[:,1].mean(); dh=np.ptp(yb[0])/2
    O['all']=plate(lambda y:wa,True,1.5,.8); O['pll']=plate(lambda y:wp*(.55+.45*np.exp(-((y-ym)/(dh*.45))**2)+.0),False,1.2,.7)
    # ligamentum flavum: from the front of the upper lamina to the upper border of the lower one
    xs=X0+np.linspace(-wf,wf,34); up=np.full((34,3),np.nan); dn=up.copy()
    for m,s in((A,0),(B,1)):
        yy=np.linspace(m.bounds[0][1],m.bounds[1][1],110)
        for j,x in enumerate(xs):
            f=hit(m,[(x,y,canal) for y in yy],(0,0,-1)); f=f[np.isfinite(f[:,2])]; f=f[f[:,2]>canal-{'cerv':22,'thor':20,'lumb':24}[g]]
            if len(f)<4: continue
            q=f[f[:,1].argsort()]; (up if s==0 else dn)[j]=q[int(len(q)*.4)] if s==0 else q[int(len(q)*.94)]
    for U in(up,dn):
        for k in range(3): U[:,k]=gf(fill(U[:,k]),1.6)
    t=np.linspace(0,1,14)[:,None,None]; O['lf']=skin(up[None]*(1-t)+dn[None]*t+np.array([0,0,.7]),{'cerv':1.6,'thor':1.8,'lumb':2.8}[g])
    # interspinous: between the two spines
    tz=lambda m:m.vertices[np.abs(m.vertices[:,0]-X0)<5][:,2].min(); z0=max(tz(A),tz(B))+1; zz=np.linspace(z0,np.nanmin([up[:,2].min(),dn[:,2].min()])+1.5,40); mx=lambda m:np.median(m.vertices[m.vertices[:,2]<tz(m)+8][:,0]); xa,xb=mx(A),mx(B)
    ua=hit(A,[(xa,lo[1]-20,z) for z in zz],(0,1,0)); db=hit(B,[(xb,hi[1]+20,z) for z in zz],(0,-1,0)); ok=np.isfinite(ua[:,1])&np.isfinite(db[:,1])&(ua[:,1]-db[:,1]>.6); q=np.flatnonzero(ok); print(g,'interspinous',len(q))
    if len(q)>5:
        a_,b_=ua[q]+[0,.8,0],db[q]-[0,.8,0]; t=np.linspace(0,1,10)[:,None,None]; O['isl']=skin(a_[None]*(1-t)+b_[None]*t,{'cerv':1.6,'thor':2,'lumb':3}[g])
    if ssl:
        tip=lambda m:m.vertices[m.vertices[:,2]<tz(m)+1.2].mean(0); p,q_=tip(A),tip(B); w=ssl; e=np.array([0,0,-1.2]); d=(p-q_)*.18; O['ssl']=band([(*(p+d+e),w,1.6),(*(p+e*1.1),w,1.8),(*((p+q_)/2+e*.8),w*.85,1.8),(*(q_+e*1.1),w,1.8),(*(q_-d+e),w,1.6)],k=5)
    if itl:
        L=[]
        for s in(-1,1):
            tp=[m.vertices[np.argmax(m.vertices[:,0]*s)] for m in(A,B)]; p,q_=[t_-np.array([s*3.5,0,0]) for t_ in tp]; pa=hit(A,[(p[0],lo[1]-20,p[2])],(0,1,0))[0]; pb=hit(B,[(q_[0],hi[1]+20,q_[2])],(0,-1,0))[0]
            if np.isfinite(pa).all() and np.isfinite(pb).all(): L.append(band([(*(pa+[0,1,0]),4.5,1.4),(*((pa+pb)/2),3.4,1.2),(*(pb-[0,1,0]),4.5,1.4)],k=4))
        O['itl']=sdf.join(L)
    # joints between the articular processes
    ka,kb=patch(A,B,gap); ca,cb=A.triangles_center[ka],B.triangles_center[kb]; FC=[];CA=[]
    lab=lambda m,k,s:np.flatnonzero(k)[(m.triangles_center[k][:,0]-X0)*s>0]
    for s in(-1,1):
        T=[]
        for m,k in((A,ka),(B,kb)):
            i=lab(m,k,s); i=i[(np.abs(m.triangles_center[i][:,0]-X0)>{'cerv':10,'thor':6,'lumb':8}[g])&(m.triangles_center[i][:,2]<bz[0][2]-3)]; z=m.submesh([i],append=True,repair=False); z.merge_vertices(); cs=z.split(only_watertight=False); z=max(cs,key=lambda c:c.area); z.vertices=z.vertices+z.vertex_normals*.18; FC.append(z); T.append(z.triangles_center)
        print(g,s,'facet mm2',[round(x.area) for x in FC[-2:]]); CA.append(capsule(np.vstack(T),r))
    O['fac']=sdf.join(FC); O['cap']=sdf.join(CA); O['dis']=D; O['bone']=sdf.join([A,B]); return O
SPEC=[('c',1.75,-98,('cerv','Fourth cerv','Fifth cerv','fourth cervical',7,6.5,9.5,4.6,2.3,None,None)),('t',1.12,0,('thor','Sixth thor','Seventh thor','sixth thoracic',13,7,9.5,3.2,1.9,1,5)),('l',1.05,100,('lumb','Third lumb','Fourth lumb','third lumbar',17,9.5,11,3.6,2.3,1,6))]
COL=dict(bone='#efe6d2',dis='#8fc4dc',fac='#dd5349',cap='#c9d6e2',all='#57c7a5',pll='#e0a84f',lf='#f7d04a',isl='#b58fd6',ssl='#4aa3e2',itl='#a7d36a')
def build():
    P={}
    for k,s,x,a in SPEC:
        U=unit(*a); c=(U['bone'].bounds[0]+U['bone'].bounds[1])/2
        for q,m in U.items(): m.vertices=(m.vertices-c)*s+[x,0,0]; P.setdefault(('b'+k) if q=='bone' else q,[]).append(m)
    return {k:sdf.join(v) for k,v in P.items()}
if __name__=='__main__':
    import pickle; P=build(); pickle.dump(P,open('m2.pkl','wb')); print({k:len(m.faces) for k,m in P.items()}); COL.update(bc='#efe6d2',bt='#efe6d2',bl='#efe6d2')
    C=lambda h=():[(m,COL[k]) for k,m in P.items() if k not in h]
    I=[render(C(['cap']),az,el,(6,0,0),140,W=1000,title=t) for az,el,t in((180,8,'back'),(-125,14,'angle'))]
    for x in(-98,0,100):
        R=[(m.submesh([np.flatnonzero(np.abs(m.triangles_center[:,0]-x)<52)],append=True,repair=False),c) for m,c in C(['cap'])if (np.abs(m.triangles_center[:,0]-x)<52).any()]; R2=[(m.submesh([np.flatnonzero(np.abs(m.triangles_center[:,0]-x)<52)],append=True,repair=False),c) for m,c in C([])if (np.abs(m.triangles_center[:,0]-x)<52).any()]
        J=[render(R,-90,0,(x,0,0),60,W=500,title='side'),render(R2,-140,10,(x,0,0),60,W=500,title='capsules'),render(R,150,20,(x,0,0),60,W=500),render([(cutp(m,[1,0,0],[x-1,0,0],False),c) for m,c in R],-90,0,(x,0,0),60,W=500,title='cut')]; I.append(np.hstack(J))
    cv2.imwrite('/tmp/m2.jpg',np.vstack([np.hstack(I[:2])]+I[2:]))
