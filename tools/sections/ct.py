import subprocess,numpy as np,struct,glob,os
from concurrent.futures import ThreadPoolExecutor
def rd(p):
    b=subprocess.run(['gzip','-dc',p],capture_output=True).stdout
    if len(b)<527704: return None
    a=np.frombuffer(b[-524288:],'>i2').reshape(512,512).astype(np.int16)
    F=lambda o: struct.unpack('>f',b[o:o+4])[0]
    return a,F(2444),F(2428),[round(F(o),1) for o in (2520,2532,2544,2548,2552,2556)]
def load(d='fct'):
    ps=sorted(glob.glob(d+'/*.Z')); ns=[int(os.path.basename(p)[:4]) for p in ps]
    with ThreadPoolExecutor(2) as ex: R=list(ex.map(rd,ps))
    return ns,R
if __name__=='__main__':
    ns,R=load(); last=None
    print(len(ns),'bad',[n for n,r in zip(ns,R) if r is None])
    for n,r in zip(ns,R):
        if r is None: continue
        k=(round(r[1],4),r[2],r[3][0]-0,)
        kk=(round(r[1],4),r[2])
        if kk!=last: print(n,r[1:]); last=kk
