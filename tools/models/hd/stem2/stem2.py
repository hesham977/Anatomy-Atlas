"""Brain stem, second model (ui129): finer grid, splayed crura, fibre relief, bundled nerve roots, measured light. Enlarged: every landmark of the surface and the roots of the cranial nerves. y up, z forwards, millimetres."""
import sys;sys.path[:0]=['/home/claude/n1/ana/tools/models/hd','/tmp/w99','/tmp/w99/mri'];from sdf import *; import sys, scipy.ndimage as nd
g=Grid((-27,-54,-24),(27,34,24),.23); x,y,z=g.x,g.y,g.z; ax=np.abs(x)
def ell(c,r,sym=1): X=ax if sym else x; k=np.sqrt(((X-c[0])/r[0])**2+((y-c[1])/r[1])**2+((z-c[2])/r[2])**2); return (k-1)*min(r)
class M: x=ax; y=y; z=z
def cap(a,b,r0,r1=None,sz=1.): 
    a,b=np.array(a,float),np.array(b,float); r1=r0 if r1 is None else r1; d=b-a; t=np.clip(((ax-a[0])*d[0]+(y-a[1])*d[1]+(z-a[2])*d[2])/(d@d),0,1); return np.sqrt((ax-a[0]-t*d[0])**2+(y-a[1]-t*d[1])**2+((z-a[2]-t*d[2])/sz)**2)-(r0+(r1-r0)*t)
C={}
n1=noise(g,.55,11,3); n2=noise(g,1.5,12,3); n3=noise(g,3.4,13,3)
# midbrain
cph=(ax*.90-y*.32)*4.1+1.3*n1+.5*n2
C['crus']=sU(sU(cap((6.3,8,7.2),(10.6,22,6.4),5.4,6.3),cap((10.6,22,6.4),(13.2,31,4.6),6.3,6.6),2),ell((8.8,18,8.6),(5.6,8.4,4.6)),2.5)-.13*np.cos(cph)*(.7+.5*n2)-.10*np.cos(cph*2.3+1.)*(.6+.4*n2)
C['mteg']=I(sU(cap((0,8,-3),(0,30,-3),9.2),cap((6,10,-4),(8,30,-3),6.6),3),y-30.2)
C['sc']=ell((4.8,25.6,-10.9),(4.7,4.0,3.7)); C['ic']=ell((4.6,17.2,-11.7),(4.1,3.5,3.7))
C['brs']=cap((7.5,26.3,-10.6),(15.6,27.8,-5.2),1.35); C['bri']=cap((7.6,18.2,-10.4),(12.6,24.2,-6.8),1.6)
C['mgb']=ell((13.2,25.0,-6.0),(2.7,2.2,2.4)); C['lgb']=ell((17.2,27.3,-3.2),(3.2,2.3,3.0))
# pons
pph=(y-1)*(1+.0020*ax**2)*3.0+1.5*n1+.6*n2
rid=.13*np.cos(pph)*(.65+.6*n2)+.10*np.cos(pph*2.1+2*n1)*(.7+.5*n2)+.07*n3
C['pons']=ell((0,1,6.2),(17.6,12.6,11.4),0)*1.0-rid*np.clip((ax-1.2)/3,0,1)+1.35*np.exp(-(ax/2.1)**2)*(z>6)
C['pteg']=cap((0,-9,-2.5),(0,10,-2.8),9.6)
C['mcp']=sU(cap((12,1.4,5),(20,-1.0,-6),7.4,7.0),cap((20,-1.0,-6),(23,-3,-14),7.0,6.6),2)-.11*np.cos((y+.45*z)*3.1+1.4*n1)*(.7+.5*n2)-.07*np.cos((y+.45*z)*6.4+2*n2)
C['scp']=cap((4.6,12.6,-10.2),(9.6,-3.5,-16.8),2.6,2.9)-.10*np.cos((ax*1.0-z*.2)*5+1.2*n1)
# medulla and cord
C['med']=sU(cap((0,-10,-1),(0,-37,-1.2),9.4,6.6,.92),cap((4.6,-10,-1.5),(2.5,-34,-1.2),5.8,4.6),2)-.10*np.cos(ax*4.4+z*2.2+1.6*n1)-.06*n3
C['cord']=cap((0,-36,-1.2),(0,-58,-1.2),6.5,6.1,.86)-.07*np.cos(ax*4.6+z*2.4+1.4*n1)-.05*n3
C['pyr']=cap((3.25,-9.2,7.0),(2.1,-31.5,4.9),3.05,1.9)-.12*np.cos((ax+.05*y)*5.2+1.3*n1)-.05*n3
C['oli']=ell((8.0,-17.6,4.2),(2.9,6.7,3.3))-.16*np.cos((y+17.6)*2.0+1.6*n1)*np.clip((ax-6)/2,0,1)-.10*n2
C['icp']=cap((7.0,-21.5,-4.8),(10.2,-8.5,-8.8),2.3,3.7); C['icp']=sU(C['icp'],cap((10.2,-8.5,-8.8),(12.6,-5,-16.5),3.6,3.3),1.5)
C['gra']=sU(ell((1.9,-25.2,-8.0),(1.75,3.6,2.3)),cap((1.4,-28,-6.6),(1.4,-58,-5.6),1.35),1.2)
C['cun']=sU(ell((5.2,-23.2,-7.4),(2.0,4.2,2.5)),cap((3.9,-28,-6.0),(3.7,-58,-4.5),1.9),1.4)
# grooves of the front: anterior median fissure, sulci beside the olive
fis=lambda f,w,d: d*np.exp(-(f/w)**2)
front=z>0
B=None; k=1.1
order=['mteg','pteg','med','cord','crus','pons','mcp','scp','icp','pyr','oli','sc','ic','brs','bri','mgb','lgb','gra','cun']
for q in order: B=C[q] if B is None else sU(B,C[q],{'mteg':2,'pteg':3,'med':2.5,'cord':2.5,'crus':1.0,'pons':1.6,'mcp':2.2,'scp':.9,'icp':1.2,'pyr':.7,'oli':.55,'sc':2.0,'ic':1.8,'brs':.7,'bri':.7,'mgb':.6,'lgb':.6,'gra':.7,'cun':.7}[q])
B=B+np.where(front&(y<-10),fis(ax,.55,1.5)*np.clip((y+33)/2,0,1)+fis(ax,.5,1.0)*(y<-39),0)
B=B+np.where((z<0)&(y<-21.5),fis(ax,.45,1.1),0)+np.where((z<0)&(y<-22),fis(ax-2.85+.012*(y+22),.35,.8),0)
B=B+np.where((z<-2)&(y>12)&(y<30),fis(ax,.7,1.6)+fis(y-21.5,.6,1.1)*np.clip((8-ax)/3,0,1),0)
# decussation: strands that cross in the fissure
dec=9.
for i,yy in enumerate(np.linspace(-32,-37.5,5)): s=1 if i%2 else -1; dec=U(dec,capsule(g,(-2.2*s,yy+1.5,4.6),(2.2*s,yy-1.5,4.2),.95))
B=sU(B,dec,.35); C['dec']=dec
# floor of the fourth ventricle: a diamond cut in from behind
Y=y; wid=np.where(Y>-7.5,np.interp(Y,[-7.5,-2,6,12.2],[11.0,8.2,4.2,.8]),np.interp(Y,[-22.6,-20,-15,-10,-7.5],[.2,1.8,5.0,9.0,11.0])).astype('f4')
fl=np.interp(Y,[-24,-20,-10,-3,6,14],[-8.0,-7.0,-6.6,-6.9,-7.4,-8.4]).astype('f4')
med_=1.0*np.exp(-((ax-1.9)/1.25)**2); fc=1.55*np.exp(-((ax-2.3)/1.55)**2-((Y+3.4)/2.1)**2); hyp=.75*np.exp(-((ax-1.45)/.75)**2-((Y+14.2)/2.9)**2); vag=.62*np.exp(-((ax-2.9+.10*(Y+16.5))/.75)**2-((Y+16.8)/2.4)**2); ves=.85*np.exp(-((ax-6.6)/2.1)**2-((Y+7.6)/4.6)**2); ap=.45*np.exp(-((ax-1.3)/.5)**2-((Y+20.2)/1.1)**2)
relief=med_*np.clip((Y+12)/3,0,1)*np.clip((11-Y)/4,0,1)+fc+hyp+vag+ves+ap; stri=0
for yy,sl in ((-7.4,.05),(-8.6,.0),(-9.7,-.06),(-10.7,-.12)): stri=stri+.55*np.exp(-((Y-yy-sl*ax+.18*np.sin(ax*.7+yy))/.30)**2)*np.clip((10.5-ax)/2,0,1)*np.clip((ax-.25)/.3,0,1)
relief=np.maximum(relief,relief*.75+stri)
FL=fl-relief+.95*np.exp(-(ax/.32)**2)*(Y>-20)
cutf=I(ax-wid,z-FL,y-12.4)   # inside: the cavity behind the floor
B=sI(B,-cutf,.45)
# cut planes: peduncles, top
B=I(B,y-29.6,-53-y,-(z+17.6+.0*y)); 
velum=I(np.abs(z-np.interp(y,[-4,12.6],[-16.6,-10.6]))-.38,ax-np.interp(y,[-4,3,12.6],[9.6,7.4,4.4]),2.2-y,y-12.8)
B=B-.055*n3-.05*n2; m=g.mesh(B,300000); print('body',len(m.faces),m.volume/1000)
# colour by the nearest component
V=m.vertices; c=m.triangles_center; idx=((c-g.lo)/g.h).T
sam=lambda f: nd.map_coordinates(np.broadcast_to(f,g.n).astype('f4'),idx,order=1,mode='nearest')
K=order+['dec']; D=np.stack([sam(C[q]) for q in K]); 
bias=dict(mteg=.9,pteg=1.2,med=.35,cord=.2,dec=-.3,gra=-.25,cun=-.2,oli=-.2,pyr=-.15,pons=0,mcp=.4,brs=-.2,bri=-.2); D+=np.array([bias.get(q,0) for q in K])[:,None]
lab=np.array(K)[D.argmin(0)]; X,Yc,Z=np.abs(c[:,0]),c[:,1],c[:,2]
dd=(lab=='dec')&~((Z>0)&(Yc<-29.5)&(X<4)); D[K.index('dec')]+=99; lab[dd]=np.array(K)[D.argmin(0)][dd]
lab[(lab=='icp')&(Z<-13)&(Yc>-4.6)]='scp'
lab[(lab=='pons')&(X>14.2)&(Z<9)]='mcp'; lab[(lab=='mcp')&(X<13.2)&(Z>0)]='pons'
w=np.interp(Yc,[-22.6,-20,-15,-10,-7.5,-2,6,12.2],[.2,1.8,5,9,11,8.2,4.2,.8]); Fz=sam(cutf); on=(np.abs(Fz)<.55)&(X<w-.05)&(Z<-4)
lab[on]='flo'; f=lambda a: on&a
lab[f(((X-6.6)/3.0)**2+((Yc+7.4)/6.0)**2<1)]='vest'; lab[f((X<3.3)&(Yc>-7.0)&(Yc<9)&(X>.12))]='mee'; lab[f(((X-2.3)/1.9)**2+((Yc+3.4)/2.5)**2<1)]='fco'
lab[f(((X-1.35)/1.05)**2+((Yc+14.2)/3.3)**2<1)]='hyt'; lab[f(((X-2.9+.10*(Yc+16.5))/.95)**2+((Yc+16.9)/2.7)**2<1)]='vat'; lab[f((X<2.2)&(Yc<-19.1)&(Yc>-21.5))]='apo'
st=np.zeros(len(c))
for yy,sl in ((-7.4,.05),(-8.6,.0),(-9.7,-.06),(-10.7,-.12)): st=np.maximum(st,np.exp(-((Yc-yy-sl*X+.18*np.sin(X*.7+yy))/.30)**2))
lab[f((st>.45)&(X<10)&(X>.3))]='stm'
P={'body':m}
np.savez('/tmp/w99/mri/st2_lab.npz',V=V,F=m.faces,lab=lab)
# cranial nerves
S=lambda pts,r,n=12: [tube([(s*a,b,c_) for a,b,c_ in pts],r,n) for s in(1,-1)]
N={}
def bundle(pts,r,k,rs,tw=.7,seed=0):
    out=[];rg=np.random.RandomState(seed);P=np.array(pts,float);R=np.broadcast_to(r,(len(P),)).astype(float)
    for s_ in (1,-1):
        for i in range(k):
            a0=2*np.pi*i/k+rg.uniform(-.3,.3);q=0 if i==0 and k>4 else 1;Q=[]
            for j,p in enumerate(P):
                t=P[min(j+1,len(P)-1)]-P[max(j-1,0)];t/=np.linalg.norm(t);u=np.cross(t,[0,1,.2]);u/=np.linalg.norm(u);w=np.cross(t,u);a_=a0+tw*j;Q.append(p+q*(R[j]-rs*.55)*(np.cos(a_)*u+np.sin(a_)*w))
            out.append(tube([(s_*q_[0],q_[1],q_[2]) for q_ in Q],rs,9))
    return out
N['n3']=bundle([(2.4,13.9,7.2),(3.2,13.5,11),(4.8,13.2,15),(7,13,20.5)],[1.5,1.2,1.0,.95],7,.42,seed=1); 
N['n4']=S([(1.6,12.6,-12.6),(4,12.2,-15),(9.5,12.4,-14),(14.8,13,-7),(17.4,13.4,1),(17.8,13.2,10),(17,13,18)],.48)
N['n5']=bundle([(14.4,3.0,8.0),(17.4,4.0,12.5),(19.2,4.6,17),(20.4,5,21.5)],[1.9,2.0,2.3,2.6],13,.68,.25,2)+S([(14.4,3.0,8.0),(17.4,4.0,12.5),(19.2,4.6,17),(20.4,5,21.3)],[1.4,1.5,1.7,1.9])+bundle([(13.4,4.9,9.3),(16,6.2,13),(17.6,7.0,17.4),(18.4,7.4,21.5)],[.75]*4,4,.40,.3,3)
N['n6']=bundle([(3.5,-11.2,8.4),(4.2,-10.9,12.6),(5.2,-7.4,17.6),(6.4,-3.4,21.6)],[.85,.75,.7,.7],4,.38,.5,4)
N['n7']=bundle([(10.4,-10.6,5.0),(14,-10.2,7.6),(19,-9.4,9.4),(24.6,-8.6,10.6)],[1.2,1.0,.95,.95],6,.42,.4,5)
N['n8']=bundle([(11.6,-11.2,2.0),(15,-11.6,4.4),(19.8,-11.0,6.6),(24.8,-10.4,8.0)],[1.7,1.45,1.35,1.35],9,.50,.35,6)
def roots(ys,p0,p1,r): return sum([S([(p0[0],yy,p0[1]),((p0[0]+p1[0])/2,yy*.6+p1[1]*.4,(p0[1]+p1[2])/2+.6),(p1[0],p1[1]+(yy-np.mean(ys))*.10,p1[2])],r,8) for yy in ys],[])
N['n9']=roots(np.linspace(-13.4,-15.6,3),(9.6,-.2),(19.5,-13.8,4.6),.42)+S([(19.5,-13.8,4.6),(24.8,-13.4,6.6)],.75)
N['n10']=roots(np.linspace(-17.2,-22.6,5),(9.0,-1.0),(19.5,-18.4,4.0),.42)+S([(19.5,-18.4,4.0),(24.8,-17.8,6.0)],.95)
N['n11']=roots(np.linspace(-37,-49,5),(6.0,-1.6),(8.6,-41,-.6),.34)+S([(6.6,-52,-1.4),(8.0,-46,-1.0),(9.6,-36,.2),(13,-28,2),(19.5,-22.6,4),(24.8,-21.6,5.8)],.62)
N['n12']=roots(np.linspace(-12.6,-24,7),(5.35,6.9),(12.6,-22,12.0),.36)+S([(12.6,-22,12.0),(17,-23.6,14.6),(22,-24.8,16.6)],.8)
pin=trimesh.creation.icosphere(4,1); pin.apply_scale((2.5,3.0,4.0)); pin.apply_translation((0,30.8,-13.6))
import pickle; pickle.dump(dict(N={k:[(t.vertices,t.faces) for t in v] for k,v in N.items()},vel=(lambda q:(q.vertices,q.faces))(g.mesh(velum,9000)),pin=(pin.vertices,pin.faces)),open('/tmp/w99/mri/st2_n.pkl','wb'))
import collections; print(collections.Counter(lab.tolist()))
