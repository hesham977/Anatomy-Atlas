"""The whole cochlea cut in half through the modiolus. y along the axis (apex up), the cut is z = 0, the back half (z < 0) is shown.
Cross-section of the canal: u outwards from the modiolus, v towards the apex, both in units of the radius of the canal."""
from sdf import *
import mapbox_earcut as ec
A=np.array; TW=5*np.pi-1e-3; T0=-np.pi                       # two and a half turns
f=lambda t: np.clip((np.asarray(t,float)-T0)/TW,0,1)
Rm=lambda t: 4.55*(1-f(t))**.80+.95*f(t)+.25*np.sin(np.pi*f(t)); Ym=lambda t: 5.6*f(t)**1.08; Ro=lambda t: 1.34-.66*f(t)
TE=T0+TW
def ribbon(poly,t0,t1,n=None):
    """sweep a closed outline (function of the angle or fixed points) along the spiral; closed at both ends"""
    n=n or max(4,int((t1-t0)/.075)); ts=np.linspace(t0,t1,n+1); V=[];F=[]
    for t in ts:
        p=A(poly(t) if callable(poly) else poly,float); r=Rm(t)+p[:,0]*Ro(t); y=Ym(t)+p[:,1]*Ro(t); V.append(np.c_[r*np.cos(t),y,r*np.sin(t)])
    m=len(V[0]); V=np.vstack(V)
    for k in range(n):
        for i in range(m): a,b=k*m+i,k*m+(i+1)%m; F+=[(a,b,a+m),(b,b+m,a+m)]
    p=A(poly(t0) if callable(poly) else poly,float); tri=ec.triangulate_float64(p,np.array([m],dtype=np.uint32)).reshape(-1,3)
    F+=[tuple(q) for q in tri]+[tuple(q[::-1]+n*m) for q in tri]
    M=trimesh.Trimesh(V,A(F),process=False); trimesh.repair.fix_normals(M); return M
halves=[(k*2*np.pi-np.pi,k*2*np.pi) for k in range(4)]; 
def sweep(poly,a=T0,b=TE): return join([ribbon(poly,max(a,h0),min(b,h1)) for h0,h1 in halves if min(b,h1)-max(a,h0)>.12])
arc=lambda r,a,b,n=14: [(r*np.cos(np.radians(q)),r*np.sin(np.radians(q))) for q in np.linspace(a,b,n)]
def line(pts,w):
    p=A(pts,float); T=np.gradient(p,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True); N=np.c_[-T[:,1],T[:,0]]; w=np.broadcast_to(w,(len(p),))[:,None]/2; return np.r_[p+N*w,(p-N*w)[::-1]]
rc=1.0; END=TE-.55                                            # the partition stops before the tip: helicotrema
lig=arc(rc,-34,58)+arc(.80,58,40,4)+[(.76,.30),(.70,.02)]+arc(.80,-12,-34,4)
stria=line([(.735,.10),(.755,.25),(.735,.40),(.665,.53)],[.05,.075,.075,.05])
lamina=[(-1.02,.075),(-.55,.055),(-.13,.03),(-.13,-.03),(-.55,-.075),(-1.02,-.11)]
limbus=[(-.62,.05),(-.56,.18),(-.42,.235),(-.27,.20),(-.20,.12),(-.24,.07),(-.14,.03)]
bm=line([(-.14,0),(.2,-.02),(.5,-.02),(.735,.01)],.045)
reis=line([(-.47,.225),(-.1,.36),(.3,.52),(.63,.62)],.032)
corti=[(-.10,.02),(-.06,.11),(.02,.19),(.14,.215),(.28,.20),(.36,.25),(.47,.20),(.56,.09),(.66,.045),(.66,.0),(.3,.0)]
tect=line([(-.30,.215),(-.12,.255),(.08,.27),(.27,.262)],[.02,.05,.055,.02])
sv=arc(.985,60,182,26)+[(-.93,.085),(-.62,.075),(-.60,.20),(-.47,.26),(-.1,.385),(.3,.545),(.55,.64)]
sm=[(-.44,.235),(-.27,.215),(-.12,.29),(.08,.305),(.30,.285),(.40,.27),(.50,.21),(.58,.10),(.70,.05),(.73,.10),(.70,.25),(.70,.40),(.63,.53),(.58,.59),(.3,.50),(-.1,.34)]
st=arc(.985,-172,-36,30)+[(.80,-.40),(.77,-.20),(.70,-.045),(.5,-.05),(.2,-.05),(-.13,-.04),(-.55,-.085),(-.96,-.12)]
apex=lambda a,b: ribbon(arc(.985,0,345,24),a,b)
# bone: the canal and the modiolus carved out of a snail-shaped block
g=Grid((-7.6,-2.6,-7.6),(7.6,7.9,.02),.075); x,y,z=g.x,g.y,g.z; r=np.sqrt(x*x+z*z); ph=np.arctan2(z,x); canal=np.full(g.n,9.,np.float32); ros=canal.copy(); shell=canal.copy()
for k in range(0,4):
    t=ph+2*np.pi*k
    ok=(t>=T0-.0)&(t<=TE); tc=np.clip(t,T0,TE); R_,Y_,P_=Rm(tc),Ym(tc),Ro(tc); d=np.sqrt((r-R_)**2+(y-Y_)**2)-P_; canal=np.where(ok,np.minimum(canal,d),canal); shell=np.where(ok,np.minimum(shell,d-.42),shell)
    rg=np.sqrt((r-(R_-P_*1.22))**2+(y-(Y_-.10))**2)-.21*(1-.35*f(tc)); ros=np.where(ok&(tc<TE-1.9),np.minimum(ros,rg),ros)
tip=A([Rm(TE)*np.cos(TE),Ym(TE),Rm(TE)*np.sin(TE)]); canal=np.minimum(canal,np.sqrt((x-tip[0])**2+(y-tip[1])**2+(z-tip[2])**2)-Ro(TE)); shell=np.minimum(shell,np.sqrt((x-tip[0])**2+(y-tip[1])**2+(z-tip[2])**2)-Ro(TE)-.42)
yy=np.clip(y,-1.2,6.2); core=np.maximum(r-np.interp(yy,[-1.2,0,1.5,3,4.6,6.2],[4.6,4.6,3.9,2.7,1.5,.9]),np.maximum(-1.75-y,y-6.0)); env=np.interp(np.clip(y,-1.9,7.2),[-1.9,-1.5,-.6,.4,1.6,2.8,3.9,4.9,5.8,6.45,6.75,6.9],[5.9,6.25,6.45,6.3,5.7,4.95,4.2,3.45,2.75,1.9,1.1,.3]); body=sU(np.maximum((r-env)*.8,np.maximum(-1.75-y,y-6.9)),shell+.12,.3); body=np.maximum(body,-1.75-y)
nr=lambda q: np.interp(q,[-2.7,-1.2,0,1.6,3.2,4.6],[1.55,1.35,1.05,.72,.42,.12]); nv=np.maximum(r-nr(y),y-4.7)
cut=z+.0; bone=I(body,-canal,-(ros),-(nv-.05),cut)
nerve=I(nv,cut+.03)
D=lambda q,n: g.mesh(q,n)
# spiral ganglion: small cells in the canal at the root of the lamina; fibres from the nerve to the ganglion and on to the organ
rs=np.random.RandomState(3); gang=[];fib=[]
for h0,h1 in halves:
    b=min(h1,TE-1.95)
    if b-h0<.1: continue
    for t in np.arange(h0+.02,b,.075):
        for j in range(3):
            a,q=rs.uniform(0,6.28),.17*np.sqrt(rs.rand()); R=Rm(t)-Ro(t)*1.22+q*np.cos(a); m=trimesh.creation.icosphere(1,.085); m.apply_translation((R*np.cos(t),Ym(t)-.10+q*np.sin(a),min(-.06,R*np.sin(t)))); gang.append(m)
for h0,h1 in halves:
    for t,s in((h0+.012,-1),(h1-.012,1)):
        if t>TE-1.95 or t<T0: continue
        R,Y,P_=Rm(t),Ym(t),Ro(t); G=R-P_*1.22; yn=max(-2.0,Y-1.15); 
        for o in(-.07,.07): fib.append(tube([(s*max(.05,nr(yn)*.62),yn-.45,.03),(s*(nr(yn)*.95),yn-.05,.02),(s*(nr(yn)*.95*.45+(G-.22)*.55),(yn-.05)*.45+(Y-.22)*.55+o,.01),(s*(G-.22),Y-.20+o,.01),(s*G,Y-.10+o,.01),(s*(R-P_*.75),Y+o*.35*P_,.01),(s*(R-P_*.05),Y+.02,.0)],[.05,.055,.05,.05,.045,.035,.03],8,7))
str_=[tube([(k*.21*nr(-2.55)/1.55*1.0,-2.6,-.015),(k*.21*nr(0)/1.55,0,-.015),(k*.21*nr(4.45-abs(k)*.62)/1.55*1.02,4.45-abs(k)*.62,-.015)],[.05,.045,.022],6,6) for k in range(-6,7)]
def at(t,u,v): q=Rm(t)+u*Ro(t); return (q*np.cos(t),Ym(t)+v*Ro(t),.03)
B=0.0; Q=-np.pi+1e-3; T1=0.0                                    # basal turn, right side of the picture: t = 0; left side: t = -pi
parts=[('bony',D(bone,110000),(5.9,-.9,.02)),('lamb',sweep(lamina,b=END),at(0,-.6,0)),('limb',sweep(limbus,b=END),at(0,-.42,.15)),('lig',sweep(lig,b=TE-.1),at(0,.88,.1)),('stria',sweep(stria,b=END),at(0,.74,.32)),
 ('reis',sweep(reis,b=END),at(0,.1,.44)),('basm',sweep(bm,b=END),at(0,.60,-.01)),('corti',sweep(corti,b=END),at(0,.2,.1)),('tect',sweep(tect,b=END),at(0,0.0,.265)),
 ('sv',join([sweep(sv,b=END)]),at(0,-.3,.6)),('sm',sweep(sm,b=END),at(0,.45,.42)),('st_',sweep(st,b=END),at(0,-.1,-.5)),('heli',ribbon(arc(.97,0,345,24),END,TE),None),
 ('gang',join(gang),(Rm(0)-Ro(0)*1.22,Ym(0)-.1,.05)),('fibr',join(fib),(-(Rm(-np.pi)-Ro(-np.pi)*1.55),Ym(-np.pi)-.28,.05)),('nerve',join([D(nerve,30000)]+str_),(0,-1.4,.0))]
c=np.array(parts[12][1].bounds).mean(0); parts[12]=('heli',parts[12][1],(c[0],c[1],min(.03,c[2]+.4)))
if __name__=='__main__': pack('snail',parts); print([round(float(q),2) for q in Rm(np.array([-np.pi,0,np.pi,2*np.pi,3*np.pi,4*np.pi,TE]))],TE/np.pi); [print(i,len(m.faces),m.bounds.round(1).tolist()) for i,m,_ in parts]
