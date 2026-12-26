import numpy as np,json,cv2,scipy.optimize as so
O=np.load('/home/claude/duf/ras.npy'); z0,n=json.load(open('/home/claude/duf/ras.json')); mus=np.array([bool(x) and 'Muscle' in x for x in n]); A=np.load('/home/claude/vf/g_ph.npy',mmap_mode='r'); K=np.ones((3,3),np.uint8); C=np.array([540.,440.])
def pre(i): p=A[i].astype(np.float32); return cv2.GaussianBlur((p[...,2]-p[...,1])-(p[...,1]>125)*30,(0,0),1)
def sl(z): return O[z-z0] if 0<=z-z0<len(O) else O[0]*0
def shell(z): m=mus[sl(z)].astype(np.uint8); return cv2.erode(m,K,iterations=2).astype(np.float32),(cv2.dilate(m,K,iterations=3)-cv2.dilate(m,K)).astype(np.float32)
def mat(p,sy=1): tx,ty,s,r=p; c,q=np.cos(r)*s,np.sin(r)*s; return np.float32([[-c,q,810-C[0]+tx+c*C[0]-q*C[1]],[-q,-c,617-C[1]+ty+q*C[0]+c*C[1]]])
def score(p,im,sh):
    v=0
    for I,(e,d) in zip(im,sh): M=mat(p); E=cv2.warpAffine(e,M,(552,320)); D=cv2.warpAffine(d,M,(552,320)); v+=(I*E).sum()/(E.sum()+1)-(I*D).sum()/(D.sum()+1)
    return -v/len(im)
if __name__=='__main__':
    for i0 in range(600,1640,60):
        ii=[i0+k for k in range(0,48,8) if i0+k not in (977,976,978,1328,1329,1330)]; im=[pre(i) for i in ii]; b=None
        for c in (1723,1725,1727,1728,1729,1730,1731,1733,1735):
            sh=[shell(c-i) for i in ii]; x0=[0,0,1,0] if b is None else b[1]; o=so.minimize(score,x0,(im,sh),method='Nelder-Mead',options=dict(initial_simplex=np.array(x0)+np.array([[0,0,0,0],[4,0,0,0],[0,4,0,0],[0,0,.02,0],[0,0,0,.02]]),xatol=.05,fatol=.01,maxiter=150))
            if b is None or o.fun<b[0]: b=(o.fun,o.x,c)
        print(i0,b[2],round(b[0],1),b[1].round(3).tolist(),flush=True)
