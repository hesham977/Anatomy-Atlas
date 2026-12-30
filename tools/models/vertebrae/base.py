import sys,json,re,os; sys.dont_write_bytecode=True
import numpy as np,trimesh,cv2
A='/home/claude/audit/Anatomy-Atlas/'; sys.path[:0]=[A+'tools/attach',A+'tools/models/hd']; cw=os.getcwd(); os.chdir(A)
import add as AD, sdf; from scipy.spatial import cKDTree
IDX=json.load(open('/home/claude/cv/idx.json'))
def raw(pat,s=None):
    o=[]
    for x in IDX:
        if re.search(pat,x['n']) and (s is None or x['s']==s): o.append(trimesh.Trimesh(np.fromfile(f"/home/claude/cv/raw/{x['i']}.v",np.float32).reshape(-1,3),np.fromfile(f"/home/claude/cv/raw/{x['i']}.f",np.uint32).reshape(-1,3).astype(int),process=True))
    return o
_c={}
def fine(g,bone):   # the smooth bone of the attachment files, in body coordinates (mm)
    if g not in _c: H,G=AD.dec(g); _c[g]=(H,G,AD.label(H,G))
    H,G,L=_c[g]; V=[];F=[];n=0
    for k in L:
        q=np.array([bool(re.search(bone,x)) for x in L[k]])
        if q.any(): V.append(G[k][0]); F.append(G[k][2][q]+n); n+=len(G[k][0])
    m=trimesh.Trimesh(np.vstack(V)+np.array(H['c']),np.vstack(F),process=False); v,i=np.unique(np.round(m.vertices/.012),axis=0,return_inverse=True); vv=np.zeros((len(v),3)); vv[i.ravel()]=m.vertices; f=i.ravel()[m.faces]; f=f[(f[:,0]!=f[:,1])&(f[:,1]!=f[:,2])&(f[:,0]!=f[:,2])]
    z=trimesh.Trimesh(vv,f,process=False); z.remove_unreferenced_vertices(); return z
def cutp(m,n,o,cap=True):
    try: return trimesh.intersections.slice_mesh_plane(m,n,o,cap=cap)
    except Exception: return trimesh.intersections.slice_mesh_plane(m,n,o,cap=False)
def render(P,az,el,c,half,W=560,grid=False,title=''):
    a,e=np.radians(az),np.radians(el); d=np.array([np.sin(a)*np.cos(e),np.sin(e),np.cos(a)*np.cos(e)]); r=np.cross([0,1,0],d); r/=np.linalg.norm(r); u=np.cross(d,r); c=np.array(c,float); T=[];B=[];Z=[]
    pr=lambda X:np.stack([(X-c)@r,-((X-c)@u)],-1)*(W/2/half)+W/2
    for m,col in P:
        t=np.asarray(m.vertices)[m.faces]; n=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]); n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9; k=n@d; h=col.lstrip('#'); b=np.array([int(h[4:6],16),int(h[2:4],16),int(h[:2],16)],float); q=k>0; T.append(t[q]);B.append(b*(.35+.65*k[q,None]));Z.append(t[q].mean(1)@d)
    T,B,Z=np.vstack(T),np.vstack(B),np.concatenate(Z); o=np.argsort(Z); xy=np.round(pr(T)*16).astype(np.int32); im=np.full((W,W,3),30,np.uint8)
    for i in o: cv2.fillConvexPoly(im,xy[i],B[i].tolist(),cv2.LINE_8,4)
    if grid:
        X=pr(T.reshape(-1,3)); V=T.reshape(-1,3); dp=V@d
        for y in range(35,W,62):
            for x in range(35,W,62):
                q=np.flatnonzero(np.hypot(X[:,0]-x,X[:,1]-y)<6)
                if len(q): p=V[q[dp[q].argmax()]]; cv2.circle(im,(x,y),2,(0,0,255),-1); cv2.putText(im,'%.0f,%.0f,%.0f'%tuple(p),(x-26,y+11),0,.3,(0,0,160),1,cv2.LINE_AA)
    cv2.putText(im,title,(6,16),0,.5,(255,255,255),1); return im
def sheet(I,fn,n=3): I=I+[np.zeros_like(I[0])]*(-len(I)%n); cv2.imwrite(fn,np.vstack([np.hstack(I[i:i+n]) for i in range(0,len(I),n)]))
