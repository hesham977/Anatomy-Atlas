# the real ear: takes the CT out of the slices of data-sec/ear. The photograph stays untouched; the cut face around it gets one plain bone colour.
import cv2,glob,numpy as np,sys,os
from scipy import ndimage as N
from concurrent.futures import ThreadPoolExecutor
SRC,OUT=sys.argv[1:3]; FLAT=np.array([150,182,200],np.float32)   # B G R
def mask(im):
    b,g,r,a=[im[...,i].astype(np.float32) for i in range(4)]; on=a>40
    s=cv2.GaussianBlur((r-b)*on,(0,0),2.2); w=cv2.GaussianBlur(on.astype(np.float32),(0,0),2.2)
    m=on&(s/np.maximum(w,.05)>9)
    m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(25,25))).astype(bool)&on
    m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,cv2.getStructuringElement(2,(9,9)))
    l,n=N.label(m); z=np.bincount(l.ravel()); z[0]=0; keep=z>max(600,z.max()*.01) if n else z>0
    m=N.binary_fill_holes(keep[l])&on
    # dark air cells of the CT caught at the edge
    d=m&(im[...,:3].max(-1)<105)&(np.abs(r-b)<9); l,n=N.label(cv2.morphologyEx(d.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8)))
    if n:
        z=np.bincount(l.ravel()); z[0]=0; m&=~cv2.dilate((z>60)[l].astype(np.uint8),cv2.getStructuringElement(2,(17,17))).astype(bool); m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,cv2.getStructuringElement(2,(7,7))).astype(bool)
    return m
def do(f):
    im=cv2.imread(f,-1); m=mask(im); k=cv2.GaussianBlur(m.astype(np.float32),(0,0),.8)[...,None]
    out=im.copy(); out[...,:3]=(im[...,:3]*k+FLAT*(1-k)).round(); o=f.replace(SRC,OUT); os.makedirs(os.path.dirname(o),exist_ok=True); cv2.imwrite(o,out,[cv2.IMWRITE_WEBP_QUALITY,88]); return f[-10:],m.sum()/max(1,(im[...,3]>40).sum())
if __name__=='__main__':
    F=sorted(glob.glob(SRC+'/*/*.webp')); 
    if len(sys.argv)>3: F=F[::int(sys.argv[3])]
    with ThreadPoolExecutor(4) as p: R=list(p.map(do,F))
    print(len(R),min(R,key=lambda x:x[1]))
