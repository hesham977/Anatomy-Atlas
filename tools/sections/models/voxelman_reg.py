# hand-segmented organs of the Visible Human Male (VOXEL-MAN, CC BY 4.0) laid on our photographs
import cv2,numpy as np
D='/home/claude/sio/VOXEL-MAN_segmented-internal-organs/'; G=np.load('/home/claude/vh/g_ph.npy',mmap_mode='r'); BM=np.load('/home/claude/vh/g_m.npy',mmap_mode='r')
H,W=359,581; Ms={}; cc={}; M0=np.float32([[1,0,0],[0,1,0]])
def pre(a): return cv2.GaussianBlur(a[...,2],(0,0),1.2)      # red channel: the blue ice is black in it
last=None
for n in range(1256,2030):
    a=cv2.imread(D+f'rgb/rgb{n}.tif')[::-1]; A=np.zeros((H,W),np.uint8); A[:330,:573]=pre(a); B=pre(np.asarray(G[n-1001]))
    m=(np.asarray(BM[n-1001])>0).astype(np.uint8)*255
    if m.sum()==0: continue
    best=None
    for s in ([last] if last is not None else [])+[np.float32([[1,0,q],[0,1,p]]) for p in range(-10,45,8) for q in (-6,2,10)]:
        if best and best[0]>.95: break
        try: c,M=cv2.findTransformECC(B,A,s.copy(),cv2.MOTION_AFFINE,(3,60,1e-5),m,3)
        except cv2.error: continue
        if best is None or c>best[0]: best=(c,M)
    cc[n],Ms[n]=best; last=best[1]
c=np.array(list(cc.values())); print(len(c),c.min(),np.median(c),[k for k,v in cc.items() if v<.93])
S=np.stack([Ms[n] for n in Ms]); print(S.mean(0),S.std(0))
O=np.zeros((774,H,W),np.uint16)
for n,M in Ms.items():
    l=cv2.imread(D+f'labels/labels{n}.tif',-1)[::-1]; L=np.zeros((H,W),np.uint16); L[:330,:573]=l; O[n-1256]=cv2.warpAffine(L,M,(W,H),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP)
np.save('/home/claude/sio/lab.npy',O); u,k=np.unique(O,return_counts=True); print(dict(zip(u.tolist(),k.tolist())))
