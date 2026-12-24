# writes the parts into the two body files: 'reproductive' (whole organs) and 'repro_s' (sections and dissections for the study view)
import pickle,json,gzip,re,numpy as np
A='/home/claude/Anatomy-Atlas/'
SRC='Drawn for this atlas (tools/repro): schematic teaching model fitted to this body'
def norm(v,f):
    n=np.zeros_like(v); c=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]])
    for i in range(3): np.add.at(n,f[:,i],c)
    return n/(np.linalg.norm(n,axis=1)[:,None]+1e-12)
def crease(v,f,deg=38):   # hard edges on cut faces: split the vertices where neighbouring faces meet at a sharp angle
    fn=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]); ar=np.linalg.norm(fn,axis=1); f=f[ar>1e-10]; fn=fn[ar>1e-10]; u=fn/np.linalg.norm(fn,axis=1)[:,None]; ax=np.abs(u).argmax(1); k=np.where(np.abs(u).max(1)>.995,ax*2+(u[np.arange(len(u)),ax]>0)+1,0)
    key=f*8+k[:,None]; q,inv=np.unique(key,return_inverse=True); return v[q//8],inv.reshape(f.shape)
for body,d,fn in(('male','data/','male.pkl'),('female','data-female/','female.pkl')):
    P=pickle.load(open(fn,'rb')); M=json.load(open(A+d+'manifest.json')); inner=lambda i:not re.match('RD_|FJ',i) or re.match('RD_(blad|ur|cfw)',i)
    M['parts']=[p for p in M['parts'] if p['s'] not in('reproductive','repro_s')]
    for sysn,sel in(('reproductive',lambda i:not inner(i)),('repro_s',inner)):
        buf=bytearray(); E=[]
        def put(a):
            while len(buf)%4: buf.append(0)
            o=len(buf); buf.extend(a.tobytes()); return o
        for id,n,v,f,col in P:
            if not sel(id): continue
            if len(v)<4: print('skip',id); continue
            v,f=crease(np.asarray(v)/1000,np.asarray(f)); nr=norm(v,f); lo,hi=v.min(0),v.max(0); assert len(v)<65536
            p=dict(id=id,n=n,c='',s=sysn,vc=len(v),ic=int(f.size)); p['po']=put(np.round((v-lo)/np.maximum(hi-lo,1e-9)*65535).astype(np.uint16)); p['no']=put(np.round(nr*127).astype(np.int8)); p['io']=put(f.astype(np.uint16)); p['b']=[round(float(x),4) for x in(*lo,*hi)]; p['q']=1; p['qb']=[round(float(x),6) for x in(*lo,*hi)]; p['i2']=1; p['src']=SRC; p['col']=col
            if sysn=='repro_s': p['ds']='reproductive'
            E.append(p)
        assert len({p['id'] for p in E})==len(E); z=gzip.compress(bytes(buf),9,mtime=0); fnm=d+sysn+'.bin.gz'; open(A+fnm,'wb').write(z); M['parts']+=E; M['systems'][sysn]=dict(file=fnm,raw=len(buf),gz=len(z),count=len(E)); print(body,sysn,len(E),sum(p['vc'] for p in E),round(len(z)/1e6,2),'MB')
    json.dump(M,open(A+d+'manifest.json','w'),ensure_ascii=False,separators=(',',':'))
