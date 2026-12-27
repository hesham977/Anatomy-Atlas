from rb import *; import pickle
H,L=read('/home/claude/w/Anatomy-Atlas/data-les/model-earreal.bin.gz'); pickle.dump((H,L),open('E.pkl','wb')); lo,hi=np.array(H['lo']),np.array(H['hi'])
w=lambda k:lo+L[k][0]*(hi-lo)/16383

import sys; sys.path[:0]=['/home/claude/fine','/home/claude/w/Anatomy-Atlas/tools/models']
from streams import *; import pickle,trimesh,cv2; from scipy.spatial import cKDTree; from br import *; from sdf import tube,shade
H,L=pickle.load(open('/home/claude/ear2/E.pkl','rb')); lo,hi=np.array(H['lo']),np.array(H['hi']); w=lambda k:lo+L[k][0]*(hi-lo)/16383; T=cKDTree(w('vest')); A=np.array
def near(k,f=lambda v:v[:,0]>-99): v=w(k); d=T.query(v)[0]; return v[(d<.15)&f(v)]
V0=w('vest'); vc=V0.mean(0); print('vest centre',vc.round(2))
def spl(k,c,R): v=w(k); f=L[k][2]; return np.linalg.norm(v[f].mean(1)-c,axis=1)<R
E={}
a=near('acan',lambda v:v[:,2]>-1.2).mean(0); l=near('lcan',lambda v:v[:,2]>-1.2).mean(0); p=near('pcan').mean(0); print('amp',a.round(2),l.round(2),p.round(2))
def rad(k,c):   # calibre of the canal along its way from the vestibule
    v=w(k); d=np.linalg.norm(v-c,axis=1); o=[]
    for r in np.arange(.4,5,.4):
        s=v[np.abs(d-r)<.15]
        if len(s)<8: continue
        cl=trimesh.grouping.clusters(s,.35); s=max(cl,key=len); s=v[np.abs(d-r)<.15][s]; q=s-s.mean(0); o.append((round(float(r),1),round(float(np.sqrt((np.linalg.svd(q,full_matrices=False)[1][:2]**2/len(s))).mean()*2*1.41),2)))
    return o
for k,c in(('acan',a),('lcan',l),('pcan',p)): print(k,rad(k,c))
s=near('sta'); fc=s.mean(0); u,sv,vt=np.linalg.svd(s-fc,full_matrices=False); ps=(s-fc)@vt.T; print('footplate',fc.round(2),np.ptp(ps,axis=0).round(2),vt.round(2))
mv=w('mal'); top=mv[mv[:,1]>4.2].mean(0); B=trimesh.Trimesh(w('bone'),L['bone'][2],process=False); 
for d in((0,1,0),(0,1,-.2),(.1,1,0),(-.2,1,0),(0,1,.2)):
    o,_,_=B.ray.intersects_location([top+A(d)*.2],[A(d)/np.linalg.norm(d)]); print('roof',d,sorted((np.linalg.norm(o-top,axis=1)).round(2))[:3])

out={}
for k,v in L.items():
    if k in('acan','pcan','lcan'):
        c,R,n={'acan':(a,2.35,'aamp'),'pcan':(p,2.5,'pamp'),'lcan':(l,2.55,'lamp')}[k]; m=spl(k,c,R); out[k]=(v[0],v[1],v[2][~m]); out[n]=(v[0],v[1],v[2][m]); H['at'][n]=w(k)[v[2][m]].reshape(-1,3).mean(0).round(3).tolist(); q=w(k)[np.unique(v[2][m])]; g_=q.mean(0); q=q[np.linalg.norm(q-g_-(g_-c)*.0,axis=1)<1.15]; H['at'][n]=q[np.argmax((q-vc)@A({'acan':(-.2,.6,1),'pcan':(0,-1,-.5),'lcan':(-1,.4,.3)}[k]))].round(3).tolist()
        cc=trimesh.Trimesh(w(k),v[2][m],process=False); print(n,m.sum(),len(cc.split(only_watertight=False)))
    elif k=='vest':
        W=w(k); f=v[2]; c=W[f].mean(1); nn=np.cross(W[f[:,1]]-W[f[:,0]],W[f[:,2]]-W[f[:,0]]); nn/=np.linalg.norm(nn,axis=1,keepdims=True)+1e-12; ou=c-vc; ou/=np.linalg.norm(ou,axis=1,keepdims=True)
        me=A([.72,.55,-.42]); sp=A([.72,-.25,.65]); me/=np.linalg.norm(me); sp/=np.linalg.norm(sp); e=(ou@me>.80); s_=(ou@sp>.84)&~e
        out[k]=(v[0],v[1],f[~(e|s_)]); out['erec']=(v[0],v[1],f[e]); out['srec']=(v[0],v[1],f[s_])
        for n,m,d in(('erec',e,me),('srec',s_,sp)): q=c[m]; H['at'][n]=q[np.argmin(np.linalg.norm(q-q.mean(0),axis=1))].round(3).tolist(); print(n,m.sum())
    else: out[k]=v
def new(n,m,at):
    V,F,N=shade(m); out[n]=(np.round((V-lo)/(hi-lo)*16383).astype(np.int32),np.round(np.nan_to_num(N)*127).astype(np.int32),F); H['at'][n]=[round(float(x),3) for x in at]
ax1,ax2=vt[0],vt[1]; ring=[fc+vt[2]*0+ax1*1.46*np.cos(t)+ax2*.80*np.sin(t) for t in np.linspace(0,2*np.pi,41)]; new('ow',tube(ring,.10,8,3),ring[10])
new('slm',tube([top-A([0,.1,0]),top+A([.02,.9,0]),top+A([0,1.95,0])],[.18,.12,.26],12,8),top+A([.1,1.0,0]))
write('/home/claude/ear2/new.bin.gz',H,out)
H2,L2=read('/home/claude/ear2/new.bin.gz'); w2=lambda k:lo+L2[k][0]*(hi-lo)/16383
assert sum(len(x[2]) for k,x in L2.items() if k not in('ow','slm'))==sum(len(x[2]) for x in L.values())
C=[(w2(k),L2[k][2],c) for k,c in(('vest','#7f8fe6'),('acan','#58c78a'),('pcan','#3fa7a0'),('lcan','#a5d45c'),('crus','#2f8f6a'),('sta','#a08a75'),('sv','#c79bf0'),('aamp','#e6bf3a'),('pamp','#e08a2e'),('lamp','#f7e08a'),('erec','#b04fd0'),('srec','#e86bb0'),('ow','#ff5a4a'),('mal','#f3e3b3'),('inc','#e2c27e'),('slm','#ffffff'))]
I=[]
for d in((-1,.2,.6),(-1,0,-.2),(1,.4,-.3),(1,0,.6),(0,1,0),(.5,.2,-1)):
    d=A(d,float); I.append(lab(scene(C,d,A([1,2,-1]),9,560),d,A([1,2,-1]),9,[(k,A(H['at'][k])) for k in('aamp','pamp','lamp','erec','srec','ow','slm')]))
grid('/tmp/ear2.png',I,3)
