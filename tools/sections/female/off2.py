from reg import *
from concurrent.futures import ProcessPoolExecutor
S=1.98
def ph(i):
    m=pm(i); g=P[i][...,1].astype(np.float32); g=np.where(m,g,0); mm=small(m,.66); gg=small(cv2.GaussianBlur(g,(0,0),1.2),.66); v=np.where(mm>.9,(gg-130)/60,0); return v,(mm>.5)
def ct(k):
    h=C[k].astype(np.float32); m=cm(k); f=np.where(h<-40,1.,np.where(h>250,.9,-1.)); f[h<-250]=-1.2; f=cv2.GaussianBlur(np.where(m,f,0).astype(np.float32),(0,0),1.2); return small(f,.72266),small(m,.72266)>.5
def best(i):
    a,ma=ph(i); 
    if ma.sum()<40: return i,None
    a=np.where(ma,a-a[ma].mean(),0); r=[]
    H,W=320,420; A=np.zeros((H,W),np.float32); A[:a.shape[0],:a.shape[1]]=a; FA=np.fft.rfft2(A); n=np.sqrt((A**2).sum())
    for o in range(-16,17):
        k=i+o
        if not 0<=k<1727: continue
        b,mb=ct(k)
        if mb.sum()<40: continue
        b=np.where(mb,b-b[mb].mean(),0); B=np.zeros((H,W),np.float32); B[:b.shape[0],:b.shape[1]]=b; c=np.fft.irfft2(FA*np.conj(np.fft.rfft2(B)),s=(H,W)); j=np.unravel_index(c.argmax(),c.shape); dy=j[0]-H if j[0]>H/2 else j[0]; dx=j[1]-W if j[1]>W/2 else j[1]
        r.append((float(c.max()/n/np.sqrt((B**2).sum())),o,dy*S,dx*S))
    return i,sorted(r)[-1]
if __name__=='__main__':
    with ProcessPoolExecutor(2) as ex: R=list(ex.map(best,range(4,1730,8)))
    np.save('off2.npy',np.array([(i,)+r for i,r in R if r])); print([(i+1001,r[1],round(r[0],2),round(r[2]),round(r[3])) for i,r in R if r])
