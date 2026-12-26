"""End of the airway: terminal bronchiole to alveoli (an acinus) with its vessels, against the pleura. Unit: 1 = 0.25 mm. y up. The right side is cut open."""
from sdf import *
g=Grid((-8.6,-7.4,-4.6),(8.6,8.6,4.2),.085); x,y,z=g.x,g.y,g.z; rs=np.random.RandomState(11)
A=np.array
tb=[((-.4,8.5,0),(0,5.2,0),.80,.72)]
rb=[((0,5.2,0),(-2.7,3.0,.35),.66,.60),((0,5.2,0),(2.6,3.1,.0),.66,.60)]
ad=[((-2.7,3.0,.35),(-5.2,.7,.9),.56,.55),((-2.7,3.0,.35),(-2.5,-.4,-.7),.56,.55),((2.6,3.1,.0),(2.0,-.3,.2),.56,.55),((2.6,3.1,.0),(5.3,.7,-.1),.56,.55)]
sac=[((-5.2,.7,.9),(-6.4,-2.4,.6)),((-5.2,.7,.9),(-4.6,-3.2,.9)),((-2.5,-.4,-.7),(-2.7,-3.6,-.9)),((-2.5,-.4,-.7),(-.8,-3.3,-.8)),((2.0,-.3,.2),(1.0,-3.5,.4)),((2.0,-.3,.2),(2.8,-3.8,.0)),((5.3,.7,-.1),(4.6,-3.0,.0)),((5.3,.7,-.1),(6.6,-2.2,-.2))]
seg=tb+rb+ad+[(a,b,.55,.60) for a,b in sac]; duct=U(*[capsule(g,a,b,r0,r1) for a,b,r0,r1 in seg])
# alveoli: dense on ducts and sacs, few on the respiratory bronchioles, none on the terminal bronchiole
B=[]
def around(a,b,r,dens,ra,cap):
    a,b=A(a,float),A(b,float); L=np.linalg.norm(b-a); d=(b-a)/L; u=np.cross(d,[0,0,1]); u/=np.linalg.norm(u); v=np.cross(d,u); n=int(L/.86*dens)+1
    for i in range(n):
        t=(i+.5)/n; m=6
        for j in range(m):
            if dens<.6 and rs.rand()<.45: continue
            q=2*np.pi*(j+.5*(i%2))/m+rs.uniform(-.12,.12); B.append(tuple(a+d*L*t+(u*np.cos(q)+v*np.sin(q))*(r+ra*.62))+(ra*rs.uniform(.92,1.08),))
    if cap:
        for dd in ((0,0,0),(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(.7,.7,0),(-.7,-.7,0)): w=d*(1-.55*bool(np.any(dd)))+(u*dd[0]+v*dd[1])*.85; w/=np.linalg.norm(w); B.append(tuple(b+w*(r+ra*.6))+(ra,))
for a,b,_,_ in rb: around(A(a)*.5+A(b)*.5,b,.62,.5,.50,False)
for a,b,_,_ in ad: around(a,b,.56,1,.60,False)
for a,b in sac: around(a,b,.56,1,.66,True)
K=[]
for b in B:      # keep them from sitting inside one another
    if all(np.linalg.norm(A(b[:3])-A(k[:3]))>.86*(b[3]+k[3])/2*1.28 for k in K) and not any(np.linalg.norm(A(b[:3])-A(s[0])-(A(s[1])-A(s[0]))*np.clip((A(b[:3])-A(s[0]))@(A(s[1])-A(s[0]))/((A(s[1])-A(s[0]))@(A(s[1])-A(s[0]))),0,1))<.62 for s in tb+rb): K.append(b)
alv=np.full(g.n,9.,np.float32)
for b in K: alv=np.minimum(alv,ball(g,b[:3],b[3]))
air=sU(alv,duct,.14); own=np.full(g.n,9.,np.float32); second=np.full(g.n,9.,np.float32)
for b in K: d=ball(g,b[:3],b[3]); second=np.minimum(second,np.maximum(own,d)); own=np.minimum(own,d)
septa=I(np.abs(own-second)-.10,own-.02,-(duct-.10)); airway=np.maximum(air,-septa)      # thin walls between neighbours
bron=y-(4.15); cond=I(U(capsule(g,*tb[0]),*[capsule(g,a,b,r0,r1) for a,b,r0,r1 in rb]),-9)
cut=I(z-.25,-(x-.35)) if 0 else I(-(x-.15),-9); front=I(x>0,1)
keep=np.where(x>-.0,z-.18,-9.); keep=np.maximum(keep,-9.)                     # x > 0: everything in front of z = 0.18 is taken away
out=air-.085; isb=U(capsule(g,(-.4,8.6,0),(0,5.2,0),1.12,1.0),*[capsule(g,a,A(a)*.35+A(b)*.65,.96,.80) for a,b,_,_ in rb])
wall=I(out,-airway,keep,isb*-1); 
bw=I(isb,-airway,y-8.45,keep); epi=I(U(*[capsule(g,a,b,r0+.13,r1+.13) for a,b,r0,r1 in tb+rb]),isb,-airway,y-8.46,keep); bw=I(bw,-epi)
al=I(wall)
net=np.abs(gyroid(g,3.3)+.35*noise(g,1.3,8))-.40; caps=I(out-.075,-(out-.0),net,keep,isb*-1+.05,-9)
half=(x*.6+y*.0-.2*z+.0); capA=caps; 
def along(a,b,off,r): a,b=A(a,float),A(b,float); return [a+off,(a+b)/2+off*1.05,b+off]
spir=[]
for a,b,r0,r1 in tb+[(a,tuple(A(a)*.35+A(b)*.65),r0,r1) for a,b,r0,r1 in rb]:
    a,b=A(a,float),A(b,float); L=np.linalg.norm(b-a); d=(b-a)/L; u=np.cross(d,[0,0,1]);u/=np.linalg.norm(u);v=np.cross(d,u)
    for ph in (0,np.pi):
        for sg in (1,-1):
            t=np.linspace(.04,.96,int(L*9)); w=sg*t*L*2.6+ph; R=1.12 if r0>.7 else .98; R1=1.0 if r0>.7 else .84; p=[a+d*L*k+(u*np.cos(q)+v*np.sin(q))*(R+(R1-R)*k+.03) for k,q in zip(t,w)]; p=[q for q in p if q[1]<8.5]
            run=[]
            for q in p+[A([9,0,9])]:
                if q[0]>0 and q[2]>.18:
                    if len(run)>3: spir.append(tube(run,.085,6,2))
                    run=[]
                else: run.append(q)
musc=join(spir)
o=A([0,0,-1.45]); pa=[tube([(-1.9,8.5,-.6),(-1.75,6.4,-.9),(-1.6,5.3,-1.2),(-3.3,3.9,-1.15),(-5.2,2.4,-.75),(-6.6,1.0,-.35)],[.42,.40,.36,.28,.2,.12],12,8),tube([(-1.65,5.6,-1.15),(0,4.9,-1.9),(1.9,4.4,-1.75),(3.7,3.2,-1.6),(5.6,2.2,-1.35),(6.9,.9,-1.1)],[.34,.32,.28,.24,.18,.1],12,8),tube([(-2.6,4.5,-1.25),(-1.9,2.4,-2.0),(-1.6,.4,-2.2),(-1.8,-1.6,-2.15)],[.24,.2,.16,.09],10,7),tube([(2.6,3.95,-1.75),(2.9,2.0,-1.9),(3.3,.2,-1.8),(3.6,-1.6,-1.7)],[.22,.18,.14,.08],10,7)]
pv=[tube([(8.1,8.5,-1.2),(8.05,5.5,-1.3),(8.1,2.5,-1.3),(8.0,-.6,-1.2),(7.6,-3.6,-.9),(6.0,-5.0,-.5),(3.2,-5.35,-.3)],[.46,.44,.42,.37,.3,.22,.13],12,8),tube([(-8.0,-5.0,.3),(-5.5,-5.15,.5),(-2.8,-5.2,.2),(0,-5.25,-.1),(3.2,-5.35,-.3)],[.12,.16,.2,.2,.14],10,8)]+[tube(p,[.05,.08,.11],7,5) for p in ([(5.6,-4.2,-.3),(5.9,-4.6,-.4),(6.0,-5.0,-.5)],[(3.4,-4.6,.1),(3.5,-5.0,-.2),(3.6,-5.3,-.3)],[(1.4,-4.6,.1),(1.3,-5.0,0),(1.2,-5.3,-.1)],[(-1.0,-4.4,-.3),(-1.2,-4.9,-.1),(-1.3,-5.22,.05)],[(-3.1,-4.7,-.2),(-3.1,-5.0,0),(-3.0,-5.2,.2)],[(-5.0,-4.3,1.0),(-5.2,-4.8,.8),(-5.4,-5.15,.5)],[(-6.9,-3.6,.7),(-7.0,-4.5,.6),(-6.9,-5.08,.4)])]
wavy=.12*np.sin(x*1.1)+.1*np.sin(z*1.7+1); pl=I(np.abs(y+6.2+wavy)-.11,np.abs(x)-8.4,np.abs(z+.2)-3.6); sub=I(np.abs(y+5.88+wavy)-.20,np.abs(x)-8.4,np.abs(z+.2)-3.6)
ly=[tube([(-8.2,-5.72,1.5),(-4,-5.75,1.3),(0,-5.7,1.7),(4,-5.76,1.3),(8.2,-5.7,1.6)],.13,8,8),tube([(-1.15,8.4,1.0),(-1.1,6.8,1.05),(-1.35,5.4,1.2)],[.12,.12,.08],8,7)]
mac=[]
def cell(c,r,seed):
    q=np.random.RandomState(seed); L=[trimesh.creation.icosphere(3,r)]
    for _ in range(9): d=q.normal(size=3); d/=np.linalg.norm(d); L.append(tube([d*r*.7,d*r*1.2,d*r*1.55],[r*.35,r*.2,r*.04],6,3))
    m=join(L); m.apply_translation(c); return m
R_=[b for b in K if b[0]>.8 and abs(b[2]-.1)<.33]; print(len(K),'alveoli',len(R_),'cut')
for i,b in enumerate(R_[::4]): mac.append(cell((b[0]+b[3]*.45,b[1]-b[3]*.55,b[2]-b[3]*.25),.14,i))
t2=[]
for i,b in enumerate(R_):
    for a in (2.2,4.9): m=trimesh.creation.icosphere(2,.09); m.apply_translation((b[0]+b[3]*.93*np.cos(a+i),b[1]+b[3]*.93*np.sin(a+i),.14)); t2.append(m)
pick=max(R_,key=lambda b:b[1]*0-abs(b[0]-4.4)-abs(b[1]+1.6))
parts=[('tb',g.mesh(bw,26000),(-1.02,7.0,.45)),('epi',g.mesh(epi,26000),(.72,6.6,.15)),('rb',g.mesh(I(isb,y-5.1,-9)*0+9.0,10),(0,0,0)) if 0 else ('musc',musc,(-.9,6.1,.8)),('alv',g.mesh(al,230000),(-6.6,-2.9,1.35)),('cap',g.mesh(caps,170000),(-4.4,-4.35,1.35)),('pa',join(pa),(-1.85,7.6,-.4)),('pv',join(pv),(8.05,4.2,-1.0)),('pleura',g.mesh(pl,12000),(-7.4,-6.15,3.1)),('subp',g.mesh(sub,12000),(6.6,-5.75,2.9)),('lymph',join(ly),(4,-5.66,1.35)),('mac',join(mac),mac[1].vertices.mean(0)),('t2',join(t2),t2[5].vertices.mean(0))]
if __name__=='__main__': pack('lung',parts); [print(i,len(m.faces),m.bounds.round(1).tolist()) for i,m,_ in parts]; print(pick)
