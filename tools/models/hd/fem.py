"""Internal female genital organs seen from behind, enlarged: x = her right, y up, z backwards (towards the viewer), millimetres. The right half is cut open."""
from sdf import *; import scipy.ndimage as nd, pickle
from scipy.interpolate import PchipInterpolator as PC, CubicSpline
sm=lambda t: np.clip(t,0,1)**2*(3-2*np.clip(t,0,1)); P1=lambda q,a,b: PC(a,b)(np.clip(q,min(a),max(a))).astype('f4')
P=[]; add=lambda i,m: P.append((i,m))
def mir(m): m=m.copy(); m.vertices=m.vertices*[-1,1,1]; m.invert(); return m
def path(pts,k=40): p=np.array(pts,float); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; return CubicSpline(s,p)(np.linspace(0,s[-1],k))
g=Grid((-44,-104,-26),(44,46,26),.42); x,y,z=g.x,g.y,g.z; ax=np.abs(x)
yy=[-34,-30,-20,-8,-1,8,18,27,33,37.5,40]; wx=P1(y,yy,[7,12,13.8,13.2,12.2,16,22.5,26,23.5,15,1]); wz=P1(y,yy,[6,10.5,12.2,11.6,10.8,13.5,18,19,16.5,10.5,1])
el=lambda a,b: (np.sqrt((x/a)**2+(z/b)**2)-1)*np.minimum(a,b)
ut=np.maximum(el(wx,wz),np.maximum(y-40,-33.5-y)); ut=sU(ut,sU(capsule(g,(20,29,0),(27,30.5,0),6.5,3.4),capsule(g,(-20,29,0),(-27,30.5,0),6.5,3.4),.1),5)
yc=[-34,-31,-26,-17,-6,-1,6,16,26,29,31]; cx=P1(y,yc,[2.6,2.4,3.6,4.2,2.6,1.7,3.6,9.5,17.5,19,2]); cz=P1(y,yc,[1.3,1.2,1.9,2.2,1.5,1.1,1.1,1.2,1.2,1.0,.4])
cav=np.maximum(el(cx,cz),y-(28.2-.0035*(18-ax)**2*(ax<18))); ost=sU(capsule(g,(16,27.6,0),(30,31,0),1.4,.7),capsule(g,(-16,27.6,0),(-30,31,0),1.4,.7),.1); cav=sU(cav,ost,1.2)
pl=.45*np.sin((y*1.0-ax*1.5)*2.0)*sm((-3-y)/4)*sm((y+31)/3); en=np.where(y>-2,cav-3.3*sm((y+3)/7)-.9,cav-1.15)+pl*.6; mu=np.maximum(en,ut+1.2)
v0=P1(y,[-104,-90,-60,-38,-28,-20,-17],[14,15,16.5,18.5,19,16.5,14]); v1=P1(y,[-104,-90,-60,-38,-28,-20,-17],[7.5,8,9.5,12.5,14.5,14,12]); rug=.75*np.sin(y*1.35+.5*np.sin(x*.55)+.4*np.sin(ax*1.1))*sm((-32-y)/8)
vo=np.maximum(el(v0+3.2,v1+3.2),np.maximum(y+17.5+.0*x,-98-y)); lu=np.maximum(el(v0,v1)+rug*.9,np.maximum(y+20.5,-120-y)); cer=np.maximum(ut,0*x-99); vag=sI(vo,-lu,.8); vag=I(vag,-(ut-.05)); vmu=np.maximum(np.maximum(el(v0+1.3,v1+1.3),y+19.2),-lu+0); vmu=np.maximum(vmu,-(ut-.05))
cut=np.maximum(-x-3.5,-z)          # negative = the part that is taken away (behind the coronal plane, her right side and the canal)
K=lambda f: I(f,-cut)
myo=I(K(ut),-(mu-.05)); cervixcut=y+1.5; add('myo',g.mesh(I(myo,-(y+1.5)),70000)); add('cer',g.mesh(I(myo,(y+1.5)),36000))
E_=I(K(mu),-cav); add('endo',g.mesh(I(E_,-(y+.5)),46000)); add('canal',g.mesh(I(E_,y+.5),30000))
add('vag',g.mesh(I(K(vag),-(-vmu)) if 0 else I(K(vag),-vmu),42000)); add('vmu',g.mesh(np.maximum(K(vmu),-97.9-y),60000))
# uterine tubes: her left whole, her right opened along the back
TP=[(25,30.4,0),(36,34,0),(47,37,1),(60,40.5,2),(74,40,4),(86,33.5,7),(92.5,23.5,10)]; q=path(TP,90); s=np.linspace(0,1,90); R=np.interp(s,[0,.12,.3,.45,.62,.82,1],[2.4,2.3,2.4,3.5,4.6,4.9,4.4]); q[:,1]+=1.0*np.sin(s*19)*sm(s*4)*(1-s*.4); q[:,2]+=.8*np.cos(s*15)*sm(s*4)
add('tube',mir(tube(q,R,n=26,k=1)))
g2=Grid((18,12,-10),(102,50,20),.30); from scipy.spatial import cKDTree
def near(G,pts,rad):
    c=np.stack(np.broadcast_arrays(G.x,G.y,G.z),-1).reshape(-1,3); d,i=cKDTree(pts).query(c,workers=2); return (d-rad[i]).reshape(G.n).astype('f4'),i.reshape(G.n),c
q3=path(q,900); s3=np.linspace(0,1,900); r3=np.interp(s3,s,R); d,i,c=near(g2,q3,r3); Tn=np.gradient(q3,axis=0); Tn/=np.linalg.norm(Tn,axis=1)[:,None]; N=np.array([0,0,1.])-Tn*Tn[:,2:3]; N/=np.linalg.norm(N,axis=1)[:,None]; B=np.cross(Tn,N); rel=c-q3[i.ravel()]; u=(rel*N[i.ravel()]).sum(1).reshape(g2.n).astype('f4'); w=(rel*B[i.ravel()]).sum(1).reshape(g2.n).astype('f4'); si=s3[i]; an=np.arctan2(w,u); rr=np.sqrt(u*u+w*w); wall=np.interp(si,[0,.3,.6,1],[1.6,1.35,1.1,.9]).astype('f4'); ri=r3[i].astype('f4')
fold=np.interp(si,[0,.25,.45,.7,1],[.12,.28,.62,.75,.6]).astype('f4'); fr=np.abs(np.sin(an*4+.6*np.sin(rr*2.2)+si*9)); lum=np.maximum(rr-(ri-wall-.5),-(rr-(ri-wall)*(1-fold)*1.0)*0-9); fl=np.maximum(rr-(ri-wall+.1),np.maximum((ri-wall)*(1-fold)-rr,(fr-.36)*rr*.24)); ends=np.maximum(q3[0,0]-c[:,0].reshape(g2.n),0*rr-9)
op=u-.15; shell=np.maximum(np.maximum(rr-ri,ri-wall-rr),op); add('tube',g2.mesh(np.maximum(shell,ends),30000)); muc=sU(np.maximum(rr-(ri-wall+.05),(ri-wall-.45)-rr),fl,.25); add('tmu',g2.mesh(np.maximum(np.maximum(muc,op),ends),70000))
def fimb(p,t,n0,r0,L,seed,reach=None):   # the funnel with its fringe
    rs=np.random.RandomState(seed); t=t/np.linalg.norm(t); a=np.cross(t,[0,0,1.]); a/=np.linalg.norm(a); b=np.cross(t,a); M,K_=300,26; out=[]
    for ly,(sc,ln,rad) in enumerate(((1,1,1),(.74,.86,.80),(.46,.70,.60))):
        th=np.linspace(0,2*np.pi,M,endpoint=False); nf=(13,11,9)[ly]; ph=rs.uniform(0,6); lob=np.abs(np.sin(nf*th/2+ph+.35*np.sin(3*th)))**.55; le=ln*(.34+.66*lob)*(1+.16*np.sin(2*th+ph))
        if reach is not None and ly==0: k=((th-reach+np.pi)%(2*np.pi))-np.pi; le=le+.75*np.exp(-(k/.16)**2)
        S=np.linspace(0,1,K_)[:,None]*le[None]; r=r0*sc+(12.5*rad-r0*sc)*np.clip(S,0,1.3)**1.5; ruf=np.sin(nf*2*th+ph*2)[None]*1.0*S**1.6; r=r+ruf; ax_=L*S*(1-.28*S)+.55*np.sin(nf*1.5*th+1)[None]*S**2
        Pt=p+t*ax_[...,None]+(np.cos(th)[None,:,None]*a+np.sin(th)[None,:,None]*b)*r[...,None]
        Nn=np.cross(np.gradient(Pt,axis=0),np.roll(Pt,-1,1)-np.roll(Pt,1,1)); Nn/=np.linalg.norm(Nn,axis=2,keepdims=True)+1e-9; h_=.42*(1-.55*np.linspace(0,1,K_)[:,None,None]); A,C=Pt+Nn*h_,Pt-Nn*h_; V=np.vstack([A.reshape(-1,3),C.reshape(-1,3)]); F=[]; o=M*K_
        I0,J0=np.meshgrid(np.arange(K_-1),np.arange(M),indexing='ij'); I0=I0.ravel();J0=J0.ravel(); J1=(J0+1)%M; v=lambda i,j: i*M+j
        F=np.r_[np.c_[v(I0,J0),v(I0+1,J0),v(I0,J1)],np.c_[v(I0,J1),v(I0+1,J0),v(I0+1,J1)]]; F2=F[:,::-1]+o; J=np.arange(M); e=(K_-1)*M; rim=np.r_[np.c_[e+J,o+e+J,e+(J+1)%M],np.c_[e+(J+1)%M,o+e+J,o+e+(J+1)%M]]; out.append(trimesh.Trimesh(V,np.r_[F,F2,rim],process=False))
    m=join(out); 
    return m
te=q[-1]-q[-5]; F_=fimb(q[-1]-te/np.linalg.norm(te)*.6,te+np.array([-.25,-.1,.15])*np.linalg.norm(te),0,4.3,13.5,3,reach=2.9); add('fim',F_); add('fim',mir(F_))
# ovaries
def ova(G,c,A): return A
OC=np.array([66,10.5,13.5]); ta=np.radians(14); U=np.array([np.cos(ta),np.sin(ta),.05]); U/=np.linalg.norm(U); Wd=np.cross([0,0,1.],U); Wd/=np.linalg.norm(Wd); Z=np.cross(U,Wd)
g3=Grid((44,-6,0),(88,28,27),.26); rel=lambda D: (g3.x-OC[0])*D[0]+(g3.y-OC[1])*D[1]+(g3.z-OC[2])*D[2]; a,b,c_=rel(U),rel(Wd),rel(Z); ov=(np.sqrt((a/17)**2+(b/9.8)**2+(c_/7.2)**2)-1)*7.6+.30*noise(g3,.42,4)+.12*noise(g3,1.1,8)
sc=sum(-.55*np.exp(-(((a-p)**2+(b-r)**2+(c_-6.6)**2)/2.6)) for p,r in((-6,2),(3,-4),(8,3),(-10,-2),(0,4.5))); ovw=ov-sc; add('ova',mir(g3.mesh(ovw,30000)))
hf=c_-.6; O_=np.maximum(ov,hf); fo=[(-10.2,2.6,1.5),(-11.2,-1.6,1.0),(-7.4,5.4,1.9),(-3.2,6.3,2.2),(-8.0,-5.6,1.3),(9.6,-4.2,4.0)]; cl=(1.6,5.0,3.4); ca=(-1.6,-6.2,2.0); ball3=lambda p,r,R: np.sqrt((a-p)**2+(b-r)**2+(c_*1.0)**2)-R
al=np.minimum.reduce([ball3(*f) for f in fo]+[ball3(cl[0],cl[1],cl[2]),ball3(*ca)]); med=(np.sqrt((a/11.5)**2+((b+1.2)/4.6)**2)-1)*4.6+.35*noise(g3,.7,2)
add('oco',g3.mesh(np.maximum(np.maximum(O_,-med),-al),34000)); add('ome',g3.mesh(np.maximum(np.maximum(O_+.1,med),-al),16000))
fw=np.minimum.reduce([np.maximum(ball3(p,r,R),-ball3(p,r,R*.68)) for p,r,R in fo]); add('fol',g3.mesh(np.maximum(np.maximum(fw,ov),hf-.35),22000)); add('oo',join([g3.mesh(np.sqrt((a-9.6-1.7)**2+(b+4.2-1.3)**2+(c_+.2)**2)-1.0,1200),g3.mesh(np.sqrt((a+3.2)**2+(b-6.3)**2+(c_)**2)-.55,500)]))
fcl=ball3(*cl)+.45*np.sin(7*np.arctan2(b-cl[1],a-cl[0]))*sm(ball3(cl[0],cl[1],1.2)/1.5); add('clu',g3.mesh(np.maximum(np.maximum(np.maximum(fcl,-ball3(cl[0],cl[1],1.3)),hf-.3),ov-.8),9000)); add('alb',g3.mesh(np.maximum(ball3(*ca)+.3*np.sin(5*np.arctan2(b-ca[1],a-ca[0])),hf-.25),3000))
# broad ligament: one curved sheet, split into its three parts
nx,ny=90,50; X=np.linspace(10,104,nx); topy=np.interp(X,q[:,0],q[:,1]-np.interp(q[:,0],q[:,0],R)*.6); hi=np.where(X>q[-1,0]-2,np.interp(X,[q[-1,0]-2,97,104],[np.interp(q[-1,0]-2,q[:,0],q[:,1]),22,26]),topy); hi=np.where(X<26,np.interp(X,[10,26],[29,30]),hi); hi=nd.gaussian_filter1d(hi,2); lowy=np.interp(X,[10,40,104],[-22,-25,-31]); mid=np.interp(X,[10,24,50,66,82,104],[20,20.5,9.5,8.5,13,27]); mid=np.minimum(mid,hi-.5)
wxl=[7,12,13.8,13.2,12.2,16,22.5,26,23.5,15,1]
def sheet(y0,y1,zf=lambda X,Y:0,th=.55):
    T_=np.linspace(0,1,ny); XX=np.repeat(X[:,None],ny,1); YY=y0[:,None]+(y1-y0)[:,None]*T_[None]; xs=PC(yy,wxl)(np.clip(YY,-34,40))-1.2; xs=np.minimum(xs,30); XX=np.where(XX<60,xs+(XX-10)/50*(60-xs),XX); tz=np.interp(XX,q[:,0],q[:,2]); ZZ=tz*sm((YY-0)/30)+1.0*np.sin(XX*.09+YY*.05)*sm((XX-20)/20)-2.5*sm((XX-80)/24)+zf(XX,YY); V=[];i,j=np.meshgrid(np.arange(nx-1),np.arange(ny-1),indexing='ij'); i=i.ravel();j=j.ravel(); v=lambda i,j:i*ny+j; F=np.r_[np.c_[v(i,j),v(i+1,j),v(i,j+1)],np.c_[v(i,j+1),v(i+1,j),v(i+1,j+1)]]; A=np.stack([XX,YY,ZZ],-1).reshape(-1,3); f=A+[0,0,th]; k=A-[0,0,th]; o=len(A); e=[]
    ring=[v(a_,0) for a_ in range(nx)]+[v(nx-1,b_) for b_ in range(1,ny)]+[v(a_,ny-1) for a_ in range(nx-2,-1,-1)]+[v(0,b_) for b_ in range(ny-2,0,-1)]; ring=np.array(ring); r2=np.roll(ring,-1); return trimesh.Trimesh(np.r_[f,k],np.r_[F,F[:,::-1]+o,np.c_[ring,ring+o,r2],np.c_[r2,ring+o,r2+o]],process=False)
ms=sheet(mid,hi); mm=sheet(lowy,mid); zb=lambda xx,yy: float(np.interp(xx,q[:,0],q[:,2])*sm(yy/30)+np.sin(xx*.09+yy*.05)*sm((xx-20)/20)-2.5*sm((xx-80)/24))
# mesovarium: a short shelf from the back of the sheet to the hilum of the ovary
m_=26; L1=[];
for k,t in enumerate(np.linspace(-14.5,14.5,m_)):
    e_=OC+U*t; ed=e_-Z*6.6*np.sqrt(max(.02,1-(t/17)**2)); st=np.array([e_[0],np.interp(e_[0],X,mid),0]); st[2]=zb(st[0],st[1]); L1.append([st+(ed-st)*w_ for w_ in np.linspace(0,1.06,10)])
L1=np.array(L1); i,j=np.meshgrid(np.arange(m_-1),np.arange(9),indexing='ij'); i=i.ravel();j=j.ravel(); v=lambda i,j:i*10+j; F=np.r_[np.c_[v(i,j),v(i+1,j),v(i,j+1)],np.c_[v(i,j+1),v(i+1,j),v(i+1,j+1)]]; A=L1.reshape(-1,3); mv=trimesh.Trimesh(np.r_[A+Wd*.6,A-Wd*.6],np.r_[F,F[:,::-1]+len(A)],process=False).subdivide()
for id_,m in(('msa',ms),('mme',mm),('mva',mv)): add(id_,m); add(id_,mir(m))
both=lambda id_,m: (add(id_,m),add(id_,mir(m)))
both('olig',tube([(22,24,5),(35,17,8.5),(OC-U*15.6)],[2.0,1.8,2.0],n=16,k=20)); both('susp',join([tube([OC+U*15.5,(90,19,8),(97,28,5),(106,40,1)],[1.9,2.4,2.9,3.6],n=18,k=16)]))
both('rnd',tube([(22,27,-9),(36,25,-15),(58,16,-21),(82,14,-27),(104,24,-34)],[2.6,2.3,2.1,2.0,1.9],n=16,k=18))
def fan(a0,b0,r0,r1,n,sa,sb,seed,sag=(0,0,0)):
    rs=np.random.RandomState(seed); L=[]
    for k in range(n): u1=rs.normal(size=3)*sa; u2=rs.normal(size=3)*sb; p0=np.array(a0)+u1; p1=np.array(b0)+u2; mdl=(p0+p1)/2+np.array(sag)+rs.normal(size=3)*.6; L.append(tube([p0,mdl,p1],[r0,(r0+r1)/2,r1],n=8,k=12))
    return join(L)
both('usl',fan((9,-14,9),(27,-2,50),1.0,.9,34,(1.5,2.4,.8),(2.6,3.2,1.0),1,(2.5,-1,2))); both('card',fan((12,-22,0),(103,-37,0),1.1,1.0,80,(.8,4.4,2.6),(1.0,6.0,5.0),2,(0,-1,0)))
# vessels and ureter
UA=[(106,-16,6),(84,-19,5),(60,-22,4.5),(42,-22,4.2),(30,-22,3.6),(22,-19,4.0)]; ua=path(UA,40); up=[]; 
for k,t in enumerate(np.linspace(0,1,120)): yv=-17+45*t; up.append([np.interp(yv,yy,[7,12,13.8,13.2,12.2,16,22.5,26,23.5,15,1])+4.0+1.35*np.sin(t*44),yv,3.0+1.1*np.cos(t*44)])
up=np.array(up); UT=[join([tube(ua,np.full(40,1.75),n=14,k=2),tube(np.r_[ua[-1:],up],np.linspace(1.6,1.15,121),n=12,k=2),tube([ua[-3],(19.5,-28,4),(20.5,-42,5),(20,-60,5),(18.5,-80,4)],[1.2,1.1,1.0,.9,.6],n=10,k=14)]),join([tube([up[k_],up[k_]*[.86,1,1]+[0,1,4],up[k_]*[.55,1,1]+[0,2,np.interp(up[k_][1],yy,[6,10.5,12.2,11.6,10.8,13.5,18,19,16.5,10.5,1])*.8]],[.7,.6,.35],n=8,k=8) for k_ in range(14,116,13)])]; add('uta',UT[0]); add('uta',mir(UT[0])); add('uta',mir(UT[1]))
OA=[(107,42,2.5),(98,30,7),(89,20,10),(80,10.5,7.5),(68,5.5,5.5),(54,6.5,5),(42,14,4.5),(33,22,4),(up[-1][0]+.5,up[-1][1]+.3,3)]; oa=path(OA,150); oa[:,1]+=.9*np.sin(np.linspace(0,60,150)); oa[:,2]+=.8*np.cos(np.linspace(0,60,150)); tb_=[]
for k_ in (62,72,82,92): e=oa[k_]; tb_.append(tube([e,e+[0,2.0,2.5],[e[0]+1,OC[1]-2,OC[2]-5]],[.6,.55,.4],n=8,k=8))
for k_ in (55,68,82,97,112,126): e=oa[k_]; ty=np.interp(e[0],X,hi); tb_.append(tube([e,[e[0]+1,(e[1]+ty)/2,zb(e[0],(e[1]+ty)/2)+1.3],[e[0]-1,ty-1,zb(e[0],ty)+1.3]],[.6,.5,.4],n=8,k=8))
both('ova_a',join([tube(oa,np.linspace(1.35,.95,150),n=12,k=2)]+tb_))
v1_=path([(106,-22,2),(84,-25,1.5),(60,-27,1.5),(40,-26.5,2),(28,-25,3)],30); vv=[tube(v1_,np.full(30,1.9),n=12,k=2)]; rs=np.random.RandomState(4)
for o_ in(0,2.1): vv.append(tube([[np.interp(yv,yy,[7,12,13.8,13.2,12.2,16,22.5,26,23.5,15,1])+7+o_+1.1*np.sin(yv*.5+o_),yv,2.0+.8*np.cos(yv*.6)] for yv in np.linspace(-23,28,40)],np.full(40,1.15),n=9,k=2))
ov_=oa+[1.2,-3.0,-.6]; ov_[:,1]-=.4; vv.append(tube(ov_[:120],np.linspace(1.8,1.2,120),n=10,k=2)); both('vei',join(vv))
both('ure',tube([(99,60,20),(93,28,22),(82,2,18),(62,-19,9),(40,-30.5,1.0),(27,-36,-7),(16,-46,-17),(10,-54,-22)],[2.2]*8,n=16,k=16))
ep=[tube([(56,21.5,3.6),(66,20.5,4.2),(76,21.5,5)],[.8,.8,.7],n=8,k=12)]+[tube([(xx,21,3.9+(xx-56)*.06),(xx+rs.uniform(-1,1),25,4.3+(xx-56)*.07),(xx+rs.uniform(-1.4,1.4),29.5,4.6+(xx-56)*.08)],[.6,.55,.3],n=7,k=8) for xx in np.linspace(57,75,8)]; both('epo',join(ep))
D={}
for i,m in P: D.setdefault(i,[]).append(m)
out=[(i,join(l)) for i,l in D.items()]; pickle.dump([(i,np.asarray(m.vertices,'f4'),np.asarray(m.faces)) for i,m in out],open('fem.pkl','wb')); print({i:len(m.faces) for i,m in out},sum(len(m.faces) for _,m in out))
