# landmarks: pictures of a bone from fixed sides with a grid; a point is (side, x, y) on such a picture and becomes a point on the bone
import sys,re,json,os,pickle; sys.path.insert(0,'/home/claude/att'); os.chdir('/home/claude/att')
from base import *; import cv2
XR=[x for x in X if x['s'] in('skeletal','connective','joints_z')]
D={'F':(0,0,1),'B':(0,0,-1),'L':(-1,0,0),'M':(1,0,0),'T':(0,1,0),'U':(0,-1,0)}   # front, back, lateral (right side), medial, top, under
def upof(d): return (0,1,0) if abs(d[1])/np.linalg.norm(d)<.9 else ((0,0,-1) if d[1]>0 else (0,0,1))
def fbasis(d): d=np.array(d,float); d/=np.linalg.norm(d); r=np.cross(upof(d),d); r/=np.linalg.norm(r); return d,r,np.cross(d,r)
_c={}
def mesh(rx):
    if rx in _c: return _c[rx]
    if rx.endswith('#h'):
        V,F,N,B=mesh(rx[:-2]); k=V[F][:,:,0].mean(1)<-.2; _c[rx]=(V,F[k],N,B); return _c[rx]
    V=[];F=[];B=[];o=0
    for x in XR:
        if x['s']!='skeletal' or not re.search(rx,x['n']): continue
        m=weld(*raw(x)); v,f=np.array(m.vertices),np.array(m.faces); V.append(v);F.append(f+o);B+=[x['n']]*len(v);o+=len(v)
    V=np.vstack(V);F=np.vstack(F); m=trimesh.Trimesh(V,F,process=False); _c[rx]=(V,F,np.array(m.vertex_normals),np.array(B)); return _c[rx]
W=620
def frame(rx,d,crop=None):
    V,F,N,B=mesh(rx); d,r,u=fbasis(d); q=np.stack([V@r,-(V@u),-(V@d)],1); lo,hi=q.min(0),q.max(0); s=(W-24)/max(hi[0]-lo[0],hi[1]-lo[1]); c=(lo+hi)/2
    if crop: x0,y0,x1=crop; k=W/(x1-x0); c=np.array([c[0]+((x0+x1)/2-W/2)/s,c[1]+(y0+(x1-x0)/2-W/2)/s,0]); s*=k
    p=q.copy(); p[:,0]=(q[:,0]-c[0])*s+W/2; p[:,1]=(q[:,1]-c[1])*s+W/2; return V,F,N,p,d,r,u,s,c
@nb.njit(fastmath=True)
def ids(P,F,W):
    Z=np.full((W,W),1e9); T=np.full((W,W),-1)
    for t in range(len(F)):
        a,b,c=F[t]; ax,ay,az=P[a]; bx,by,bz=P[b]; cx,cy,cz=P[c]; A=(bx-ax)*(cy-ay)-(by-ay)*(cx-ax)
        if abs(A)<1e-9: continue
        for y in range(max(0,int(min(ay,by,cy))),min(W-1,int(max(ay,by,cy))+1)+1):
            for x in range(max(0,int(min(ax,bx,cx))),min(W-1,int(max(ax,bx,cx))+1)+1):
                w0=((bx-x)*(cy-y)-(by-y)*(cx-x))/A; w1=((cx-x)*(ay-y)-(cy-y)*(ax-x))/A; w2=1-w0-w1
                if w0>=-1e-4 and w1>=-1e-4 and w2>=-1e-4:
                    z=w0*az+w1*bz+w2*cz
                    if z<Z[y,x]: Z[y,x]=z; T[y,x]=t
    return Z,T
def pick(rx,side,x,y,crop=None):
    V,F,N,p,d,r,u,s,c=frame(rx,D.get(side,side),crop); Z,T=ids(p,F,W); x,y=int(round(x)),int(round(y))
    for R in range(0,30):
        best=None
        for yy in range(max(0,y-R),min(W,y+R+1)):
            for xx in range(max(0,x-R),min(W,x+R+1)):
                if T[yy,xx]>=0 and (best is None or (xx-x)**2+(yy-y)**2<best[0]): best=((xx-x)**2+(yy-y)**2,xx,yy)
        if best: break
    if not best: return None
    _,xx,yy=best; P=r*((xx-W/2)/s+c[0])-u*((yy-W/2)/s+c[1])-d*(Z[yy,xx]/1); f=F[T[yy,xx]]; n=N[f].mean(0); n/=np.linalg.norm(n); return P,n
def pic(rx,side,crop=None,marks=(),label=''):
    V,F,N,p,d,r,u,s,c=frame(rx,D.get(side,side),crop); k=2; q=p.copy(); q[:,:2]*=k; q[:,2]*=1; l1=N@(d*.62+u*.55-r*.55); l1/=1.0; col=np.clip(.22+.8*np.clip(l1,0,1),0,1)[:,None]*np.array([195,218,234.]); I,Z=rast(q,F,col,W*k,W*k)
    # crease shading from the depth
    z=np.where(Z>1e8,np.nan,Z); I[Z>1e8]=(38,30,28); zf=np.where(np.isnan(z),np.nanmean(z),z).astype(np.float32); e=zf-cv2.GaussianBlur(zf,(0,0),9); e=np.clip(e/2.2,-.5,.6); I*=(1-np.clip(e,0,.6))[...,None]; im=cv2.resize(np.clip(I,0,255).astype(np.uint8),(W,W),interpolation=cv2.INTER_AREA)
    for t in range(0,W,100): cv2.line(im,(t,0),(t,W-1),(110,90,60),1); cv2.line(im,(0,t),(W-1,t),(110,90,60),1); cv2.putText(im,str(t),(t+2,9),0,.33,(0,255,255),1); cv2.putText(im,str(t),(1,t+10),0,.33,(0,255,255),1)
    for t in range(50,W,100):
        for v in range(50,W,100): cv2.circle(im,(t,v),1,(0,255,255),-1)
    for t,P in marks:
        x=((P@r)-c[0])*s+W/2; y=(-(P@u)-c[1])*s+W/2; zz=-(P@d)
        if 0<=x<W and 0<=y<W and zz<Z[int(y)*k,int(x)*k]+2.5: cv2.circle(im,(int(x),int(y)),3,(0,0,255),-1); cv2.putText(im,t[:26],(int(x)+4,int(y)+3),0,.33,(255,255,255),2,cv2.LINE_AA); cv2.putText(im,t[:26],(int(x)+4,int(y)+3),0,.33,(160,0,0),1,cv2.LINE_AA)
    cv2.putText(im,label or str(side),(W-60,28),0,.8,(0,255,0),2); return im
def sheet(out,L,cols=3):
    a=[pic(*x) for x in L]
    while len(a)%cols: a.append(a[0]*0)
    cv2.imwrite(out,np.vstack([np.hstack(a[i:i+cols]) for i in range(0,len(a),cols)]),[cv2.IMWRITE_JPEG_QUALITY,88])
MK={}
_x={x['id']:x for x in X}
for q in json.load(open('/home/claude/w/Anatomy-Atlas/data-les/marks-male.json')):
    if q['b'] in _x: MK.setdefault(_x[q['b']]['n'],[]).append((q['t'],np.array(q['p'])*1000))
def old(n): return MK.get(n,[])

def contact(rx,other,gap=2.2,box=None):
    """the place of a bone that lies against another one"""
    V,F,N,B=mesh(rx); m=trimesh.Trimesh(V,F,process=False); P,fi=trimesh.sample.sample_surface(m,40000,seed=1); n=m.face_normals[fi]; o=mesh(other); Q=trimesh.Trimesh(o[0],o[1],process=False).sample(60000,seed=2)
    if box is not None: k=box(P); P,n=P[k],n[k]
    d,j=cKDTree(Q).query(P); w=((Q[j]-P)*n).sum(1); g=max(gap,d.min()+.6); k=(d<g)&((w>.3*d)|(d<.5)); 
    if k.sum()<5: k=d<g
    c=np.median(P[k],0); i=np.nonzero(k)[0][np.linalg.norm(P[k]-c,axis=1).argmin()]; u=n[k].mean(0); return P[i],u/np.linalg.norm(u),float(d.min())
