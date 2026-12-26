import numpy as np,json,cv2,scipy.optimize as so
O=np.load('/home/claude/du/ras.npy'); n=json.load(open('/home/claude/du/ras.json')); mus=np.array([bool(x) and 'Muscle' in x for x in n]); A=np.load('/home/claude/vh/g_ph.npy',mmap_mode='r')
K=np.ones((3,3),np.uint8)
def pre(i):  # muscle-likeness of photo
    p=A[i].astype(np.float32); return cv2.GaussianBlur((p[...,2]-p[...,1])*1.0-(p[...,1]>120)*30,(0,0),1)
def shell(z):
    m=mus[O[z-120]].astype(np.uint8); e=cv2.erode(m,K,iterations=2); d=cv2.dilate(m,K,iterations=3)-cv2.dilate(m,K,iterations=1); return e.astype(np.float32),d.astype(np.float32)
C=np.array([345.,150.])
def mat(p): # stl(x,y)->grid : x'=s*c*(x-C)... ; y flipped
    tx,ty,s,r=p; c,q=np.cos(r)*s,np.sin(r)*s; return np.float32([[c,q,C[0]-50+tx-c*C[0]-q*C[1]],[q,-c,212+ty-q*C[0]+c*C[1]]])
def score(p,im,sh):
    v=0
    for I,(e,d) in zip(im,sh):
        M=mat(p); E=cv2.warpAffine(e,M,(581,359)); D=cv2.warpAffine(d,M,(581,359)); v+=(I*E).sum()/(E.sum()+1)-(I*D).sum()/(D.sum()+1)
    return -v/len(im)
if __name__=='__main__':
    res=[]
    for i0 in range(880,1700,45):
        ii=[i0+k for k in (0,8,16,24,32,40)]; im=[pre(i) for i in ii]; best=None
        for dz in (451,452,453,454,455):
            sh=[shell(i-dz) for i in ii]; x0=[0,0,1,0] if best is None else best[1]
            o=so.minimize(score,x0,(im,sh),method='Nelder-Mead',options=dict(initial_simplex=np.array(x0)+np.array([[0,0,0,0],[4,0,0,0],[0,4,0,0],[0,0,.02,0],[0,0,0,.02]]),xatol=.05,fatol=.01,maxiter=160))
            if best is None or o.fun<best[0]: best=(o.fun,o.x,dz)
        res.append((i0,best[2],round(best[0],1),best[1].round(3).tolist())); print(res[-1],flush=True)
