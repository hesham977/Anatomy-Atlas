"""Section of one turn of the cochlea with the organ of Corti. The front face (z = 0) is the cut; the canal runs back along -z. x to the outer wall, y up (scala vestibuli). Cells are drawn larger than they are."""
from sdf import *
A=np.array; ZB=-7.0
g=Grid((-12.2,-9.6,ZB),(11.2,9.8,.12),.085); x,y,z=g.x,g.y,g.z; box=I(z,ZB+.05-z)
n1=.12*noise(g,.8,1); el=lambda cx,cy,a,b: (np.sqrt(((x-cx)/a)**2+((y-cy)/b)**2)-1)*min(a,b)
canal=sU(el(-.2,0,8.6,7.9),el(-1.5,.2,7.6,7.4),.6)
outer=I(np.abs(x+.6)-11.2,np.abs(y)-9.3); bone=I(outer,-canal,box); gy=np.abs(gyroid(g,1.5)+.5*noise(g,.9,3))-.42
ros=el(-9.3,-1.1,1.75,1.7)                                   # canal for the spiral ganglion (in the modiolus)
bone=I(bone,-ros,-I(-gy,outer+.5,-(canal-.55),-(ros-.45)))
lam=I(np.maximum(np.abs(y+.15+.05*x*0)-(.30+.09*np.clip(-x-3,0,6)),I(x+2.6,-x-10.2)),canal-.4 if 0 else -9.*0-9.); ch=I(np.abs(y+.15)-.11,x+2.45,-x-8.6); lamb=I(lam,-ch,-ros,box)
lig=I(canal,-(np.sqrt(((x+2.1)/8.7)**2+((y-.2)/7.6)**2)-1)*7.6,-x+3.6,np.abs(y-.1)-5.9,box); lig=sU(lig,I(np.sqrt(((x-8.3)/2.2)**2+((y+.05)/.85)**2)*.85-.85,canal,box),.6)
limb=I(sU(el(-4.6,.45,1.95,.95),I(np.abs(x+3.6)-.55,np.abs(y-.95)-.33),.3),-(el(-2.75,.62,.55,.38)),-y+.05,box)
D=lambda f,n=30000: g.mesh(f,n)
strip=lambda pts,w,z0=ZB+.05,z1=0.: None
def sheet(pts,t,zs,wig=0):
    """sheet with a given outline, thickness t, along z"""
    from scipy.interpolate import CubicSpline
    p=A(pts,float); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; u=np.linspace(0,s[-1],46); q=CubicSpline(s,p)(u); T=np.gradient(q,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True); N=np.c_[-T[:,1],T[:,0]]; th=np.interp(u,s,np.broadcast_to(t,(len(p),)))[:,None]; ring=np.r_[q+N*th/2,(q-N*th/2)[::-1]]; m=len(ring); V=np.vstack([np.c_[ring,np.full(m,zz)] for zz in zs]); F=[]
    for k in range(len(zs)-1):
        for i in range(m): a,b=k*m+i,k*m+(i+1)%m; F+=[(a,b,a+m),(b,b+m,a+m)]
    h=len(q)
    for k,fl in ((0,0),(len(zs)-1,1)):
        for i in range(h-1): a,b,c,d=k*m+i,k*m+i+1,k*m+m-1-i,k*m+m-2-i; F+=[(a,c,b),(b,c,d)] if fl==0 else [(a,b,c),(b,d,c)]
    M=trimesh.Trimesh(V,A(F),process=False); 
    if M.volume<0: M.invert()
    return M
Z=np.linspace(ZB+.05,0,8)
bm=sheet([(-2.7,-.12),(-1,-.20),(2,-.26),(4.5,-.20),(6.35,-.06)],[.13,.13,.17,.16,.14],Z)
rm=sheet([(-4.6,1.30),(-2,2.75),(1.5,4.55),(5.1,6.05)],.085,Z)
stria=sheet([(6.22,.95),(6.46,2.1),(6.28,3.6),(5.58,5.2)],[.34,.44,.44,.3],Z)
tm=sheet([(-3.95,1.38),(-3.0,1.72),(-1.6,2.02),(.4,2.18),(2.2,2.14),(3.25,1.98)],[.14,.34,.50,.52,.38,.12],Z-.0)
def pillar(p,q,r0,r1,zz): return [tube([(p[0],p[1],zz),((p[0]*2+q[0])/3,(p[1]*2+q[1])/3,zz),((p[0]+2*q[0])/3,(p[1]+2*q[1])/3,zz),(q[0],q[1],zz)],[r0*1.7,r0,r0,r1],8,4)]
def cell(p,q,r,zz,taper=1.): 
    p,q=A([*p,zz]),A([*q,zz]); t=np.linspace(0,1,7); R=r*A([.35,.86,1,.98,.92,.88,.5])*np.linspace(1,taper,7); return tube([p+(q-p)*k for k in t],R,12,3)
ip=[];op=[];ihc=[];ohc=[];dei=[];hen=[];cla=[];sti=[];sto=[];iph=[];nuc=[]
dz=.62; zs=[-.34-dz*i for i in range(11)]
for k,zz in enumerate(zs):
    ip+=pillar((-1.05,-.08),(-.42,1.36),.10,.19,zz)+pillar((-1.05,-.08),(-.42,1.36),.10,.19,zz-.31); op+=pillar((1.05,-.12),(-.12,1.40),.10,.17,zz-.15)+pillar((1.05,-.12),(-.12,1.40),.10,.17,zz-.46)
    ihc.append(cell((-1.92,.50),(-1.02,1.56),.30,zz)); iph.append(cell((-2.35,.05),(-1.55,1.42),.19,zz-.31)); iph.append(cell((-1.62,-.03),(-1.30,.62),.20,zz))
    for j in range(3):
        o=zz-.2*j; a=(1.52+.72*j,.62-.03*j); b=(.86+.74*j,1.60-.02*j); ohc.append(cell(a,b,.185,o)); d0=(1.62+.80*j,-.12); dei.append(cell(d0,(a[0]+.02,a[1]-.02),.27,o,.8)); dei.append(tube([(a[0]+.1,a[1],o),(a[0]+.18,1.05,o-.12),(b[0]+.33,b[1]-.02,o-.1)],[.05,.035,.07],6,4))
        for t in np.linspace(-.75,.75,5): sto.append(tube([(b[0]-.02+.09*abs(t),b[1]+.02,o+t*.16),(b[0]-.03+.09*abs(t),b[1]+.24,o+t*.16)],[.026,.018],5,1))
    for t in np.linspace(-1,1,6): sti.append(tube([(-1.02,1.60,zz+t*.17),(-1.02,1.86,zz+t*.17)],[.032,.022],5,1))
    for j,(hx,hy,hr) in enumerate(((3.55,1.02,.46),(4.15,.80,.44),(3.75,.35,.40),(4.62,.42,.34))): m=trimesh.creation.icosphere(2,hr); m.apply_translation((hx,hy,zz-.3*(j%2))); hen.append(m)
    for j in range(3): m=trimesh.creation.icosphere(2,.27); m.apply_scale([1,1.0,1]); m.apply_translation((5.12+.45*j,.10+.02*j,zz-.3*(j%2))); cla.append(m)
# spiral ganglion and its fibres
rs=np.random.RandomState(2); gang=[];fib=[];eff=[]
for i in range(70):
    a,rr=rs.uniform(0,6.28),1.4*np.sqrt(rs.rand()); m=trimesh.creation.icosphere(2,.24); m.apply_scale([1.2,.9,.9]); m.apply_translation((-9.3+rr*np.cos(a),-1.1+rr*np.sin(a),rs.uniform(ZB+.4,-.02))); gang.append(m)
for zz in zs:
    for t in (-.12,.08): fib.append(tube([(-8.1,-.75,zz+t),(-7.0,-.22,zz+t),(-4.6,-.15,zz+t),(-2.6,-.12,zz+t*.8),(-2.2,.18,zz+t*.6),(-1.95,.50,zz+t*.4)],.05,6,5))
    for j in range(3): eff.append(tube([(-2.5,-.05,zz-.3),(-1.5,.22,zz-.3),(-.2,.42,zz-.3+.05*j),(.9,.45,zz-.3+.05*j),(1.45+.70*j,.55-.02*j,zz-.2*j)],.032,6,6))
fib.append(tube([(-11.6,-3.6,-.2),(-10.6,-2.4,-.2),(-9.9,-1.8,-.2)],[.55,.5,.4],12,6)); 
cap=[tube([(6.42+.10*np.sin(k*1.7),1.3+.72*k,ZB+.1),(6.60-.05*k*.7,1.35+.72*k,-3.5),(6.42+.10*np.sin(k*1.7+1)-.12*max(0,k-2),1.3+.72*k,.06)],.10,8,8) for k in range(6)]; vas=[tube([(.35,-.52,ZB+.1),(.42,-.50,-3),(.35,-.52,.05)],.15,8,8)]
rl=sheet([(-1.5,1.60),(-.3,1.50),(1.2,1.62),(3.2,1.42)],.05,Z)
parts=[('bony',D(bone,90000),(-1,-8.7,0)),('lamb',D(lamb,20000),(-6.6,-.62,0)),('lig',D(lig,30000),(7.75,2.4,0)),('stria',stria,(6.55,2.9,.0)),('limb',D(limb,16000),(-5.0,.85,0)),('reis',rm,(.2,3.86,0)),('basm',bm,(5.0,-.2,0)),('tect',tm,(1.6,2.18,0)),
 ('ihc',join(ihc),(-1.5,1.05,zs[0]+.3)),('ohc',join(ohc),(1.95,1.15,zs[0]+.15)),('stin',join(sti),(-1.02,1.78,zs[0]+.18)),('stout',join(sto),(2.31,1.74,zs[0]-.3)),('ipil',join(ip),(-.72,.7,zs[0]+.1)),('opil',join(op),(.5,.6,zs[0]-.05)),('dei',join(dei),(2.45,.18,zs[0]+.05)),('iph',join(iph),(-2.0,.55,zs[0]-.1)),('hen',join(hen),(3.6,1.1,zs[0]+.44)),('clau',join(cla),(5.6,.18,zs[0]+.2)),('retl',rl,(2.9,1.46,0)),
 ('gang',join(gang),(-9.3,-1.1,.05)),('aff',join(fib),(-4.6,-.15,zs[0]+.12)),('eff',join(eff),(.35,.44,zs[0]-.24)),('scap',join(cap),(6.45,4.2,.08)),('vspi',join(vas),(.35,-.52,.12)),
 ('sv',None,(-2.5,5.4,-.6)),('sm',None,(3.4,3.2,-.6)),('st_',None,(0,-4.4,-.6)),('tun',None,(.05,.62,-.02))]
from sdf import U as _U
bl=lambda c,r: (lambda m:(m.apply_translation(c),m)[1])(trimesh.creation.icosphere(2,r)); parts=[(i,m if m is not None else bl(c,.10 if i!='tun' else .06),c) for i,m,c in parts]
if __name__=='__main__': pack('cochlea',parts); [print(i,len(m.faces),m.bounds.round(1).tolist()) for i,m,_ in parts]
