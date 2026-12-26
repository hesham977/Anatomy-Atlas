import json,numpy as np,cv2
from scipy import ndimage as nd
J=json.load(open('names.json'));V=np.load('V.npy');O=np.array(J['org'])
C=np.isin(V,[62,63,120,121,128])
# white matter of cerebellum: enclosed 'white matter' id
wm=V[tuple(((np.array([-22,-60,-36])-O)*2).astype(int))];print('wm',wm,J['names'][wm])
XX=[np.arange(s)*.5+O[i] for i,s in enumerate(V.shape)];X,Y,Z=np.meshgrid(*XX,indexing='ij')
W=(V==wm)&(Y<-42)&(Z<0)&(Z>-62)
bx=nd.binary_dilation(C,iterations=3); W&=bx
l,n=nd.label(W|C);k=np.argmax(np.bincount(l.ravel())[1:])+1;M=l==k
# mirror for midline
i0=int(np.abs(XX[0]).argmin());half=M[:i0+1];F=np.concatenate([half,half[:-1][::-1]],0)
F=np.pad(F,12);r=5
D=nd.distance_transform_edt(~F);cl=D<=r;cl=nd.distance_transform_edt(cl)>r
cl=nd.binary_fill_holes(cl);cl=cl[12:-12,12:-12,12:-12][:i0+1];
other=(V[:i0+1]>0)&~M[:i0+1];cl&=~other|M[:i0+1]
np.savez_compressed('/tmp/cbm.npz',M=M[:i0+1],cl=cl,i0=i0)
