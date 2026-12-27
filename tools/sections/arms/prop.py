# names of the arm: outlines drawn at key photographs, drawn to the visible borders and carried through the photographs between them
import sys,os,numpy as np,cv2
def setup(b):
    global P,X0,Y0,GW,GH,W,LOW; LOW=46 if b=='m' else 34
    W='/home/claude/vh/' if b=='m' else '/home/claude/vf/'; X0,Y0,GW,GH=(70*.66,62*.66,581,359) if b=='m' else (120*.66,108*.66,552,320); P=np.load(W+'ph66.npy',mmap_mode='r')
LOW=46
S=2                                            # pixels per millimetre
def crop(z,o,wh):                              # o: upper left corner in mm
    M=np.float32([[1/S/.66,0,(o[0]+X0)/.66],[0,1/S/.66,(o[1]+Y0)/.66]]); return cv2.warpAffine(np.asarray(P[z-1001]),M,(int(wh[0]*S),int(wh[1]*S)),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP)
def enh(a):
    L=cv2.cvtColor(a,cv2.COLOR_BGR2LAB); L[...,0]=cv2.createCLAHE(5,(5,5)).apply(cv2.GaussianBlur(L[...,0],(0,0),.7)); return cv2.cvtColor(L,cv2.COLOR_LAB2BGR)
def flesh(a):                                  # muscle: red and not bright
    q=cv2.GaussianBlur(a,(0,0),.8).astype(np.int16); return ((q[...,2]-q[...,0]>12)&(q[...,1]<118)&(q[...,2]>LOW)).astype(np.uint8)
E_=lambda m,r: cv2.erode(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)))
def snap(a,mk,bone):                           # watershed from sure cores; bone ids may cover bright tissue
    f=flesh(a); e=enh(a); g=cv2.GaussianBlur(e,(0,0),1.0); m=mk.astype(np.int32).copy(); m[(f==0)&~np.isin(m,bone)]=0
    bz=cv2.dilate(np.isin(m,bone).astype(np.uint8),np.ones((9,9)))>0; bg=(cv2.erode(1-f,np.ones((3,3)))>0)&(m==0)&~bz; m[bg]=9999; m[0]=m[-1]=9999; m[:,0]=m[:,-1]=9999; r=cv2.watershed(g,m.copy()); r[r<0]=0; r[r==9999]=0
    # the watershed lines themselves go to the nearest name inside the flesh
    h=((r==0)&(f>0)).astype(np.uint8)
    if h.any() and (r>0).any():
        d,ix=cv2.distanceTransformWithLabels((r==0).astype(np.uint8),cv2.DIST_L2,3,labelType=cv2.DIST_LABEL_PIXEL); lut=np.zeros(ix.max()+1,np.int32); lut[ix[r>0]]=r[r>0]; q=(h>0)&(d<3); r[q]=lut[ix[q]]
    q=cv2.GaussianBlur(a,(0,0),.8).astype(np.int16); lit=((q[...,1]>112)&(q[...,2]>120)&(q[...,2]-q[...,0]>0)).astype(np.uint8)
    r[np.isin(r,bone)&(f>0)]=0
    for v in bone:                             # a bone fills its bright area out to the cortex
        m=(r==v).astype(np.uint8)
        if m.sum()<20: continue
        w=(cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))>0)&(lit>0)&((r==0)|(r==v)); w=cv2.morphologyEx((w|(m>0)).astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); n,c,s,_=cv2.connectedComponentsWithStats(w)
        for j in range(1,n):
            if (m[c==j]>0).any(): r[(c==j)&((r==0)|(r==v))]=v
    return r.astype(np.uint16)
def key(z,polys,o,wh,ids,bone,er=3):
    a=crop(z,o,wh); mk=np.zeros(a.shape[:2],np.uint16); 
    for n,p in polys.items():
        for q in (p if isinstance(p[0][0],(tuple,list)) else [p]):
            m=np.zeros(mk.shape,np.uint8); cv2.fillPoly(m,[np.round((np.array(q,float)-o)*S).astype(np.int32)],1); c=E_(m,er); 
            if c.sum()<12: c=E_(m,1)
            mk[c>0]=ids[n]
    return a,snap(a,mk,bone)
def smooth(l):
    o=np.zeros_like(l); best=np.full(l.shape,.5,np.float32)
    for v in np.unique(l)[1:]: q=cv2.GaussianBlur((l==v).astype(np.float32),(0,0),1.3); w=q>=best; o[w]=v; best[w]=q[w]
    for v in np.unique(o)[1:]:
        q=(o==v).astype(np.uint8); w=cv2.morphologyEx(q,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7))); w=w if w.sum()>.55*q.sum() else cv2.morphologyEx(q,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); o[(q>0)&(w==0)]=0
        n,c,s,_=cv2.connectedComponentsWithStats((o==v).astype(np.uint8))
        for j in range(1,n):
            if s[j,4]<max(16,.12*s[1:,4].max()): o[c==j]=0
    return o
def flow(a,b): 
    d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); return d.calc(cv2.cvtColor(enh(b),6),cv2.cvtColor(enh(a),6),None)    # where each point of b lies in a
def step(l,a,b):
    f=flow(a,b); h,w=l.shape; x,y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32)); f=cv2.GaussianBlur(f,(0,0),4); return cv2.remap(l,x+f[...,0],y+f[...,1],cv2.INTER_NEAREST)
def show(a,l,names,o,k=2,txt=True):
    import colorsys; e=cv2.resize(enh(a),None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC); t=[]
    for v in np.unique(l)[1:]:
        m=cv2.resize((l==v).astype(np.uint8),None,fx=k,fy=k,interpolation=cv2.INTER_NEAREST); c=tuple(int(255*x) for x in colorsys.hsv_to_rgb(int(v)*.618%1,.9,1)); cv2.drawContours(e,cv2.findContours(m,0,2)[0],-1,c,1); n,_,s,ce=cv2.connectedComponentsWithStats(m); t.append((ce[1+s[1:,4].argmax()],names[v],c))
    for p,v,c in t: cv2.putText(e,v,(int(p[0])-14,int(p[1])+4),0,.42,(0,0,0),3); cv2.putText(e,v,(int(p[0])-14,int(p[1])+4),0,.42,c,1)
    return e
