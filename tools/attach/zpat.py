from base import *; import pickle
Z=pickle.load(open('z.pkl','rb')); ZB=pickle.load(open('zb.pkl','rb')); M=np.load('zM.npy'); ap=lambda M,v: np.c_[v,np.ones(len(v))]@M
B=[(x['n'],raw(x)[0]) for x in X if x['s']=='skeletal' and 'tooth' not in x['n']]; B=[(n,v) for n,v in B if 'disc' not in n]; BC=np.array([np.r_[v.min(0),v.max(0)] for _,v in B])
def samp(v,f,n): m=trimesh.Trimesh(v,f,process=False); return m.sample(n,seed=1) if m.area>0 else v
XB={x['n']+x['id']:x for x in X if x['s']=='skeletal' and 'tooth' not in x['n']}; BL=[x for x in X if x['s']=='skeletal' and 'tooth' not in x['n'] and 'disc' not in x['n']]; BP=[samp(*raw(x),4000) for x in BL]; BT=[cKDTree(p) for p in BP]
zb={}
for n,(v,f) in ZB.items():
    if re.search(r'disc|tooth|teeth|molar|incisor|canine|cartilage of ear',n,re.I): continue
    w=ap(M,v); c=np.r_[w.min(0),w.max(0)]; sc=np.abs(BC-c).sum(1); cand=np.argsort(sc)[:4]; s=samp(w,f,1500); best=None
    for k in cand:
        T=np.eye(4)[:,:3].copy(); p=s.copy()
        for it in range(25):
            d,j=BT[k].query(p); g=d<np.percentile(d,90); A=np.c_[s[g],np.ones(g.sum())]; 
            if it<12:
                a,b=s[g],BP[k][j[g]]; ca,cb=a.mean(0),b.mean(0); U,S,Vt=np.linalg.svd((a-ca).T@(b-cb)); R=U@np.diag([1,1,np.sign(np.linalg.det(U@Vt))])@Vt; T=np.vstack([R,cb-ca@R])
            else: T=np.linalg.lstsq(A,BP[k][j[g]],rcond=None)[0]
            p=ap(T,s)
        d1=np.median(BT[k].query(p)[0]); d2=np.median(cKDTree(p).query(BP[k])[0]); e=max(d1,d2)
        if best is None or e<best[0]: best=(e,k,T)
    zb[n]=(best,s)
bad=[(n,round(b[0],1),BL[b[1]]['n']) for n,(b,_) in zb.items() if b[0]>2.2]; print(len(zb),'poor',len(bad),bad[:40])
good=[n for n in zb if zb[n][0][0]<=4 and not re.search('Malleus|Incus|Stapes|Skeletal|cells',n)]; allp=np.vstack([zb[n][1] for n in good]); own=np.repeat(np.arange(len(good)),[len(zb[n][1]) for n in good]); KT=cKDTree(allp); out={}
for n,(v,f) in Z.items():
    if not len(f): continue
    w=ap(M,v); d,j=KT.query(w); o=own[j]; u,cn=np.unique(o,return_counts=True); parts=[]
    q=np.zeros_like(w)
    for b in u: g=o==b; q[g]=ap(zb[good[b]][0][2],w[g])
    out[n]=(q,f,BL[zb[good[u[cn.argmax()]]][0][1]]['n'],float(np.median(d)))
pickle.dump(out,open('zout.pkl','wb'))
A={x['id'][3:]:x for x in X if x['s']=='attach_z'}; key=lambda n: re.sub(r'\W+','_',re.sub(r'\.([oe])(\d*)\.?([lr]?)$',lambda x:f'_{x[1]}{x[2]}_{x[3].upper()}',n)).strip('_')
e=[(np.median(cKDTree(raw(A[key(n)])[0]).query(q)[0]),n) for n,(q,f,b,d) in out.items() if key(n) in A and n.endswith('r')]; print('check vs atlas',np.percentile([x[0] for x in e],[25,50,75,90,97]).round(1),sorted(e)[-12:])
