# Choroid plexus, medullary vela, cisterns of the subarachnoid space and the way of the cerebrospinal fluid, in millimetres of the Allen Human Reference Atlas 3D 2020 brain (CC BY 4.0).
# The cisterns are the real free space between the parts of the atlas brain; plexus, vela and arrows are drawn for this atlas.
import pickle,re,numpy as np
from scipy import ndimage as nd
from skimage.measure import marching_cubes
import fast_simplification as fs
VS=[]
def setup(Vol,NM,ORG):
    isn=lambda rx:np.isin(Vol,[i for i,n in enumerate(NM) if n and re.search(rx,n)]); return isn
def frill(curve,P,r,seed=1,k=16,step=.42):          # tufted cord: a tube with a rough surface
    g=np.random.default_rng(seed); P=np.asarray(P,float); L=np.linalg.norm(np.diff(P,axis=0),axis=1).sum(); n=max(12,int(L/step)); C=curve(P,n); rr=np.interp(np.linspace(0,1,n),np.linspace(0,1,len(r)),r)
    q=nd.gaussian_filter(g.normal(size=(n,k)),(.8,.8),mode=('nearest','wrap')); q/=q.std(); T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; u=np.cross(T[0],(0,0,1.)); u/=np.linalg.norm(u); V=[];F=[]; th=np.linspace(0,2*np.pi,k,endpoint=False)
    for i in range(n):
        u=u-T[i]*(u@T[i]); u/=np.linalg.norm(u); w=np.cross(T[i],u); e=(1 if 0<i<n-1 else .15); V.append(C[i]+(rr[i]*e*(1+.34*q[i]))[:,None]*(np.cos(th)[:,None]*u+np.sin(th)[:,None]*w))
    V=np.vstack(V)
    for i in range(n-1):
        for j in range(k): a=i*k+j;b=i*k+(j+1)%k; F+=[[a,b,b+k],[a,b+k,a+k]]
    c0=len(V); V=np.vstack([V,C[0],C[-1]])
    for j in range(k): F+=[[c0,(j+1)%k,j],[c0+1,(n-1)*k+j,(n-1)*k+(j+1)%k]]
    return V,np.array(F)
def way(tube,curve,join,P,r=.75,gap=13,first=.6,cone=2.1):      # course of the fluid with arrow heads
    C=curve(P,max(20,int(np.linalg.norm(np.diff(np.asarray(P,float),axis=0),axis=1).sum()/1.6))); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]; G=[tube(C,r,8)]; n=max(1,int(round(s[-1]/gap)))
    for q in (np.arange(n)+first)/n*s[-1]:
        at=lambda t:np.array([np.interp(t,s,C[:,j]) for j in range(3)]); a=at(max(0,q-2.4)); b=at(min(s[-1],q+2.4)); G.append(tube(np.array([a,a*.99+b*.01,a*.5+b*.5,b]),[cone*.5,cone,cone*.55,.08],12))
    return join(G)
def cisterns(Vol,ORG):
    B=Vol>0; i0=int(round(-ORG[0]*2)); H=B[:i0+1]; F=np.concatenate([H,H[:-1][::-1]],0); r=26; F=F[:, :330, :230]; Q=F[::2,::2,::2]; Q=np.pad(Q,14); D=nd.distance_transform_edt(~Q); hull=nd.distance_transform_edt(D<=r/2)>r/2-1.4; hull=hull[14:-14,14:-14,14:-14]; free=hull&~F[::2,::2,::2]
    x,y,z=[np.arange(s)*1.+o for s,o in zip(free.shape,(ORG[0],ORG[1],ORG[2]))]; X,Y,Z=np.meshgrid(x,y,z,indexing='ij'); A=np.abs(X); fine=F; out={}
    R={'cm':('cerebellomedullary cistern (cisterna magna)',(A<17)&(Y>-80)&(Y<-46)&(Z<-41)&(Z>-72),'#3f7fe6'),
       'pont':('pontine (prepontine) cistern',(A<12)&(Y>-37)&(Y<2)&(Z<-22)&(Z>-48.5),'#43b0c9'),
       'cpa':('cerebellopontine cistern',(A>=12)&(A<31)&(Y>-46)&(Y<-14)&(Z<-24)&(Z>-50),'#1f8f9f'),
       'ip':('interpeduncular cistern',(A<10.5)&(Y>-24)&(Y<-7)&(Z<=-9)&(Z>=-22),'#f2b04e'),
       'chi':('chiasmatic cistern',(A<12)&(Y>=-7)&(Y<15)&(Z<-9)&(Z>-27),'#e0607a'),
       'quad':('quadrigeminal cistern (cisterna venae magnae cerebri)',(A<13)&(Y>-52)&(Y<-28)&(Z<9)&(Z>-19),'#62b56a'),
       'amb':('ambient cistern',(A>8)&(A<24)&(Y>-37)&(Y<-12)&(Z<2)&(Z>-23),'#a877d8'),
       'syl':('cistern of the lateral cerebral fossa',(A>14)&(A<62)&(Y>-34)&(Y<22)&(Z<18)&(Z>-22),'#e88a3c'),
       'peri':('pericallosal cistern',(A<5)&(Y>-52)&(Y<46)&(Z>2)&(Z<44)&~((Y>-52)&(Y<-28)&(Z<9)),'#8fce3a')}
    for k,(n,m,c) in R.items():
        g=free&m; two=k in('amb','syl','cpa'); q=np.argwhere(m&(X<=0)); lo=np.array([a_[i] for a_,i in zip((x,y,z),q.min(0))]); hi=np.array([a_[i] for a_,i in zip((x,y,z),q.max(0))]); hi[0]=hi[0] if two else -lo[0]
        ce=(lo+hi)/2; ra=(hi-lo)/2*1.1; e_=2.5 if k!='peri' else 6; g&=sum((np.abs(a_-c_)/r_)**e_ for a_,c_,r_ in zip((X,Y,Z),ce,ra))<1
        if two: g=g&(X<0)
        l,q=nd.label(g); 
        if not q: print('none',k); continue
        cnt=np.bincount(l.ravel()); cnt[0]=0; g=np.isin(l,np.nonzero(cnt>max(12,.12*cnt.max()))[0]); print(k,g.sum()/1000,'ml')
        f=nd.zoom(nd.gaussian_filter(np.pad(g,2).astype(np.float32),.75),2,order=1); br=nd.gaussian_filter(np.pad(F[::2,::2,::2],2).astype(np.float32),.5); br=nd.zoom(br,2,order=1); f=np.minimum(f,1.02-br)
        v,t,_,_=marching_cubes(-f,-.42); v,t=fs.simplify(v.astype(np.float32),t.astype(np.int32),target_count=min(len(t),5200 if k in('syl','peri') else 3600)); sc=[(s+4-1)/(2*(s+4)-1) for s in g.shape]; v=(v*sc-2)+[ORG[0],ORG[1],ORG[2]]; out[k]=(n,c,v,t.astype(int),two)
    return out
def add_csf(both,one,Vol,NM,ORG,tube,curve,join,blob,cache={}):
    if not cache:
        cache['c']=cisterns(Vol,ORG); cache['b']=pickle.load(open('cbl.pkl','rb')); cache['s']=pickle.load(open('cbsec.pkl','rb'))
    from build_cbl import LOB
    VER={'lin','cen','cul','dec','fol','tub','pyr','uvu','nod'}; tint=lambda c:'#'+''.join('%02x'%int(int(c[i:i+2],16)*.62+.38*205) for i in(1,3,5))
    for id,n,c in LOB: both('b_'+id,('half of the '+n) if id in VER else n,cache['b'][id],c)
    for id,(v,f) in cache['s'].items(): one('bs_'+id,'Arbor vitae (white matter of the vermis)' if id=='wm' else 'Midsagittal section: '+dict((l[0],l[1]) for l in LOB)[id],(v,f),'#fffaf0' if id=='wm' else tint(dict((l[0],l[2]) for l in LOB)[id]))
    both('b_pfl','peduncle of flocculus',tube(curve([(-14,-41.2,-45),(-10,-45.4,-43.2),(-6.5,-46.4,-41.6),(-3,-46.6,-40)],16),.65,8),'#f7c9de')
    one('b_smv','Superior medullary velum',tube(curve([(0,-37.6,-17.8),(0,-41.6,-22.6),(0,-46,-26.4),(0,-50.6,-29)],18),1,14,(3.6,.32)),'#f6d98a')
    one('b_imv','Inferior medullary velum',tube(curve([(0,-51,-30.8),(0,-47.6,-33.4),(0,-46.1,-37.4),(0,-46.7,-41.4),(0,-48.6,-45)],20),1,14,(5.6,.3)),'#e6b36a')
    cp='#d8364a'
    both('f_cpl','choroid plexus of lateral ventricle',frill(curve,[(-3.2,.2,4.4),(-3,-1.8,12),(-3.8,-8,19.4),(-6,-16,20.8),(-10,-26,19),(-17.4,-35,15.4),(-24.5,-42,10),(-30,-42.5,3),(-33,-37,-3.6),(-33.6,-29,-8.6),(-32,-20,-13.6),(-28.5,-12.5,-18.4)],[.7,1,1.2,1.3,1.5,2.2,3.5,2.6,1.6,1.3,1.1,.6]),cp)
    both('f_cp3','choroid plexus of third ventricle',frill(curve,[(-1,0,2.4),(-.9,-6,-.6),(-.9,-12,-.4),(-.9,-18,2),(-.9,-24,4.6)],[.5,.75,.75,.75,.5],2,12),cp)
    both('f_cp4','choroid plexus of fourth ventricle',join([frill(curve,[(-1,-49.4,-55),(-1.1,-48.4,-50),(-1.3,-47.2,-45.6),(-3,-46.4,-42.6),(-8,-46,-43.2),(-13,-45.2,-44.6),(-17,-42.6,-46)],[.5,.8,.9,.95,1,1.15,1.5],3,12)]),cp)
    W=lambda P,**k:way(tube,curve,join,P,**k); fl='#36c5f0'
    both('f_1','lateral ventricle: flow of cerebrospinal fluid to the interventricular foramen',join([W([(-30,-22,-12),(-33,-34,-3),(-29,-46,8),(-19,-37,16.5),(-11.5,-22,22.5),(-8,-8,20),(-5,-1,9),(-2.6,.2,2)]),W([(-11,22,8),(-9,10,10),(-6,3,8),(-3.4,.6,3)],gap=9)]),fl)
    one('f_2','Third ventricle and cerebral aqueduct: flow of cerebrospinal fluid',W([(0,-1,0),(0,-9,-4.4),(0,-18,-3),(0,-26,-4),(0,-31,-8),(0,-35.4,-14),(0,-38,-21),(0,-41.4,-29)],gap=11,cone=1.9),'#ffd23f')
    one('f_3','Median aperture: flow of cerebrospinal fluid to the cerebellomedullary cistern',W([(0,-43,-33),(0,-45,-42),(0,-48.4,-52),(0,-52,-59),(0,-58,-60)],gap=11,cone=1.9),'#ff8c42')
    both('f_4','lateral aperture: flow of cerebrospinal fluid to the pontine cistern',W([(-1.5,-44.4,-40),(-7,-45.6,-41.8),(-13,-44.6,-44),(-18.5,-38,-47.4),(-18,-28,-49),(-10,-14,-49),(-4,-10.4,-38),(-3,-10,-24),(-3.4,-6,-19.6)],gap=13,cone=1.9),'#ff8c42')
    one('f_5','Flow of cerebrospinal fluid down around the spinal cord',W([(0,-55,-62),(0,-52.5,-70),(0,-51,-84)],gap=10),'#9be15d')
    return cache
