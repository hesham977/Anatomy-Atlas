# Pelvis of a 25-year-old woman from high-resolution MRI: audreybyrd (Oklahoma State University, 2022), "Bony Pelvis, Supply, Organs from MRI", Sketchfab, CC BY 4.0.
# Reads the exported meshes (m.pkl), simplifies them, separates sides and named branches, and writes the 'pelvis_mri' layer of the female body.
import pickle,json,gzip,numpy as np,trimesh,fast_simplification as fs
from scipy.spatial import cKDTree
A='/home/claude/Anatomy-Atlas/'; OFF=np.array([-12.5,860,-60.])
D=pickle.load(open('/home/claude/mri/m.pkl','rb')); q=lambda v:np.c_[v[:,0],-v[:,1],-v[:,2]].astype(float)
OUT=[]
def vn(v,f):
    n=np.zeros_like(v); c=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]])
    for i in range(3): np.add.at(n,f[:,i],c)
    return n/(np.linalg.norm(n,axis=1)[:,None]+1e-12)
def get(k,t):
    v,f=D[k]; v=v.astype(np.float32)
    if t<len(f): v,f=fs.simplify(v,f,target_count=t)
    v=q(np.asarray(v)); f=np.asarray(f); m=trimesh.Trimesh(v,f,process=True); trimesh.smoothing.filter_taubin(m,iterations=6); 
    if m.volume<0: m.invert()
    if k in('iliac-artery-branches','lumbosacral-plexus'): m=trimesh.intersections.slice_mesh_plane(m,[0,-1,0],[0,166,0]); m.merge_vertices()
    return np.asarray(m.vertices),np.asarray(m.faces)
def add(id,n,v,f,nr,sel,col):
    g=f[sel]; 
    if len(g)<20: print('small',id,len(g)); return
    u,i=np.unique(g,return_inverse=True); OUT.append((id,n,v[u],i.reshape(-1,3),nr[u],col))
def lr(k,t,id,nl,col,c=None):
    v,f=get(k,t); nr=vn(v,f); x=v[f].mean(1)[:,0]; cc=trimesh.graph.connected_components(trimesh.Trimesh(v,f,process=False).face_adjacency,nodes=np.arange(len(f))); s=np.zeros(len(f),bool)
    for a in cc: s[a]=x[a].mean()>(c if c is not None else -3)
    add(id+'_R','Left '+nl,v,f,nr,s,col); add(id+'_L','Right '+nl,v,f,nr,~s,col)
B='#e3d6b2'; J='#a9cbd8'
lr('pelvis',34000,'MR_hip','hip bone',B); lr('femur',11000,'MR_fem','femur (proximal part)',B); lr('ovaries',9000,'MR_ov','ovary','#f0e2d2')
for k,id,n,t,c in(('sacrum','MR_sac','Sacrum and coccyx',15000,'#dccda6'),('L3','MR_L3','Third lumbar vertebra',7000,B),('L4','MR_L4','Fourth lumbar vertebra',7000,B),('L5','MR_L5','Fifth lumbar vertebra',8000,B),('bladder','MR_bl','Urinary bladder and urethra',11000,'#ecc878'),('rectum','MR_re','Rectum and anal canal',13000,'#c98d7c'),('vulva','MR_vu','Vulva and perineum',10000,'#dc98a4')): v,f=get(k,t); add(id,n,v,f,vn(v,f),np.ones(len(f),bool),c)
v,f=get('cartilage-joints',12000); nr=vn(v,f); c=v[f].mean(1); cc=trimesh.graph.connected_components(trimesh.Trimesh(v,f,process=False).face_adjacency,nodes=np.arange(len(f)))
for a in cc:
    m=c[a].mean(0); s=np.zeros(len(f),bool); s[a]=True; sd=('R','Left ') if m[0]>-3 else ('L','Right '); 
    if len(a)<50: continue
    if abs(m[0]+3)<12: add('MR_sym','Pubic symphysis (interpubic disc)',v,f,nr,s,J)
    elif m[2]<20: add('MR_si_'+sd[0],sd[1]+'sacro-iliac joint',v,f,nr,s,J)
    else: add('MR_hj_'+sd[0],sd[1]+'hip joint: articular cartilage',v,f,nr,s,J)
    print('joint',m.round(0),len(a))
v,f=get('intevertebral-discs',6000); nr=vn(v,f); c=v[f].mean(1); cc=sorted([a for a in trimesh.graph.connected_components(trimesh.Trimesh(v,f,process=False).face_adjacency,nodes=np.arange(len(f))) if len(a)>50],key=lambda a:-c[a][:,1].mean())
for a,n in zip(cc,('L3–L4','L4–L5','L5–S1')): s=np.zeros(len(f),bool); s[a]=True; add('MR_d'+n[-1]+n[1],f'Intervertebral disc {n}',v,f,nr,s,J)
# uterus with cervix, tubes and vagina form one mesh in the source: separated by position
v,f=get('uterus-and-tubes',16000); nr=vn(v,f); c=v[f].mean(1); xm=np.median(c[c[:,1]<-40][:,0]); up=c[:,1]>-22+(-(c[:,2]-10))*0
tl=(c[:,0]>21)&(c[:,1]>-25); tr=(c[:,0]<-29)&(c[:,1]>-25); va=(c[:,1]<-20-(12-c[:,2])*.0)&~tl&~tr&(c[:,2]<30+(-20-c[:,1])*.9); ut=~(tl|tr|va)
add('MR_ut','Uterus (body and cervix)',v,f,nr,ut,'#d9757b'); add('MR_va','Vagina',v,f,nr,va,'#e39aa2'); add('MR_tu_R','Left uterine tube',v,f,nr,tl,'#e88f86'); add('MR_tu_L','Right uterine tube',v,f,nr,tr,'#e88f86')
def branches(k,t,L):   # every face goes to the nearest named course
    v,f=get(k,t); nr=vn(v,f); c=v[f].mean(1); best=np.full(len(c),1e9); lab=np.full(len(c),-1)
    for i,(id,n,col,P,r) in enumerate(L):
        P=np.array(P,float); C=np.vstack([P[j]+(P[j+1]-P[j])*np.linspace(0,1,30)[:,None] for j in range(len(P)-1)]); d=cKDTree(C).query(c)[0]-r; m=d<best; best[m]=d[m]; lab[m]=i
    ids={}
    for i,(id,n,col,P,r) in enumerate(L): ids.setdefault(id,[n,col,np.zeros(len(c),bool)]); ids[id][2]|=lab==i
    for id,(n,col,s) in ids.items(): add(id,n,v,f,nr,s,col)
    print(k,'farthest face from its course mm',best.max().round(1))
R_='#d8382f'
L=[('MR_ao','Abdominal aorta (bifurcation)','#c22f28',[(2,172,46),(2,158,46)],10)]
for s,id,sn,X in((1,'R','Left',[(12,150),(19,125),(25,108),(32,85),(42,50),(55,10),(65,-20),(70,-40),(77,-62),(80,-85),(81,-165)]),(-1,'L','Right',[(-7,150),(-24,125),(-35,105),(-43,80),(-56,40),(-68,5),(-75,-22),(-80,-40),(-90,-65),(-95,-90),(-94,-165)])):
    z=[47,48,52,58,66,85,94,95,94,98,106]; P=[(x,y,zz) for (x,y),zz in zip(X,z)]
    L+=[('MR_ci_'+id,sn+' common iliac artery','#d8382f',P[:3],6),('MR_ei_'+id,sn+' external iliac artery','#e5564a',P[2:7],5),('MR_fa_'+id,sn+' femoral artery','#ef7f6c',P[6:],5),('MR_pf_'+id,sn+' deep artery of thigh (first part)','#f0a08c',[(s*(82 if s<0 else 78),-52 if s<0 else -58,90),(s*(100 if s<0 else 92),-68 if s<0 else -73,88)],2)]
    I=[(22,104,42),(20,88,34),(27,62,28),(41,28,20)] if s>0 else [(-28,104,42),(-24,88,34),(-36,58,24),(-51,12,4)]; L+=[('MR_ii_'+id,sn+' internal iliac artery and branches','#b5262f',I,6),('MR_ii_'+id,sn+' internal iliac artery and branches','#b5262f',[I[1],(I[1][0]-s*2,88,20)],3),('MR_ii_'+id,sn+' internal iliac artery and branches','#b5262f',[I[2],(s*39,47,9)],2)]
branches('iliac-artery-branches',18000,L)
Y='#f0d048'
L=[('MR_du','Dural sac and sacral nerve roots','#d9a93c',[(0,172,9),(0,120,5),(-1,92,-4),(-3,62,-36),(-4,30,-55),(-7,-10,-57)],8)]
for s,id,sn in((1,'R','Left'),(-1,'L','Right')):
    o=lambda P:[(s*x-(3 if s<0 else 0),y,z) for x,y,z in P]
    L+=[('MR_rl_'+id,sn+' lumbar nerve roots (L3–L5)','#f7e07a',o(P),2) for P in([(8,155,9),(20,140,13)],[(8,120,5),(20,109,12)],[(8,92,2),(22,78,8)])]
    L+=[('MR_fn_'+id,sn+' femoral nerve (from the lumbar plexus)',Y,o([(24,132,15),(28,112,22),(33,85,34),(42,45,54),(52,5,80),(60,-30,93),(64 if s>0 else 76,-58,95)]),5),('MR_lf_'+id,sn+' lateral cutaneous nerve of the thigh','#e8b84a',o([(36,112,20),(50,98,21),(64,84,28)]),2)]
    L+=[('MR_ls_'+id,sn+' lumbosacral trunk','#d6c04a',o([(27,92,14),(33,62,10),(42,25,6),(50,0,1)]),4),('MR_sp_'+id,sn+' sacral plexus (S1–S3)','#c8a23a',o([(8,76,-14),(15,60,-20),(26,48,-14),(42,36,-7),(54,27,-5)]),3),('MR_sp_'+id,sn+' sacral plexus (S1–S3)','#c8a23a',o([(10,45,-45),(18,28,-38),(32,12,-18),(48,-5,-4)]),4),('MR_sg_'+id,sn+' superior gluteal nerve','#f5e49a',o([(62,25,-5),(98,22,-5)]),3)]
    L+=[('MR_sn_'+id,sn+' sciatic nerve','#ffd23a',o([(56,-12,-2),(72,-28,-5),(82,-45,-9),(89,-85,-16),(88,-165,-14)]),6)]
    L+=[('MR_dr_'+id,sn+' posterior rami of sacral nerves','#bfae5a',o(P),2) for P in([(16,62,-36),(32,73,-31)],[(16,49,-46),(33,57,-44)],[(12,29,-56),(30,31,-55)],[(9,9,-55),(16,8,-52)])]
branches('lumbosacral-plexus',34000,L)
def write():
    buf=bytearray();E=[]
    def put(a):
        while len(buf)%4: buf.append(0)
        o=len(buf); buf.extend(a.tobytes()); return o
    for id,n,v,f,nr,col in OUT:
        v=(v+OFF)/1000; lo,hi=v.min(0),v.max(0); p=dict(id=id,n=n,c='',s='pelvis_mri',vc=len(v),ic=int(f.size)); p['po']=put(np.round((v-lo)/(hi-lo)*65535).astype(np.uint16)); p['no']=put(np.round(nr*127).astype(np.int8)); p['io']=put(f.astype(np.uint16)); p['b']=[round(float(x),4) for x in(*lo,*hi)]; p['q']=1; p['qb']=[round(float(x),6) for x in(*lo,*hi)]; p['i2']=1
        p['src']='MRI of a 25-year-old woman: audreybyrd, Oklahoma State University 2022, "Bony Pelvis, Supply, Organs from MRI" (CC BY 4.0), simplified and divided into parts'; p['col']=col; p['ds']='reproductive'
        if id.startswith('MR_lf'): p['a']='lateral femoral cutaneous nerve'
        E.append(p)
    assert len({p['id'] for p in E})==len(E); M=json.load(open(A+'data-female/manifest.json')); M['parts']=[p for p in M['parts'] if p['s']!='pelvis_mri']+E; z=gzip.compress(bytes(buf),9,mtime=0); fn='data-female/pelvis_mri.bin.gz'; open(A+fn,'wb').write(z); M['systems']['pelvis_mri']=dict(file=fn,raw=len(buf),gz=len(z),count=len(E)); json.dump(M,open(A+'data-female/manifest.json','w'),ensure_ascii=False,separators=(',',':')); print(len(E),sum(p['vc'] for p in E),len(z)/1e6)
write(); pickle.dump([(i,n,v,f,c) for i,n,v,f,nr,c in OUT],open('/home/claude/mri/p.pkl','wb'))
