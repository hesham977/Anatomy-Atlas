import json,gzip,hashlib,pickle,numpy as np,re,sys
sys.path.insert(0,'/home/claude/Anatomy-Atlas/tools/repro')
A='/home/claude/Anatomy-Atlas/'; src=open(A+'tools/repro/pack.py').read(); ns={'np':np}; i=src.index('def norm'); j=src.index('for body,d'); exec(src[i:j],ns); norm,crease=ns['norm'],ns['crease']
SRC='Drawn for this atlas (tools/repro): schematic teaching model fitted to this body'
M=json.load(open(A+'data-female/manifest.json')); S=M['systems']['repro_s']; f=A+'data-female/repro_s.bin.gz'; raw=gzip.decompress(open(f,'rb').read()); old=[p for p in M['parts'] if p['s']=='repro_s']; keep=[p for p in old if not p['id'].startswith('RK_')]
end=max([p[k]+p[c]*w for p in keep for k,c,w in(('po','vc',6),('no','vc',3),('io','ic',2))]); buf=bytearray(raw[:end]); new=[]
def put(a):
    while len(buf)%4: buf.append(0)
    o=len(buf); buf.extend(a.tobytes()); return o
for id,n,v,fa,col in pickle.load(open('clitoris.pkl','rb')):
    v,fa=crease(np.asarray(v)/1000,np.asarray(fa)) if id in() else (np.asarray(v)/1000,np.asarray(fa)); nr=norm(v,fa); lo,hi=v.min(0),v.max(0); p=dict(id=id,n=n,c='',s='repro_s',vc=len(v),ic=int(fa.size)); p['po']=put(np.round((v-lo)/np.maximum(hi-lo,1e-9)*65535).astype(np.uint16)); p['no']=put(np.round(nr*127).astype(np.int8)); p['io']=put(fa.astype(np.uint16)); p['b']=[round(float(x),4) for x in(*lo,*hi)]; p['q']=1; p['qb']=[round(float(x),6) for x in(*lo,*hi)]; p['i2']=1; p['src']=SRC; p['col']=col; p['ds']='reproductive'; new.append(p)
at=M['parts'].index(old[0]); M['parts']=[p for p in M['parts'] if p['s']!='repro_s']; M['parts'][at:at]=keep+new; z=gzip.compress(bytes(buf),9,mtime=0); open(f,'wb').write(z); S.update(raw=len(buf),gz=len(z),count=len(keep)+len(new),h=hashlib.sha256(z).hexdigest()[:12]); json.dump(M,open(A+'data-female/manifest.json','w'),ensure_ascii=False,separators=(',',':')); print(S)
