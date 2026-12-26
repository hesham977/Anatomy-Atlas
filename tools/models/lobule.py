"""Classic hepatic lobule. Unit: 1 = 0.1 mm. y is the axis; a wedge at the front is lowered to show the inside."""
from sdf import *
R=9.0; H=7.0
g=Grid((-10.6,-.1,-10.6),(10.6,H+.2,10.6),.085); x,y,z=g.x,g.y,g.z; r=np.sqrt(x*x+z*z); th=np.arctan2(z,x)
hexa=lambda k: np.maximum.reduce([x*np.cos(a)+z*np.sin(a) for a in np.arange(6)*np.pi/3+np.pi/6])-k     # corners at 0,60,120…
wedge=I(np.abs(th-np.pi/2)-np.pi/6,3.55-y)   # lowered part: the sector that faces the viewer, above y = 3.55
wd=I(z*np.cos(np.pi/6)*-1+0*x,-1.) if 0 else I(-(z*np.sin(np.pi/3)*1-np.abs(x)*np.cos(np.pi/3)*1.732*1.0),3.55-y)
top=lambda f,e=0: I(f,-(wd-e))
wob=.16*noise(g,.8,5); twist=.05*np.sin(y*.55)+.035*np.sin(r*.9)
cells=np.full(g.n,9.,np.float32); nuc=np.full(g.n,9.,np.float32); rings=[1.17+.95*i for i in range(9)]; hy=.98
yy=(y/hy)%1-.5; iy=np.floor(y/hy)
for i,r0 in enumerate(rings):
    n=8 if r0<1.5 else 11 if r0<2.6 else 16 if r0<4.4 else 28 if r0<7 else 40; t=(th+twist)/(2*np.pi)*n; k=np.floor(t+.0); u=(t-k-.5)*2*np.pi*np.maximum(r,.6)/n; w=2*np.pi*(r0+.49)/n; half=.43; dr=r-(r0+.49)-.10*np.sin(k*2.4+iy*1.7); q=lambda a,b,c,e: np.sqrt(np.maximum(np.abs(a)-b+e,0)**2+np.maximum(np.abs(c[0])-c[1]+e,0)**2+np.maximum(np.abs(c[2])-c[3]+e,0)**2)-e+np.minimum(np.maximum(np.maximum(np.abs(a)-b+e,np.abs(c[0])-c[1]+e),np.abs(c[2])-c[3]+e),0)
    c=q(u,half,(dr,.465,yy*hy,.455),.17); cells=np.minimum(cells,c); nuc=np.minimum(nuc,np.sqrt(u*u+dr*dr+(yy*hy)**2)-.19)
lob=I(hexa(R-.55),y-(H-.02),.02-y); cv=r-1.05-.05*np.sin(th*3+y)
cells=I(top(cells,.0),lob+.05,-(r-1.14)); cutface=I(wd-.18*0,-9.)
cells=U(cells,I(lob+.05,y-.22,-(r-1.1))); nucs=I(nuc,lob-.12,-(r-1.5),-(np.minimum(np.abs(y-H+.02),9)-9) if 0 else -9.); 
sep=I(np.abs(hexa(R-.18))-.30-.05*wob,y-H,.0-y)
C=[(np.cos(a)*(R-.18)/np.cos(np.pi/6),np.sin(a)*(R-.18)/np.cos(np.pi/6)) for a in np.arange(6)*np.pi/3]; ct=U(sep,*[I(np.sqrt((x-a*.965)**2+(z-b*.965)**2)-1.28,y-H,-y) for a,b in C]); ct=top(I(ct,hexa(R+.32)),0)
tri=[]
for j,(a,b) in enumerate(C):
    d=np.array([a,b])/np.hypot(a,b); t=np.array([-d[1],d[0]]); c=np.array([a,b])*.955; tri.append((c+d*-.28,c+t*.68+d*.22,c-t*.55+d*.42,c-t*.62-d*.42))
holes=U(*[np.sqrt((x-p[0])**2+(z-p[1])**2)-q for T in tri for p,q in zip(T,(.60,.30,.27,.2))]); ct=I(ct,-holes)
ann=lambda k,ro,ri: top(I(U(*[np.sqrt((x-T[k][0])**2+(z-T[k][1])**2)-ro for T in tri]),-U(*[np.sqrt((x-T[k][0])**2+(z-T[k][1])**2)-ri for T in tri]),y-H-.06,-y))
lv=[H-.35,3.2]
# sinusoids: from the portal venule and arteriole to the central vein, between the plates; bile canaliculi run the other way
sin_=[];can=[];ku=[]
rs=np.random.RandomState(4)
def path(n,k,yv,off=0): 
    R0=np.linspace(R-.75,1.12,12); return [(q*np.cos(2*np.pi*((k+off)/n)-.05*np.sin(yv*.55)-.035*np.sin(q*.9)),yv+.05*np.sin(q*3+k),q*np.sin(2*np.pi*((k+off)/n)-.05*np.sin(yv*.55)-.035*np.sin(q*.9))) for q in R0]
hexr=lambda a: (R-.75)/max(np.cos(a-(np.floor(a/(np.pi/3))*np.pi/3+np.pi/6)),.5)
for lev in (H-.02,3.52):
    n=28
    for k in range(n):
        a=2*np.pi*k/n; inw=abs((a-np.pi/2+np.pi)%(2*np.pi)-np.pi)<np.pi/6-.02
        if (lev>4 and inw) or (lev<4 and not inw): continue
        e=min(hexr(a),R+.2); ed=np.linspace(e,1.05,14); f=lambda q:2*np.pi*k/n-.05*np.sin(lev*.55)-.035*np.sin(q*.9)
        if lev<4: ed=np.linspace(e,1.05,14)
        sin_.append(tube([(q*np.cos(f(q)),lev-.02,q*np.sin(f(q))) for q in ed],.155,8,3))
        if k%4==1: q=ed[5]; ku.append((q*np.cos(f(q)),lev+.10,q*np.sin(f(q))))
        a2=2*np.pi*(k+.5)/n; f2=lambda q:a2-.05*np.sin(lev*.55)-.035*np.sin(q*.9); e2=min(hexr(a2),R+.2); can.append(tube([(q*np.cos(f2(q)),lev+.01,q*np.sin(f2(q))) for q in np.linspace(2.0,e2+.1,10)],[.035]*5+[.055]*5,6,3))
def star(c,r=.17):
    L=[trimesh.creation.icosphere(2,r)]; 
    for _ in range(6): d=rs.normal(size=3); d/=np.linalg.norm(d); L.append(tube([d*r*.6,d*r*1.5,d*r*2.2+rs.normal(size=3)*.04],[r*.42,r*.2,r*.05],6,3))
    m=join(L); m.apply_translation(c); return m
portv=ann(0,.60,.47); arts=ann(1,.30,.14); bile=ann(2,.27,.165); lym=ann(3,.2,.13)
cvw=top(I(r-1.12,-(r-.92),y-H-.05,-y),-9) if 0 else I(r-1.12,-(r-.95),y-H-.05,-y); cvw=I(cvw,-I(wd,-9.))
p0=C[2]; p1=C[1]
T0=tri[2]
parts=[('hep',g.mesh(cells,200000),(-4.9,H,-3.1)),('cvein',g.mesh(cvw,8000),(-.95,H,-.35)),('sinus',join(sin_),(4.4,H,-2.2)),('canal',join(can),(-3.0,H+.03,-6.2)),('kup',join([star(c) for c in ku]),ku[2]),('septa',g.mesh(ct,40000),(0,H,-9.0)),('pvein',g.mesh(portv,20000),(tri[4][0][0]-.5,H,tri[4][0][1])),('part',g.mesh(arts,14000),(tri[5][1][0],H,tri[5][1][1]-.2)),('bile',g.mesh(bile,14000),(tri[3][2][0],H,tri[3][2][1]+.2)),('lymph',g.mesh(lym,9000),(tri[0][3][0]+.1,H,tri[0][3][1]))]
if __name__=='__main__': pack('liver',parts); [print(i,len(m.faces),m.bounds.round(1).tolist()) for i,m,_ in parts]
