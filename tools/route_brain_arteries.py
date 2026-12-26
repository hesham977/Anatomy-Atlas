# surface arteries of the woman's brain: centre lines taken from the present meshes, led again through the free space between the gyri, and drawn as tubes with the same calibre
import sys,os; WR='w' in sys.argv
src=open('brfix.py').read(); exec(src[:src.index("M0={")]); NQ,NN=a[o].copy(),nn[o].copy()
import scipy.sparse as sp; from scipy.sparse.csgraph import dijkstra,connected_components; from scipy import ndimage as nd; from skimage.graph import MCP_Geometric
from grow import tubem
J=json.load(open('/home/claude/sec/names.json')); Vol=np.load('/home/claude/sec/V.npy'); ORG=np.array(J['org']); VM=json.load(open('/home/claude/Anatomy-Atlas/data/brain_vol.json'))['m']['female']
i0=int(round(-ORG[0]*2)); H=Vol[:i0+1]>0; B=np.concatenate([H,H[:-1][::-1]],0); B=np.pad(B,((0,0),(8,8),(8,8))); OR=ORG-[0,4,4]; FREE=~B; CL=nd.distance_transform_edt(FREE)*.5; DEP=nd.distance_transform_edt(B)*.5
MT={s:(np.array(VM[s])[:,:3],np.array(VM[s])[:,3]) for s in'LR'}; IN={s:np.linalg.inv(a) for s,(a,_) in MT.items()}
def mm(v): # body -> brain mm, x signed (- right)
    v=np.asarray(v,float); r=v[:,0]<mx; o=np.zeros_like(v)
    for s,m_,sg in(('L',r,1),('R',~r,-1)): a,b=MT[s]; q=v[m_]@a.T+b; q[:,0]*=1; o[m_]=np.c_[q[:,0]*sg,q[:,1:]]
    return o
def body(q):
    q=np.asarray(q,float); w=np.clip(q[:,0:1]*.25+.5,0,1); a=lambda s,sg:(np.c_[q[:,0]*sg,q[:,1:]]-MT[s][1])@IN[s].T; return a('L',1)*(1-w)+a('R',-1)*w
z=np.vstack([F.b.mesh(i)[0] for i in ids[:6]]); print('there and back, mm',np.abs(body(mm(z))-z).max()*1000)
ix=lambda q:np.clip(np.round((np.asarray(q)-OR)*2).astype(int),0,np.array(B.shape)-1)
SUR=[i for i in sur]; NODES=[];RAD=[];PART=[];ED=[]; ME={}
root=np.array([0,-5,-22.])
for i in SUR:
    v,f=F.b.mesh(i); f=np.asarray(f,int); q=mm(v); u,iv=np.unique(np.round(q,2),axis=0,return_inverse=True); iv=iv.ravel(); f=iv[f]; q=np.zeros((len(u),3)); np.add.at(q,iv,mm(v)); q/=np.bincount(iv)[:,None]
    E=np.vstack([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]); E=np.unique(np.sort(E[E[:,0]!=E[:,1]],1),axis=0); n=len(q); G=sp.coo_matrix((np.linalg.norm(q[E[:,0]]-q[E[:,1]],axis=1)+1e-4,(E[:,0],E[:,1])),shape=(n,n)).tocsr(); G=G+G.T; nc,lab=connected_components(G); N0=len(NODES)
    for c in range(nc):
        k=np.where(lab==c)[0]
        if len(k)<12: continue
        s0=k[np.linalg.norm(q[k]-root,axis=1).argmin()]; D=dijkstra(G,indices=s0); b=np.floor(np.where(np.isfinite(D),D,0)/1.6).astype(int); m=np.isin(E[:,0],k)&(b[E[:,0]]==b[E[:,1]]); G2=sp.coo_matrix((np.ones(m.sum()),(E[m,0],E[m,1])),shape=(n,n)); _,l2=connected_components(G2,directed=False); ul,li=np.unique(l2[k],return_inverse=True); st=len(NODES)
        C=np.zeros((len(ul),3)); np.add.at(C,li,q[k]); C/=np.bincount(li)[:,None]; R=np.bincount(li,np.linalg.norm(q[k]-C[li],axis=1))/np.bincount(li); NODES+=list(C); RAD+=list(R); PART+=[i]*len(ul); mp=np.full(n,-1); mp[k]=li+st; e=mp[E[np.isin(E[:,0],k)]]; e=e[e[:,0]!=e[:,1]]; ED+=list(map(tuple,np.unique(np.sort(e,1),axis=0)))
X=np.array(NODES); R=np.array(RAD); PART=np.array(PART); print(len(X),'nodes',len(ED),'edges')
# joints between shells and parts
T=cKDTree(X); N=len(X); G=sp.coo_matrix((np.linalg.norm(X[[a for a,_ in ED]]-X[[b for _,b in ED]],axis=1),tuple(zip(*ED))),shape=(N,N)).tocsr(); G=G+G.T; deg=np.diff(G.indptr); nc,lab=connected_components(G); print('trees',nc)
ends=np.where(deg<=1)[0]; JO=[]
for e in ends:
    for j in sorted(T.query_ball_point(X[e],4.5),key=lambda j:np.linalg.norm(X[j]-X[e])):
        if lab[j]!=lab[e] and np.linalg.norm(X[j]-X[e])<R[e]+R[j]+1.6: JO.append((e,j)); break
print('joints',len(JO))
W=[(a,b) for a,b in ED]+JO; G=sp.coo_matrix((np.maximum(np.linalg.norm(X[[a for a,_ in W]]-X[[b for _,b in W]],axis=1),1e-3),tuple(zip(*W))),shape=(N,N)).tocsr(); G=(G+G.T).tocsr(); G=sp.csgraph.minimum_spanning_tree(G); G=(G+G.T).tocsr(); deg=np.diff(G.indptr)
# prune twigs shorter than 2.2 mm that end free (bins at forks)
al=np.ones(N,bool)
for _ in range(2):
    deg=np.array([al[G.indices[G.indptr[a]:G.indptr[a+1]]].sum() if al[a] else 0 for a in range(N)])
    for e in np.where((deg==1)&al)[0]:
        pth=[e]; p=-1; c=e; L=0
        while True:
            nb=[b for b in G.indices[G.indptr[c]:G.indptr[c+1]] if al[b] and b!=p]
            if len(nb)!=1 and c!=e: break
            if not nb: break
            p,c=c,nb[0]; L+=np.linalg.norm(X[p]-X[c]); pth.append(c)
            if L>2.6: break
        if L<2.6 and len(pth)>1 and deg[pth[-1]]>2: al[pth[:-1]]=False
nb=lambda a:[b for b in G.indices[G.indptr[a]:G.indptr[a+1]] if al[b]]; deg=np.array([len(nb(a)) if al[a] else 0 for a in range(N)]); key=np.where((deg!=2)&al)[0]; print('kept nodes',al.sum(),'forks and ends',len(key))
def bur(Q): return DEP[tuple(ix(Q).T)]
sd=np.array([side[p] for p in PART]); print('centre line in tissue deeper than 0.5 mm: %.0f%%, 1.5 mm: %.0f%%'%(100*(bur(X[al])>.5).mean(),100*(bur(X[al])>1.5).mean()))
fp=np.argwhere(CL>=.7); FT=cKDTree(fp/2+OR); fq=fp[:,0]/2+OR[0]; KS={s:(cKDTree((fp/2+OR)[(fq*s>.2)]) if s else FT) for s in(-1,0,1)}
Y=X.copy(); AT=cKDTree(mm(anc)); fixd=AT.query(X)[0]<R+.8; print('held at the carotid and vertebral arteries',(fixd&al).sum())
for a in key:
    if fixd[a]: continue
    s=sd[a]; T3=KS[s]; d,j=T3.query(X[a]); 
    if CL[tuple(ix(X[a]))]<min(R[a]+.1,.7) or (s and X[a,0]*s<.2): Y[a]=T3.data[j]
big=[(round(float(np.linalg.norm(Y[a]-X[a])),1),P[PART[a]]['n'],X[a].round(0).tolist()) for a in key]; print(sorted(big,reverse=True)[:12]); print('forks moved: median %.1f, 95%% %.1f, most %.1f mm'%tuple(np.percentile(np.linalg.norm(Y[key]-X[key],axis=1),[50,95,100])))
done=set(); CH=[]; 
for a in key:
    for b in nb(a):
        c=[a,b]
        while deg[c[-1]]==2: n_=[x for x in nb(c[-1]) if x!=c[-2]]; c.append(n_[0])
        k=(min(c[0],c[-1]),max(c[0],c[-1]),min(c[1],c[-2]))
        if k in done: continue
        done.add(k); CH.append(c)
print('courses',len(CH)); OUT={}; bad0=bad1=tot=0; LEN=[];SH=[]
for c in CH:
    P0=X[c]; s=int(np.sign(sd[c].sum())); a,b=Y[c[0]],Y[c[-1]]; r=float(np.median(R[c])); Q0=np.vstack([a,P0[1:-1],b]); L0=np.linalg.norm(np.diff(Q0,axis=0),axis=1).sum()
    if len(c)<=3 or L0<4: Q=np.vstack([a,b]) if np.linalg.norm(a-b)>.3 else None
    else:
        lo=np.maximum(ix(Q0.min(0))-16,0); hi=np.minimum(ix(Q0.max(0))+17,B.shape); sl=tuple(slice(p,q) for p,q in zip(lo,hi)); g=np.stack(np.meshgrid(*[np.arange(p,q) for p,q in zip(lo,hi)],indexing='ij'),-1)/2+OR; dd=cKDTree(P0).query(g.reshape(-1,3))[0].reshape(g.shape[:3]); cl=CL[sl]
        co=np.where(FREE[sl],1+4*np.clip(min(r,1.2)+.3-cl,0,2),45+10*np.minimum(DEP[sl],3))+.35*np.maximum(dd-1.5,0)**1.5+.25*np.maximum(cl-r-1.6,0)
        if s: co=co+np.where(g[...,0]*s<.2,60,0)
        M=MCP_Geometric(co); st=tuple(np.clip(ix(a)-lo,0,np.array(co.shape)-1)); en=tuple(np.clip(ix(b)-lo,0,np.array(co.shape)-1)); M.find_costs([st],[en]); Q=(np.array(M.traceback(en))+lo)/2+OR
        Q[0],Q[-1]=a,b; Q=nd.gaussian_filter1d(Q,2.2,axis=0,mode='nearest'); Q[0],Q[-1]=a,b
    if Q is None: continue
    t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]; n=max(3,int(t[-1]/1.1)); u=np.linspace(0,t[-1],n); Q=np.c_[[np.interp(u,t,Q[:,k]) for k in range(3)]].T
    rr=np.interp(np.linspace(0,1,n),np.linspace(0,1,len(c)),nd.gaussian_filter1d(nd.median_filter(R[c],5,mode='nearest'),1.5,mode='nearest')); rr=np.clip(rr,.28,2.2); LEN.append((t[-1],np.linalg.norm(np.diff(nd.gaussian_filter1d(P0,1.5,axis=0,mode='nearest'),axis=0),axis=1).sum() if len(c)>3 else L0)); SH.append(np.linalg.norm(cKDTree(P0).query(Q)[0])); tot+=n; bad1+=(bur(Q)>.5).sum()
    pt=collections.Counter(PART[c]).most_common(1)[0][0]; OUT.setdefault(pt,[]).append((Q,rr))
print('new course in tissue deeper than 0.5 mm: %.1f%%'%(100*bad1/tot),'length new/old %.2f'%(sum(a for a,_ in LEN)/sum(b for _,b in LEN)),'parts',len(OUT),'of',len(SUR),[P[i]['n'] for i in SUR if i not in OUT])
pickle.dump((OUT,X,R,PART,al),open('/tmp/brroute.pkl','wb'))

for i in SUR:
    if i in OUT: continue
    k=np.where(PART==i)[0]; q=X[k]; o=np.argsort(np.linalg.norm(q-root,axis=1)); q=q[o]; q=FT.data[FT.query(q)[1]] if len(q)>1 else q; q=nd.gaussian_filter1d(q,1.2,axis=0,mode='nearest') if len(q)>3 else q
    if len(q)>1: OUT[i]=[(q,np.clip(R[k][o],.28,1.2))]
ALL=np.vstack([q for L in OUT.values() for q,_ in L]); AR_=np.concatenate([r for L in OUT.values() for _,r in L]); AA=cKDTree(ALL)
# deep branches stay; a short piece joins each to the trunk that moved
for i in ids:
    if i in SUR or i in OUT: continue
    v=mm(F.b.mesh(i)[0]); oldT=cKDTree(X[al]); d,_=oldT.query(v); 
    if d.min()>3.5: continue
    k=np.where(d<d.min()+.8)[0]; c=v[k].mean(0); g,j=AA.query(c); 
    if .8<g<9: OUT.setdefault('+'+i,[]).append((np.vstack([ALL[j],(ALL[j]+c)/2,c]),np.array([.5,.45,.4])))
print('joining pieces',sum(1 for i in OUT if i[0]=='+'))
TN=cKDTree(NQ)
def out(Q,r):   # keeps the tube just outside her own gyri
    k=np.r_[True,np.linalg.norm(np.diff(Q,axis=0),axis=1)>.05]; Q,r=Q[k],np.asarray(r)[k]
    if len(Q)<2: return None
    C=body(Q); r=r/1000
    if len(C)>3:
        w=np.clip(np.minimum(np.arange(len(C)),np.arange(len(C))[::-1])/2.,.0,1)[:,None]
        for it in range(14):
            ins=np.abs(wn(C,Va,Ta))>.5; d,j=TN.query(C); sd_=np.where(ins,-d,d); need=np.clip(.8*r+.0001-sd_,0,.002); D=NN[j]*need[:,None]*.6
            if need.max()<2e-4: break
            D=nd.gaussian_filter1d(D,1.,axis=0,mode='nearest'); C=C+D*w; C[1:-1]+=w[1:-1]*.12*((C[:-2]+C[2:])/2-C[1:-1])
    return C,r
M={}
for i,L in OUT.items():
    L=[x for x in (out(*z) for z in L) if x]
    if not L: print('nothing left',i); continue
    V=[];T_=[];n=0
    for Q,r in L:
        v,f=tubem(Q,r,10 if r.max()>.0009 else 8); assert np.isfinite(v).all(),i; vo=(v[f[:,0]]*np.cross(v[f[:,1]],v[f[:,2]])).sum(); f=f if vo>0 else f[:,::-1]; V.append(v);T_.append(f+n);n+=len(v)
    M[i]=(np.vstack(V),np.vstack(T_))
print('vertices',sum(len(v) for v,_ in M.values()),'before',sum(P[i]['vc'] for i in SUR)); q=np.vstack([v[::5] for i,(v,_) in M.items()]); print('new tubes in her own brain meshes: %.1f%%'%(100*(np.abs(wn(q,Va,Ta))>.5).mean()),'before: %.1f%%'%(100*np.mean(np.concatenate([np.abs(wn(np.asarray(F.b.mesh(i)[0],float)[::15],Va,Ta))>.5 for i in SUR]))))
if WR:
    for i in ids:
        if i in M: v,f=M[i]
        elif '+'+i in M:
            v0,f0=F.b.mesh(i); v,f=M['+'+i]; v,f=np.vstack([v0,v]),np.vstack([np.asarray(f0,int),f+len(v0)])
        else: continue
        F.comp[i]=[dict(v=v,f=f,no=np.round(vnorm(v,f)*127).astype(np.int8))]
    F.write('/home/claude/Anatomy-Atlas/','arterial_h')
