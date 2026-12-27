# bones of the hands moved onto the bright bone of the photograph: all bones of one hand together, slice by slice, then each bone a little.  handfix.fix(V,labels,b)
import sys; sys.path.insert(0,'/home/claude/arm'); from prop import *; import prop,re
KEY=('scaphoid','lunate','triquetrum','pisiform','trapezium','trapezoid','capitate','hamate','metacarpal','thumb','index finger','middle finger','ring finger','little finger')
# the fingers bend each in its own way: shift (mm, right and down) read off the photographs, blended between these levels
FIN={('f','Left'):{'thumb':{1740:(-5,2),1760:(-5,3)},'index finger':{1755:(-4,0),1775:(-3,0),1790:(-3,0),1800:(-8,0)},'middle finger':{1762:(-5,-1),1775:(-5,-1),1790:(-3,0),1800:(-6,-1),1810:(-3,0)},'ring finger':{1770:(-2,0),1775:(-2,0),1790:(-7,0),1800:(-6,0),1810:(-5,0)},'little finger':{1775:(-2,0),1790:(0,1)}},
('f','Right'):{'thumb':{1765:(0,0),1775:(2,-1),1790:(4,-4),1805:(6,-2)},'index finger':{1790:(0,-1),1805:(1,0),1820:(-2,-1),1830:(0,0)},'middle finger':{1805:(4,1),1820:(0,0),1830:(-1,0),1838:(0,0)},'ring finger':{1805:(6,2),1820:(2,0),1830:(2,1),1838:(0,0)},'little finger':{1805:(7,2),1820:(2,1),1830:(0,0)}},
('m','Right'):{'middle finger':{1845:(0,-3),1860:(-2,-2),1870:(0,0)},'ring finger':{1855:(-3,-2),1870:(0,0)}},
('m','Left'):{'middle finger':{1860:(0,0),1875:(2,0)},'ring finger':{1860:(6,0),1875:(6,2),1890:(3,0)},'little finger':{1860:(3,0),1875:(6,3),1890:(4,0),1905:(6,0)}}}
def fingers(V,lb,b):
    for S in ('Right','Left'):
        for f,T in FIN[(b,S)].items():
            ids=[i for i,l in enumerate(lb) if l and l['n']==f'Phalanges of {S.lower()} {f}']; q=sorted(T)
            for z in range(len(V)):
                l=np.asarray(V[z]); m=np.isin(l,ids)
                if not m.any(): continue
                d=[int(round(float(np.interp(z+1001,q,[T[k][c] for k in q])))) for c in (0,1)]
                if d==[0,0]: continue
                l=l.copy(); l[m]=0; w=cv2.warpAffine(m.astype(np.uint8),np.float32([[1,0,d[0]],[0,1,d[1]]]),(prop.GW,prop.GH))>0; l[w&(l==0)]=ids[0]; V[z]=l
def fix(V,lb,b,skip={}):
    fingers(V,lb,b)
    out=[]
    G=[KEY[:9]]+([('radius',),('ulna',)] if b=='m' else [])
    for S,g_ in [(S,g_) for S in ('Right','Left') for g_ in G]:
        ids=[i for i,l in enumerate(lb) if l and S.lower() in l['n'].lower().split() and any(k in l['n'] for k in g_) and l['n'].split()[0] in ('Right','Left','Phalanges') and 'and' not in l['n'].split()]
        if len(g_)==1 and g_[0] in KEY: ids=[i for i in ids if lb[i]['n'].startswith('Phalanges')]
        lo={'Right':1755,'Left':1732}[S] if g_[0] in('radius','ulna') else 0
        Z=[z for z in range(len(V)) if np.isin(np.asarray(V[z]),ids).any()]
        Z=[z for z in Z if z+1001>=lo]
        if not Z: continue
        F={}; sc={}; R=11
        for z in Z:
            l=np.asarray(V[z]); y,x=np.nonzero(np.isin(l,ids)); x0,x1,y0,y1=max(0,x.min()-R-6),min(prop.GW,x.max()+R+7),max(0,y.min()-R-6),min(prop.GH,y.max()+R+7)
            a=prop.crop(z+1001,(x0,y0),(x1-x0,y1-y0)); a=cv2.resize(a,(x1-x0,y1-y0),interpolation=cv2.INTER_AREA).astype(np.float32); 
            if a.mean()<8: continue
            # bone: bright, not very yellow (fat) ; the skin side is kept out by the body mask
            g=cv2.GaussianBlur(a.min(2)*.6+a[...,1]*.4,(0,0),1.0); q=np.isin(l[y0:y1,x0:x1],ids).astype(np.uint8); 
            n=cv2.dilate(q,np.ones((7,7)))-cv2.dilate(q,np.ones((3,3))); k=q/max(1,q.sum())-n/max(1,n.sum()); g=np.where(np.asarray(prop.np.load(prop.W+'g_m.npy',mmap_mode='r')[z])[y0:y1,x0:x1]>0,g,0) if g_[0] in KEY[9:] else g; p=cv2.copyMakeBorder(g,R,R,R,R,cv2.BORDER_REPLICATE); s=cv2.matchTemplate(p,k.astype(np.float32),cv2.TM_CCORR); sc[z]=s/ (g.std()+1)
        z=[q for q in Z if q in sc]
        if not z: continue
        # best smooth path of the shift through the slices
        gy,gx=np.mgrid[-R:R+1,-R:R+1]; D=[sc[q]-.006*np.hypot(gx,gy) for q in z]; C=D[0].copy(); B=[]
        nb=[(i,j) for i in(-1,0,1) for j in(-1,0,1)]
        for i in range(1,len(z)):
            T=np.stack([cv2.warpAffine(C.astype(np.float32),np.float32([[1,0,j],[0,1,i_]]),(2*R+1,2*R+1),borderValue=-99)-(.04 if g_[0] in KEY[9:] else .10)*(i_*i_+j*j) for i_,j in nb]); B.append(T.argmax(0)); C=T.max(0)+D[i]
        p=np.unravel_index(C.argmax(),C.shape); path=[p]
        for i in range(len(z)-2,-1,-1): d=nb[B[i][p]]; p=(p[0]-d[0],p[1]-d[1]); p=(min(max(p[0],0),2*R),min(max(p[1],0),2*R)); path.append(p)
        path=np.array(path[::-1],float)-R; path=np.stack([cv2.GaussianBlur(path[:,c][None].astype(np.float32),(9,1),2)[0] for c in(0,1)],1)
        for q,(dy,dx) in zip(z,path):
            l=np.asarray(V[q]).copy(); m=np.isin(l,ids); t=np.where(m,l,0).astype(np.uint16); l[m]=0; t=cv2.warpAffine(t,np.float32([[1,0,round(float(dx))],[0,1,round(float(dy))]]),(prop.GW,prop.GH),flags=cv2.INTER_NEAREST)
            # each bone up to 2 mm more, towards bright bone
            y,x=np.nonzero(t)
            if len(x):
                x0,x1,y0,y1=max(0,x.min()-8),min(prop.GW,x.max()+9),max(0,y.min()-8),min(prop.GH,y.max()+9); a=cv2.resize(prop.crop(q+1001,(x0,y0),(x1-x0,y1-y0)),(x1-x0,y1-y0),interpolation=cv2.INTER_AREA).astype(np.float32); g=cv2.GaussianBlur(a.min(2)*.6+a[...,1]*.4,(0,0),1.0); u=t[y0:y1,x0:x1]; w=np.zeros_like(u)
                for v in np.unique(u)[1:]:
                    c=(u==v).astype(np.uint8); n=cv2.dilate(c,np.ones((7,7)))-cv2.dilate(c,np.ones((3,3))); n[(u>0)&(u!=v)]=0; k=(c/max(1,c.sum())-n/max(1,n.sum())).astype(np.float32); s=cv2.matchTemplate(cv2.copyMakeBorder(g,2,2,2,2,cv2.BORDER_REPLICATE),k,cv2.TM_CCORR)-1.5*np.hypot(*np.mgrid[-2:3,-2:3]); i,j=np.unravel_index(s.argmax(),s.shape); c=cv2.warpAffine(c,np.float32([[1,0,j-2],[0,1,i-2]]),(c.shape[1],c.shape[0])); w[(c>0)&(w==0)]=v
                t[:]=0; t[y0:y1,x0:x1]=w
            l[(t>0)]=t[t>0]; V[q]=l
        out.append((S,g_[0],z[0]+1001,z[-1]+1001,np.abs(path).max(0).round(1),np.round(path[::12],0).astype(int).tolist()))
    return out
if __name__=='__main__':
    import json; b=sys.argv[1]; setup(b); V=np.load(prop.W+'g_lab_ui90.npy').astype(np.uint16); lb=json.load(open(prop.W+'labels_ui90.json')); 
    for r in fix(V,lb,b): print(r)
    np.save(prop.W+'g_lab_t.npy',V)
