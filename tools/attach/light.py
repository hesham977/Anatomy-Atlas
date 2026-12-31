import sys,glob,json,gzip,os;sys.path[:0]=['.']   # mdl.py (reads the packed files) and ao.py (light by depth images) stand beside it
import numpy as np;from mdl import dec;from ao import bake
R="data-les/";S=json.load(open(R+'attach/single.json'))
def put(f,H,o,A):
    u=gzip.decompress(open(f,'rb').read());hl=int.from_bytes(u[:4],'little');H['ao']=1;h=json.dumps(H,separators=(',',':'),ensure_ascii=False).encode();h+=b' '*(-len(h)%4)
    w=np.clip(np.round(A*255),0,255).astype('i4');open(f,'wb').write(gzip.compress(len(h).to_bytes(4,'little')+h+u[4+hl:o]+(np.diff(w,prepend=0)&255).astype('u1').tobytes(),9,mtime=0))
def one(f):
    H,P,o=dec(f);
    if H.get('ao'): return
    st=np.cumsum([0]+[len(p[1]) for p in P]);n=st[-1];V=np.vstack([p[1] for p in P]);N=np.vstack([p[3] for p in P]);F=np.vstack([p[2]+st[i] for i,p in enumerate(P) if p[0]!='occ']);A=np.ones(n);res=600 if len(F)<60000 else 900
    k=np.unique(F);
    def run(F):
        k=np.unique(F);m=np.full(n,-1);m[k]=np.arange(len(k));return k,bake(V[k],m[F],N[k],110,res,bias=np.ptp(V[k],0).max()*.004)
    k,a=run(F);A[k]=a;g=os.path.basename(f)[:-7]
    if '/attach/' in f:
        idx={p[0]:i for i,p in enumerate(P)}
        for e in S:
            if e['g']!=g: continue
            Q=[]
            for kk,q in e['r'].items():
                if kk not in idx or kk=='occ': continue
                i=idx[kk];T=P[i][2]
                for j in range(0,len(q),2): Q.append(T[q[j]:q[j]+q[j+1]]+st[i])
            if Q: k,a=run(np.vstack(Q));A[k]=a
    put(f,H,o,A);print(g,len(F),np.percentile(A[k],[5,50]).round(2),flush=True)
L=sorted(glob.glob(R+'plates/*.gz')+glob.glob(R+'attach/*.gz'),key=os.path.getsize)
from concurrent.futures import ProcessPoolExecutor
with ProcessPoolExecutor(2) as ex: list(ex.map(one,L))
