from net import *; import cv2
A=np.load('/home/claude/vh/g_ph.npy',mmap_mode='r'); lab0=np.load('/home/claude/vh/g_lab0.npy',mmap_mode='r')
import json; lb=json.load(open('/home/claude/vh/labels0.json')); bi=[i for i,l in enumerate(lb) if l and l['n']=='Brain'][0]; print('Brain idx',bi)
z0,y0,x0=60,34,194; im=A[z0:z0+160,y0:y0+256,x0:x0+192].astype(np.float32); BR=np.asarray(lab0[z0:z0+160,y0:y0+256,x0:x0+192])==bi; print(BR.sum())
import scipy.ndimage as nd
M=nd.binary_dilation(BR,iterations=3)
g=im@np.array([.2,.5,.3],np.float32); S=sorted(LB)
def show(L): return {k:int((L==S.index(k)).sum()) for k in (16,15,7,8,46,47)}
V={'plain':g,'mask':g*M,'blue':im[...,0]*M,'red':im[...,2]*M,'inv':(255-g)*M,'loc':None}
b=nd.gaussian_filter(g*M,12)/(nd.gaussian_filter(M.astype(np.float32),12)+1e-3); V['loc']=np.where(M,100+(g-b)*1.5,0).clip(0,255)
P={}
for k,v in V.items(): P[k]=seg(v.astype(np.float32)); print(k,show(P[k].argmax(0)),flush=True)
np.savez('/home/claude/ss/var.npz',**{k:v.astype(np.float16) for k,v in P.items()})
