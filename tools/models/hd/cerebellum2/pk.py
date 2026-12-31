import sys;sys.path.insert(0,'/tmp/w99/mri');import numpy as np,json,gzip,os
from numba import njit
from scipy import ndimage as nd
@njit(cache=True)
def walk(F,nv,start):
    # order the triangles by neighbours, so that corners repeat recent ones
    nf=len(F);cnt=np.zeros(nv+1,np.int64)
    for i in range(nf):
        for j in range(3): cnt[F[i,j]+1]+=1
    ptr=np.cumsum(cnt);pos=ptr.copy();inc=np.empty(nf*3,np.int64)
    for i in range(nf):
        for j in range(3): inc[pos[F[i,j]]]=i;pos[F[i,j]]+=1
    seen=np.zeros(nf,np.bool_);out=np.empty(nf,np.int64);k=0;st=np.empty(nf*13+10,np.int64)
    for s in start:
        if seen[s]: continue
        t=0;st[0]=s;t=1
        while t:
            t-=1;f=st[t]
            if seen[f]: continue
            seen[f]=True;out[k]=f;k+=1
            for j in range(3):
                a=F[f,j];b=F[f,(j+1)%3]
                for q in range(ptr[a],ptr[a+1]):
                    g=inc[q]
                    if not seen[g] and (F[g,0]==b or F[g,1]==b or F[g,2]==b): st[t]=g;t+=1
    return out
def pack(f,parts,at,ao=True):
    """parts: [(id,V,F,N,A)]"""
    lo=np.min([p[1].min(0) for p in parts],0);hi=np.max([p[1].max(0) for p in parts],0);pos=[];nor=[];aa=[];ib=bytearray();G=[]
    for i,V,F,N,A in parts:
        F=np.asarray(F,'i8');c=V[F].mean(1);o=np.lexsort((c[:,0],np.round(c[:,2]/(hi-lo).max()*24),np.round(c[:,1]/(hi-lo).max()*24)));F=F[walk(F,len(V),o)]
        fl=F.ravel();u,first,inv=np.unique(fl,return_index=True,return_inverse=True);r=np.argsort(first);rank=np.empty(len(u),'i8');rank[r]=np.arange(len(u));ix=rank[inv];old=u[r]
        new=np.zeros(len(fl),bool);new[first]=True;nx=np.cumsum(new)-new;code=np.where(new,0,nx-ix)
        b=[];
        for c_ in code.tolist():
            while c_>127: ib.append((c_&127)|128);c_>>=7
            ib.append(c_)
        pos.append(np.round((V[old]-lo)/(hi-lo)*16383).astype('i4'));nor.append(np.round(np.nan_to_num(N[old])*127).astype('i4'));aa.append(np.clip(np.round((np.ones(len(old)) if A is None else A[old])*255),0,255).astype('i4'));G.append([i,0,0,len(old),len(F)])
    P=np.vstack(pos);Q=np.vstack(nor);z=lambda A:(lambda D:((D<<1)^(D>>31)))(np.diff(A,axis=0,prepend=np.zeros((1,A.shape[1]),'i4')).astype('i4'));a,b=z(P),z(Q);H={'lo':lo.round(5).tolist(),'hi':hi.round(5).tolist(),'nv':len(P),'nt':sum(g[4] for g in G),'g':G,'at':at}
    if ao: H['ao']=1
    H=json.dumps(H,separators=(',',':')).encode();H+=b' '*(-len(H)%4);R=len(H).to_bytes(4,'little')+H+b''.join((q&255).astype('u1').T.tobytes()+(q>>8).astype('u1').T.tobytes() for q in (a,b))+bytes(ib)
    if ao: w=np.concatenate(aa);R+=(np.diff(w,prepend=0)&255).astype('u1').tobytes()
    open(f,'wb').write(gzip.compress(R,9,mtime=0));print(f,len(P),sum(g[4] for g in G),os.path.getsize(f))
@njit(cache=True)
def idr(P,F,I,W,H):
    Z=np.full((H,W),-1e9);O=np.zeros((H,W),np.int64)
    for k in range(len(F)):
        x0,y0,z0=P[F[k,0]];x1,y1,z1=P[F[k,1]];x2,y2,z2=P[F[k,2]];d=(x1-x0)*(y2-y0)-(x2-x0)*(y1-y0)
        if abs(d)<1e-9: continue
        for y in range(max(0,int(np.ceil(min(y0,y1,y2)))),min(H-1,int(max(y0,y1,y2)))+1):
            for x in range(max(0,int(np.ceil(min(x0,x1,x2)))),min(W-1,int(max(x0,x1,x2)))+1):
                u=((x-x0)*(y2-y0)-(x2-x0)*(y-y0))/d;v=((x1-x0)*(y-y0)-(x-x0)*(y1-y0))/d
                if u>=0 and v>=0 and u+v<=1:
                    z=z0+u*(z1-z0)+v*(z2-z0)
                    if z>Z[y,x]: Z[y,x]=z;O[y,x]=I[k]
    return Z,O
def anchors(parts,views,S=700):
    V=np.vstack([p[1] for p in parts]);o=np.cumsum([0]+[len(p[1]) for p in parts]);F=np.vstack([np.asarray(p[2])+o[i] for i,p in enumerate(parts)]).astype('i8');I=np.concatenate([np.full(len(p[2]),i+1) for i,p in enumerate(parts)]);at={p[0]:[] for p in parts}
    for az,el in views:
        a,b=np.radians(az),np.radians(el);d=np.array([np.sin(a)*np.cos(b),np.sin(b),np.cos(a)*np.cos(b)]);r=np.array([np.cos(a),0,-np.sin(a)]);u=np.cross(d,r);P=np.c_[V@r,V@u,V@d];lo=P[:,:2].min(0);h=np.ptp(P[:,:2],0).max()/S;Q=np.c_[(P[:,:2]-lo)/h+2,P[:,2]];w=int(np.ptp(P[:,0])/h)+5;hh=int(np.ptp(P[:,1])/h)+5;Z,O=idr(Q,F,I,w,hh)
        for i,p in enumerate(parts):
            m=O==i+1
            if m.sum()<30: continue
            m2=nd.binary_closing(m,iterations=2);l,n=nd.label(m2);s=nd.sum(m2,l,range(1,n+1))
            for j in np.argsort(-s)[:1]:
                dt=nd.distance_transform_edt(np.pad(l==j+1,1))[1:-1,1:-1]*m;yy,xx=np.unravel_index(dt.argmax(),dt.shape);q=r*((xx-2)*h+lo[0])+u*((yy-2)*h+lo[1])+d*Z[yy,xx];at[p[0]].append([round(float(t),2) for t in (*q,*d)])
    return at
