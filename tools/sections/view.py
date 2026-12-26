import sys; from mask import *; import numpy as np,cv2,json
B=np.load('bones.npy',mmap_mode='r'); sh=np.load('sh.npy'); pmk=np.load('pmask.npy',mmap_mode='r')
from scipy.signal import medfilt
sm=np.stack([nd.gaussian_filter1d(medfilt(np.where((sh[:,2]>.6),sh[:,j],np.nan_to_num(sh[:,j],nan=0)).astype(float),41),8) for j in (0,1)],1)
sm[1850:]=sm[1849]
def warp(L,i,sz=(1024,608),mm=.66,interp=cv2.INTER_NEAREST):
    f=0.9375/mm; M=np.float32([[f,0,sm[i,1]/mm],[0,f,sm[i,0]/mm]]); return cv2.warpAffine(L,M,sz,flags=interp)
if __name__=='__main__':
    T=[]
    for n in map(int,sys.argv[1:]):
        i=n-1001; k=min(max(i+off(i),0),1872); L=warp(B[k],i); im=P[i].copy(); m=np.unpackbits(pmk[i])[:608*1024].reshape(608,1024).astype(np.uint8)
        im[m==0]=0
        e=(L!=cv2.erode(L,np.ones((3,3))))|(L!=cv2.dilate(L,np.ones((3,3)))); im[e]=(0,255,255); T.append(im[:, 100:950])
    r=[np.hstack(T[j:j+2]) for j in range(0,len(T),2)]; cv2.imwrite('/tmp/v.jpg',np.vstack(r))
