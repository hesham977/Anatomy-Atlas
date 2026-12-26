# The cerebellum in detail: lobules, fissures and folia of one half, and the midsagittal section with the arbor vitae.
# Drawn for this atlas: the outline and the main fissures follow the cerebellum of the Allen Human Reference Atlas 3D 2020 (CC BY 4.0); folia and white-matter branches are schematic.
import json,pickle,numpy as np,cv2
from scipy import ndimage as nd
from skimage.measure import marching_cubes
import fast_simplification as fs
H=.4
#        id    name (without side)                          colour
LOB=[('lin','lingula of cerebellum','#d9483f'),('cen','central lobule of vermis','#ef8f3c'),('cul','culmen','#f2c14e'),('dec','declive','#7fc46a'),('fol','folium of vermis','#3f9f86'),('tub','tuber of vermis','#4aa3e2'),('pyr','pyramid of vermis','#5b6fd0'),('uvu','uvula of vermis','#a877d8'),('nod','nodule of vermis','#e0609a'),
 ('ala','ala (wing) of central lobule','#f3b27a'),('aqu','anterior quadrangular lobule','#f7dc8f'),('sim','posterior quadrangular lobule (lobulus simplex)','#a9d998'),('ssl','superior semilunar lobule','#7cc7b4'),('isl','inferior semilunar lobule','#8fc6ee'),('gra','gracile lobule','#7f9fd8'),('biv','biventral lobule','#9aa2e6'),('ton','tonsil of cerebellum','#cdaae8'),('flo','flocculus','#f08fbc'),('wm','cut surface of the white matter of cerebellum (towards the peduncles)','#f3e6cf')]
ID={l[0]:i+1 for i,l in enumerate(LOB)}
B={ # borders: |x| -> angle round the transverse axis (0 = front, 90 = top, 180 = back, 270 = below)
 'lin':([0,60],[46,46]),'cen':([0,8,14,19,24,60],[74,70,54,30,0,0]),'pri':([0,6,14,25,34,40,42,44],[133,130,126,112,90,50,20,0]),
 'psf':([0,4,10,30,38,41,43,44,44.6],[163,165,160,154,145,125,95,40,0]),'hor':([0,4,10,30,45,50,53,56],[172,171.5,171,175,180,190,205,214]),
 'ans':([0,10,25,40,50,55],[196,196,200,211,226,240]),'pbv':([0,8,12,25,40,50,55],[211,211,214,222,238,254,265])}
bd=lambda k,x:np.interp(x,*B[k])
axy=lambda x:(np.interp(x,[0,6,22,45,60],[-52,-51,-43,-44,-45]),np.interp(x,[0,6,22,45,60],[-29,-30,-37,-41.5,-41.5]))
def cerebellum():
    q=np.load('/tmp/cbm.npz'); cl=q['cl']; J=json.load(open('names.json')); O=np.array(J['org']); V=np.load('V.npy')
    i0=int(q['i0']); sub=cl[:, :166,:160]; core_=np.isin(V[:i0+1,:166,:160],[128,127,118]) ; wmv=V[:i0+1,:166,:160]==64
    sub=sub&~np.isin(V[:i0+1,:166,:160],[128])
    # nothing of the closed fourth ventricle, tonsils end on their own side
    F=np.concatenate([sub,sub[:-1][::-1]],0); F=np.pad(F,6)
    s=nd.distance_transform_edt(~F)-nd.distance_transform_edt(F); s=nd.gaussian_filter(s*.5,1.4)
    ox=O-3.
    x=np.arange(-59,1.2,H); y=np.arange(-97,-26,H); z=np.arange(-70,6,H); X,Y,Z=np.meshgrid(x,y,z,indexing='ij')
    c=[(X-ox[0])*2,(Y-ox[1])*2,(Z-ox[2])*2]; S=nd.map_coordinates(s,c,order=1,mode='nearest')
    near=lambda m:nd.map_coordinates(nd.gaussian_filter(np.pad(np.concatenate([m,m[:-1][::-1]],0),6).astype(np.float32),1.2),c,order=1)
    PED=near(core_|(V[:i0+1,:166,:160]==64)&(~q['M'][:,:166,:160]|True)&(nd.distance_transform_edt(sub|core_)<2.2))
    ax=np.abs(X); a,b=axy(ax); rng=np.random.default_rng(5)
    def noise(sg,am):
        n=nd.gaussian_filter(rng.normal(size=(40,48,52)),sg); n*=am/n.std(); return nd.zoom(n,[X.shape[i]/n.shape[i] for i in range(3)],order=1)[:X.shape[0],:X.shape[1],:X.shape[2]]
    th=(180-np.degrees(np.arctan2(Z-b,-(Y-a))))%360; th=np.where(th>352,0,th); r=np.hypot(Y-a,Z-b); tn=th+noise(1.6,1.1)
    L=np.zeros(X.shape,np.uint8); vx=nd.gaussian_filter1d(np.interp(np.arange(361),[0,46,60,100,133,150,163,172,190,205,220,240,290,330],[3.6,4,5.2,6.6,7.2,7,5,4,5,5.8,5.4,4.4,5,5]),5)[np.clip(th,0,360).astype(int)]; ver=ax<vx
    e=[bd(k,ax) for k in('lin','cen','pri','psf','hor','ans','pbv')]
    k=np.sum([tn>q_ for q_ in e],0)          # 0 lin .. 7 below prebiventral
    for i,n in enumerate(['ala','ala','aqu','sim','ssl','isl','gra','biv']): L[(k==i)]=ID[n]
    L[(L==ID['ala'])&(ax>21.5)]=ID['aqu']
    vb=[46,74,133,163,172,196,232,290]; kv=np.sum([tn>q_ for q_ in vb],0)
    for i,n in enumerate(['lin','cen','cul','dec','fol','tub','pyr','uvu','nod']): L[ver&(kv==i)]=ID[n]
    # tonsil: medial part of the lower surface, beside the uvula
    tx=np.interp(tn,[212,222,240,270,300],[9,12.4,13.2,13.6,13.4]); T_=(~ver)&(tn>213)&(ax<tx)&(tn<312); L[T_]=ID['ton']
    fl=(((ax-20.5)/8.5)**2+((Y+38.5)/6.)**2+((Z+46.)/4.4)**2); fd=(np.sqrt(fl)-1)*4.6     # flocculus
    S=np.maximum(S,np.clip(2.6-fd,-9,3)*.6*(tn>262)+(-9)*(tn<=262)); S2=np.minimum(S,fd); L[(fd<.8)&(fd<S+.5)]=ID['flo']; S=S2
    D=np.zeros(X.shape,np.float32); mm=np.pi/180*np.maximum(r,1)
    def gn(u): g=np.gradient(u.astype(np.float32),H); return np.sqrt(g[0]**2+g[1]**2+g[2]**2)
    def cut(d,m,w,dep): np.maximum(D,np.where(m,dep*np.exp(-(d/np.maximum(gn(d),.15)/w)**2),0),out=D)
    for kk,dep in(('pri',5),('psf',4.5),('hor',7),('cen',3),('ans',3),('pbv',3.6)): cut(tn-bd(kk,ax),~ver,.62,dep)
    for q_,dep in zip(vb,(3,3,6,4,4,4,5,5)): cut(tn-q_,ver,.62,dep)
    cut(ax-vx,th>195,.6,4); cut(ax-vx,(th>160)&(th<=195),.5,2); cut(ax-vx,th<=160,.5,.8)
    cut(ax-tx,(~ver)&(tn>213)&(tn<312),.62,5); cut(tn-213,(~ver)&(ax<tx),.62,4)
    # folia
    gS=np.gradient(nd.gaussian_filter(S,1.5),H); q_=np.sqrt(sum(p*p for p in gS))+1e-3; gS=[p/q_ for p in gS]
    def folia(lo,hi,n,m,A=1.05,t=tn):
        u=((t-lo)/np.maximum(hi-lo,1.)*n).astype(np.float32) if n else t; gu=np.gradient(u,H); q_=sum(p*q for p,q in zip(gu,gS)); tg=np.sqrt(np.maximum(sum(p*p for p in gu)-q_*q_,0)); w=1/np.maximum(tg,1e-3); am=A*np.clip((w-.8)/1.,0,1)*np.clip((7-w)/2,0,1); g=am*(1-np.abs(np.sin(np.pi*u))**.55)
        j=np.floor(u+.5).astype(int); keep=np.where((np.sin(j*2.7+X*.09+Y*.05)>-.25)|ver,1,.4); D[m]=np.maximum(D[m],(g*keep)[m])
    E={'ala':(18+0*ax,e[1],9),'aqu':(e[1],e[2],13),'sim':(e[2],e[3],8),'ssl':(e[3],e[4],8),'isl':(e[4],e[5],7),'gra':(e[5],e[6],4),'biv':(e[6],np.interp(ax,[13,25,40,55],[318,312,305,300]),19)}
    zh=np.interp(ax,[4,10,22,30,38,50,56],[-22,-25,-31,-35,-39,-44,-46]); E['ssl']=(0,0,0)
    for n,(lo,hi,m) in E.items(): folia(lo,hi,m,L==ID[n],t=(Z-zh+noise(2,.5))/2.25 if n=='ssl' else tn)
    for n,lo,hi,m in(('lin',20,46,5),('cen',46,74,6),('cul',74,133,13),('dec',133,163,6),('fol',163,172,2),('tub',172,196,5),('pyr',196,232,7),('uvu',232,290,9),('nod',290,335,5)): folia(lo+0*ax,hi+0*ax,m,L==ID[n],.95)
    tt=(Z*.93-Y*.0+ax*.35)*1.0; g=1.0*(1-np.abs(np.sin(np.pi*tt/2.5))**.55); m=L==ID['ton']; D[m]=np.maximum(D[m],g[m])
    g=.8*(1-np.abs(np.sin(np.pi*(ax+.25*Z)/2.1))**.6); m=L==ID['flo']; D[m]=np.maximum(D[m],g[m])
    q6=nd.binary_opening((V[:i0+1,:166,:160]==64)|(V[:i0+1,:166,:160]==63),iterations=3); q6[:,:,140:]=False; WM=near(q6)>.5; WM&=(ax>2.2)&(S<1.2); WM=nd.binary_opening(WM,iterations=2); L[WM]=ID['wm']; D[WM]=0
    P={}; G=np.maximum(nd.gaussian_filter(S+D,.55),X)                       # flat cut at the midline
    for i,(n,_,_) in enumerate(LOB):
        lm=nd.gaussian_filter((L==i+1).astype(np.float32),.8); f=np.maximum(G,(.5-lm)*2.6); f=f if n=='wm' else np.maximum(f,-(S+13))
        bx=np.argwhere(f<0)
        if not len(bx): print('empty',n); continue
        lo=np.maximum(bx.min(0)-2,0); hi=bx.max(0)+3; f=f[lo[0]:hi[0],lo[1]:hi[1],lo[2]:hi[2]]; f=np.pad(f,1,constant_values=1.)
        l,k_=nd.label(f<0); print(n,(f<0).sum()) if n in("nod","lin") else 0; cnt=np.bincount(l.ravel()); cnt[0]=0; bad=np.isin(l,np.nonzero(cnt<max(60,.05*cnt.max()))[0])&(l>0); f=np.where(bad,.3,f)
        v,t,_,_=marching_cubes(f,0); n0=len(v); v,t=fs.simplify(v.astype(np.float32),t.astype(np.int32),target_reduction=RED,agg=7)
        v=(v-1+lo)*H+[x[0],y[0],z[0]]; v[:,0]=np.minimum(v[:,0],-.02); P[n]=(v,t.astype(int)); print(n,n0,len(v))
    print('total',sum(len(p[0]) for p in P.values())); return P
# ---------------------------------------------------------------- midsagittal section: cortex of every lobule, white matter (arbor vitae)
SEG=[('lin',[(24,46)]),('cen',[(46,60),(60,74)]),('cul',[(74,91),(91,112),(112,133)]),('dec',[(133,148),(148,163)]),('fol',[(163,172)]),('tub',[(172,185),(185,196)]),('pyr',[(196,214),(214,232)]),('uvu',[(232,251),(251,270),(270,285)]),('nod',[(285,338)])]
def section():
    import shapely as sh
    from shapely.geometry import Polygon,LineString,Point
    from shapely.ops import unary_union
    q=np.load('/tmp/cbm.npz'); V=np.load('V.npy'); O=np.array(json.load(open('names.json'))['org']); i0=int(q['i0'])
    m=np.isin(V[i0-1,:,:160],[62,64])&(np.arange(V.shape[1])[:,None]*.5+O[1]<-40)|q['cl'][i0-1,:,:160]&(V[i0-1,:,:160]==0); m[:,:int((-51-O[2])*2)]=0
    m[int((-46.5-O[1])*2):, :int((-31-O[2])*2)]=0; l,n=nd.label(m); m=l==np.argmax(np.bincount(l.ravel())[1:])+1; m=nd.binary_fill_holes(m)
    big=cv2.resize(m.astype(np.float32),None,fx=10,fy=10,interpolation=cv2.INTER_LINEAR); big=cv2.GaussianBlur(big,(0,0),16)
    c,_=cv2.findContours((big>.5).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); c=max(c,key=len)[:,0].astype(float)   # columns = z, rows = y
    out=Polygon(np.c_[(c[:,1]+.5)*.05+O[1]-.25,(c[:,0]+.5)*.05+O[2]-.25]).simplify(.05).buffer(0); A0=np.array([-52.5,-29.2]); dr=lambda t:np.array([np.cos(np.radians(180-(180-t))),np.sin(np.radians(t))])
    d_=lambda t:np.array([np.cos(np.radians(t)),np.sin(np.radians(t))])                              # 0 front, 90 up, 180 back
    def hit(t):
        g=out.boundary.intersection(LineString([A0,A0+d_(t)*70])); P=[np.array(p.coords[0]) for p in getattr(g,'geoms',[g]) if not p.is_empty]; return max([np.linalg.norm(p-A0) for p in P]+[3.])
    rng=np.random.default_rng(2); C={}; W=[]
    # a fissure is a gently bent line from the surface towards the centre
    deep={46:.62,74:.7,133:.74,163:.62,172:.5,196:.72,232:.72,285:.6}
    def ray(t,k,off=0.):  # k = share of the way inwards
        R=hit(t); r=np.linspace(R+3,max(R*(1-k),3.2),14); b=1.9*np.sin(r/R*np.pi)*(r<R)*min(1,R/25); return np.array([A0+d_(t)*x+d_(t+90)*y for x,y in zip(r,b)])
    cutl=[]
    for n,sg in SEG:
        for a,b in sg:
            for t in(a,b):
                k=deep.get(t); cutl.append(LineString(ray(t,k if k else .44)).buffer(.2 if k else .13))
    cuts=unary_union(cutl)
    for n,sg in SEG:
        Cn=[]
        for a,b in sg:
            la=ray(a,.995)[1:]; lb=ray(b,.995)[1:]; R=70
            wedge=Polygon(np.vstack([[A0+d_(a)*R],la[la[:,0]*0+np.linalg.norm(la-A0,axis=1)>2.],[A0],lb[::-1][np.linalg.norm(lb[::-1]-A0,axis=1)>2.],[A0+d_(b)*R],[A0+d_((a+b)/2)*R*1.2]])).buffer(0)
            pc=wedge.intersection(out).difference(cuts); pc=pc.buffer(-.4).buffer(.4)          # rounded corners
            if pc.is_empty: continue
            pc=max(getattr(pc,'geoms',[pc]),key=lambda g:g.area); Cn.append(pc)
            mid=(a+b)/2; ho=hit(mid); tip=max(ho-2.6,ho*.7); tr=np.array([A0+d_(mid)*x+d_(mid+90)*(1.9*np.sin(x/ho*np.pi)*min(1,ho/25)+.35*np.sin(x*.5+a)) for x in np.linspace(0,tip,40)])
            tr=np.array([p for p in tr if pc.buffer(-.9).contains(Point(p)) or np.linalg.norm(p-A0)<ho*.5]); wd=np.interp(np.linspace(0,1,len(tr)),[0,.35,1],[1.15,.62,.3])*min(1,(b-a)/15+.25)
            Wn=[LineString(tr[i:i+2]).buffer((wd[i]+wd[i+1])/2) for i in range(len(tr)-1)]
            ring=pc.exterior; Ln=ring.length; N=int(Ln/2.05); gro=[]
            for i in range(N):
                p=np.array(ring.interpolate((i+.5+rng.uniform(-.12,.12))*Ln/N).coords[0]); rr=np.linalg.norm(p-A0)
                if rr<ho*.36+2.: continue
                j=np.linalg.norm(tr-p,axis=1); w_=j+.0; k=int(np.argmin(w_)); k=max(0,k-int(np.clip(j[k]*1.1,1,9))); s0=tr[k]; dd=p-s0; Lp=np.linalg.norm(dd)
                if Lp<1.5: continue
                e_=s0+dd*(1-.95/Lp); md=(s0+e_)/2+np.array([-dd[1],dd[0]])/Lp*.12*Lp*np.sign(np.cross(np.r_[tr[min(k+1,len(tr)-1)]-tr[max(k-1,0)],0],np.r_[dd,0])[2])
                pts=[(1-u)**2*s0+2*u*(1-u)*md+u*u*e_ for u in np.linspace(0,1,7)]; Wn+= [LineString(pts[i:i+2]).buffer(w) for i,w in zip(range(6),(.34,.3,.27,.24,.22,.2))]
                g0=np.array(ring.interpolate((i+1)*Ln/N%Ln).coords[0]); g1=np.array(ring.interpolate(((i+1)*Ln/N+.05)%Ln).coords[0]); tt=(g1-g0)/(np.linalg.norm(g1-g0)+1e-9); nn=np.array([-tt[1],tt[0]]); nn=nn if pc.contains(Point(g0+nn*.3)) else -nn
                gro.append(LineString([g0-nn*.6,g0+nn*rng.uniform(.9,1.5)]).buffer(.11))
            w_=unary_union(Wn).intersection(pc.buffer(.02) if False else unary_union([pc.buffer(-.55),Point(A0).buffer(ho*.5).intersection(out)]))
            g=unary_union(gro); Cn[-1]=pc.difference(g).buffer(-.03).buffer(.03); W.append(w_)
        C[n]=unary_union(Cn).simplify(.03)
    core=Point(A0).buffer(3.4).intersection(out.buffer(-.4)); Wm=unary_union(W+[core]).buffer(.12).buffer(-.12).simplify(.03)
    for n in C: C[n]=C[n].difference(Wm.buffer(.0))
    def plate(g,x0,x1):
        V_=[];F_=[]; o=0
        for pg in getattr(g,'geoms',[g]):
            if pg.geom_type!='Polygon' or pg.area<.15: continue
            pg=sh.geometry.polygon.orient(pg)
            for t in sh.constrained_delaunay_triangles(pg).geoms: c=np.array(t.exterior.coords)[:3]; V_.append(np.c_[np.full(3,x1),c]); F_.append([o,o+1,o+2]); o+=3; V_.append(np.c_[np.full(3,x0),c[::-1]]); F_.append([o,o+1,o+2]); o+=3
            for rg in[pg.exterior,*pg.interiors]:
                c=np.array(rg.coords)
                for a,b in zip(c[:-1],c[1:]): V_.append(np.array([[x0,*a],[x0,*b],[x1,*b],[x1,*a]])); F_+=[[o,o+1,o+2],[o,o+2,o+3]]; o+=4
        V_=np.vstack(V_); F_=np.array(F_); k=np.round(V_*200).astype(int); nx=np.arange(len(V_))  # weld the flat face, keep sharp edges
        fl=np.zeros(len(V_),bool); fl[F_[:, :].reshape(-1)]=False; u,ix,iv=np.unique(np.c_[k,np.r_[[0]*0,[0]*len(k)]],axis=0,return_index=True,return_inverse=True)
        n_=np.cross(V_[F_[:,1]]-V_[F_[:,0]],V_[F_[:,2]]-V_[F_[:,0]]); face=np.abs(n_[:,0])>1e-9; tag=np.zeros(len(V_),int); tag[F_[~face].reshape(-1)]=1; up=V_[F_[:,0],0]>(x0+x1)/2; bad=face&(up!=(n_[:,0]>0)); F_[bad]=F_[bad][:,::-1]
        u,ix,iv=np.unique(np.c_[k,tag],axis=0,return_index=True,return_inverse=True); return V_[ix],iv.reshape(-1)[F_]
    P={n:plate(g,-.4,.8) for n,g in C.items()}; P['wm']=plate(Wm,-.4,1.05); print({n:len(p[0]) for n,p in P.items()},sum(len(p[0]) for p in P.values())); return P
RED=.82
if __name__=='__main__':
    import sys
    if 'sec' not in sys.argv: pickle.dump(cerebellum(),open('cbl.pkl','wb'))
    pickle.dump(section(),open('cbsec.pkl','wb'))
