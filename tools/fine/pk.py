"""packs the new parts for the two bodies: right and left, male; carried to the female body with the bones and muscles that have the same mesh in both"""
from br import *
F=Bd('df'); L=lambda n:n.replace('Right ','Left ').replace('right ','left ')
D=[x[:5] for x in pickle.load(open('digits_out.pkl','rb'))]; R=[]
fd=lambda n:n.replace('Intermetatarsal bursa of right foot, ','')
for k,n,v,f,c in D:
    if k.startswith('BUR'): n=k[-1:]; n={'1':'First','2':'Second','3':'Third','4':'Fourth'}[n]+' intermetatarsal bursa of right foot'
    n=n[0].upper()+n[1:]; R.append((k+'_R',n,v,f,c)); R.append((k+'_L',L(n),v*[-1,1,1],f[:,::-1],c))
R+=[(k+('' if k=='PVL' else '_R'),n,v,f,c) for k,n,v,f,c in pickle.load(open('ves_out.pkl','rb'))]+[(k+'_L',n,v,f,c) for k,n,v,f,c in pickle.load(open('ves_outL.pkl','rb'))]
try: R+=pickle.load(open('extra_out.pkl','rb'))
except FileNotFoundError: pass
R+=pickle.load(open('extra107.pkl','rb'))
A=[];C=[];S=[]; oth=[]; no=[]; bs=lambda n:'skel'
for x in B.X:
    if x['s'] not in('skeletal','muscular','muscular_z','joints_z','arterial_z','arterial'): continue
    y=F.I.get('H_'+x['id']) or F.I.get(x['id'])
    if not y: continue
    a,fa=B.m(x); b,fb=F.m(y)
    if len(a)!=len(b) or fa.shape!=fb.shape: continue
    if not (fa==fb).all():
        no.append(x['n']); oth.append((x,a,b)) if x['s']=='skeletal' else 0; continue
    A.append(a);C.append(b);S.append(np.full(len(a),{'skeletal':1,'arterial':2,'arterial_z':2}.get(x['s'],0)))
A=np.vstack(A);C=np.vstack(C);S=np.concatenate(S); KT=cKDTree(A); TR={'b':(A[S==1],C[S==1]),'a':(A[S==2],C[S==2]),'x':(A,C)}; TR={k:(p,q,cKDTree(p)) for k,(p,q) in TR.items()}; print('pairs',len(A),'other order',len(no),no[:6])
def warp(v,cl='b',k=400,sg=5.):
    """moving least squares (rotation and scale): every point follows the nearest surfaces that have the same mesh in both bodies"""
    P0,Q0,T=TR[cl]; k=min(k,len(P0)); d,j=T.query(v,k=k); 
    w=np.exp(-(d/(sg+d[:,:1]))**2)+1e-9; P=P0[j]; Q=Q0[j]; W=w/w.sum(1,keepdims=True); p0=(P*W[...,None]).sum(1); q0=(Q*W[...,None]).sum(1); p=P-p0[:,None]; q=Q-q0[:,None]
    K=np.einsum('nk,nki,nkj->nij',W,q,p); U,s_,Vt=np.linalg.svd(K); D=np.ones((len(v),3)); D[:,2]=np.sign(np.linalg.det(U@Vt)); Rm=(U*D[:,None])@Vt; sc=np.sqrt((W*(q**2).sum(2)).sum(1)/(W*(p**2).sum(2)).sum(1))
    o=q0+np.einsum('nij,nj->ni',Rm,v-p0)*sc[:,None]; r=np.linalg.norm(q-np.einsum('nij,nkj->nki',Rm,p)*sc[:,None,None],axis=2); return o,float(np.median((r*W).sum(1)))
ex=[]
for x,a,b in oth:                                      # bones whose points are stored in another order: carried by their neighbours, then fitted
    v=a[:: max(1,len(a)//2500)]; p=warp(v,'b',300,12)[0]; p+=b.mean(0)-p.mean(0); T=cKDTree(b); X_=np.c_[v,np.ones(len(v))]
    for it in range(60):
        d,j=T.query(p); g=d<np.quantile(d,.93); M=np.linalg.lstsq(np.c_[p[g],np.ones(g.sum())],b[j[g]],rcond=None)[0]; p=np.c_[p,np.ones(len(p))]@M
    d,j=T.query(p); ex.append((x['n'],round(float(d.mean()),2))); 
    if d.mean()<1.2: P0,Q0,_=TR['b']; TR['b']=(np.vstack([P0,v]),np.vstack([Q0,p]),None); TR['b']=(*TR['b'][:2],cKDTree(TR['b'][0]))
print('fitted',len(ex),[e for e in ex if e[1]>.8])
_e=[(B.m(a)[0],F.m('H_'+a)[0]) for a in('FJ1375','FJ1379','FJ1324','FJ1328')]; _p,_q=np.vstack([a for a,b in _e]),np.vstack([b for a,b in _e]); print('eyelids',[(len(a),len(b)) for a,b in _e]); TR['e']=(_p,_q,cKDTree(_p))
CFG=lambda k:('b',500,6.) if k[:2]=='CC' else ('e',400,5.) if k[:2]=='PA' else ('a',400,8.) if k[:2]=='IL' else ('x',900,14.) if k[:2]=='SU' else ('x',900,9.) if k[:2]=='MF' else ('b',500,6.)
W=[]; bad=[]
for k,n,v,f,c in R:
    if k=='PVL': continue
    q,e=warp(v,*CFG(k)); W.append((k,n,q,f,c)); 
    if e>.8: bad.append((k,round(e,1)))
print('local misfit > .8 mm',bad); pickle.dump((R,W),open('all.pkl','wb')); print(len(R),len(W),sum(len(x[3]) for x in R))
