from view import *
from concurrent.futures import ProcessPoolExecutor
ct=lambda i: warp(cm(ck(i)).astype(np.uint8),i)
def m2(i):
    p=P[i].astype(np.int16); m=((p[...,2]>p[...,0]+6)&(p[...,2]>40)).astype(np.uint8)
    m[:,:125]=0; m[:,1015:]=0
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)); m=nd.binary_fill_holes(m)
    m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)))
    l,n=nd.label(m)
    if not n: return i,np.packbits(m)
    c=cv2.dilate(ct(i),np.ones((25,25) if i>380 else (9,9),np.uint8)); keep=np.zeros(n+1,bool)
    for j,s in enumerate(nd.find_objects(l),1):
        q=l[s]==j; a=q.sum(); cy=(s[0].start+s[0].stop)/2; ov=(c[s]&q).sum()/a; bx=q.size
        keep[j]= (a>60 and ov>.35) if cy<135 else ((a>60 and ov>.2) or a>6000)
    return i,np.packbits(keep[l].astype(np.uint8))
if __name__=='__main__':
    with ProcessPoolExecutor(2) as ex: R=list(ex.map(m2,range(1730),chunksize=16))
    M=np.stack([r[1] for r in R]); np.save('pm2.npy',M); U=lambda i: np.unpackbits(M[i])[:608*1024].reshape(608,1024)
    bb=[]
    for i in range(1730):
        u=U(i); y=np.where(u.any(1))[0]; x=np.where(u.any(0))[0]; bb.append((i+1001,y[0],y[-1],x[0],x[-1]) if len(y) else (i+1001,0,0,0,0))
    bb=np.array(bb); g=bb[bb[:,2]>0]; print(g[:,1:].min(0),g[:,1:].max(0)); print(bb[::40].tolist())
    a=np.array([U(i).sum() for i in range(1730)]); print([(i+1001,int(a[i])) for i in range(6,1722) if a[i]<.85*np.median(a[i-5:i+6]) or a[i]>1.15*np.median(a[i-5:i+6])])
