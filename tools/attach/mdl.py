import gzip,json,numpy as np
def dec(f):
    u=np.frombuffer(gzip.decompress(open(f,'rb').read()),'u1');hl=int.from_bytes(u[:4].tobytes(),'little');H=json.loads(u[4:4+hl].tobytes());n=H['nv'];o=4+hl
    def ch():
        nonlocal o
        lo=u[o:o+n*3].astype('i4').reshape(3,n);hi=u[o+n*3:o+n*6].astype('i4').reshape(3,n);o+=n*6;z=lo|hi<<8;return np.cumsum((z>>1)^-(z&1),1).T
    Q=ch();N=ch();lo=np.array(H['lo']);hi=np.array(H['hi']);P=lo+Q*(hi-lo)/16383;b=0;R=[];B=u[o:].tolist();p=0
    for g in H['g']:
        k,nv,nt=g[0],g[3],g[4];ix=np.empty(nt*3,'i8');nx=0
        for i in range(nt*3):
            r=s=0
            while True:
                c=B[p];p+=1;r|=(c&127)<<s;s+=7
                if not c&128:break
            if r:ix[i]=nx-r
            else:ix[i]=nx;nx+=1
        R.append((k,P[b:b+nv],ix.reshape(-1,3),N[b:b+nv]/127));b+=nv
    return H,R,(o+p)
