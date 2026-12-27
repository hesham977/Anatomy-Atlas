from base import *; from spec import *; import pickle,sys,fast_simplification as fs,cv2,os
DROP=set(); LAST=set(); L=[]; SWAP={}; KILL=set(); RENAME={}; ROLE={}; FRONT={}; CLIP={}; WIPE=set()
try: from fixes import DROP,LAST,L,SWAP,KILL,RENAME,ROLE,FRONT,CLIP,WIPE
except ImportError: pass
XR=[x for x in X if x['s']=='skeletal' and 'tooth' not in x['n'] and 'disc' not in x['n']]; MU=[x for x in X if x['s'].startswith('muscular')]
def bones(sc):
    rx,ed=SC[sc]; V=[];F=[];B=[];o=0
    for x in XR:
        if not re.search(rx,x['n']): continue
        m=weld(*raw(x)); v,f,_=pn(m,ed*1.25); t=int(m.area/(ed*ed*.433)*1.1)
        if len(f)>t: v,f=fs.simplify(v.astype(np.float32),f.astype(np.int32),target_count=t,agg=3)
        V.append(v);F.append(f+o);B+=[x['n']]*len(v);o+=len(v)
    m=trimesh.Trimesh(np.vstack(V),np.vstack(F),process=False); return m,np.array(B)
def smooth(m,s,it=7):
    e=m.edges_unique; n=len(m.vertices); d=np.bincount(e.ravel(),minlength=n); 
    for _ in range(it): a=np.bincount(e[:,0],s[e[:,1]],n)+np.bincount(e[:,1],s[e[:,0]],n); s=.4*s+.6*a/np.maximum(d,1)
    return s
def inpatch(V,Nn,p,g=.35,h=4.):
    q=trimesh.Trimesh(p['v'],p['f'],process=False); q=q.sample(3000,seed=4) if q.area>0 else p['v']; j=cKDTree(V).query(q)[1]; nj=Nn[j][cKDTree(V[j]).query(V)[1]]; same=(nj*Nn).sum(1)>.05
    c,d,_=trimesh.proximity.closest_point(trimesh.Trimesh(p['v'],p['f'],process=False),V); w=V-c; n=(w*Nn).sum(1); t=np.linalg.norm(w-n[:,None]*Nn,axis=1); return same&(np.abs(n)<h)&(t<g+.25*np.abs(n))
_BN=None
def owner(p):
    # the bones that a source area really lies on
    global _BN
    if _BN is None:
        P=[];N=[]
        for i,x in enumerate(XR):
            a=trimesh.Trimesh(*raw(x),process=False).sample(6000,seed=2); P.append(a); N+=[i]*len(a)
        _BN=(cKDTree(np.vstack(P)),np.array(N))
    v=trimesh.Trimesh(p['v'],p['f'],process=False); q=v.sample(400,seed=3) if v.area>0 else p['v']; i=_BN[1][_BN[0].query(q)[1]]; u,c=np.unique(i,return_counts=True); return {XR[k]['n'] for k,n in zip(u,c) if n>=.12*len(q)}
def build(sc,cache=True):
    fn=f'sc_{sc}.pkl'
    m,B=bones(sc); V=np.array(m.vertices); Nn=np.array(m.vertex_normals); R={}
    lo,hi=V.min(0)-6,V.max(0)+6
    for p in pickle.load(open('patch.pkl','rb')):
        v=p['v']; k=((v>lo)&(v<hi)).all(1)
        if k.mean()<.5: continue
        if (p['n'],p['r'][0]) in DROP or (sc,p['n'],p['r'][0]) in DROP: continue
        if 'own' not in p: p['own']=owner(p)
        near=(cKDTree(v).query(V)[0]<14)&np.isin(B,list(p['own']))
        if not near.any(): continue
        s=np.zeros(len(V),bool); i=np.nonzero(near)[0]; s[i]=inpatch(V[i],Nn[i],p)
        if s.sum()<4: continue
        key=(RENAME.get(p['n'],p['n']),ROLE.get((p['n'],p['r'][0]),p['r'][0])); fr=FRONT.get((sc,)+key)
        if fr: s&=Nn@np.array(fr,float)>.1
        R[key]=R.get(key,np.zeros(len(V),bool))|s
    for n,r,mr,br,o in C:
        b=np.array([bool(re.search(br,x)) for x in B]); 
        if not b.any(): continue
        S=[]; 
        for x in MU:
            if re.search(mr,x['n']) : a=trimesh.Trimesh(*raw(x),process=False); S.append(a.sample(min(60000,int(a.area/1.2)+500),seed=1))
        if not S: print('no muscle',n); continue
        d=np.full(len(V),99.); S=np.vstack(S); dd,jj=cKDTree(S).query(V[b]); w=((S[jj]-V[b])*Nn[b]).sum(1); d[b]=np.where((w<-.35*dd)&(dd>.8),99,dd)
        if 'prox' in o: y=V[b][:,1]; h=(y.max()-V[:,1])/(y.max()-y.min()); d[(h<o['prox'][0])|(h>o['prox'][1])]=99
        if 'clip' in o: d[~o['clip'](V)]=99
        if 'nrm' in o: d[Nn@np.array(o['nrm'],float)<.1]=99
        A=m.area/len(m.faces)*2
        for t in ((d.min()+o['far'],) if 'far' in o else (o.get('t',1.6),2.4,3.4,5,7)):
            s=d<t
            if s.sum()*A>o.get('min',22): break
        else:
            if s.sum()<4 and 'far' not in o: print('FAR',n,r,round(d.min(),1)); continue
        R[(n,r)]=R.get((n,r),np.zeros(len(V),bool))|s; print(sc,n,r,'t',t,'mm2',round(s.sum()*A))
    for k in list(R):
        if (sc,)+k in CLIP: R[k]=R[k]&CLIP[(sc,)+k](V)
        if (sc,)+k in WIPE: del R[k]
    for n,r,s_,bx,pts,rad in L:
        if s_!=sc: continue
        p=np.array(pts,float); 
        if len(p)>1: p=np.vstack([p[i]+(p[i+1]-p[i])*t for i in range(len(p)-1) for t in np.linspace(0,1,12)])
        ok=np.array([bool(re.search(bx,x)) for x in B]); i=np.nonzero(ok)[0]; j=i[cKDTree(V[i]).query(p)[1]]; q=V[j]; dd,jj=cKDTree(q).query(V); s=ok&(dd<rad)&((Nn[j][jj]*Nn).sum(1)>.15); R[(n,r)]=R.get((n,r),np.zeros(len(V),bool))|s
    for a,b_ in SWAP.get(sc,[]): R[a],R[b_]=R[b_],R[a]
    for k in [k for k in R if (sc,)+k in KILL]: del R[k]
    import rules as RL; RL.FACES[0]=np.array(m.faces); RL.rules(sc,V,Nn,B,R)
    pickle.dump(dict(m=(V,np.array(m.faces),Nn),B=B,R=R),open(fn,'wb')); return fn
def hc(n,r):
    import colorsys,zlib; h=zlib.crc32((n+r).encode()); a,b=(h%97)/97,(h//97%5)/5
    k=(a*.42-.16)%1 if r=='o' else .36+a*.36; return np.array(colorsys.hsv_to_rgb(k,.55+.4*b,.75+.25*((h//7)%3)/2))[::-1]*255
def comps(m,s):
    import scipy.sparse as sp; from scipy.sparse.csgraph import connected_components as cc
    e=m.edges_unique; k=s[e[:,0]]&s[e[:,1]]; e=e[k]; n=len(s); return cc(sp.coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),(n,n)),directed=False)[1]
def tidy(m,s,A,it):
    f=smooth(m,s.astype(float),it)>.47
    if f.sum()*A<.45*s.sum()*A: f=smooth(m,s.astype(float),2)>.42
    if f.sum()<3: f=s.copy()
    l=comps(m,f); c=np.bincount(l[f]); big=c.max(); keep=np.nonzero(c>=max(4,min(9/A,big*.5)))[0]; f&=np.isin(l,keep)
    l=comps(m,~f); c=np.bincount(l[~f],minlength=len(f)); e=m.edges_unique; x=e[f[e[:,0]]!=f[e[:,1]]].ravel(); touch=np.zeros(len(c),bool); touch[l[x[~f[x]]]]=True; f|=(~f)&np.isin(l,np.nonzero(touch&(c>0)&(c*A<max(45,min(160,.35*f.sum()*A))))[0]); return f
def final(sc,d):
    V,F,_=d['m']; m=trimesh.Trimesh(V,F,process=False); A=m.area/len(V); it=int(max(5,min(22,10/A))); T={k:tidy(m,s,A,it) for k,s in d['R'].items() if s.sum()}; free=np.ones(len(V),bool); O={}
    for k in sorted(T,key=lambda k:(k in LAST,T[k].sum())): s=T[k]&free; O[k]=s; free&=~s
    out={}
    for k,s in O.items():
        if s.sum()<3: continue
        l=comps(m,s); c=np.bincount(l[s]); s=s&np.isin(l,np.nonzero(c>=max(3,min(8/A,c.max()*.4)))[0]); out[k]=s
    return out
def colour(sc,sel=None):
    d=pickle.load(open(f'sc_{sc}.pkl','rb')); V,F,Nn=d['m']; R=final(sc,d); col=np.tile(np.array([190,215,232.]),(len(V),1)); m=trimesh.Trimesh(V,F,process=False); lab=[]
    for (n,r),s in sorted(R.items(),key=lambda q:-q[1].sum()):
        f=s
        edge=smooth(m,f.astype(float),1); rim=f&(edge<.99); c=hc(n,r) if sel else np.array([62,72,224.]) if r=='o' else np.array([224,120,59.]); col[f]=c; col[rim]=c*.45
        p=V[f]; q=p[np.linalg.norm(p-np.median(p,0),axis=1).argmin()]; j=np.nonzero(f)[0][np.linalg.norm(p-q,axis=1).argmin()]; lab.append((n,r,q,Nn[j]))
    return V,F,Nn,col,lab
def sheet(sc,dirs,W,H,fn,up=(0,1,0),crop=None,hue=True):
    V,F,Nn,col,lab=colour(sc,hue); T=[]
    for d in dirs:
        im,pr=view([(V,F,Nn,col)],d,up if abs(np.dot(d,up)/np.linalg.norm(d))<.95 else ((0,0,1) if up[1] else (0,1,0)),W,H); dd=np.array(d,float)/np.linalg.norm(d); im=cv2.copyMakeBorder(im,0,0,150,150,cv2.BORDER_CONSTANT,value=(38,30,28)); A=[[],[]]
        for n,r,q,nn in lab:
            if nn@dd<.15: continue
            xy=pr(q[None])[0][0]; A[int(xy[0]>W/2)].append((xy[1],xy[0]+150,n,r))
        for side in (0,1):
            y=-9
            for yy,x,n,r in sorted(A[side]): 
                y=max(y+11,yy); s=n.replace(' muscle','')[:28]; w=cv2.getTextSize(s+' (o)',0,.34,1)[0][0]; tx=3 if side==0 else W+297-w; c=tuple(int(q) for q in np.minimum(255,hc(n,r)*.8+60)) if hue else (120,130,255) if r=='o' else (255,190,120); s+=' ('+r+')'; cv2.putText(im,s,(tx,int(y)+4),0,.34,c,1,cv2.LINE_AA); cv2.line(im,(tx+w+2 if side==0 else tx-2,int(y)),(int(x),int(yy)),(150,150,150),1,cv2.LINE_AA)
        T.append(im)
    cv2.imwrite(fn,np.hstack(T),[1,88])
if __name__=='__main__':
    for sc in sys.argv[1:]: build(sc)
