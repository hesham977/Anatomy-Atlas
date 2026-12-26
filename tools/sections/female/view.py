import sys,numpy as np,cv2,json,scipy.ndimage as nd
from reg import P,C,cm,small,shift
B=np.load('bones.npy',mmap_mode='r'); _a=np.load('al.npz'); sm=_a['sm']; OFF=_a['off']; off=lambda i:int(OFF[i])
def warp(L,i,sz=(1024,608),mm=.66,interp=cv2.INTER_NEAREST):
    f=.72266/mm; return cv2.warpAffine(L,np.float32([[f,0,sm[i,1]/mm],[0,f,sm[i,0]/mm]]),sz,flags=interp)
ck=lambda i: min(max(i+off(i),0),1726)
if __name__=='__main__':
    T=[]
    for n in map(int,sys.argv[1:]):
        i=n-1001; L=warp(B[ck(i)],i); im=np.clip(P[i]*1.15,0,255).astype(np.uint8); e=(L!=cv2.erode(L,np.ones((3,3))))|(L!=cv2.dilate(L,np.ones((3,3)))); im[e]=(0,255,255); cv2.putText(im,str(n),(160,90),0,1,(255,255,255),2); T.append(im[60:580,140:940])
    r=[np.hstack(T[j:j+3]) for j in range(0,len(T),3)]; cv2.imwrite('/tmp/v.jpg',np.vstack(r))
