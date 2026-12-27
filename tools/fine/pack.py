"""writes the new layers arterial_d, venous_d, fascia_d, joints_d of both bodies, adds the persistent median artery to variants_z, and gives the heads of FDS and ECU their own names"""
import json,gzip,hashlib,pickle,re,os,numpy as np,trimesh,fast_simplification as fs
W='/home/claude/w/Anatomy-Atlas/'; R,WF=pickle.load(open('/home/claude/fine/all.pkl','rb')); pma=pickle.load(open('/home/claude/fine/pma.pkl','rb'))
def nrm(v,f):
    n=np.zeros_like(v); c=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]])
    for k in range(3): np.add.at(n,f[:,k],c)
    return n/np.maximum(np.linalg.norm(n,axis=1),1e-12)[:,None]
def app(buf,k,n,v,f,s,col=None,src=''):
    v=v/1000; a,z=v.min(0),v.max(0); q=np.round((v-a)/np.maximum(z-a,1e-9)*65535).astype('<u2'); no=np.clip(np.round(nrm(v*1000,f)*127),-127,127).astype('i1'); assert len(v)<65536; pad=lambda m:buf.extend(b'\0'*(-len(buf)%m))
    pad(4); po=len(buf); buf.extend(q.tobytes()); pad(4); noo=len(buf); buf.extend(no.tobytes()); pad(4); io=len(buf); buf.extend(f.astype('<u2').tobytes())
    p=dict(id=k,n=n,c='',s=s,vc=len(v),ic=int(f.size),po=po,no=noo,io=io,b=[round(float(x),4) for x in(*a,*z)],q=1,qb=[float(x) for x in(*a,*z)],src=src,i2=1); 
    if col: p['col']=col
    return p
def small(v,f):
    f=np.asarray(f); k=np.unique(f); r=np.zeros(len(v),int); r[k]=np.arange(len(k)); v,f=np.asarray(v)[k],r[f]
    return v.astype(float),f
SYS=lambda k:'skeletal_d' if re.match('CC|T3',k) else 'venous_d' if k.startswith('PVL') else 'joints_d' if k.startswith('MF') else 'fascia_d' if re.match('PUL|SYN|EXP|BUR',k) else 'arterial_d'
def ren(p):
    h={'1472':'Humeral head of ','1517':'Ulnar head of ','1475':'Humero-ulnar head of ','1499':'Radial head of '}
    m=re.match(r'(H_)?FJ(1472|1517|1475|1499)M?$',p['id'])
    if m and 'head' not in p['n']: p['n']=h[m[2]]+p['n'][0].lower()+p['n'][1:]; p['c']=''; return True
for d,L in (('data',R),('data-female',WF)):
    M=json.load(open(W+d+'/manifest.json')); M['parts']=[p for p in M['parts'] if not p['s'].endswith('_d') or (d=='data-female' and p['s']=='joints_d')]   # joints_d of the female body was drawn on her own bones by hand: never write it again
    print(d,'renamed',sum(bool(ren(p)) for p in M['parts']))
    by={}
    for x in L: by.setdefault(SYS(x[0]),[]).append(x)
    for s in ('arterial_d','venous_d','fascia_d','joints_d','skeletal_d'):
        if d=='data-female' and s=='joints_d': continue
        if s not in by: M['systems'].pop(s,None); continue
        buf=bytearray(); ps=[]
        for k,n,v,f,c in by[s]: v,f=small(v,f); ps.append(app(buf,'FD_'+k,n,v,f,s,c if s in ('fascia_d','skeletal_d') else None,'Drawn for this atlas on the bones, tendons and vessels of the model'+(' (female body: carried over from the male)' if d!='data' else '')))
        g=gzip.compress(bytes(buf),9,mtime=0); open(W+f'{d}/{s}.bin.gz','wb').write(g); M['systems'][s]=dict(file=f'{d}/{s}.bin.gz',raw=len(buf),gz=len(g),count=len(ps),h=hashlib.md5(g).hexdigest()[:12]); M['parts']+=ps; print(s,len(ps),len(g))
    if d=='data' and not any(p['id']=='VAR_pma' for p in M['parts']):
        fn=W+'data/variants_z.bin.gz'; buf=bytearray(gzip.decompress(open(fn,'rb').read())); v,f=pma; p=app(buf,'VAR_pma','Right persistent median artery (palmar type)',v,f,'variants_z','#ffd23f','Drawn for this atlas on the BodyParts3D body (CC BY 4.0)'); g=gzip.compress(bytes(buf),9,mtime=0); open(fn,'wb').write(g); i=max(i for i,q in enumerate(M['parts']) if q['s']=='variants_z'); M['parts'].insert(i+1,p); S=M['systems']['variants_z']; S.update(raw=len(buf),gz=len(g),count=S['count']+1,h=hashlib.md5(g).hexdigest()[:12]); print('variants',S)
    json.dump(M,open(W+d+'/manifest.json','w'),ensure_ascii=False,separators=(',',':'))
