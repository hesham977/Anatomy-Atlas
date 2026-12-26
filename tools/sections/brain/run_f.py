from net import *; import cv2,scipy.ndimage as nd
A=np.load('/home/claude/vf/g_ph.npy',mmap_mode='r'); z0,y0,x0=8,0,174; im=A[z0:z0+192,y0:y0+256,x0:x0+192].astype(np.float32); W=np.array([.2,.5,.3],np.float32); g=im@W
B=np.load('/home/claude/vf/g_bone.npy',mmap_mode='r'); import json; bn=json.load(open('/home/claude/vf/bones.json')); sk=[int(k) for k,v in bn.items() if v.startswith('SKULL')]
S=sorted(LB); L0=None; Q=0
for k,v in (('plain',g),):
    P=seg(v); L=P.argmax(0); print(k,{q:int((L==S.index(q)).sum()) for q in (2,3,41,42,16,8,47,10,49,12,51,4,43,14)},flush=True); Q=P
L=Q.argmax(0).astype(np.uint8); np.save('f_lab.npy',L); rng=np.random.RandomState(3); C=rng.randint(60,255,(32,3)); C[0]=0
ov=lambda a,l: np.where((l>0)[...,None],a*.45+C[l]*.55,a)
r=[np.hstack([im[z],ov(im[z],L[z])]) for z in (40,60,75,90,100,112,125,140)]; cv2.imwrite('/tmp/b.jpg',np.vstack([np.hstack(r[i:i+4]) for i in (0,4)]).astype(np.uint8))
cv2.imwrite('/tmp/c.jpg',np.hstack([im[:,:,96],ov(im[:,:,96],L[:,:,96]),im[:,120],ov(im[:,120],L[:,120])]).astype(np.uint8))
