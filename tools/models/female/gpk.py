import sys,re,os,json,struct,io;sys.path.insert(0,'/tmp/w99/mri');sys.path.insert(0,'/tmp/w99')
from glb_ import *;import pk,gzip;from pk import walk,anchors;from ao import bake;from PIL import Image
A='/home/claude/n1/ana/'
def pack(f,parts,at,extra):
    """parts: [(id,V,F,N,A,UV)]"""
    lo=np.min([p[1].min(0) for p in parts],0);hi=np.max([p[1].max(0) for p in parts],0);pos=[];nor=[];aa=[];uu=[];ib=bytearray();G=[]
    for i,V,F,N,Ao,U in parts:
        F=np.asarray(F,'i8');c=V[F].mean(1);o=np.lexsort((c[:,0],np.round(c[:,2]/(hi-lo).max()*24),np.round(c[:,1]/(hi-lo).max()*24)));F=F[walk(F,len(V),o)]
        fl=F.ravel();u,first,inv=np.unique(fl,return_index=True,return_inverse=True);r=np.argsort(first);rank=np.empty(len(u),'i8');rank[r]=np.arange(len(u));ix=rank[inv];old=u[r]
        new=np.zeros(len(fl),bool);new[first]=True;nx=np.cumsum(new)-new;code=np.where(new,0,nx-ix)
        for c_ in code.tolist():
            while c_>127: ib.append((c_&127)|128);c_>>=7
            ib.append(c_)
        pos.append(np.round((V[old]-lo)/(hi-lo)*16383).astype('i4'));nor.append(np.round(np.nan_to_num(N[old])*127).astype('i4'));aa.append(np.clip(np.round(Ao[old]*255),0,255).astype('i4'));uu.append(U[old]);G.append([i,0,0,len(old),len(F)])
    P=np.vstack(pos);Q=np.vstack(nor);UV=np.vstack(uu);ul,uh=UV.min(0),UV.max(0);UQ=np.round((UV-ul)/(uh-ul)*65535).astype('u2')
    z=lambda X:(lambda D:((D<<1)^(D>>31)))(np.diff(X,axis=0,prepend=np.zeros((1,X.shape[1]),'i4')).astype('i4'));a,b=z(P),z(Q)
    H={'lo':lo.round(5).tolist(),'hi':hi.round(5).tolist(),'nv':len(P),'nt':sum(g[4] for g in G),'g':G,'at':at,'ao':1,'uv':[round(float(x),6) for x in (*ul,*uh)],**extra}
    H=json.dumps(H,separators=(',',':')).encode();H+=b' '*(-len(H)%4);R=len(H).to_bytes(4,'little')+H+b''.join((q&255).astype('u1').T.tobytes()+(q>>8).astype('u1').T.tobytes() for q in (a,b))+bytes(ib)
    w=np.concatenate(aa);R+=(np.diff(w,prepend=0)&255).astype('u1').tobytes()
    d=np.diff(UQ.astype('i4'),axis=0,prepend=np.zeros((1,2),'i4'))&65535;R+=(d&255).astype('u1').T.tobytes()+(d>>8).astype('u1').T.tobytes()
    open(f,'wb').write(gzip.compress(R,9,mtime=0));print(f,len(P),H[:0],sum(g[4] for g in G),os.path.getsize(f))
def raw(f):
    b=open(G+f,'rb').read();n=struct.unpack('<I',b[12:16])[0];j=json.loads(b[20:20+n]);B=b[20+n+8:]
    def img(t):
        s=j['images'][j['textures'][t]['source']];v=j['bufferViews'][s['bufferView']];o=v.get('byteOffset',0);return Image.open(io.BytesIO(B[o:o+v['byteLength']])).convert('RGB')
    M={}
    for m in j['materials']:
        p=m.get('pbrMetallicRoughness',{});sg=m.get('extensions',{}).get('KHR_materials_pbrSpecularGlossiness');t=(sg or {}).get('diffuseTexture') or p.get('baseColorTexture');ro=p.get('roughnessFactor',.5)
        if 'metallicRoughnessTexture' in p: ro=float(np.asarray(img(p['metallicRoughnessTexture']['index']))[...,1].mean()/255)
        if sg: ro=.5
        M[m['name']]=dict(b=img(t['index']) if t else None,n=img(m['normalTexture']['index']) if 'normalTexture' in m else None,r=round(ro,2))
    return M
def tex(M,pre,names,q=82,sb=1024,sn=1024):
    o={}
    for k,n in names.items():
        k2=pre+k;M[n]['b'].resize((sb,sb),Image.LANCZOS).save(A+f'data-les/tex/{k2}.webp',quality=q,method=6);w=[k2,0,M[n]['r']]
        if M[n]['n'] is not None: M[n]['n'].resize((sn,sn),Image.LANCZOS).save(A+f'data-les/tex/{k2}-n.webp',quality=80,method=6);w[1]=1
        o[n]=w
    return o
def comps(m):
    q=trimesh.Trimesh(np.round(m.vertices,5),m.faces,process=False);q.merge_vertices(merge_tex=True,merge_norm=True);return trimesh.graph.connected_component_labels(q.face_adjacency,node_count=len(q.faces)),q.triangles_center
def sub(m,sel):
    f=m.faces[sel];u,i=np.unique(f,return_inverse=True);return np.array(m.vertices)[u],i.reshape(-1,3),np.array(m.vertex_normals)[u],np.array(m.visual.uv)[u]
def model(f,P,TX,views,groups,names,sizemm=28):
    """P: [(id,mat,V,F,N,UV)]"""
    allv=np.vstack([p[2] for p in P]);lo,hi=allv.min(0),allv.max(0);c=(lo+hi)/2;s=sizemm/(hi-lo).max();D={}
    for i,mt,V,F,N,U in P: D.setdefault(i,[]).append((mt,(V-c)*s,F,N,U))
    out=[]
    for i,L in D.items():
        assert len({q[0] for q in L})==1,(i,{q[0] for q in L});o=0;v=[];ff=[];n=[];u=[]
        for _,V,F,N,U in L: v.append(V);ff.append(F+o);n.append(N);u.append(U);o+=len(V)
        U=np.vstack(u);U=np.c_[U[:,0],1-U[:,1]];out.append([i,np.vstack(v),np.vstack(ff),np.vstack(n),None,U,L[0][0]])
    for g in groups:
        S=[p for p in out if p[0] in g];V=np.vstack([p[1] for p in S]);N=np.vstack([p[3] for p in S]);o=np.cumsum([0]+[len(p[1]) for p in S]);F=np.vstack([p[2]+o[k] for k,p in enumerate(S)]);a=np.clip(bake(V,F,N,n=150,res=900),0,1)
        for k,p in enumerate(S): p[4]=.35+.65*a[o[k]:o[k+1]]
    assert all(p[4] is not None for p in out),[p[0] for p in out if p[4] is None]
    at={}
    for g in groups: at.update({k:v for k,v in anchors([(p[0],p[1],p[2]) for p in out if p[0] in g],views).items()})
    miss=[k for k,v in at.items() if len(v)==0];print('no anchor',miss);pack(A+f'data-les/model-{names}.bin.gz',[tuple(p[:6]) for p in out],at,{'tex':{p[0]:TX[p[6]] for p in out}});print([(k,len(v)) for k,v in at.items()]);return c,s
