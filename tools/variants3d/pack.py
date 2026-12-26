import sys,json,gzip,hashlib,pickle,numpy as np,os
sys.path.insert(0,'/home/claude/v3d'); from lib import nrm
O=pickle.load(open('/home/claude/v3d/o1.pkl','rb'))+pickle.load(open('/home/claude/v3d/o2.pkl','rb'))
def pack():
    buf=bytearray(); parts=[]; tri=0
    for k,n,v,f,c in O:
        u,f=np.unique(f,return_inverse=True); v=v[u]/100; f=f.reshape(-1,3); a,z=v.min(0),v.max(0); q=np.round((v-a)/np.maximum(z-a,1e-9)*65535).astype('<u2'); no=np.clip(np.round(nrm(v,f)*127),-127,127).astype('i1'); assert len(v)<65536; tri+=len(f)
        pad=lambda m:buf.extend(b'\0'*(-len(buf)%m))
        pad(4); po=len(buf); buf.extend(q.tobytes()); pad(4); noo=len(buf); buf.extend(no.tobytes()); pad(4); io=len(buf); buf.extend(f.astype('<u2').tobytes())
        parts.append(dict(id='VAR_'+k,n=n,c='',s='variants_z',vc=len(v),ic=int(f.size),po=po,no=noo,io=io,b=[round(float(x),4) for x in(*a,*z)],q=1,qb=[float(x) for x in(*a,*z)],col=c,src='Original model for this atlas, Hesham N. Mustafa',i2=1))
    g=gzip.compress(bytes(buf),9,mtime=0); return g,parts,dict(file='data/variants_z.bin.gz',raw=len(buf),gz=len(g),count=len(parts),h=hashlib.md5(g).hexdigest()[:12])
if __name__=='__main__': g,p,s=pack(); print(s); print([x['n'] for x in p])
