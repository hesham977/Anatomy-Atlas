import numpy as np,time,sys,onnxruntime as o,scipy.ndimage as nd,os
from ct import load
P=(96,128,160); 
def vol():
    if os.path.exists('ct15.npy'): return np.load('ct15.npy')
    ns,R=load(); zs=np.arange(1001,2883); V=np.zeros((len(zs),320,320),np.int16)-1024
    import cv2
    for n,r in zip(ns,R):
        a,px,_,c=r; a=np.where(a==0,0,a)-1024
        # to 1.5 mm grid, 480 mm field centred
        s=1.5/px; M=np.float32([[s,0,256-160*s+ (s-1)/2],[0,s,256-160*s+(s-1)/2]])
        V[n-1001]=cv2.warpAffine(cv2.blur(a.astype(np.float32),(2,2)) if s>1.9 else a.astype(np.float32),M,(320,320),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderValue=-1024)
    have=np.array(sorted(n-1001 for n in ns)); 
    for z in range(len(zs)):
        if z not in set(have): V[z]=V[have[np.abs(have-z).argmin()]]
    W=np.stack([V[min(int(i*1.5+k),len(zs)-1)] .astype(np.float32) for i in range(len(zs)*2//3) for k in (0,)])  # nearest, then smooth in z
    W=nd.gaussian_filter1d(W,0.5,axis=0).astype(np.int16); np.save('ct15.npy',W); return W
def run(V,path,nc,step=(72,96,120),z=None):
    so=o.SessionOptions(); so.intra_op_num_threads=2; S=o.InferenceSession(path,so)
    V=V[::-1,::-1,::-1].astype(np.float32); D=V.shape
    g=np.ones(P,np.float32)
    for ax,n in enumerate(P):
        w=np.exp(-0.5*((np.arange(n)-(n-1)/2)/(n/8))**2).clip(1e-3); g*=w.reshape([-1 if i==ax else 1 for i in range(3)])
    best=np.zeros((nc,)+D,np.float16) if np.prod(D)*nc*2<9e9 else None
    st=[]
    for ax in range(3):
        n=max(1,int(np.ceil((D[ax]-P[ax])/step[ax]))+1); st.append([int(round(v)) for v in np.linspace(0,max(0,D[ax]-P[ax]),n)])
    T=time.time();k=0;tot=np.prod([len(s) for s in st])
    for a in st[0]:
        for b in st[1]:
            for c in st[2]:
                k+=1; X=V[a:a+P[0],b:b+P[1],c:c+P[2]]
                if (X>-300).mean()<0.02: continue
                Y=S.run(None,{'input':X[None,None]})[0][0]; best[:,a:a+P[0],b:b+P[1],c:c+P[2]]+=(Y*g).astype(np.float16)
                if k%5==1: print(path,k,tot,round(time.time()-T),flush=True)
    L=best.argmax(0).astype(np.uint8); L[best.sum(0)==0]=0
    return L[::-1,::-1,::-1]
if __name__=='__main__':
    V=vol(); print(V.shape,V.min(),V.max())
