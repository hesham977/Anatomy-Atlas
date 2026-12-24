# Brain sections: label volume (Allen Human Reference Atlas 3D 2020, 0.5 mm, CC BY 4.0) for the slice view, with the internal, external and extreme capsules
# separated from the forebrain white matter by their anatomical position (the source does not separate them), and the internal capsule as 3D parts for both bodies.
import numpy as np,json,gzip,pickle,re,os,glob
from scipy import ndimage as nd
from scipy.spatial import cKDTree
from skimage import measure
import trimesh
A='/home/claude/Anatomy-Atlas/'
a=np.load('/tmp/a.npy')[:146]; x0,y0,z0,R=pickle.load(open('/tmp/o.pkl','rb')); u=[int(i) for i in np.unique(a) if i]
N={i:R[i] for i in u}; I={n:k+1 for k,(i,n) in enumerate(N.items())}; names=[None]+list(N.values())
V=np.zeros(a.shape,np.uint8)
for k,i in enumerate(u): V[a==i]=k+1
V[144:]=V[143]   # the outermost medial voxels are a stray rim
org=np.array([-98+x0*.5,-134+y0*.5,-72+z0*.5])
has=lambda *s:np.isin(V,[I[n] for n in I if any(re.search(q,n) for q in s)])
WM=V==I['white matter of forebrain']
Lnt=has('putamen','globus pallidus'); Cau=has('head of caudate','body of caudate'); Tha=has('thalamus$','thalamus ?\\(','ventral posterior','midline nuclear complex','zona incerta','subthalamic','reuniens')&~has('hypothal')
Cla=has('^claustrum'); Ins=has('insular','limen insula'); Put=has('putamen')
Lc=nd.binary_closing(np.pad(Lnt,8),iterations=4)[8:-8,8:-8,8:-8]
def near(m):
    d,ix=nd.distance_transform_edt(~m,return_indices=True); return d*.5,ix
G=np.indices(V.shape).astype(np.float32)
def cosang(i1,i2):
    p=i1-G; q=i2-G; return (p*q).sum(0)/np.maximum(np.sqrt((p*p).sum(0)*(q*q).sum(0)),1e-6)
dL,iL=near(Lc); dC,iC=near(Cau); dT,iT=near(Tha)
M=Cau|Tha; dM,iM=near(M)
c=cosang(iL,iM); ic=WM&~Lc&(c<-.5)&(dL+dM<17)&(dL<11)&(dM<11)
ic=nd.gaussian_filter(ic.astype(np.float32),1.6)>.5; ic&=WM&~Lc; ic[(G[2]*.5+org[2]<-3)&(G[0]*.5+org[0]<-19.5)]=0   # below the lentiform only the medial part goes on into the cerebral peduncle
lb,n=nd.label(ic); sz=np.bincount(lb.ravel()); sz[0]=0; ic=lb==sz.argmax()
# limbs: anterior = between lentiform and caudate head, posterior = between lentiform and thalamus, genu = where the two meet at the apex of the globus pallidus
hd=has('head of caudate'); dH,_=near(hd); df=dH-dT
genu=ic&(np.abs(df)<2.6); ant=ic&(df<=-2.6); post=ic&(df>=2.6)
P,iP=near(Put); K,iK=near(Cla); S,iS=near(Ins)
ext=WM&(cosang(iP,iK)<-.4)&(P+K<5); exr=WM&(cosang(iK,iS)<-.3)&(K+S<6)&~ext
ext=(nd.gaussian_filter(ext.astype(np.float32),.8)>.42)&WM&~ic; exr=(nd.gaussian_filter(exr.astype(np.float32),.8)>.42)&WM&~ext&~ic
print('voxels mm3 ic',ic.sum()/8,'ant',ant.sum()/8,'genu',genu.sum()/8,'post',post.sum()/8,'ext',ext.sum()/8,'exr',exr.sum()/8)
new=['Anterior limb of internal capsule','Genu of internal capsule','Posterior limb of internal capsule','External capsule','Extreme capsule']
for n,m in zip(new,(ant,genu,post,ext,exr)): V[m]=len(names); names.append(n)
NB=len(names)      # labels up to here have a 3D part of their own
# finer names used in teaching: position rules inside a source structure
PAR={}; X_,Y_,Z_=(G[i]*.5+org[i] for i in range(3))
def split(src,name,cond):
    m=(V==names.index(src))&cond; V[m]=len(names); PAR[len(names)]=names.index(src); names.append(name); print('split',name,round(m.sum()/8),'mm3')
cc='corpus callosum'; split(cc,'Rostrum of corpus callosum',(Y_>8)&(Z_<1)&(Y_<27)); split(cc,'Genu of corpus callosum',Y_>17); split(cc,'Splenium of corpus callosum',Y_<-31); split(cc,'Trunk of corpus callosum',Y_<99)
fx='fornix'; split(fx,'Fimbria of hippocampus',(Z_<0)&(Y_<-12)); split(fx,'Column of fornix',(Y_>-8)&(Z_<14)); split(fx,'Crus of fornix',Y_<-22); split(fx,'Body of fornix',Y_<99)
split('septal nuclei','Septum pellucidum',Z_>3)
for q in ('midline nuclear complex','reuniens nucleus (medioventral nucleus) of thalamus'): split(q,'Interthalamic adhesion',X_>-1.6)
wm='white matter of forebrain'
dg=nd.distance_transform_edt(V!=names.index('Genu of corpus callosum'))*.5; ds=nd.distance_transform_edt(V!=names.index('Splenium of corpus callosum'))*.5
split(wm,'Forceps minor',(dg<11)&(Y_>24)&(Z_>-6)&(Z_<18)&(X_<-4)); split(wm,'Forceps major',(ds<15)&(Y_<-42)&(Z_>-4)&(Z_<20)&(X_<-3))
py=np.full(V.shape[2],np.nan)
for k in range(V.shape[2]):
    j=np.where(Lnt[:,:,k].any(0))[0]
    if len(j)>6: py[k]=j[0]*.5+org[1]
ic0=V==names.index('Posterior limb of internal capsule'); dp=nd.distance_transform_edt(~ic0)*.5
split('Posterior limb of internal capsule','Retrolenticular part of internal capsule',Y_<py[None,None,:]+1)
split(wm,'Retrolenticular part of internal capsule ',(Y_<py[None,None,:]+1)&(Y_>py[None,None,:]-7)&(dT<9)&(dp<7)&(Z_>-3)&(X_<-14)&(X_>-36))
json.dump(PAR,open('par.json','w')); np.save('V.npy',V); json.dump(dict(names=names,org=org.tolist()),open('names.json','w'))
norm=lambda t:re.sub(r'[^a-z]','',t.lower())
COL={r'^putamen$':'#d6453d',r'posteroventral putamen':'#e2736a',r'external segment of globus':'#f08a32',r'internal segment of globus':'#f7b75e',r'head of caudate':'#3f74e0',r'body of caudate':'#5f8df0',r'tail of caudate':'#86aaf5',r'^thalamus$':'#9a54c4',r'^claustrum$':'#19b5a5',r'ventricle|aqueduct|central canal':'#4d94bd'}
NEW={'Anterior limb of internal capsule':'#ffd84d','Genu of internal capsule':'#ff9d2e','Posterior limb of internal capsule':'#ffe98f','External capsule':'#cfe8b8','Extreme capsule':'#e8d3b0'}
SUB={'Septum pellucidum':'#b9a2d8','Interthalamic adhesion':'#c07ad0','Forceps minor':'#e9e2c4','Forceps major':'#e9e2c4','Retrolenticular part of internal capsule':'#f3e3a0','Retrolenticular part of internal capsule ':'#f3e3a0'}
def verts(p,buf):
    q=np.frombuffer(buf,np.uint16,p['vc']*3,p['po']).reshape(-1,3)/65535.; b=np.array(p['qb']); return b[:3]+q*(b[3:]-b[:3])
out=dict(dim=list(V.shape),org=org.tolist(),vox=.5,file='data/brain_vol.bin.gz',names=[],col=[],ids=[],m={},src='Allen Human Reference Atlas, 3D, 2020 (CC BY 4.0); internal, external and extreme capsules separated by position')
idm=None
surf={}
FA=['','Primary motor cortex (BA 4)','Premotor cortex (BA 6)','Supplementary motor area (BA 6)','BA 8 (includes the frontal eye field)','Prefrontal cortex (BA 9, 10, 46)','Orbitofrontal cortex (BA 11, 12, 47)','Broca (BA 44, 45)','Primary somatosensory cortex (BA 3, 1, 2)','Somatosensory association cortex (BA 5, 7)','Supramarginal gyrus (BA 40)','Angular gyrus (BA 39)','Primary auditory cortex (BA 41, 42)','Auditory association cortex (BA 22)','Wernicke (posterior BA 22)','Primary visual cortex (BA 17)','Visual association cortex (BA 18, 19)','Temporal association cortex (BA 20, 21, 37)','Temporal pole (BA 38)','Limbic lobe','Cerebellum']
_cu=V==I['cuneus']; _li=V==I['lingual gyrus']; _op=V==I['occipital pole']; _sm=lambda q:nd.distance_transform_edt(~q)*.5
_d=np.maximum(_sm(_cu),_sm(_li))   # small close to the calcarine sulcus, where the two gyri face each other
def func(n,m):
    x,y,z=m.T; z0=np.zeros(len(m),int); w=np.where
    c=lambda k:z0+k
    if re.search('cerebell',n): return c(20)
    if n=='precentral gyrus' or n.startswith('paracentral lobule, rostral'): return c(1)
    if n=='postcentral gyrus' or n.startswith('paracentral lobule, caudal'): return c(8)
    if n=='superior frontal gyrus': return w(y<8,w(np.abs(x)<9,3,2),w(y<24,4,5))
    if n=='middle frontal gyrus': return w(y<8,2,w((y<24)&(z>30),4,5))
    if re.search('inferior frontal gyrus',n): return c(7)
    if re.search('orbital|rectus',n): return c(6)
    if re.search('frontal pole|frontomarginal|rostral gyrus|^paracingulate',n): return w((n=='paracingulate gyrus')&(y<8),3,5)
    if re.search('supraparietal|precuneus',n): return c(9)
    if n=='supramarginal gyrus': return c(10)
    if n=='angular gyrus': return c(11)
    if n.startswith('transverse temporal'): return c(12)
    if n=='superior temporal gyrus': return w(y<-26,14,13)
    if n=='planum temporale': return c(14)
    if n=='planum polare': return c(13)
    if re.search('^(middle|inferior) temporal|fusiform',n) and 'occipital part' not in n: return c(17)
    if n=='temporal pole': return c(18)
    if n=='occipital pole': return w(np.abs(z)<9,15,16)
    if n in('cuneus','lingual gyrus'):
        j=((m-org)/.5).T; return w((nd.map_coordinates(_d,j,order=1,mode='nearest')<9)&(y<-60),15,16)
    if re.search('occipital',n): return c(16)
    if re.search('cingul|parahippo|isthmus|subcallosal|ambiens|perirhinal',n): return c(19)
    return None
br=np.pad(np.concatenate([V>0,(V>0)[::-1]],0)[:V.shape[0]+20],((20,0),(20,20),(20,20))); e=lambda m,r:nd.distance_transform_edt(m)>r
hull=~e(~br,14); hull=nd.distance_transform_edt(np.pad(hull,1))[1:-1,1:-1,1:-1]>14; DEP=nd.distance_transform_edt(hull)*.5
V0=V.copy()
for q in sorted(PAR,reverse=True): V0[V0==q]=PAR[q]
trees={i:cKDTree(np.argwhere(V0==i)[::2]*.5+org) for i in range(1,NB-5)}
cen={i:t.data.mean(0) for i,t in trees.items()}
for body,mf,sysn,pre in (('male','m0.json','brain_hra','HB_'),('female','f0.json','nervous','Allen_')):
    M=json.load(open(mf)); S=M['systems'][sysn]
    raw=b''.join(open(os.path.basename(S['file'])+(f'.{i}' if S.get('parts') else ''),'rb').read() for i in range(S.get('parts') or 1)); buf=bytearray(gzip.decompress(raw))
    P={p['id']:p for p in M['parts'] if p['id'].startswith(pre)}; out['m'][body]={}
    def vol_index(p):   # label with the nearest shape: used once to pair part ids with labels
        return None
    if body=='male':
        # pair by position (names on the source meshes are partly swapped): full fit on name matches first, then nearest shape
        nm={norm(names[i]):i for i in trees}; pr=[]
        for k,p in P.items():
            if k.endswith('_L'):
                b=norm(k[len(pre):-2]); h=[i for n,i in nm.items() if n==b or n.startswith(b) or b.startswith(n)]
                if len(h)==1: pr.append((k,h[0]))
        X=np.array([np.r_[verts(P[k],buf).mean(0),1] for k,i in pr]); Y=np.array([cen[i] for k,i in pr]); w=np.ones(len(X),bool)
        for _ in range(8):
            T=np.linalg.lstsq(X[w],Y[w],rcond=None)[0]; r=np.linalg.norm(X@T-Y,axis=1); w=r<max(4,np.median(r)*2.5)
        idm={}
        for k,p in P.items():
            if not k.endswith('_L'): continue
            v=np.c_[verts(p,buf),np.ones(p['vc'])]@T; best=[]
            for i,t in trees.items():
                if np.linalg.norm(cen[i]-v.mean(0))>30: continue
                q=t.data[::max(1,len(t.data)//300)]; best.append((t.query(v[::max(1,len(v)//300)])[0].mean()+cKDTree(v).query(q)[0].mean(),i))
            idm[k[len(pre):-2]]=min(best)[1]
        assert len(set(idm.values()))==141,len(set(idm.values()))
    for sd in 'LR':
        prs=[]
        for k,i in idm.items():
            kk=pre+k+'_'+sd
            if kk not in P: kk=pre+k.replace('precentral_gyrus','primary_motor_cortex')+'_'+sd
            prs.append((kk,i))
        W=[(verts(P[k],buf),i) for k,i in prs]
        X=np.array([np.r_[v.mean(0),1] for v,i in W]); Y=np.array([cen[i] for v,i in W]); T=np.linalg.lstsq(X,Y,rcond=None)[0]
        for it in range(6):    # refine on the surfaces of the parts
            A1=[];B1=[]
            for v,i in W:
                if 'white matter' in names[i]: continue
                v=v[::max(1,len(v)//150)]; m=np.c_[v,np.ones(len(v))]@T
                sf=surf.get(i)
                if sf is None: sf=surf[i]=cKDTree(np.argwhere((V0==i)&~nd.binary_erosion(V0==i))*.5+org)
                d,j=sf.query(m); ok=d<4; A1.append(np.c_[v,np.ones(len(v))][ok]); B1.append(sf.data[j][ok])
            A1=np.vstack(A1);B1=np.vstack(B1); T=np.linalg.lstsq(A1,B1,rcond=None)[0]; res=np.median(np.linalg.norm(A1@T-B1,axis=1))
        print(body,sd,'surface fit median mm',res.round(2)); out['m'][body][sd]=[[round(float(q),4) for q in row] for row in T.T]
    # world position where the two halves meet
    # names, colours, ids
    if body=='male':
        out['par']=PAR; out['nb']=NB
        inv={i:k for k,i in idm.items()}
        for i,n in enumerate(names):
            if not n: out['names'].append(''); out['col'].append('#000000'); out['ids'].append(''); continue
            if i>=NB: out['names'].append(n.strip()); out['col'].append(out['col'][PAR[i]] if n not in SUB else SUB[n]); out['ids'].append(''); continue
            if n in NEW: out['names'].append(n); out['col'].append(NEW[n]); out['ids'].append(n.lower().replace(' ','_')); continue
            p=P['HB_'+inv[i]+'_L']; out['names'].append(re.sub(r'^Right (\w)',lambda z:z[1].upper(),p['n']).replace(' (right half)','')); c=p['col']
            for rx,cc in COL.items():
                if re.search(rx,n): c=cc
            if n=='white matter of forebrain': c='#f3f1ea'
            out['col'].append(c); out['ids'].append(inv[i])
        lut={k:c for k,c in zip(out['ids'],out['col'])}
    for k,p in P.items():
        q=k[len(pre):-2].replace('primary_motor_cortex','precentral_gyrus'); p['col']=lut[q]
    def put(a,al):
        while len(buf)%al: buf.append(0)
        o=len(buf); buf.extend(a.tobytes()); return o
    # groove shading: how deep each surface point lies below the smooth outer envelope of the brain (0 = crown of a gyrus)
    for k,p in P.items():
        i=idm.get(k[len(pre):-2].replace('primary_motor_cortex','precentral_gyrus'))
        if i is None or not re.search(r'gyr|lobule|cuneus|pole|operc|cerebell|planum|cingul|fusiform',names[i]) or re.search('white|peduncle|nuclei',names[i]): continue
        T=np.array(out['m'][body][k[-1]]); m=np.c_[verts(p,buf),np.ones(p['vc'])]@T.T; j=(m-org)/.5+20
        d=nd.map_coordinates(DEP,j.T,order=1,mode='nearest'); cv=np.clip(1.0-.80*np.clip((d-.4)/6.5,0,1)**.8,0,1); p['co']=put(np.round(cv*255).astype(np.uint8),4); fa=func(names[i],m)
        if fa is not None: p['fa']=put(fa.astype(np.uint8),4)
    # 3D parts of the capsules
    M['parts']=[p for p in M['parts'] if not re.search('_capsule',p['id'])]
    at=max(i for i,p in enumerate(M['parts']) if p['s']==sysn)+1; add=[]
    for n in NEW:
        i=names.index(n); thin='capsule' in n and 'internal' not in n; f=nd.gaussian_filter(np.pad((V0==i).astype(np.float32),3),.7 if thin else 1.0); vv,ff,_,_=measure.marching_cubes(f,.34 if thin else .42); vv=(vv-3)*.5+org
        t=trimesh.Trimesh(vv,ff); t=max(t.split(only_watertight=False),key=lambda q:len(q.faces)); trimesh.smoothing.filter_taubin(t,iterations=12); t=t.simplify_quadric_decimation(face_count=min(len(t.faces),2600))
        for sd,sn in (('L','Right'),('R','Left')):
            T=np.array(out['m'][body][sd]); v=(t.vertices-T[:,3])@np.linalg.inv(T[:,:3]).T; g=trimesh.Trimesh(v,t.faces,process=True); g.fix_normals()
            if g.volume<0: g.invert()
            v=np.asarray(g.vertices); f=np.asarray(g.faces); nr=np.asarray(g.vertex_normals); lo,hi=v.min(0),v.max(0)
            p=dict(id=pre+n.lower().replace(' ','_')+'_'+sd,n=f'{sn} {n[0].lower()+n[1:]}',c='',s=sysn,vc=len(v),ic=int(f.size)); p['po']=put(np.round((v-lo)/(hi-lo)*65535).astype(np.uint16),4); p['no']=put(np.round(nr*127).astype(np.int8),4); p['io']=put(f.astype(np.uint16),4)
            p['b']=[round(float(x),4) for x in(*lo,*hi)]; p['q']=1; p['qb']=[float(x) for x in(*lo,*hi)]; p['src']='Allen Human Reference Atlas 3D 2020 (CC BY 4.0), separated from the forebrain white matter by position'; p['i2']=1; p['col']=NEW[n]
            if sysn=='brain_hra': p['ds']='nervous'
            add.append(p); print(p['n'],p['vc'],p['b'])
    M['parts'][at:at]=add; z=gzip.compress(bytes(buf),9,mtime=0); S.update(raw=len(buf),count=S['count']+len(add))
    if 'gz' in S: S['gz']=len(z)
    d=A+S['file']
    if S.get('parts'):
        c=-(-len(z)//S['parts'])
        for i in range(S['parts']): open(f'{d}.{i}','wb').write(z[i*c:(i+1)*c])
    else: open(d,'wb').write(z)
    json.dump(M,open(A+('data' if body=='male' else 'data-female')+'/manifest.json','w'),ensure_ascii=False,separators=(',',':'))
lv=np.isin(V0,[names.index(q) for q in names[1:NB] if 'lateral ventricle' in q]); tv=V0==I['third ventricle']; fv=np.argwhere(V0==I['fourth ventricle'])*.5+org
a1=np.argwhere(lv)*.5+org; b1=np.argwhere(tv&(Y_>-8))*.5+org; a1=a1[(a1[:,1]>-10)&(a1[:,2]<16)]; d1,j1=cKDTree(b1).query(a1); g=d1.argmin(); ivf=(a1[g]+b1[j1[g]])/2
out['pt']=dict(ivf=ivf.round(1).tolist(),lat=fv[fv[:,0].argmin()].round(1).tolist(),med=fv[fv[:,2]<np.percentile(fv[:,2],6)].mean(0).round(1).tolist()); print(out['pt'])
z=gzip.compress(V.transpose(2,1,0).tobytes(),9,mtime=0); open(A+out['file'],'wb').write(z)
out['fa']=FA; out['gz']=len(z); json.dump(out,open(A+'data/brain_vol.json','w'),ensure_ascii=False,separators=(',',':')); print('vol',len(z)/1e6,'MB',len(out['names']))
