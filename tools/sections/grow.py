import numpy as np,cv2
A=np.load('g_ph.npy',mmap_mode='r'); GH,GW=359,581
def poly(p): p=np.array(p,float).reshape(-1,2); return p
def ell(cx,cy,rx,ry,k=24): t=np.linspace(0,2*np.pi,k,endpoint=False); return np.stack([cx+rx*np.cos(t),cy+ry*np.sin(t)],1)
def res(p,k=48):  # resample polygon to k points from its leftmost point, clockwise
    q=np.vstack([p,p[:1]]); d=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]; t=np.linspace(0,d[-1],k,endpoint=False); r=np.stack([np.interp(t,d,q[:,j]) for j in (0,1)],1)
    if cv2.contourArea(r.astype(np.float32),True)<0: r=r[::-1]
    return np.roll(r,-int(r[:,0].argmin()),0)
def fill(p): m=np.zeros((GH,GW),np.uint8); cv2.fillPoly(m,[np.round(p).astype(np.int32)],1); return m
def track(keys,grow=7,shrink=5,iters=3):
    ks=sorted(keys); R={n:res(np.asarray(keys[n],float)) for n in ks}; out={}
    for n in range(ks[0],ks[-1]+1):
        a=max(k for k in ks if k<=n); b=min(k for k in ks if k>=n); f=0 if a==b else (n-a)/(b-a); p=R[a]*(1-f)+R[b]*f; m=fill(p)
        k=lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
        sure=cv2.erode(m,k(shrink)); mx=cv2.dilate(m,k(grow)); g=np.full(m.shape,cv2.GC_BGD,np.uint8); g[mx>0]=cv2.GC_PR_BGD; g[m>0]=cv2.GC_PR_FGD; g[sure>0]=cv2.GC_FGD
        ys,xs=np.where(cv2.dilate(mx,k(14))); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1; im=np.ascontiguousarray(A[n-1001][y0:y1,x0:x1]); gg=np.ascontiguousarray(g[y0:y1,x0:x1])
        try: cv2.grabCut(im,gg,None,np.zeros((1,65)),np.zeros((1,65)),iters,cv2.GC_INIT_WITH_MASK); r=((gg==1)|(gg==3)).astype(np.uint8)
        except cv2.error: r=m[y0:y1,x0:x1]
        r=cv2.morphologyEx(r,cv2.MORPH_OPEN,k(2)); l,c,s,_=cv2.connectedComponentsWithStats(r); 
        if l>1: r=(c==1+s[1:,4].argmax()).astype(np.uint8)
        r=cv2.morphologyEx(r,cv2.MORPH_CLOSE,k(3)); o=np.zeros_like(m); o[y0:y1,x0:x1]=r; out[n]=o
    return out
