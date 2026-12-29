import numpy as np, trimesh, pickle, scipy.ndimage as nd, sys; sys.path.insert(0,'/home/claude/hd'); from sdf import tube
from scipy.sparse import coo_matrix
z=np.load('ext.npz'); v,t=z['v'].astype(float),z['t'].astype(int); q=np.load('vol.npz'); lo=q['lo']; W=np.load('lab2.npz')['W']
import fast_simplification as fs
v,t=fs.simplify(v.astype('f4'),t.astype('i8'),1-430000/len(t),agg=3); v=v.astype(float); t=t.astype(int)
m=trimesh.Trimesh(v,t,process=False); c=m.triangles_center; n=m.face_normals; i=np.clip(np.round((c-lo)/.44).astype(int),0,np.array(W.shape)-1); L=W[i[:,0],i[:,1],i[:,2]].astype(int)
x,y,zz=c.T; f=y>16; box=lambda a,b,d,e: (x>a)&(x<b)&(zz>d)&(zz<e)&f
L[(((x-14)/7.9)**4+((zz-7.8)/6.9)**4<1)&(n[:,1]>-.2)&(y>20)]=11; L[(((x+20.5)/7.8)**4+((zz-8)/4.9)**4<1)&(n[:,1]>-.2)&f]=11; L[box(-14,-8.8,2.5,12)&(L==9)]=11; L[box(2.2,8.6,5,15)&(L!=9)&(L!=1)]=11
ell=lambda cx,cz,rx,rz: ((x-cx)/rx)**2+((zz-cz)/rz)**2<1
L[ell(19.3,-2.0,7.4,3.7)&(y>19)]=10; L[ell(-21.4,0.2,8.1,4.6)&(y>17)]=10
L[ell(0,4.5,3.4,3.2)&(y>8)&(L!=11)]=12
adj=m.face_adjacency; N=len(t); A=coo_matrix((np.ones(2*len(adj)),(np.r_[adj[:,0],adj[:,1]],np.r_[adj[:,1],adj[:,0]])),shape=(N,N)).tocsr()
for k in range(14):       # smooth the outlines
    H=np.zeros((N,13)); H[np.arange(N),L]=1; B=H
    for _ in range(3): B=A@B+B
    L=B.argmax(1)
av=np.abs(x); V=L.copy().astype(object); nm={1:'l14',2:'l5',3:'l6',4:'cr1',5:'cr2',6:'l7b',7:'l8a',8:'l8b',9:'ton',10:'floc',11:'ped',12:'nod'}
P=np.array([nm.get(int(a),'l6') for a in L],object)
P[(L==1)&(av<5.5)&(zz<16.5)&(y>8)]='ling'; P[(L==1)&(av<6)&(P=='l14')&(y>4)]='cen'; P[((L==1)|(L==2))&(av<6.5)&(y<=4)]='culm'; P[(L==3)&(av<6)]='decl'; P[((L==4)|(L==5)|(L==6))&(av<4.5)]='fotu'; P[((L==7)|(L==8))&(av<5)]='pyr'; P[(L==9)&(av<3.6)&((zz>-9)|(y<8))]='uvu'
ids=sorted(set(P)); code={a:i for i,a in enumerate(ids)}; C=np.array([code[a] for a in P])
for k in range(6):
    H=np.zeros((N,len(ids))); H[np.arange(N),C]=1; B=H
    for _ in range(2): B=A@B+B
    C=B.argmax(1)
P=np.array(ids,object)[C]; inv={'l14':1,'ling':1,'cen':1,'culm':1.5,'l5':2,'l6':3,'decl':3,'cr1':4,'cr2':5,'fotu':4.5,'l7b':6,'l8a':7,'l8b':8,'pyr':7.5,'ton':9,'uvu':9,'floc':10,'nod':10,'ped':11}; Lb=np.array([inv[a] for a in P])
E_=m.face_adjacency_edges; a,b=Lb[adj[:,0]],Lb[adj[:,1]]; lo_,hi_=np.minimum(a,b),np.maximum(a,b); vn=m.vertex_normals
F={'f_pri':(lo_<=2)&(hi_==3),'f_psu':(lo_==3)&(hi_>=4)&(hi_<=4.5),'f_hor':(lo_==4)&(hi_==5),'f_pre':((lo_==6)|(lo_==4.5)|(lo_==5))&(hi_>=7)&(hi_<=8),'f_sec':(lo_>=7)&(lo_<=8)&(hi_==9),'f_pla':(lo_<10)&(lo_>=4)&(hi_==10)}
out=[]
for k,s in F.items():
    e=E_[s]; u,ix=np.unique(e,return_inverse=True); ix=ix.reshape(-1,2); p=v[u]; M=coo_matrix((np.ones(2*len(ix)),(np.r_[ix[:,0],ix[:,1]],np.r_[ix[:,1],ix[:,0]])),shape=(len(u),)*2).tocsr(); d=np.asarray(M.sum(1)).ravel()[:,None]
    from scipy.sparse.csgraph import connected_components as cc; ncc,cl=cc(M); ln=np.bincount(cl[ix[:,0]],np.linalg.norm(p[ix[:,0]]-p[ix[:,1]],axis=1)); 
    for _ in range(10): p=.5*p+.5*(M@p)/d
    p=p+vn[u]*.22; ts=[]
    for i0,j0 in ix:
        if ln[cl[i0]]<9: continue
        A0,B0=p[i0],p[j0]; g=B0-A0; l=np.linalg.norm(g)
        if l<1e-3: continue
        g/=l; h=np.cross(g,vn[u[i0]]); h/=np.linalg.norm(h)+1e-9; w=np.cross(g,h); an=np.arange(5)*2*np.pi/5; ring=.34*(np.cos(an)[:,None]*h+np.sin(an)[:,None]*w); q0,q1=A0-g*.10+ring,B0+g*.10+ring; J=np.arange(5); ts.append((np.r_[q0,q1],np.r_[np.c_[J,(J+1)%5,J+5],np.c_[(J+1)%5,(J+1)%5+5,J+5]]))
    o=0; VV=[];FF=[]
    for a_,b_ in ts: VV.append(a_); FF.append(b_+o); o+=len(a_)
    out.append((k,np.vstack(VV),np.vstack(FF),None)); print(k,len(ts))
T=lambda a: np.asarray(a)[:,[0,2,1]]*[-1,1,1]
pickle.dump(dict(V=T(v),F=t,P=P.astype(str),N=T(vn),X=[(k,T(a),b,None) for k,a,b,_ in out]),open('/home/claude/hd/cb.pkl','wb')); import collections; print(collections.Counter(P.tolist()))
# midline section
import shapely.geometry as sg; from skimage.measure import find_contours; from shapely.ops import unary_union
a=q['a']; h=float(q['h']); k=int(round((0.0-lo[0])/h)); s=nd.gaussian_filter(a[k].astype('f4'),.28); 
s2=nd.zoom(s,3,order=1); d=nd.distance_transform_edt(s2>.55)*h/3; Ws=W[int(round(-lo[0]/.44))]
np.savez('sec.npz',s=s2,d=d,W=Ws,lo=lo,h=h); print(s2.shape,d.max())

# polygons of the section: grey matter by lobule, white matter
import mapbox_earcut as me
from shapely.geometry import Polygon; from shapely import affinity
def polys(mask):
    F_=nd.gaussian_filter(np.pad(mask.astype('f4'),2),.7); R=[np.round(c_-2,3) for c_ in find_contours(F_,.5) if len(c_)>24]; P_=sorted([Polygon(r).buffer(0) for r in R if len(r)>8],key=lambda p:-p.area); out=[]
    for p in P_:
        for g_ in (p.geoms if p.geom_type=='MultiPolygon' else [p]):
            if g_.area<20: continue
            rp=g_.representative_point(); inside=F_[int(rp.x)+2,int(rp.y)+2]>.5
            if inside: out.append(Polygon(g_.exterior))
            else:
                for q_ in range(len(out)):
                    if out[q_].contains(rp): out[q_]=out[q_].difference(g_); break
    return out
def flat(ps,xx,name):
    VV=[];FF=[];o=0
    for p in ps:
        for g_ in (p.geoms if p.geom_type=='MultiPolygon' else [p]):
            g_=g_.simplify(.35); rings=[np.array(g_.exterior.coords)[:-1]]+[np.array(r.coords)[:-1] for r in g_.interiors]; vv=np.vstack(rings).astype('f8'); T_=me.triangulate_float64(vv,np.cumsum([len(r) for r in rings]).astype('uint32')).reshape(-1,3).astype(int); VV.append(np.c_[np.full(len(vv),xx),vv*h/3+[lo[1],lo[2]]]); FF.append(T_+o); o+=len(vv)
    V_=np.vstack(VV); F_=np.vstack(FF); nn=np.cross(V_[F_[:,1]]-V_[F_[:,0]],V_[F_[:,2]]-V_[F_[:,0]])[:,0]; F_[nn<0]=F_[nn<0][:,::-1]; return name,T(V_),F_,None
sy=np.arange(s2.shape[0])*h/3+lo[1]; sz=np.arange(s2.shape[1])*h/3+lo[2]; Yg,Zg=np.meshgrid(sy,sz,indexing='ij'); J1=np.clip(((Yg-lo[1])/.44).round().astype(int),0,Ws.shape[0]-1); J2=np.clip(((Zg-lo[2])/.44).round().astype(int),0,Ws.shape[1]-1); Lg=Ws[J1,J2].astype(int)
Lg[(Lg==9)&(Zg>1.4)&(Zg<9.4)&(Yg>6)]=10
Lg[(Lg==9)&(Zg<-7+.6*Yg)&(Yg>-4)]=12
sec=[]; gm=s2>.55
for a_,nn in ((1,'s_ant'),(2,'s_cul'),(3,'s_dec'),(4,'s_fol'),(7,'s_pyr'),(9,'s_uvu'),(12,'s_ton'),(10,'s_nod')):
    mk=np.isin(Lg,{4:[4,5,6],7:[7,8]}.get(a_,[a_]))&gm; 
    if a_==1:
        l_=mk&(Yg>15)&(Zg<16); sec.append(flat(polys(l_),0.02,'s_lin')) if l_.sum()>300 else None; mk&=~l_
    if mk.sum()>200: sec.append(flat(polys(mk),0.02,nn)); print(nn,mk.sum())
sec.append(flat(polys(d>.80),0.10,'s_wm'))
half=c[:,0]<-.05; keep=np.flatnonzero(half); vs=v.copy(); vs[:,0]=np.minimum(vs[:,0],0)
cap=nd.binary_fill_holes(gm); hull2=nd.binary_closing(cap,iterations=6); hull2=nd.binary_fill_holes(hull2); sec.append(flat(polys(hull2),-.12,'s_gap'))
pickle.dump(dict(V=T(vs),F=t[keep],P=P[keep].astype(str),N=T(vn),X=sec),open('/home/claude/hd/cbs.pkl','wb')); print([(q_[0],len(q_[2])) for q_ in sec])
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; plt.figure(figsize=(9,8)); plt.axes().set_facecolor('#15171b')
for (nme,A_,B_,_),cl_ in sorted(zip(sec,['#ffb3a0','#dd6a5c','#e8915a','#9fd4e8','#4f8fca','#d6e6a8','#b490d8','#f2cf4a','#fff','#333'] if len(sec)==10 else ['#ffb3a0','#dd6a5c','#e8915a','#9fd4e8','#4f8fca','#d6e6a8','#d6b8ee','#b490d8','#f2cf4a','#fff','#333']),key=lambda q_:q_[0][0]!='s_gap'): plt.tripcolor(-A_[:,2],A_[:,1],B_,facecolors=np.zeros(len(B_)),cmap=matplotlib.colors.ListedColormap([cl_]))
plt.axis('equal'); plt.savefig('/tmp/sec.png',dpi=90)
