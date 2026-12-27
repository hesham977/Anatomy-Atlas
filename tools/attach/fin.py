from reg import *; import gzip,json,sys
OUT='/home/claude/w/Anatomy-Atlas/data-les/attach'; os.makedirs(OUT,exist_ok=True)
def smf(m,s,it): return smooth(m,s.astype(float),it)
def slug(k): return re.sub(r'[^a-z0-9]+','_',k[0].lower()).strip('_')+'_'+k[1]
def partition(sc):
    d=pickle.load(open(f'sc_{sc}.pkl','rb')); V,F,Nn=d['m']; m=trimesh.Trimesh(V,F,process=False); R=final(sc,d); K=list(R); n=len(V); A=m.area/n; it=int(max(3,min(10,4/A)))
    f=np.zeros((len(K)+1,n),np.float32)
    for i,k in enumerate(K): f[i+1]=smf(m,R[k],it)
    f[0]=1-f[1:].sum(0); small=np.array([0]+[R[k].sum()*A for k in K]); 
    for i in range(1,len(f)):
        if small[i]<60: f[i]*=1.25
    lab=f.argmax(0); 
    for i,k in enumerate(K):
        if (lab==i+1).sum()<.5*R[k].sum(): q=R[k]; lab[q]=i+1; f[i+1][q]=np.maximum(f[i+1][q],f[:,q].max(0)+.05)
    # cut every triangle along the borders of the fields
    a,b,c=F.T; same=(lab[a]==lab[b])&(lab[b]==lab[c]); T=[F[same]]; TL=[lab[a][same]]; NV=[V];NN=[Nn];nx=n; E={}; XV=[];XN=[];tt=[];tl=[]
    def mid(i,j):
        nonlocal nx
        k=(i,j) if i<j else (j,i)
        if k in E: return E[k]
        i,j=k; p,q=lab[i],lab[j]; ga=f[p,i]-f[q,i]; gb=f[q,j]-f[p,j]; t=np.clip(ga/max(ga+gb,1e-9),.08,.92); XV.append(V[i]+(V[j]-V[i])*t); w=Nn[i]*(1-t)+Nn[j]*t; XN.append(w/(np.linalg.norm(w)+1e-9)); E[k]=nx; nx+=1; return E[k]
    for x,y,z in F[~same].tolist():
        l=(lab[x],lab[y],lab[z])
        if len(set(l))==3:
            p,q,r=mid(x,y),mid(y,z),mid(z,x); XV.append((V[x]+V[y]+V[z])/3); w=Nn[x]+Nn[y]+Nn[z]; XN.append(w/np.linalg.norm(w)); o=nx; nx+=1
            for v,e1,e0,L_ in ((x,p,r,l[0]),(y,q,p,l[1]),(z,r,q,l[2])): tt+=[(v,e1,o),(v,o,e0)]; tl+=[L_,L_]
        else:
            if l[0]==l[1]: x,y,z=z,x,y
            elif l[0]==l[2]: x,y,z=y,z,x
            p,q=mid(x,y),mid(z,x); tt+=[(x,p,q),(p,y,z),(p,z,q)]; tl+=[lab[x],lab[y],lab[y]]
    T=np.vstack(T+([np.array(tt)] if tt else [])); TL=np.r_[TL[0],np.array(tl,int)]; V2=np.vstack([V]+([np.array(XV)] if XV else [])); N2=np.vstack([Nn]+([np.array(XN)] if XN else []))
    return V2,N2,T,TL,K,m
def anchors(m,V,N,f,k=5):
    a=trimesh.Trimesh(V,f,process=False); cs=a.triangles_center; ar=a.area_faces; nn=N[f].mean(1); from scipy.cluster.vq import kmeans2
    X6=np.hstack([cs,nn/np.linalg.norm(nn,axis=1,keepdims=True)*18]); g=min(k,max(1,int(ar.sum()/90)+1),len(cs)); lb=np.zeros(len(cs),int)
    if g>1: lb=kmeans2(X6,g,seed=3,minit='++')[1]
    O=[]
    for i in range(g):
        q=lb==i
        if not q.any() or ar[q].sum()<.06*ar.sum(): continue
        c=(cs[q]*ar[q,None]).sum(0)/ar[q].sum(); j=np.nonzero(q)[0][np.linalg.norm(cs[q]-c,axis=1).argmin()]; u=nn[j]/np.linalg.norm(nn[j]); O.append(np.r_[cs[j]+u*.15,u].round(3).tolist())
    return O
def write(sc):
    V,N,T,TL,K,m=partition(sc); c=(V.min(0)+V.max(0))/2; V=V-c; pos=[];nor=[];ib=bytearray();G=[];at={}; lo,hi=V.min(0),V.max(0); big=(hi-lo).max()
    occ=fs.simplify((np.array(m.vertices)-c).astype(np.float32),np.array(m.faces,np.int32),target_count=9000,agg=5); parts=[('bone',V,T[TL==0],N)]+[(slug(k),V,T[TL==i+1],N) for i,k in enumerate(K) if (TL==i+1).any()]+[('occ',occ[0].astype(float),occ[1],np.zeros((len(occ[0]),3))+[0,0,1])]
    for i,v,F,n in parts:
        q=v[F].mean(1); o=np.lexsort((q[:,0],np.round(q[:,2]/big*30),np.round(q[:,1]/big*30))); mp={}; nx=0; adj=[[] for _ in F]
        for a,b in trimesh.Trimesh(v,F,process=False).face_adjacency: adj[a].append(b);adj[b].append(a)
        seen=np.zeros(len(F),bool);order=[]
        for s in o:
            if seen[s]: continue
            st=[s];seen[s]=True
            while st:
                f=st.pop();order.append(f)
                for w in adj[f]:
                    if not seen[w]: seen[w]=True;st.append(w)
        Q=np.clip(np.round((v-lo)/(hi-lo)*16383),0,16383).astype(np.int32); Nq=np.round(n*127).astype(np.int32)
        for t in F[order].tolist():
            for x in t:
                j=mp.get(x)
                if j is None: mp[x]=nx;pos.append(Q[x]);nor.append(Nq[x]);nx+=1;d=0
                else: d=nx-j
                while d>127: ib.append((d&127)|128);d>>=7
                ib.append(d)
        G.append([i,0,0,nx,len(F)])
        if i not in('bone','occ'): at[i]=anchors(m,V,N,F)
    P=np.array(pos);Nn=np.array(nor); z=lambda A:(lambda D:((D<<1)^(D>>31)))(np.diff(A,axis=0,prepend=0).astype(np.int32)); a,b=z(P),z(Nn)
    H=json.dumps({'lo':lo.round(4).tolist(),'hi':hi.round(4).tolist(),'c':c.round(2).tolist(),'nv':len(P),'g':G,'at':at,'p':[[slug(k),k[0],k[1],round(float(trimesh.Trimesh(V,T[TL==i+1],process=False).area))] for i,k in enumerate(K) if (TL==i+1).any()]},separators=(',',':')).encode(); H+=b' '*(-len(H)%4)
    raw_=len(H).to_bytes(4,'little')+H+b''.join((q&255).astype(np.uint8).T.tobytes()+(q>>8).astype(np.uint8).T.tobytes() for q in (a,b))+bytes(ib); f=f'{OUT}/{sc}.bin.gz'; open(f,'wb').write(gzip.compress(raw_,9,mtime=0)); print(sc,len(P),sum(g[4] for g in G),'regions',len(at),os.path.getsize(f),flush=True)
if __name__=='__main__':
    for s in (sys.argv[1:] or SC): write(s)
