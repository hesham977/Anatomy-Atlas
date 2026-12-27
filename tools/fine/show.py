import sys; sys.path.insert(0,'/home/claude/lm'); import cv2,pickle; from lm import *; import lm
import os; os.chdir('/home/claude/fine')
def hexc(c): c=c.lstrip('#'); return np.array([int(c[i:i+2],16) for i in(4,2,0)],float)
def scene(parts,d,ctr,rad,W=560,cut=None):
    """parts: list of (v,f,colour)"""
    d,r,u=fbasis(d); k=2; Vs=[];Fs=[];Cs=[];o=0; s=W/2/rad
    for v,f,c in parts:
        m=np.linalg.norm(v[f].mean(1)-ctr,axis=1)<rad*1.9; f=f[m]
        if not len(f): continue
        n=np.array(trimesh.Trimesh(v,f,process=False).vertex_normals); l=n@(d*.62+u*.55-r*.55); col=np.clip(.3+.72*np.clip(l,0,1),0,1)[:,None]*hexc(c); p=v-ctr; Vs.append(np.c_[(p@r)*s*k+W*k/2,-(p@u)*s*k+W*k/2,-(p@d)]);Fs.append(f+o);Cs.append(col);o+=len(v)
    I,Z=rast(np.vstack(Vs),np.vstack(Fs),np.vstack(Cs),W*k,W*k); I[Z>1e8]=(38,30,28); return cv2.resize(np.clip(I,0,255).astype(np.uint8),(W,W),interpolation=cv2.INTER_AREA)
def P(rx,c,sysm=None): return [(*raw(x),c) for x in X if re.search(rx,x['n'],re.I) and (not sysm or x['s']==sysm)]
