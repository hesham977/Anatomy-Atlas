import numpy as np,cv2,scipy.ndimage as nd
P=np.load('ph66.npy',mmap_mode='r'); C=np.load('duhu.npy',mmap_mode='r'); print(P.shape,C.shape)
S=1.98 # mm work grid
def tm(i):  # tissue mask on photo
    p=P[i].astype(np.int16); r,b,g=p[...,2],p[...,0],p[...,1]
    m=((r>b+6)&(r>40)).astype(np.uint8); m[:, :0]=0
    return m
def clean(m,k=5):
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((k,k),np.uint8)); m=nd.binary_fill_holes(m); return m
def pm(i):
    m=clean(tm(i)); l,n=nd.label(m); 
    if n==0: return m
    s=nd.sum(m,l,range(1,n+1)); keep=[k+1 for k in range(n) if s[k]>max(60,0.02*s.max())]; return np.isin(l,keep)
def cm(k):
    m=(C[k]>-350).astype(np.uint8); m[425:]=0; return clean(m,5)
def small(m,mm): h,w=m.shape; return cv2.resize(m.astype(np.float32),(int(w*mm/S),int(h*mm/S)),interpolation=cv2.INTER_AREA)
def shift(a,b): # a photo, b ct (moving); returns shift (dy,dx) of ct->photo in mm and score
    H,W=320,420; A=np.zeros((H,W),np.float32);B=A.copy(); A[:a.shape[0],:a.shape[1]]=a; B[:b.shape[0],:b.shape[1]]=b
    c=np.fft.irfft2(np.fft.rfft2(A)*np.conj(np.fft.rfft2(B)),s=(H,W)); j=np.unravel_index(c.argmax(),c.shape)
    dy=j[0]-H if j[0]>H/2 else j[0]; dx=j[1]-W if j[1]>W/2 else j[1]; I=c.max(); return dy*S,dx*S,2*I/(A.sum()+B.sum()+1e-6)
if __name__=='__main__':
    for i in (100,250,400,600,900,1000,1200,1500,1800):
        a=small(pm(i),0.66); r=[]
        for off in range(-12,13,2):
            k=i+off
            if 0<=k<len(C): r.append((round(shift(a,small(cm(k),0.9375))[2],4),off))
        k=max(r); print(i+1001,k,shift(a,small(cm(i+k[1]),0.9375)))
