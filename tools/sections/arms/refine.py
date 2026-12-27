# automatic outlines drawn to the borders that can be seen on the photograph: inside a narrow band around each outline the photograph decides
import sys; sys.path.insert(0,'/home/claude/arm'); from prop import *; import prop
def grad(z):
    a=np.asarray(prop.P[z-1001]); M=np.float32([[1/.66,0,prop.X0/.66],[0,1/.66,prop.Y0/.66]]); a=cv2.warpAffine(cv2.GaussianBlur(a,(0,0),.7),M,(prop.GW,prop.GH),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP); return a
el=lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
def refine(z,l,ids,band=3,fixed=(),muscle=()):      # l: label picture (1 mm); ids: labels to adjust; every other label stays as it is
    a=enh(grad(z)); mk=np.zeros(l.shape,np.int32); T=np.isin(l,ids)
    if not T.any(): return l
    oth=(l>0)&~T; near=cv2.dilate(T.astype(np.uint8),el(band))>0
    for v in np.unique(l[T]):
        m=(l==v).astype(np.uint8); c=cv2.erode(m,el(band)); 
        n,cc,s,_=cv2.connectedComponentsWithStats(m)
        for j in range(1,n):          # thin pieces keep at least their middle line
            q=cc==j
            if not c[q].any(): d=cv2.distanceTransform(q.astype(np.uint8),2,3); c[(d>=max(1,d.max()*.7))&q]=1
        mk[c>0]=v
    # different tissue inside one organ outline: seeds that look like fat are taken out for muscles
    if len(muscle):
        g=a.astype(int); fat=(g[...,1]>150)&(g[...,0]>105); mk[fat&np.isin(mk,muscle)]=0
    mk[oth]=60000; mk[~near&~oth]=60001; r=cv2.watershed(cv2.GaussianBlur(a,(0,0),.8),mk.copy()); o=l.copy(); o[T]=0; k=np.isin(r,ids)&~oth; o[k]=r[k]
    # watershed lines: nearest name
    h=((r==-1)&near&~oth).astype(np.uint8)
    if h.any():
        d,ix=cv2.distanceTransformWithLabels((h).astype(np.uint8),2,3,labelType=cv2.DIST_LABEL_PIXEL); lut=np.zeros(ix.max()+1,l.dtype); src=h==0; lut[ix[src]]=o[src]; hh=h>0; o[hh]=lut[ix[hh]]
    out=o.copy()
    for v in np.unique(o[np.isin(o,ids)]):
        m=(o==v).astype(np.uint8); w=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)) if m.sum()>150 else m; out[(m>0)&(w==0)]=0
    return out
if __name__=='__main__':
    import json; b=sys.argv[1]; setup(b); V=np.load(prop.W+'g_lab.npy',mmap_mode='r'); lb=json.load(open(prop.W+'labels.json')); N=[x and x['n'] for x in lb]; S=set(sys.argv[2].split(',')); ids=[i for i,n in enumerate(N) if n in S]; r=[]
    for z in map(int,sys.argv[3:]):
        l=np.asarray(V[z-1001]).astype(np.uint16); o=refine(z,l,ids); a=grad(z); k=2
        for q in (l,o): e=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC); r.append(e); [cv2.drawContours(e,cv2.findContours(cv2.resize((q==i).astype(np.uint8),None,fx=k,fy=k,interpolation=0),0,2)[0],-1,(0,255,255) if j%2 else (255,255,0),1) for j,i in enumerate(ids)]; cv2.putText(e,str(z),(5,20),0,.6,(0,255,0),2)
    cv2.imwrite('/tmp/r.jpg',np.vstack([np.hstack([q[40:600,130:980] for q in r[i:i+2]]) for i in range(0,len(r),2)]),[1,85])
