from grid import *
bn=json.load(open('bones.json')); G=np.load('g_bone.npy',mmap_mode='r'); M=np.load('g_m.npy',mmap_mode='r'); A=np.load('g_ph.npy',mmap_mode='r'); BAD=set(json.load(open('bad.json')))
AR=('HUMERUS','RADIUS','ULNA','CAPIT','HAMATE','LUNATE','PISI','SCAPHOID','TRAPEZ','TRIQ','METACARPAL','PHALANGE_HAND')
D={}; W=30; el=lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
for sd in('LEFT','RIGHT'):
    ids=np.array([int(k) for k,v in bn.items() if v.endswith(sd) and v.startswith(AR)],np.uint8); I=[];C_=[]
    for i in range(280,905,4):
        b=np.isin(G[i],ids).astype(np.uint8)
        if b.sum()<15 or i+1001 in BAD: continue
        g=A[i].astype(np.float32); v=g[...,1]-.0*g[...,2]; v=np.where(M[i]>0,v,-60); o=cv2.dilate(b,el(5))-cv2.dilate(b,el(1)); k=b/b.sum()-o/max(o.sum(),1)
        ys,xs=np.where(o|b); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1; T=k[y0:y1,x0:x1].astype(np.float32); V=cv2.copyMakeBorder(v,W,W,W,W,cv2.BORDER_CONSTANT,value=-60)
        s=cv2.matchTemplate(V[y0:y1+2*W,x0:x1+2*W],T,cv2.TM_CCORR)
        if sd=='RIGHT': s[:,:W-7]=-1e3; s[:,W+16:]=-1e3
        I.append(i); C_.append(s)
    # dynamic programming: best path that changes slowly from slice to slice
    n=2*W+1; pen=el(2)*0; E=C_[0]-0.02*0; back=[]; yy,xx=np.indices((n,n)); 
    for s in C_[1:]:
        best=np.full((n,n),-1e9); arg=np.zeros((n,n,2),int)
        for a in range(-3,4):
            for c in range(-3,4):
                Z=np.full((n,n),-1e9); Z[max(0,a):n+min(0,a),max(0,c):n+min(0,c)]=E[max(0,-a):n+min(0,-a),max(0,-c):n+min(0,-c)]; Z=Z-4*(abs(a)+abs(c)); w=Z>best; best=np.where(w,Z,best); arg[w]=(a,c)
        back.append(arg); E=best+s
    p=np.array(np.unravel_index(E.argmax(),E.shape)); P=[p.copy()]
    for arg in back[::-1]: p=p-arg[p[0],p[1]]; P.append(p.copy())
    P=np.array(P[::-1])-W; I=np.array(I); f=lambda v: nd.gaussian_filter1d(np.interp(np.arange(1730),I,v.astype(float)),4); D[sd]=np.stack([f(P[:,0]),f(P[:,1])],1); print(sd,[(int(a)+1001,int(b),int(c)) for a,(b,c) in zip(I[::8],P[::8])])
np.savez('arms.npz',**D)
T=[]
for n in (1510,1530,1550,1575,1600,1640,1680,1720,1760,1800):
    i=n-1001; im=np.clip(A[i]*1.15,0,255).astype(np.uint8)
    for sd in D:
        ids=np.array([int(k) for k,v in bn.items() if v.endswith(sd) and v.startswith(AR)],np.uint8); b=np.isin(G[i],ids).astype(np.uint8); dy,dx=D[sd][i]; b=cv2.warpAffine(b,np.float32([[1,0,dx],[0,1,dy]]),(GW,GH),flags=0); cv2.drawContours(im,cv2.findContours(b,0,1)[0],-1,(0,255,0),1)
    cv2.putText(im,str(n),(230,30),0,.8,(255,255,255),2); T.append(im)
cv2.imwrite('/tmp/v.jpg',np.vstack([np.hstack(T[j:j+4]) for j in (0,4)]+[np.hstack(T[8:10]+[T[0]*0]*2)]))
