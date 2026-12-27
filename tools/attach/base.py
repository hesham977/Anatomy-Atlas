import numpy as np,json,re,trimesh,numba as nb
from scipy.spatial import cKDTree
X=json.load(open('/home/claude/att/idx.json'))
def raw(x): return np.fromfile(f'/home/claude/att/raw/{x["i"]}.v','<f4').reshape(-1,3).astype(float),np.fromfile(f'/home/claude/att/raw/{x["i"]}.f','<u4').reshape(-1,3).astype(int)
def weld(v,f):
    m=trimesh.Trimesh(v,f,process=False); m.merge_vertices(digits_vertex=3); m.update_faces(m.nondegenerate_faces()); m.update_faces(m.unique_faces()); m.remove_unreferenced_vertices(); return m
def pn(m,edge):
    """curved (PN) subdivision until every edge is short: the old corners stay, the surface between them is rounded"""
    v,f=np.array(m.vertices),np.array(m.faces); n=np.array(m.vertex_normals)
    for _ in range(9):
        E=np.sort(np.vstack([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]),1); u,inv=np.unique(E,axis=0,return_inverse=True); L=np.linalg.norm(v[u[:,0]]-v[u[:,1]],axis=1); cut=L>edge
        if not cut.any(): break
        a,b=u[cut].T; pa,pb,na,nb_=v[a],v[b],n[a],n[b]; d=pb-pa; wa=(d*na).sum(1); wb=-(d*nb_).sum(1)
        bend=(-wa[:,None]*na-wb[:,None]*nb_)/8*-1; sharp=(na*nb_).sum(1); k=np.clip((sharp-.3)/.4,0,1)[:,None]; lim=np.linalg.norm(d,axis=1)*.12; q=np.linalg.norm(bend,axis=1); bend*=np.minimum(1,lim/np.maximum(q,1e-9))[:,None]
        mid=(pa+pb)/2-bend*k*1.0; nm=na+nb_; r=2*((d*nm).sum(1)/np.maximum((d*d).sum(1),1e-9))[:,None]; nn=nm-r*d*.5*k; nn/=np.linalg.norm(nn,axis=1,keepdims=True)+1e-12
        idx=np.full(len(u),-1); idx[cut]=np.arange(cut.sum())+len(v); v=np.vstack([v,mid]); n=np.vstack([n,nn]); e=idx[inv].reshape(3,-1).T; F=[]; c=(e>=0).sum(1)
        F.append(f[c==0]); q=c==3; F+= [np.stack(s,1) for s in ((f[q,0],e[q,0],e[q,2]),(f[q,1],e[q,1],e[q,0]),(f[q,2],e[q,2],e[q,1]),(e[q,0],e[q,1],e[q,2]))]
        for s in range(3):
            i,j,k_=s,(s+1)%3,(s+2)%3; q=(c==1)&(e[:,i]>=0); F+=[np.stack((f[q,i],e[q,i],f[q,k_]),1),np.stack((e[q,i],f[q,j],f[q,k_]),1)]
            q=(c==2)&(e[:,i]<0); F+=[np.stack((f[q,i],f[q,j],e[q,k_]),1),np.stack((f[q,j],e[q,j],e[q,k_]),1),np.stack((e[q,j],f[q,k_],e[q,k_]),1)]
        f=np.vstack(F)
    return v,f,n
def right(x): return not re.search(r'\b[Ll]eft\b|\(left\)',x['n']) and not re.search(r'_L$',x['id'])
@nb.njit(fastmath=True)
def rast(P,F,C,W,H):
    Z=np.full((H,W),1e9,np.float32); I=np.zeros((H,W,3),np.float32)
    for t in range(len(F)):
        a,b,c=F[t]; ax,ay,az=P[a]; bx,by,bz=P[b]; cx,cy,cz=P[c]; A=(bx-ax)*(cy-ay)-(by-ay)*(cx-ax)
        if abs(A)<1e-9: continue
        x0=max(0,int(min(ax,bx,cx))); x1=min(W-1,int(max(ax,bx,cx))+1); y0=max(0,int(min(ay,by,cy))); y1=min(H-1,int(max(ay,by,cy))+1)
        for y in range(y0,y1+1):
            for x in range(x0,x1+1):
                w0=((bx-x)*(cy-y)-(by-y)*(cx-x))/A; w1=((cx-x)*(ay-y)-(cy-y)*(ax-x))/A; w2=1-w0-w1
                if w0>=-1e-4 and w1>=-1e-4 and w2>=-1e-4:
                    z=w0*az+w1*bz+w2*cz
                    if z<Z[y,x]:
                        Z[y,x]=z
                        for d in range(3): I[y,x,d]=w0*C[a,d]+w1*C[b,d]+w2*C[c,d]
    return I,Z
def view(L,dirn,up,W,H,box=None,ss=2):
    """L: [(v,f,n,col)] orthographic picture; dirn points from the object to the camera"""
    d=np.array(dirn,float); d/=np.linalg.norm(d); r=np.cross(up,d); r/=np.linalg.norm(r); u=np.cross(d,r); V=np.vstack([l[0] for l in L]); o=0; F=[]; C=[]
    for v,f,n,c in L:
        F.append(f+o); o+=len(v); li=np.clip(n@(d*.75+u*.45-r*.35)/.94,0,1); sh=.30+.72*li; C.append(np.asarray(c,float)*(sh[:,None] if np.ndim(c)<2 else sh[:,None]))
    F=np.vstack(F); C=np.vstack(C); p=np.stack([V@r,-(V@u),-(V@d)],1); lo=p.min(0) if box is None else box[0]; hi=p.max(0) if box is None else box[1]; W*=ss;H*=ss; s=min((W-20)/(hi[0]-lo[0]),(H-20)/(hi[1]-lo[1])); q=p.copy(); q[:,0]=(p[:,0]-(lo[0]+hi[0])/2)*s+W/2; q[:,1]=(p[:,1]-(lo[1]+hi[1])/2)*s+H/2
    I,Z=rast(q,F,C,W,H); I[Z>1e8]=(38,30,28); import cv2; return cv2.resize(np.clip(I,0,255).astype(np.uint8),(W//ss,H//ss),interpolation=cv2.INTER_AREA),(lambda P:(np.stack([(P@r-(lo[0]+hi[0])/2)*s+W/2,(-(P@u)-(lo[1]+hi[1])/2)*s+H/2],1)/ss,P@d))
