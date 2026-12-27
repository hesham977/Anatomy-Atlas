# puts the corrected areas into the layer "Muscle attachments" of the two bodies, right and left (raw layout of the manifest)
import json,re,gzip,hashlib,sys,numpy as np,trimesh,fast_simplification as fs
from scipy.spatial import cKDTree
from scipy.interpolate import RBFInterpolator
from fin import partition
A='/home/claude/w/Anatomy-Atlas/'
SET={'scapula':['Levator scapulae i','Rhomboid minor i','Rhomboid major i','Supraspinatus o','Subscapularis o','Serratus anterior i','Teres major o'],'femur':['Pectineus i','Adductor longus i','Adductor magnus i','Gluteus medius i'],'humerus':['Pectoralis major i'],'hip':['Gluteus minimus o','Long head of biceps femoris o','Semimembranosus o','Semitendinosus o','Tensor fasciae latae o','Adductor magnus o','Gluteus medius o'],'foot':['Flexor digitorum brevis o','Abductor hallucis o']}
BN={'scapula':'scapula','femur':'femur','humerus':'humerus','hip':'hip bone','foot':'calcaneus'}
D={'data':(json.load(open('idx.json')),'raw'),'data-female':(json.load(open('idxf.json')),'rawf')}
def g(b,x): f=D[b][1]; return np.fromfile(f'{f}/{x["i"]}.v','<f4').reshape(-1,3).astype(float),np.fromfile(f'{f}/{x["i"]}.f','<u4').reshape(-1,3).astype(int)
def bone(b,n,side):
    # every mesh of the target body that belongs to this bone
    s={'R':'right','L':'left'}[side]; Vs=[];Fs=[];o=0
    for x in D[b][0]:
        if not x['s'].startswith('skeletal'): continue
        q=x['n'].lower()
        if s in q and (n in q or (n=='hip bone' and b=='data-female' and re.search('ilium|ischium|pubis|acetab|pelvi|hip|iliac|ischi|pubic',q))) and 'cartilage' not in q: v,f=g(b,x); Vs.append(v);Fs.append(f+o);o+=len(v)
    return trimesh.Trimesh(np.vstack(Vs),np.vstack(Fs),process=False)
NEW={}
src={x['id']:x for x in D['data'][0] if x['s']=='attach_z'}
for sc,keys in SET.items():
    V,N,T,TL,K,m=partition(sc); K=[f'{a} {r}' for a,r in K]; B0=bone('data',BN[sc],'R'); tr=cKDTree(B0.vertices)
    for b in D:
        dst={x['id']:x for x in D[b][0] if x['s']=='attach_z'}
        for side in 'RL':
            B=bone(b,BN[sc],side); SS=np.array([-1.,1,1]) if side=='L' else np.ones(3)
            tp,ti=trimesh.sample.sample_surface(B,60000,seed=1); tn=B.face_normals[ti]; KT=cKDTree(np.c_[tp,tn*12])
            if (b,side)==('data','R'): warp=lambda P,N_:(P,N_)
            else:
                m0,_=trimesh.sample.sample_surface(B0,6000,seed=2); n0=B0.face_normals[_]; P0=m0*SS; N0=n0*SS
                lo,hi=np.percentile(P0,[1,99],axis=0); tl,th=np.percentile(tp,[1,99],axis=0); k0=(th-tl)/(hi-lo); M=np.vstack([np.diag(k0),tl-lo*k0]); H=np.c_[P0,np.ones(len(P0))]
                def rot(M,N_): q=N_@np.linalg.inv(M[:3]).T; return q/np.linalg.norm(q,axis=1,keepdims=True)
                for it in range(60):
                    Y=H@M; d,j=KT.query(np.c_[Y,rot(M,N0)*12]); ok=d<np.percentile(d,85); M=np.linalg.lstsq(H[ok],tp[j[ok]],rcond=None)[0]
                Y=H@M; NY=rot(M,N0); print(sc,b,side,'after affine',np.percentile(np.linalg.norm(tp[KT.query(np.c_[Y,NY*12])[1]]-Y,axis=1),[50,95]).round(2)); fs_=[]
                for sm in (400,120,40):
                    d,j=KT.query(np.c_[Y,NY*12]); r=tp[j]-Y; i=np.nonzero(d<np.percentile(d,93))[0][::2]; f=RBFInterpolator(Y[i],r[i],neighbors=60,smoothing=sm,kernel='linear'); fs_.append(f); Y=Y+f(Y)
                print('   after bending',np.percentile(np.linalg.norm(tp[KT.query(np.c_[Y,NY*12])[1]]-Y,axis=1),[50,95]).round(2))
                def warp(P,N_,M=M,fs_=fs_,SS=SS):
                    Z=np.c_[P*SS,np.ones(len(P))]@M; q=rot(M,N_*SS)
                    for f in fs_: Z=Z+f(Z)
                    return Z,q
            for k in keys:
                t=T[TL==K.index(k)+1]; u,iv=np.unique(t,return_inverse=True); v=V[u]; f=iv.reshape(-1,3)
                if len(f)>1500: v,f=fs.simplify(v.astype(np.float32),f.astype(np.int32),target_count=1500,agg=1); v=v.astype(float)
                n0=np.array(trimesh.Trimesh(v,f,process=False).vertex_normals); w,nw=warp(v,n0); d,j=KT.query(np.c_[w,nw*12],k=6); W_=1/(np.linalg.norm(tp[j]-w[:,None],axis=2)+.2)**2; c=(tp[j]*W_[...,None]).sum(1)/W_.sum(1)[:,None]; d=np.linalg.norm(c-w,axis=1); bn=tn[j[:,0]]; o=c+bn*4; loc,ir,_t=B.ray.intersects_location(o,-bn,multiple_hits=True); h=np.full(len(c),9.); D_=np.linalg.norm(loc-o[ir],axis=1); np.minimum.at(h,ir,D_); h[h>8]=4; c=o-bn*h[:,None]; 
                q=trimesh.Trimesh(c,f if side=='R' else f[:,::-1],process=False); n=np.array(q.vertex_normals); 
                pos=c+n*.35; nm=k[:-2]+(': origin' if k[-1]=='o' else ': insertion')+(' (right)' if side=='R' else ' (left)')
                print('  ',b,nm,'snap med/95',np.round(np.percentile(d,[50,95]),1),'normal ok',round(float(((n*bn).sum(1)>.3).mean()),2),'mm2',round(q.area)); 
                if not(b=='data-female' and sc=='foot'): Fq=np.array(q.faces); fl=(q.face_normals*bn[Fq].mean(1)).sum(1)<0; Fq[fl]=Fq[fl][:,::-1]; NEW[(b,nm)]=(c+bn*.45,Fq,bn)
if '-w' in sys.argv:
    for b in D:
        mf=json.load(open(A+b+'/manifest.json')); buf=bytearray(); done=0
        idx={x['id']:x for x in D[b][0] if x['s']=='attach_z'}
        def al(k):
            while len(buf)%k: buf.append(0)
        for p in mf['parts']:
            if p['s']!='attach_z': continue
            if (b,p['n']) in NEW: P,F,N=NEW[(b,p['n'])]; done+=1
            else: P,F=g(b,idx[p['id']]); N=np.array(trimesh.Trimesh(P,F,process=False).vertex_normals)
            P=P/1000; lo,hi=P.min(0),P.max(0); hi=np.maximum(hi,lo+1e-6); Q=np.round((P-lo)/(hi-lo)*65535).astype('<u2'); 
            for x in('sh','nx','co'): p.pop(x,None)
            p['vc']=len(P);p['ic']=F.size;p['i2']=1; al(4); p['po']=len(buf); buf+=Q.tobytes(); p['no']=len(buf); buf+=np.round(N*127).astype('i1').tobytes(); al(4); p['io']=len(buf); buf+=F.astype('<u2').tobytes(); p['qb']=[round(float(x),6) for x in [*lo,*hi]]; p['b']=[round(float(x),4) for x in [*lo,*hi]]
        z=gzip.compress(bytes(buf),9,mtime=0); open(A+b+'/attach_z.bin.gz','wb').write(z); s=mf['systems']['attach_z']; s.pop('z',None); s.update(raw=len(buf),gz=len(z),h=hashlib.sha256(z).hexdigest()[:12]); json.dump(mf,open(A+b+'/manifest.json','w'),ensure_ascii=False,separators=(',',':')); print(b,'replaced',done,len(z))
