"""reads and writes the model streams, so that parts can be divided or added without the original scan"""
import gzip,json,numpy as np
def read(f):
    u=gzip.open(f).read(); n=int.from_bytes(u[:4],'little'); H=json.loads(u[4:4+n]); o=4+n; N=H['nv']; A=np.frombuffer(u,np.uint8)
    def ch():
        nonlocal o
        lo=A[o:o+3*N].reshape(3,N).astype(np.int32); hi=A[o+3*N:o+6*N].reshape(3,N).astype(np.int32); o+=6*N; z=lo|hi<<8; return np.cumsum((z>>1)^-(z&1),axis=1).T
    Q,M=ch(),ch(); L={}; b=0; ib=u[o:]; p=0
    for k,_,_,nv,nt in H['g']:
        ix=np.empty(nt*3,np.int64); nx=0
        for i in range(nt*3):
            r=0;s=0
            while 1:
                c=ib[p]; p+=1; r|=(c&127)<<s; s+=7
                if c<128: break
            if r: ix[i]=nx-r
            else: ix[i]=nx; nx+=1
        L[k]=(Q[b:b+nv],M[b:b+nv],ix.reshape(-1,3)); b+=nv
    return H,L
def write(f,H,L):
    pos=[];nor=[];ib=bytearray();G=[]
    for k,(Q,M,F) in L.items():
        mp={};nx=0;od=[]
        for v in F.ravel().tolist():
            j=mp.get(v)
            if j is None: mp[v]=nx; nx+=1; od.append(v); c=0
            else: c=nx-j
            while c>127: ib.append((c&127)|128); c>>=7
            ib.append(c)
        pos.append(Q[od]);nor.append(M[od]);G.append([k,0,0,nx,len(F)])
    z=lambda A:(lambda D:((D<<1)^(D>>31)))(np.diff(A,axis=0,prepend=0).astype(np.int32)); a,b=z(np.vstack(pos)),z(np.vstack(nor)); H=dict(H,nv=len(a),nt=int(sum(g[4] for g in G)),g=G); h=json.dumps(H,separators=(',',':')).encode()
    open(f,'wb').write(gzip.compress(len(h).to_bytes(4,'little')+h+b''.join((q&255).astype(np.uint8).T.tobytes()+(q>>8).astype(np.uint8).T.tobytes() for q in(a,b))+bytes(ib),9,mtime=0))
