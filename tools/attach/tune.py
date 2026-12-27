# second round of corrections, made on the packed files: python3 tune.py <folder data-les/attach>
# an area is a smooth function of the place (negative inside); triangles are cut along its zero line
import gzip,json,struct,sys,numpy as np,trimesh
def load(f):
    u=gzip.decompress(open(f,'rb').read());hl=struct.unpack('<I',u[:4])[0];H=json.loads(u[4:4+hl]);o=4+hl;n=H['nv'];a=np.frombuffer(u,np.uint8)
    def chan():
        nonlocal o
        z=(a[o:o+n*3].astype(np.int64)|a[o+n*3:o+n*6].astype(np.int64)<<8).reshape(3,n);o+=n*6
        return np.cumsum((z>>1)^-(z&1),axis=1).T
    Q=chan();N=chan();b=0;G={}
    for k,_,_,nv,nt in H['g']:
        I=np.empty(nt*3,np.int64);nx=0
        for i in range(nt*3):
            r=s=0
            while 1:
                c=u[o];o+=1;r|=(c&127)<<s;s+=7
                if not c&128: break
            if r: I[i]=nx-r
            else: I[i]=nx;nx+=1
        G[k]=(Q[b:b+nv],N[b:b+nv],I.reshape(-1,3));b+=nv
    return H,G
def anchors(V,N,f,k=5):
    from scipy.cluster.vq import kmeans2
    a=trimesh.Trimesh(V,f,process=False);cs=a.triangles_center;ar=a.area_faces;nn=N[f].mean(1);X6=np.hstack([cs,nn/(np.linalg.norm(nn,axis=1,keepdims=True)+1e-9)*18]);g=min(k,max(1,int(ar.sum()/90)+1),len(cs));lb=np.zeros(len(cs),int)
    if g>1: lb=kmeans2(X6,g,seed=3,minit='++')[1]
    O=[]
    for i in range(g):
        q=lb==i
        if not q.any() or ar[q].sum()<.06*ar.sum(): continue
        c=(cs[q]*ar[q,None]).sum(0)/ar[q].sum();j=np.nonzero(q)[0][np.linalg.norm(cs[q]-c,axis=1).argmin()];u=nn[j]/np.linalg.norm(nn[j]);O.append(np.r_[cs[j]+u*.15,u].round(3).tolist())
    return O
slug=lambda n,r:__import__('re').sub(r'[^a-z0-9]+','_',n.lower()).strip('_')+'_'+r
def run(path,ops):
    H,G=load(path);lo=np.array(H['lo']);hi=np.array(H['hi']);names={p[0]:(p[1],p[2]) for p in H['p']};key={};V=[];N=[];T=[];L=[];labs=[g for g in G if g!='occ']
    for li,k in enumerate(labs):
        Q,n,F=G[k];mp=np.empty(len(Q),np.int64)
        for i,(q,m) in enumerate(zip(Q.tolist(),n.tolist())):
            j=key.setdefault((*q,*m),len(V));mp[i]=j
            if j==len(V): V.append(q);N.append(m)
        T.append(mp[F]);L.append(np.full(len(F),li))
    V=lo+np.array(V)*(hi-lo)/16383;N=np.array(N)/127.;T=np.vstack(T);L=np.concatenate(L)
    def lab(k):
        if k=='bone': return 0
        s=slug(*k)
        if s not in labs: labs.append(s);names[s]=k
        return labs.index(s)
    for tgt,src,fn in ops:
        t=lab(tgt);S=[lab(s) for s in src]
        if fn is None: L[np.isin(L,S)]=t;continue
        f=np.asarray(fn(V[:,0],V[:,1],V[:,2],N),float);f=np.where(abs(f)<1e-6,1e-6,f);w=np.isin(L,S);ins=(f[T]<0);al=w&ins.all(1);cut=w&ins.any(1)&~ins.all(1);L[al]=t
        E={};nv=[];nn=[];nt=[];nl=[];base=len(V)
        def mid(i,j):
            k=(min(i,j),max(i,j))
            if k not in E:
                i,j=k;s=np.clip(f[i]/(f[i]-f[j]),.03,.97);E[k]=base+len(nv);nv.append(V[i]+(V[j]-V[i])*s);m=N[i]*(1-s)+N[j]*s;nn.append(m/(np.linalg.norm(m)+1e-9))
            return E[k]
        for (x,y,z),l in zip(T[cut].tolist(),L[cut].tolist()):
            a,b,c=f[x]<0,f[y]<0,f[z]<0
            if a==b: x,y,z=z,x,y
            elif a==c: x,y,z=y,z,x
            p,q=mid(x,y),mid(z,x);one,two=(t,l) if f[x]<0 else (l,t);nt+=[(x,p,q),(p,y,z),(p,z,q)];nl+=[one,two,two]
        T=np.vstack([T[~cut]]+([np.array(nt)] if nt else []));L=np.r_[L[~cut],np.array(nl,int)]
        if nv: V=np.vstack([V,nv]);N=np.vstack([N,nn])
    big=(hi-lo).max();pos=[];nor=[];ib=bytearray();O=[];at={};P=[]
    oq,on,of=G['occ'];parts=[(k,V,N,T[L==i]) for i,k in enumerate(labs) if (L==i).any()]+[('occ',lo+oq*(hi-lo)/16383,on/127.,of)]
    for k,v,n,F in parts:
        c=v[F].mean(1);o=np.lexsort((c[:,0],np.round(c[:,2]/big*30),np.round(c[:,1]/big*30)));adj=[[] for _ in F]
        for a,b in trimesh.Trimesh(v,F,process=False).face_adjacency.tolist(): adj[a].append(b);adj[b].append(a)
        seen=np.zeros(len(F),bool);order=[]
        for s in o.tolist():
            if seen[s]: continue
            st=[s];seen[s]=True
            while st:
                f=st.pop();order.append(f)
                for w in adj[f]:
                    if not seen[w]: seen[w]=True;st.append(w)
        Q=np.clip(np.round((v-lo)/(hi-lo)*16383),0,16383).astype(np.int32);Nq=np.round(n*127).astype(np.int32);mp={};nx=0
        for t in F[order].tolist():
            for x in t:
                j=mp.get(x)
                if j is None: mp[x]=nx;pos.append(Q[x]);nor.append(Nq[x]);nx+=1;d=0
                else: d=nx-j
                while d>127: ib.append((d&127)|128);d>>=7
                ib.append(d)
        O.append([k,0,0,nx,len(F)])
        if k not in('bone','occ'): at[k]=anchors(v,n,F);P.append([k,*names[k],round(float(trimesh.Trimesh(v,F,process=False).area))])
    A=np.array(pos);B=np.array(nor);z=lambda A:(lambda D:((D<<1)^(D>>31)))(np.diff(A,axis=0,prepend=0).astype(np.int32));H.update(nv=len(A),g=O,at=at,p=P);h=json.dumps(H,separators=(',',':')).encode();h+=b' '*(-len(h)%4)
    raw=len(h).to_bytes(4,'little')+h+b''.join((q&255).astype(np.uint8).T.tobytes()+(q>>8).astype(np.uint8).T.tobytes() for q in (z(A),z(B)))+bytes(ib)
    import os;os.path.exists(path) and os.remove(path);open(path,'wb').write(gzip.compress(raw,9,mtime=0));print(path,len(raw))
def border(P,x,y):      # distance to a line of points
    d=np.full(len(x),1e9)
    for a,b in zip(P,P[1:]):
        a=np.array(a,float);b=np.array(b,float);u=b-a;s=np.clip(((x-a[0])*u[0]+(y-a[1])*u[1])/(u@u),0,1);d=np.minimum(d,np.hypot(x-a[0]-u[0]*s,y-a[1]-u[1]*s))
    return d
hyp=np.hypot;MB=[(40,72),(47,58),(53,36),(52,5),(47,-25),(38,-52),(27,-76)];mid=lambda z:np.interp(z,[-18,-10,-2,6,12],[7,4.4,.2,-3,-4])
BF=('Long head of biceps femoris','o');ST=('Semitendinosus','o');SM=('Semimembranosus','o');NA=('Nasalis','o');PR=('Procerus','o');SC=('Semispinalis capitis','i');PS=('Psoas major','o');HG=('Hyoglossus','o');TH=('Thyrohyoid','i')
OPS={
# serratus anterior: a strip along the medial border, wider at the two angles; the rest of the fossa belongs to subscapularis
'scapula':[(('Subscapularis','o'),[('Serratus anterior','i')],lambda x,y,z,n:np.interp(y,[-85,-62,-45,45,58,80],[24,22,8,8,15,17])-border(MB,x,y))],
# upper lateral part of the ischial tuberosity: semimembranosus; lower medial part: long head of biceps and semitendinosus
'hip':[('bone',[SM],None),(SM,[BF],None),(SM,['bone'],lambda x,y,z,n:np.maximum(hyp((x-7)/8,(y+81)/11)-1,n[:,2]+.25)),(BF,[ST],lambda x,y,z,n:x-19)],
# procerus: nasal bone; nasalis: maxilla beside the nasal opening; semispinalis capitis: medial area between the nuchal lines
'skull':[('bone',[PR],None),(PR,[NA],None),(NA,['bone'],lambda x,y,z,n:np.maximum(hyp(hyp(x+15,y+65),(z-84)*.7)/4.6-1,.1-n[:,2])),(SC,['bone'],lambda x,y,z,n:np.maximum(hyp((x+16)/12.5,(z+75)/5.8)-1,(y+35)/9))],
'lumb':[('bone',[('Longissimus thoracis','i')],lambda x,y,z,n:-(x+10))],
'thor':[('bone',[PS],lambda x,y,z,n:.4-abs(n[:,1])),(PS,['bone'],lambda x,y,z,n:np.maximum.reduce([hyp((y+131)/9,(z-32)/8)-1,(x+9)/5,abs(n[:,1])-.6]))],
'hyoid':[(HG,['bone'],lambda x,y,z,n:np.maximum.reduce([mid(z)-y+.2,(n[:,0]+.2)*6,-15.5-z,z-9,x+6])),(TH,['bone'],lambda x,y,z,n:np.maximum.reduce([y-mid(z)+.6,(n[:,0]+.1)*6,-9-z,z-7,x+6]))]}
if __name__=='__main__':
    for k in (sys.argv[2:] or OPS): run(f'{sys.argv[1]}/{k}.bin.gz',OPS[k])
