"""Both cavernous sinuses, cut across at the pituitary gland (z = 0) and seen from the front. x to the left side of the body, y up, z forwards. On the right side of the body (x < 0) carotid artery and nerves run on forwards."""
from sdf import *
A=np.array; g=Grid((-12.5,-10.6,-9.2),(12.5,6.4,.12),.10); x,y,z=g.x,g.y,g.z; ax=np.abs(x); cut=I(z,-9.-z); el=lambda cx,cy,cz,a,b,c:(np.sqrt(((ax-cx)/a)**2+((y-cy)/b)**2+((z-cz)/c)**2)-1)*min(a,b,c)
# body of the sphenoid with its air sinuses
sella=(np.sqrt((x/4.15)**2+((y-1.2)/2.75)**2)-1)*2.75; bodyS=sU(I(ax-(5.3+.12*(y+6)),-9.6-y,y+.4),I(np.abs(y+7.6-.02*ax*ax)-1.5,ax-11.6),.8); bodyS=I(bodyS,-sella); air=sU(el(2.55,-5.2,-3.2,2.15,2.9,5.2),el(2.9,-4.4,-6,1.9,1.9,2.2),.5); air=I(air,-(ax-.16-.10*np.sin(y*1.3))); shell=I(bodyS,-air); muc=I(air,-(air+.17),cut)
gy=np.abs(gyroid(g,2.1)+.5*noise(g,1.1,3))-.52; bone=I(shell,-I(-gy,bodyS+.42,-(air-.32)),-(np.sqrt((ax-9.9)**2+(z+6.8)**2)-1.05),-(np.sqrt((ax-7.2)**2+(z+8.6)**2)-1.5),cut)
ant=I(el(0,.75,-1.6,3.55,2.05,3.6),-(z+3.9),cut); post=I(el(0,.75,-4.6,2.0,1.65,1.6),-(-z-3.95),cut)
# sinus space between dura (medial, lateral, roof) and bone
def poly(P):  # signed distance to a closed outline in (|x|, y)
    P=A(P,float); X,Y=np.broadcast_arrays(ax[:,:,:1],y[:,:,:1]); d=np.full(X.shape,1e9); s=np.ones(X.shape)
    for i in range(len(P)):
        a,b=P[i],P[i-1]; e=b-a; w0,w1=X-a[0],Y-a[1]; t=np.clip((w0*e[0]+w1*e[1])/(e@e),0,1); d=np.minimum(d,(w0-e[0]*t)**2+(w1-e[1]*t)**2); c1=Y>=a[1]; c2=Y<b[1]; c3=e[0]*w1>e[1]*w0; s=np.where((c1&c2&c3)|(~c1&~c2&~c3),-s,s)
    return (s*np.sqrt(d)).astype(np.float32)
from scipy.interpolate import splprep,splev
o=A([(4.05,2.55),(5.6,3.0),(7.3,2.85),(8.5,1.6),(9.0,-.6),(8.95,-3.0),(8.3,-4.9),(6.9,-5.6),(5.75,-4.9),(5.0,-2.9),(4.35,-1.1),(3.85,.7)]); tck,_=splprep(np.vstack([o,o[:1]]).T,s=.02,per=True); out=np.array(splev(np.linspace(0,1,70)[:-1],tck)).T
S=poly(out)
bone=I(bone,-(S-.12))
ic=[(7.0,-10.5,-9.4),(6.9,-7.5,-8.9),(6.55,-4.9,-8.1),(6.25,-2.6,-6.2),(6.15,-1.6,-3.2),(6.1,-1.25,0.)]; n3=[(2.6,4.3,-14.5),(4.6,3.7,-9.6),(6.6,2.75,-6),(7.75,2.05,-2.5),(7.85,1.95,0)]; n4=[(4.8,3.9,-15),(6.9,3.1,-9.6),(8.2,1.9,-6),(8.75,.85,-2.5),(8.8,.75,0)]; v1=[(9.8,-2.6,-7.6),(9.45,-1.8,-5),(9.1,-1.05,-2),(9.05,-.95,0)]; v2=[(9.9,-3.9,-7.2),(9.4,-3.9,-4.5),(8.95,-3.75,-2),(8.85,-3.7,0)]; n6=[(3.0,-4.2,-15),(3.9,-2.9,-11.5),(5.6,-2.0,-8.6),(7.35,-2.0,-5.6),(7.75,-2.3,-2.6),(7.8,-2.35,0)]
f3=[(7.7,1.75,3),(7.0,1.5,7),(6.2,1.4,11)]; f4=[(8.5,1.1,3),(7.2,2.35,7.2),(5.6,2.7,11)]; f1=[(8.9,-.5,3),(8.4,1.0,7),(7.9,2.0,11)]; f2=[(8.75,-3.85,3),(8.5,-4.2,7),(8.0,-4.4,11)]; f6=[(7.7,-1.9,3),(7.5,-.6,7),(7.6,-.4,11)]
ICF=[(6.05,-1.0,2.2),(5.9,.1,4.1),(5.6,1.7,4.7),(5.2,3.2,3.7),(5.1,4.3,2.1),(5.6,5.5,1.1),(6.4,6.6,.7)]
mx=lambda P,s: [(p[0]*s,p[1],p[2]) for p in P]
def both(P,F,r,rf=None,n=14,k=8): return join([tube(mx(P,1),r,n,k),tube(mx(P+F,-1),r if rf is None else rf,n,k)])
def field(P,r): p=A(P,float); return np.minimum.reduce([capsule(type('G',(),dict(x=ax,y=y,z=z)),p[i],p[i+1],r) for i in range(len(p)-1)])
hold=U(field(ic,1.42),field(n6,.40)); trab=np.abs(gyroid(g,2.6)+.6*noise(g,1.5,9))-.24
blood=I(S+.16,cut,-(hold),-I(trab,-(S+1.9)-0,-9.),-(U(field(n3,.62),field(n4,.36),field(v1,.62),field(v2,.75))-.10)); wall=I(np.abs(S+.02)-.13,cut,-(U(field(n3,.55),field(n4,.3),field(v1,.55),field(v2,.68)))); lay=I(S-.32,-(S-.18),cut,3.4-ax if 0 else -(ax-7.4),-(y+5.2),-(U(field(n3,.66),field(n4,.4),field(v1,.66),field(v2,.80)))); outer=I(U(S-.62,I(field(v2,.95),1)) if 0 else S-.62,-(S-.42),cut,-(ax-6.6),-(y+5.4),-9.)
dia=I(np.abs(y-2.72+.02*x*x*.4)-.13,ax-4.35,-(np.sqrt(x*x+(z+3.4)**2)-.75),cut)
art=both(ic,ICF,1.32,None,20,9); lum=None; nv=lambda P,F,r: both(P,F,r)
gang=[]
for s in (1,-1): 
    m=trimesh.creation.icosphere(3,1.); m.apply_scale([.75,1.9,2.0]); m.apply_transform(trimesh.transformations.rotation_matrix(.25*s,[0,0,1])); m.apply_translation((9.95*s,-3.4,-8.2)); gang+=[m,tube(mx([(6.6,-.9,-15.5),(8.2,-1.6,-12),(9.6,-2.7,-9.2)],s),[.95,.95,1.1],14,8)]
v3=join([tube(mx([(10.0,-4.6,-8),(10.0,-6.6,-7.1),(9.9,-8.6,-6.8),(9.9,-11.2,-6.6)],s),[.85,.8,.78,.72],14,7) for s in (1,-1)])
chi=join([tube([(-5.2,5.9,-9.5),(-2.6,5.75,-4.6),(-.9,5.6,-2.4),(0,5.55,-1.9),(.9,5.6,-2.4),(2.6,5.75,-4.6),(5.2,5.9,-9.5)],[.85,.85,.9,1.0,.9,.85,.85],14,7),tube([(0,5.55,-1.7),(-1.3,5.5,.2),(-3.0,5.2,3.6),(-4.4,4.4,8),(-4.9,4.0,11)],[1.0,.95,.95,.95,.95],16,8),tube([(0,5.55,-1.7),(1.1,5.5,-.1)],[1.0,.95],16,6)])
stalk=tube([(0,2.4,-3.4),(0,3.6,-3.6),(0,5.2,-4.0)],[.42,.36,.55],12,8)
sov=tube(mx([(5.9,1.7,2.4),(6.9,2.6,5.4),(6.3,3.6,8.5),(5.3,3.9,11)],-1),[.8,.55,.5,.5],12,8); sps=join([tube(mx([(8.0,1.4,-8.6),(10.2,1.5,-10.6),(13,1.4,-13.2)],s),[.75,.6,.6],12,7) for s in(1,-1)]); ips=join([tube(mx([(5.9,-3.7,-8.8),(4.9,-5.3,-10.6),(4.5,-8.2,-13)],s),[.75,.65,.65],12,7) for s in(1,-1)]); ics=join([tube([(-4.35,-.55,-.02),(-2.9,-1.45,-.02),(0,-1.75,-.02),(2.9,-1.45,-.02),(4.35,-.55,-.02)],[.42,.34,.3,.34,.42],10,8),tube([(-4.4,-.3,-6.4),(-2.2,-.9,-6.6),(0,-1.0,-6.7),(2.2,-.9,-6.6),(4.4,-.3,-6.4)],[.42,.34,.3,.34,.42],10,8)])
sym=[]
C=A(mx(ic[1:]+ICF[:5],-1)); from scipy.interpolate import CubicSpline
s_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]; cs=CubicSpline(s_,C)
for ph in (0,2.1,4.2):
    P=[]
    for u in np.linspace(.3,s_[-1]-.2,46): p=cs(u); t=cs(u,1); t/=np.linalg.norm(t); a=np.cross(t,[1,0,0]); a/=np.linalg.norm(a); b=np.cross(t,a); q=ph+u*.42; P.append(p+(a*np.cos(q)+b*np.sin(q))*1.40)
    sym.append(tube(P,.085,6,2))
D=lambda f,n: g.mesh(f,n)
parts=[('sph',D(bone,90000),(9.0,-8.3,0)),('air',D(muc,26000),(2.9,-7.7,0)),('ant_',D(ant,20000),(1.6,1.1,0)),('post_',D(post,9000),(0,1.6,-4.4)),('stalk',stalk,(0,4.2,-3.4)),('dia',D(dia,12000),(-2.4,2.8,0)),('blood',D(blood,110000),(5.35,.9,0)),('wall',D(wall,30000),(4.6,-2.0,0)),('dura',D(outer,22000),(9.5,-2.1,0)),
 ('ica',art,(-5.75,1.0,5.7)),('sym',join(sym),(-6.6,-.1,3.6)),('n3',nv(n3,f3,.5),(7.85,1.95,.1)),('n4',nv(n4,f4,.26),(8.8,.75,.1)),('v1',nv(v1,f1,.5),(9.05,-.95,.1)),('v2',nv(v2,f2,.63),(8.85,-3.7,.1)),('n6',nv(n6,f6,.34),(7.8,-2.35,.1)),('gang',join(gang),(-9.95,-3.2,-6.3)),('v3',v3,(-9.9,-9.6,-6)),('chi',chi,(-1.6,5.5,1.6)),('sov',sov,(-6.5,3.3,7.8)),('ics',ics,(0,-1.75,.25)),('sps',sps,(-10.6,1.5,-10.4)),('ips',ips,(-4.7,-6.5,-11.2))]
# branches of the cavernous part of the internal carotid artery, dural folds and rings (both sides behind the cut; the front part on the right side of the body only)
def pair(P,r,n=16,k=7): return join([tube(mx(P,q),r,n,k) for q in (1,-1)])
M0=(6.45,-3.45,-7.75); M1=(6.15,-2.75,-8.75)                                                     # the first bend of the artery; the trunk leaves its convex back
mht=pair([M0,(6.3,-3.0,-8.3),M1],[.42,.38,.34],10,9)
tent=pair([M1,(6.9,-1.6,-9.5),(8.4,-.2,-10.3),(10.6,.65,-11.6),(13.0,.9,-13.0)],[.26,.22,.2,.17,.13],26)
dmen=pair([M1,(5.0,-3.2,-9.9),(3.6,-4.6,-10.4),(2.3,-6.4,-10.7),(1.2,-8.6,-11.1)],[.26,.22,.2,.16,.1],26)
ihy=pair([M1,(5.3,-1.5,-8.3),(4.2,-.4,-7.2),(2.9,.2,-6.35),(1.7,.5,-5.75)],[.26,.23,.2,.17,.12],24)
L0=(7.25,-1.45,-3.9); L1=(8.0,-1.55,-3.75); L2=(8.45,-1.95,-3.6)                                  # lateral side of the horizontal part; the trunk crosses above VI
ilt=pair([L0,L1,L2],[.36,.33,.28],12,9)
ils=pair([L1,(8.35,-.4,-4.0),(8.45,.9,-4.4),(8.0,2.2,-4.8)],[.2,.17,.14,.1],18)
ilam=join([tube(mx([L2,(8.6,-1.7,-1.6),(8.5,-1.5,.0)],1),[.2,.17,.15],14,7),tube(mx([L2,(8.6,-1.7,-1.6),(8.5,-1.5,1.4),(8.1,-.7,5),(7.8,.2,9)],-1),[.2,.18,.16,.14,.1],26,7)])
ilal=join([tube(mx([L2,(8.75,-2.7,-2.0),(8.75,-2.95,.0)],1),[.2,.17,.15],14,7),tube(mx([L2,(8.75,-2.7,-2.0),(8.75,-2.95,1.2),(8.6,-3.35,5),(8.1,-3.5,9.6)],-1),[.2,.18,.16,.14,.1],26,7)])
ilp=pair([L2,(9.0,-3.0,-4.9),(9.35,-4.6,-6.0),(9.35,-6.8,-6.0),(9.35,-9.6,-5.8)],[.22,.19,.17,.14,.1],26)
cap=pair([(4.85,-1.75,-3.2),(4.35,-1.75,-3.25),(2.9,-1.95,-3.4),(1.3,-2.05,-3.5)],[.2,.17,.14,.09],18)
oph=tube(mx([(5.0,3.85,2.9),(5.2,3.75,4.6),(5.75,3.3,7.4),(6.0,3.05,11)],-1),[.62,.58,.55,.52],22,10)
sha=tube(mx([(4.9,4.4,1.5),(3.9,4.75,-.2),(2.3,4.75,-2.0),(.75,4.35,-3.3)],-1),[.24,.2,.17,.12],20,7)
def ring(c,n,R,r):
    m=trimesh.creation.torus(R,r,48,12); m.apply_transform(trimesh.geometry.align_vectors([0,0,1],np.array(n,float)/np.linalg.norm(n))); m.apply_translation(c); return m
cf=CubicSpline(np.arange(len(ICF)),A(mx(ICF,-1)))                                                 # the clinoid part lies between the two rings
dr=ring(cf(3.25),cf(3.25,1),1.52,.2); pr=ring(cf(2.0),cf(2.0,1),1.5,.17)
PX=(9.3,.75,-10.6)                                                                                # tip of the petrous part
apf=join([tube(mx([PX,(9.15,1.9,-6.6),(8.75,2.9,-2.6),(8.55,3.25,-.05)],1),[.34,.27,.25,.25],20,8),tube(mx([PX,(9.15,1.9,-6.6),(8.75,2.9,-2.6),(8.1,3.7,1.2),(7.5,4.25,3.4)],-1),[.34,.27,.25,.27,.36],28,8)])
ppf=pair([PX,(7.4,1.55,-10.0),(5.7,2.15,-9.45),(4.3,2.75,-9.0)],[.34,.26,.25,.32],18,8)
psl=pair([(8.7,-1.0,-10.5),(6.6,-1.1,-10.15),(4.6,-.55,-9.75)],[.24,.2,.24],14,8)
spar=tube(mx([(7.6,1.0,2.4),(9.2,2.6,3.6),(11.4,4.0,4.8),(14.2,4.9,5.6)],-1),[.62,.5,.45,.4],20,9)
def cut_wall():
    m=D(wall,34000); c=m.triangles_center; X,Y=np.abs(c[:,0]),c[:,1]; roof=(Y>1.75)&(X<8.75)&(X>4.2)&(Y>2.0-.0*(X)); med=(X<5.75)&~roof&(Y>-4.6); med|=(X<4.6)&(Y<2.3); roof&=~med
    k=np.where(med,1,np.where(roof,2,0)); return [m.submesh([np.where(k==i)[0]],append=True) for i in range(3)]
wl,wm,wr=cut_wall()
def sheet(P,z0):                                                                                  # thin plate with the outline of the sinus: its hind wall
    from shapely.geometry import Polygon
    m=trimesh.creation.extrude_polygon(Polygon(P).buffer(.12),.22); m.apply_translation((0,0,z0-.22)); n=m.copy(); n.apply_scale([-1,1,1]); return join([m,n])
wp=sheet(out,-9.25)
q=lambda x: A(x).tolist()
parts=[p for p in parts if p[0]!='wall']; k=[p[0] for p in parts].index('dura')
parts[k:k]=[('wall',wl,(9.05,-3.0,0)),('wallm',wm,(4.5,-1.6,0)),('wallr',wr,(6.3,2.95,0)),('wallp',wp,[(-7.4,-4.0,-9.5,0,0,-1),(7.4,-4.0,-9.5,0,0,-1)])]
parts+=[('mht',mht,[(-6.3,-3.0,-8.4),(6.3,-3.0,-8.4)]),('tent',tent,[(-9.4,.3,-10.9),(9.4,.3,-10.9)]),('dmen',dmen,[(-2.9,-5.4,-10.6),(2.9,-5.4,-10.6)]),('ihy',ihy,[(-4.2,-.4,-7.2),(4.2,-.4,-7.2)]),('ilt',ilt,[(-8.1,-1.6,-3.7),(8.1,-1.6,-3.7)]),('ils',ils,[(-8.45,.9,-4.4),(8.45,.9,-4.4)]),('ilam',ilam,(-8.1,-.7,5)),('ilal',ilal,(-8.6,-3.35,5)),('ilp',ilp,[(-9.35,-7.4,-6.0),(9.35,-7.4,-6.0)]),('cap',cap,[(-3.2,-1.95,-3.4),(3.2,-1.95,-3.4)]),('oph',oph,(-5.85,3.2,8.4)),('sha',sha,(-3.2,4.75,-1.0)),('dr',dr,q(cf(3.25)+A([-1.2,.6,.9]))),('pr',pr,q(cf(2.0)+A([-1.3,0,.9]))),('apf',apf,(-8.4,3.3,0)),('ppf',ppf,[(-5.9,2.1,-9.5),(5.9,2.1,-9.5)]),('psl',psl,[(-6.6,-1.1,-10.2),(6.6,-1.1,-10.2)]),('spar',spar,(-11.4,4.0,4.9))]
print('empty:',[i for i,m,_ in parts if m is None])
if __name__=='__main__': pack('cavsin',parts); [print(i,len(m.faces),m.bounds.round(1).tolist()) for i,m,_ in parts]
