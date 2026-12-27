"""Right ear seen from the front. x to the midline, y up, z forwards. The ear canal and the auditory tube are cut open; middle and inner ear are drawn about 1.5 times larger than the canal."""
from sdf import *
A=np.array; pi=np.pi
# ear canal: skin and wall, front half taken away
g=Grid((-27,-8,-7),(0,8.5,.3),.14); x,y,z=g.x,g.y,g.z
ay=lambda q: .9*np.sin((q+26)/22*pi)*1.1-1.2+.06*(q+4); r0=lambda q: 3.6+.55*np.cos((q+26)/22*2*pi)
rad=np.sqrt((y-ay(x))**2+(z*1.02)**2)-r0(x); slant=x+3.6-.42*(y+1.0)            # the drum closes the canal obliquely
skin=I(rad-.55,-rad,slant+.5,-26.5-x,z-.0); wall=I(rad-1.9-.12*noise(g,1.1,2),-(rad-.55),slant+.2,-26.5-x,z-.02)
cart=I(wall,x+17.6-.5*np.sin(y)); bone=I(wall,-(x+17.4-.5*np.sin(y))); 
# drum: a shallow cone pulled in at the umbo
um=A([-1.55,-2.2,.1]); 
def drum(e=0.):
    V=[];n=48;m=14; c=A([-3.75,-1.05,0]); nrm=A([1,-.42,.25]); nrm/=np.linalg.norm(nrm); u=np.cross([0,0,1.],nrm); u/=np.linalg.norm(u); v=np.cross(nrm,u); F=[]
    for i in range(m+1):
        q=i/m
        for j in range(n): a=2*pi*j/n; b=c+(u*np.cos(a)*4.05+v*np.sin(a)*3.95)*q; d=(1-q)**1.25; V.append(b*(1-d)+um*d if i else um)
    for i in range(m):
        for j in range(n): a,b=i*n+j,i*n+(j+1)%n; F+=[(a,b,a+n),(b,b+n,a+n)]
    V=A(V); N=trimesh.Trimesh(V,F,process=False).vertex_normals; k=len(V); W=np.vstack([V+N*.05,V-N*.05]); F=A(F); E=(m)*n; R=[]
    for j in range(n): a,b=E+j,E+(j+1)%n; R+=[(a,b,a+k),(b,b+k,a+k)]
    M=trimesh.Trimesh(W,np.vstack([F,F[:,::-1]+k,A(R)]),process=False); 
    if M.volume<0: M.invert()
    return M,c,u,v
dm,dc,du,dv=drum(); ann=tube([dc+(du*np.cos(a)*4.12+dv*np.sin(a)*4.02) for a in np.linspace(.0,2*pi,33)],.24,8,3)
# ossicles
gm=Grid((-5,-5.6,-3.6),(4.6,7.2,3.4),.055); q=lambda *a: capsule(gm,*a)
from functools import reduce
sm=lambda L,k: reduce(lambda a,b:sU(a,b,k),L)
mal=sm([ball(gm,(-1.55,4.55,.75),1.08),q((-1.55,4.0,.7),(-1.75,2.55,.6),.62,.42),q((-1.75,2.55,.6),(-2.15,1.75,.55),.45,.42),q((-2.15,1.75,.55),(-1.72,-2.05,.1),.42,.26),q((-2.15,1.8,.55),(-2.5,1.9,.45),.3,.15),q((-1.75,2.4,.65),(-1.65,2.1,2.0),.22,.10)],.28)
inc=sm([ball(gm,(-1.25,4.35,-.95),1.02),q((-1.3,4.45,-1.0),(-1.3,3.95,-3.0),.72,.24),q((-1.2,3.7,-1.05),(-.75,1.2,-1.15),.55,.32),q((-.75,1.2,-1.15),(-.55,-.35,-1.05),.32,.25),q((-.55,-.35,-1.05),(-.12,-.55,-1.0),.24,.22)],.28); inc=I(inc,-(ball(gm,(-1.55,4.55,.75),1.14)))
hd=(.32,-.56,-1.0); fp=I(np.sqrt(((gm.y+.25)/.72)**2+((gm.z+.95)/1.42)**2)*1.0-1.0,np.abs(gm.x-2.72+.0*gm.y)-.13); fp=I(np.sqrt(((gm.y+.25)/.78)**2+((gm.z+.95)/1.42)**2)-1,np.abs(gm.x-2.72)-.13)
sta=sm([ball(gm,hd,.32),q(hd,(.72,-.52,-1.0),.25,.24),sm([q((.75,-.5,-.95),(1.35,-.4,-.05),.19,.17),q((1.35,-.4,-.05),(2.65,-.3,.10),.17,.18)],.12),sm([q((.75,-.5,-1.05),(1.35,-.4,-1.95),.19,.17),q((1.35,-.4,-1.95),(2.65,-.3,-2.05),.17,.18)],.12)],.12); sta=sU(sta,fp,.1)
# inner ear: membranous parts and the bone shell around them
V=A([5.3,.3,-1.3]); amp=[]; can={}
def loop(c,u,v,R,a0,a1,n=26): c,u,v=A(c,float),A(u,float),A(v,float); u/=np.linalg.norm(u); v-=u*(v@u); v/=np.linalg.norm(v); return [c+R*(u*np.cos(a)+v*np.sin(a)) for a in np.linspace(a0,a1,n)]
# petrous axis runs medially and forwards (45 degrees): the front canal stands across it, the hind canal along it
up=A([0,1,0]); across=A([-.72,0,.69]); along=A([-.70,0,-.71]); cc=[A([6.6,2.0,-2.6]),A([6.5,3.4,-2.75])]
antc=loop((5.35,3.9,-1.55),across,up,3.1,-.75,3.45); posc=loop((4.55,2.7,-4.55),along,up,3.0,3.95,-.55); latc=loop((2.75,1.75,-3.55),[-1,.12,-.35],[.35,0,-1],2.45,-2.45,2.35)
antc=[A([4.3,1.2,-.35])]+antc[2:-2]+[cc[1],cc[0]]; posc=[A([5.6,-1.15,-2.5])]+posc[::-1][2:-3][::1]+[cc[1],cc[0]]; latc=[A([4.0,1.15,-.9])]+latc[2:-2]+[A([4.9,.9,-2.6])]
CH=A([7.6,-2.2,3.1]); ax_=A([-.62,-.32,.72]); ax_/=np.linalg.norm(ax_); e1=np.cross(ax_,up); e1/=np.linalg.norm(e1); e2=np.cross(ax_,e1)      # the axis points to the tip: forwards, outwards and down
tt=np.linspace(0,2.6*2*pi,150); start=np.arctan2((V-CH)@e2,(V-CH)@e1); Rr=3.55*np.exp(-.098*tt)+.0; hh=.0+3.6*(tt/tt[-1])**.92; sp=[CH-ax_*1.4+ax_*h+(e1*np.cos(start+t)+e2*np.sin(start+t))*R for t,R,h in zip(tt,Rr,hh)]; sp=[V+A([.6,-.8,1.2]),(V+A([.6,-.8,1.2])+sp[2])/2]+sp[3:]
wr=np.linspace(1.12,.55,len(sp))
G2=Grid((-1.6,-6.4,-9.6),(12.4,8.9,8.6),.10)
def path(gr,P,r):
    r=np.broadcast_to(r,(len(P),)); return reduce(np.minimum,[capsule(gr,P[i],P[i+1],r[i],r[i+1]) for i in range(len(P)-1)])
sub=lambda P,k: P[::k]+([P[-1]] if (len(P)-1)%k else [])
S=sub(sp,3); wS=np.interp(np.linspace(0,1,len(S)),np.linspace(0,1,len(sp)),wr)
ves=(np.sqrt(((G2.x-V[0])/2.25)**2+((G2.y-V[1])/2.25)**2+((G2.z-V[2])/2.0)**2)-1)*2.0
bony=reduce(lambda a,b:sU(a,b,.45),[ves,path(G2,sub(antc,2),.72),path(G2,sub(posc,2),.72),path(G2,sub(latc,2),.72),path(G2,S,wS)])
win=np.sqrt(((G2.y+.25)/.9)**2+((G2.z+.95)/1.5)**2)-1; rw=np.sqrt((G2.x-4.1)**2+(G2.y+2.5)**2+(G2.z+.35)**2)-.72
bony=I(bony,-(bony+.17)); bony=I(bony,-I(win,G2.x-4.2))
T=lambda P,r,n=12,k=5: tube(P,r,n,k)
sm_=lambda c,s:(lambda m:(m.apply_scale(s),m.apply_translation(c),m)[2])(trimesh.creation.icosphere(3,1.))
utr=join([sm_((5.35,.95,-1.6),(1.45,.72,.85)),T([cc[0],(6.2,1.5,-2.2),(5.8,1.1,-1.8)],[.3,.34,.4])]); sac=sm_((5.45,-.75,-.25),(.72,.78,.72)); ampa,ampp,ampl=sm_(antc[1]*.7+antc[0]*.3,(.55,.62,.55)),sm_(posc[1]*.42+posc[0]*.58,(.55,.55,.55)),sm_(latc[1]*.7+latc[0]*.3,(.6,.5,.55))
mc=lambda P: T(sub(P,2),.27,10,4)
duct=[p+ (p-(CH-ax_*1.4+ax_*h))*.10+ax_*.18 for p,h in zip(sp[2:],hh[1:])]; cdu=T(sub(duct,2),np.linspace(.42,.2,len(sub(duct,2))),10,3)
# nerves
mod=T([CH-ax_*2.6,CH-ax_*1.2,CH+ax_*.6,CH+ax_*1.9],[.95,.9,.6,.25],14,6); cn=T([CH-ax_*2.5,(11.2,-1.1,-.3),(14,-.5,-1.6),(19.5,-.1,-3.0)],[.95,.92,.9,.9],14,8)
vn=join([T([(19.5,1.2,-3.9),(14.5,.9,-2.9),(10.6,.75,-2.2),(8.8,.7,-1.9)],[.85,.82,.8,.75],14,8),T([(9.0,.95,-1.9),(7.6,1.5,-1.5),(5.9,1.45,-1.0),(4.5,1.35,-.5)],[.45,.4,.35,.25],10,6),T([(8.9,.95,-1.9),(7.2,1.45,-1.6),(5.6,1.5,-1.6)],[.4,.35,.3],10,6),T([(9.0,.3,-1.9),(7.6,-.2,-1.5),(6.1,-.7,-.4)],[.4,.32,.25],10,6),T([(8.9,.3,-2.0),(7.4,-.9,-2.6),(5.8,-1.15,-2.6)],[.36,.28,.22],10,6)])
sg=sm_((10.4,.75,-2.15),(1.15,.95,.95))
fac=T([(19.5,2.3,-2.7),(14,2.5,-1.4),(10.3,2.7,.4),(8.0,2.75,2.5),(6.2,2.6,3.2),(4.6,2.45,2.1),(3.4,2.15,.2),(2.6,1.95,-1.8),(2.1,1.4,-3.6),(1.75,-1,-4.7),(1.65,-6.8,-4.9)],[.72,.72,.7,.72,.95,.68,.62,.6,.62,.62,.6],14,8)
chor=T([(1.66,-4.9,-4.9),(.8,-1.9,-4.0),(-.7,1.2,-2.9),(-1.35,2.35,-1.2),(-1.55,2.35,.3),(-1.3,1.6,2.4),(-.6,-.6,4.0),(.6,-3.4,5.2)],[.2,.19,.18,.17,.17,.17,.17,.16],8,8); gpn=T([(6.3,2.75,3.3),(8.2,2.9,5.2),(10.6,2.6,7.4)],[.3,.26,.22],8,7)
# tube, muscles
gt=Grid((.4,-10.5,2.2),(16.5,2.4,14.6),.13); ta,tb,tc=A([1.6,-1.6,3.2]),A([6.4,-4.2,6.6]),A([15.2,-8.8,13.0]); tf=sU(capsule(gt,ta,tb,1.35,.62),capsule(gt,tb,tc,.62,1.5),.4); d_=tc-ta; d_/=np.linalg.norm(d_); side=np.cross(d_,[0,1,0]); side/=np.linalg.norm(side); fr=(gt.x-ta[0])*side[0]+(gt.y-ta[1])*side[1]+(gt.z-ta[2])*side[2]
if side[2]<0: fr=-fr
tub=I(tf-.5,-tf,fr-.15,-((gt.x-ta[0])*d_[0]+(gt.y-ta[1])*d_[1]+(gt.z-ta[2])*d_[2]))
ten=T([(12.6,-4.6,11.0),(9.2,-2.6,8.2),(5.4,-.6,5.0),(2.7,.95,2.5),(1.9,1.25,1.65)],[.35,.72,.78,.5,.28],12,8); tend=T([(1.95,1.25,1.7),(.6,1.15,1.1),(-.9,1.05,.65),(-1.85,1.0,.45)],[.26,.17,.15,.15],8,6)
stm=join([T([(2.3,-2.6,-4.4),(1.9,-1.4,-3.9),(1.25,-.75,-2.6)],[.55,.5,.18],10,8),T([(1.25,-.75,-2.6),(.75,-.6,-1.75),(.45,-.56,-1.25)],[.15,.11,.09],8,5)])
rwm=sm_((4.1,-2.45,-.35),(.18,.62,.62)); rwm.apply_transform(trimesh.transformations.rotation_matrix(.5,[0,0,1],(4.1,-2.45,-.35)))
# rim of the oval window around the footplate, hollow of the vestibule for the utricle (elliptical recess), upper ligament of the malleus
owin=tube([(2.98,-.25+.90*np.cos(a),-.95+1.52*np.sin(a)) for a in np.linspace(0,2*pi,37)],.13,8,3)
_e=trimesh.creation.icosphere(5,1.); _d=A([.55,.72,-.42]); _d/=np.linalg.norm(_d); _k=(_e.triangles_center@_d)>.88; _e=_e.submesh([np.where(_k)[0]],append=True); _u=_e.vertices.copy(); _R=A([2.25,2.25,2.0]); _o=V+_u*(_R+.06); _i=V+_u*(_R-.16); _n=len(_u); _ed=trimesh.grouping.group_rows(_e.edges_sorted,require_count=1); _b=_e.edges[_ed]
erec=trimesh.Trimesh(np.vstack([_o,_i]),np.vstack([_e.faces,_e.faces[:,::-1]+_n,np.c_[_b[:,1],_b[:,0],_b[:,0]+_n],np.c_[_b[:,1],_b[:,0]+_n,_b[:,1]+_n]]),process=False); erc=V+_d*2.3
slm=T([(-1.55,5.35,.75),(-1.6,6.4,.72),(-1.7,7.5,.65)],[.2,.13,.26],12,8)
apex=CH+ax_*2.3; D=lambda gr,f,n: gr.mesh(f,n); mx=lambda P,i: tuple(P[i])
parts=[('skin',D(g,skin,26000),(-14,-4.6,.0)),('cart',D(g,cart,24000),(-22.5,4.4,0)),('bone',D(g,bone,24000),(-10.5,3.6,0)),('drum',dm,tuple(dc+du*2.6+dv*(-.6))),('ann',ann,tuple(dc+du*4.1)),('mal',D(gm,mal,16000),(-1.5,5.0,1.6)),('inc',D(gm,inc,16000),(-1.2,4.9,-1.4)),('sta',D(gm,sta,14000),(1.6,-.35,.08)),
 ('bony',D(G2,bony,70000),(4.0,-.9,.6)),('acan',mc(antc),mx(antc,11)),('pcan',mc(posc),mx(posc,9)),('lcan',mc(latc),mx(latc,11)),('ampa',ampa,tuple(antc[1])),('ampp',ampp,tuple(posc[1]*.42+posc[0]*.58)),('amp',ampl,tuple(latc[1])),('ow',owin,(2.6,.55,-.95)),('erec',erec,tuple(erc)),('slm',slm,(-1.55,6.5,.75)),('utr',utr,(4.9,1.35,-1.0)),('sac',sac,(5.45,-.75,.45)),('cdu',cdu,mx(duct,60)),('coch',None,tuple(apex)),('rw',rwm,(4.0,-2.45,-.1)),
 ('mod',mod,tuple(CH+ax_*1.2)),('cn',cn,(14.5,-.8,-1.2)),('vn',vn,(15,1.1,-2.3)),('sg',sg,(10.4,.9,-1.3)),('fac',fac,(14,2.7,-.7)),('chor',chor,(-.9,.4,3.2)),('gpn',gpn,(9.4,2.85,6.4)),('tub',D(gt,tub,24000),(9.5,-5.9,9.2)),('ten',join([ten,tend]),(8.2,-2.0,7.9)),('stm',stm,(1.9,-1.4,-3.5))]
parts=[(i,m if m is not None else sm_(c,(.25,.25,.25)),c) for i,m,c in parts]
if __name__=='__main__': pack('ear',parts); [print(i,len(m.faces),m.bounds.round(1).tolist()) for i,m,_ in parts]
