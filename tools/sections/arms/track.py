# thin layers of the abdominal wall: the drawn middle lines are blended between key photographs and then follow the wall, slice by slice, by the light and dark
# pattern across it.  track.py b module z...
import sys,importlib; sys.path.insert(0,'/home/claude/arm'); from prop import *; import prop
from band import band
b,mod=sys.argv[1:3]; setup(b); k=importlib.import_module(mod); W=k.W; WH=k.WH; O0=k.O[min(k.O)]; z0=min(k.K); z1=max(k.K)+k.EXT; n=['']+list(W); T=np.arange(-9,9.01,.25)
def rs(p,m):
    p=np.array(p,float); s=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]; t=np.linspace(0,s[-1],m); return np.stack([np.interp(t,s,p[:,0]),np.interp(t,s,p[:,1])],1)
def line(c,z,m=25):
    v=W[c]; q=sorted(v); 
    if z<q[0]-0 or z>q[-1]+k.EXT: return None
    a=max([x for x in q if x<=z]); d=min([x for x in q if x>=z],default=a); t=0 if a==d else (z-a)/(d-a); return v[a][0]*(1-t)+v[d][0]*t, rs(v[a][1],m)*(1-t)+rs(v[d][1],m)*t
def nor(L): d=np.gradient(L,axis=0); d/=np.hypot(*d.T)[:,None]; return np.stack([-d[:,1],d[:,0]],1)
ims={}
def img(z):
    if z not in ims: a=crop(z,O0,WH); ims[z]=cv2.GaussianBlur(a[...,1],(0,0),1.0).astype(np.float32)
    return ims[z]
def prof(z,L,N,s):      # brightness across the wall at every node, moved by s
    P=L[:,None]+N[:,None]*(T[None,:,None]+s[:,None,None]); a=cv2.remap(img(z),np.float32((P[...,0]-O0[0])*2),np.float32((P[...,1]-O0[1])*2),cv2.INTER_LINEAR); a=cv2.blur(a,(1,3)); return a
nc=lambda a,c: ((a-a.mean(1,keepdims=True))*(c-c.mean(1,keepdims=True))).sum(1)/(a.std(1)*c.std(1)*a.shape[1]+1e-3)
def run(ref,za,zb):     # shift of the nodes for za..zb, zero at both ends
    st=1 if zb>za else -1; s=np.zeros(25); L=line(ref,za)[1]; R=prof(za,L,nor(L),s); out={za:s.copy()}
    for z in range(za+st,zb,st):
        if img(z).mean()<8: out[z]=s.copy(); continue
        L=line(ref,z)[1]; N=nor(L); C=[]; D=np.arange(-1.5,1.51,.25)
        for d in D: C.append(nc(prof(z,L,N,s+d),R)-.02*abs(d))
        C=cv2.GaussianBlur(np.array(C,np.float32),(9,1),2.0); s=s+D[C.argmax(0)]; s=cv2.GaussianBlur(s.astype(np.float32)[None],(9,1),1.6)[0]; R=.8*R+.2*prof(z,L,N,s); out[z]=s.copy()
    return out
S={}
for ref,own in ((None,['EOB','IOB','TAB']),):
    own=[c for c in own if c in W]; keys=sorted({z for c in own for z in W[c]})
    for a,d in zip(keys,keys[1:]):
        r=ref or ('IOB' if a>=min(W['IOB']) else 'EOB'); F=run(r,a,d); B=run(r,d,a)
        for z in range(a,d+1): t=(z-a)/(d-a); f=F.get(z,np.zeros(25)); g=B.get(z,np.zeros(25)); S[(own[0],z)]=(r,f*(1-t)+g*t)
# the rectus lies free in fat: its line goes to the middle of the flesh, a few mm at most
def free(z):
    w,L=line('RAB',z); N=nor(L); f=flesh(crop(z,O0,WH)).astype(np.float32); D=np.arange(-6,6.01,.5); t=np.arange(-w-2,w+2.01,.25); ker=np.where(abs(t)<=w,1.,-.7); C=[]
    for d in D: P=L[:,None]+N[:,None]*(t+d)[None,:,None]; C.append((cv2.remap(f,np.float32((P[...,0]-O0[0])*2),np.float32((P[...,1]-O0[1])*2),cv2.INTER_LINEAR)*ker).sum(1)/len(t)-.02*abs(d))
    C=cv2.GaussianBlur(np.array(C,np.float32),(15,1),3.0); return cv2.GaussianBlur(D[C.argmax(0)].astype(np.float32)[None],(9,1),2)[0]
R0={z:free(z) for z in range(min(W['RAB']),z1+1)}
for z in R0: q=[R0[x] for x in range(z-3,z+4) if x in R0]; S[('RAB',z)]=('RAB',np.median(q,0))
Ls=[]
for z in range(z0,z1+1):
    l=np.zeros((int(WH[1]*S_),int(WH[0]*S_)) if 0 else (WH[1]*2,WH[0]*2),np.uint8); a=crop(z,O0,WH); f=cv2.dilate(flesh(a),np.ones((3,3)))>0
    for i,c in enumerate(n):
        if not c or c not in W: continue
        q=line(c,z)
        if q is None: continue
        w,L=q; g=S.get(('RAB' if c=='RAB' else 'EOB',z))
        if g:
            r,s=g; M=line(r,z)
            if M is not None: M=M[1]; j=np.hypot(L[:,None,0]-M[None,:,0],L[:,None,1]-M[None,:,1]).argmin(1); L=L+nor(M)[j]*s[j][:,None]
        m=np.zeros_like(l); cv2.fillPoly(m,[np.int32(np.round([[(x-O0[0])*2,(y-O0[1])*2] for x,y in band(w+.35,[tuple(p) for p in L])]))],1); l[(m>0)&f&(l==0)]=i
    Ls.append(l)
np.savez_compressed(mod+'.npz',L=np.stack(Ls),z0=z0,o=np.array([O0]*len(Ls),float),n=np.array(n)); r=[]
for z in map(int,sys.argv[3:]): r.append(prop.show(crop(z,O0,WH),Ls[z-z0],n,None,1.0)); cv2.putText(r[-1],str(z),(8,20),0,.6,(0,255,255),2)
r+=[np.zeros_like(r[0])]*(-len(r)%4); cv2.imwrite('/tmp/v.jpg',np.vstack([np.hstack(r[i:i+4]) for i in range(0,len(r),4)]))
