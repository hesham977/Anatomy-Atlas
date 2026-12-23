import json,pickle,gzip,numpy as np,trimesh,runpy,sys
sys.argv=['x']; 
A='/home/claude/Anatomy-Atlas/'
G=pickle.load(open('m.pkl','rb'))
# constrained fit: no left-right shear (keeps the midline plane), from the same landmark pairs as fitm.py
ns={}; exec(open('fitm.py').read().split("Xc=np.array")[0].replace("print(","(lambda *a:None)("),ns)
X=np.array([x[0] for x in ns['X']]); Y=np.array([y[0] for y in ns['Y']])
ax,tx=np.polyfit(X[:,0],Y[:,0],1)
Q=np.c_[X[:,1:],np.ones(len(X))]; T2=np.linalg.lstsq(Q,Y[:,1:],rcond=None)[0]
ZA,ZB=1.0,0.0
def tf(v):
    o=np.empty_like(v); o[:,0]=ax*v[:,0]+tx; o[:,1:]=np.c_[v[:,1:],np.ones(len(v))]@T2; o[:,2]=ZA*o[:,2]+ZB; return o
_V=tf(np.vstack([G[k][0] for k in G if k.startswith('Allen_')])); z0,z1=_V[:,2].min(),_V[:,2].max(); ZA=(0.0697-0.002+0.1065-0.002)/(z1-z0); ZB=(-0.1065+0.002)-ZA*z0; print('ZA',ZA,ZB)
r=np.linalg.norm(tf(X)-Y,axis=1)*1000; print('fit ax',ax,tx,'\n',T2.round(3),'median mm',np.median(r).round(1),'max',r.max().round(1))
F={p['id']:p['n'] for p in json.load(open(A+'data-female/manifest.json'))['parts']}
M=json.load(open(A+'data/manifest.json')); M['parts']=[p for p in M['parts'] if p['s']!='brain_hra']
buf=bytearray(); P=[]
def put(a,al):
    while len(buf)%al: buf.append(0)
    o=len(buf); buf.extend(a.tobytes()); return o
allv=[]
for k in sorted(G):
    if not k.startswith('Allen_'): continue
    v=tf(G[k][0]).astype(np.float64); f=G[k][1]; n=F[k.replace('precentral_gyrus','primary_motor_cortex')]
    cx=v[:,0].mean(); side=k[-1]
    if n.startswith('Right') and cx>0.004 or n.startswith('Left') and cx<-0.004: print('SIDE?',k,n,cx)
    t=trimesh.Trimesh(v,f,process=False); nr=np.nan_to_num(np.asarray(t.vertex_normals)); lo=v.min(0); hi=v.max(0)
    q=np.round((v-lo)/np.maximum(hi-lo,1e-9)*65535).astype(np.uint16); i2=len(v)<65536
    p=dict(id='HB_'+k[6:],n=n,c='',s='brain_hra',vc=len(v),ic=int(f.size)); p['po']=put(q,4); p['no']=put(np.round(nr*127).astype(np.int8),4); p['io']=put(f.astype(np.uint16 if i2 else np.uint32),4)
    p['b']=[round(float(x),4) for x in(*lo,*hi)]; p['q']=1; p['qb']=[float(x) for x in(*lo,*hi)]; p['src']='HuBMAP Human Reference Atlas / Allen Human Reference Atlas 3D 2020 (CC BY 4.0), fitted'; p['ds']='nervous'
    if i2: p['i2']=1
    P.append(p); allv.append(v)
V=np.vstack(allv); lo,hi=V.min(0),V.max(0); print('fitted bbox',lo.round(4),hi.round(4),len(P))
z=gzip.compress(bytes(buf),9,mtime=0); open(A+'data/brain_hra.bin.gz','wb').write(z)
M['systems']['brain_hra']=dict(file='data/brain_hra.bin.gz',raw=len(buf),gz=len(z),count=len(P)); M['parts']+=P
json.dump(M,open(A+'data/manifest.json','w'),ensure_ascii=False,separators=(',',':')); print(len(z)/1e6,'MB')
# candidates to hide
skip=('nerve','ganglion','plexus','Tentorium','spinal','tract','chiasm','root','ramus','trunk','branch','cord')
rep=sorted({'Medulla oblongata'}^{p['n'] for p in M['parts'] if p['s']=='nervous' and not any(s in p['n'] for s in skip) and all(lo[i]-0.004<= (p['b'][i]+p['b'][i+3])/2 <=hi[i]+0.004 for i in range(3))})
print(len(rep),rep); json.dump(rep,open('rep.json','w'))
out=sorted({p['n'] for p in M['parts'] if p['s']=='nervous' and p['n'] not in rep and all(lo[i]-0.01<= (p['b'][i]+p['b'][i+3])/2 <=hi[i]+0.01 for i in range(3))}); print('KEPT inside',out)
sc=[p['b'] for p in M['parts'] if p['n'] in('Medulla oblongata','Pons','Cerebellum')]; print('bp3d med/pons/cereb',sc)
