"""Fundus (lateral end) of the right internal acoustic meatus, looked at from the medial side: x backwards, y up, z medially (to the reader). About 4 units = 1 mm."""
from sdf import *
A=np.array; g=Grid((-14,-12.5,-9),(14,12.5,9.2),.13); x,y,z=g.x,g.y,g.z
r=(np.sqrt((x/9.6)**2+(y/8.1)**2)-1)*8.1; floor=z+.35-.012*(x*x+y*y)*.5                         # shallow dish
cav=sI(r-.10*np.clip(z,0,9),-floor,1.0); rim=I(np.sqrt((x/1.12)**2+y*y)-11.4+.5*noise(g,.35,3),z-7.4-.35*noise(g,.5,8),-8.2-z)
bone=sI(rim,-cav,.35)
tc=U(*[capsule(g,(-9.8,.25,.2),(9.8,.55,.2),.62)]); tc=np.maximum(tc,-(z+1.2)); tcr=sU(np.abs(y-(.35+.015*x))-.42,z-2.3+.05*np.abs(x),.5) if 0 else np.maximum(np.abs(y-(.35+.015*x))-.46-.12*np.clip(1.6-z,0,3),z-2.5)
tcr=I(tcr,r-.6,-(z+2)); vcr=I(np.maximum(np.abs(x+.35+.02*y)-.40-.12*np.clip(1.3-z,0,3),z-1.9),-(y-.2),r-.6,-(z+2))
bone=sU(bone,tcr,.35); bone=sU(bone,vcr,.35)
FC,SV,CO,IV,FS=(-4.3,3.75),(4.1,3.7),(-3.9,-3.55),(3.0,-3.2),(6.9,-4.0)
def hole(c,rad,d=(0,0),L=-7.5): return capsule(g,(c[0],c[1],1.2),(c[0]+d[0],c[1]+d[1],L),rad)
H=[hole(FC,1.75,(-1.2,.9),-9.5),hole(FS,.62,(1.6,-.6))]
dish=lambda c,a,b,e: (np.sqrt(((x-c[0])/a)**2+((y-c[1])/b)**2+((z+.1)/e)**2)-1)*min(a,b,e)
bone=sI(bone,-dish(SV,2.7,2.2,1.2),.4); bone=sI(bone,-dish(CO,3.3,2.7,1.5),.4); bone=sI(bone,-dish(IV,1.9,1.8,.95),.35)
for i in range(9): H.append(hole((SV[0]+1.35*np.cos(i*.785)*(i<8),SV[1]+1.05*np.sin(i*.785)*(i<8)),.27))
for i in range(6): H.append(hole((IV[0]+.95*np.cos(i*1.257)*(i<5),IV[1]+.9*np.sin(i*1.257)*(i<5)),.25))
H.append(hole(CO,.42))                                                                            # central canal of the modiolus, then the spiral of fine holes
for i in range(26): t=1.1+i*.36; q=.75+.155*t; H.append(hole((CO[0]+q*np.cos(t)*1.12,CO[1]+q*np.sin(t)*.92),.17))
bone=I(bone,-U(*H)); m=g.mesh(bone,230000,.5); c=m.triangles_center
def near(q,a,b): return np.sqrt(((c[:,0]-q[0])/a)**2+((c[:,1]-q[1])/b)**2)
deep=(c[:,2]<1.0)&(c[:,2]>-2.2); k=np.zeros(len(c),int); up=c[:,1]>.35+.015*c[:,0]
k[deep&up&(near(FC,3.0,2.6)<1)&(c[:,0]<-.4)]=1; k[deep&up&(near(SV,3.4,2.7)<1)&(c[:,0]>-.3)]=2; k[deep&~up&(near(CO,3.6,3.0)<1)]=3; k[deep&~up&(near(IV,2.3,2.2)<1)]=4; k[(c[:,2]<1)&(near(FS,1.25,1.2)<1)]=5
k[(np.abs(c[:,1]-(.35+.015*c[:,0]))<.95)&(c[:,2]>.25)&(c[:,2]<2.8)&(np.abs(c[:,0])<9.3)&(np.abs(c[:,1]-.4)<1)]=6; k[(np.abs(c[:,0]+.35)<.8)&(c[:,1]>.9)&(c[:,2]>.25)&(c[:,2]<2.2)&(c[:,1]<7.6)]=7
sub=lambda i:m.submesh([np.where(k==i)[0]],append=True)
nv=lambda q,r0,e,d: tube([(e[0],e[1],11.5),((q[0]*2+e[0])/3,(q[1]*2+e[1])/3,6.5),(q[0],q[1],3.0),(q[0],q[1],.6),(q[0]+d[0]*.5,q[1]+d[1]*.5,-3)],r0,22,14)
fan=lambda q,L,r0: join([tube([(q[0]*1.0+(p[0]-q[0])*.2,q[1]+(p[1]-q[1])*.2,3.4),(p[0],p[1],1.0),(p[0],p[1],-2.5)],[r0*2.0,r0,r0*.9],10,7) for p in L])
sv=[(SV[0]+1.35*np.cos(i*.785)*(i<8),SV[1]+1.05*np.sin(i*.785)*(i<8)) for i in range(9)]; iv=[(IV[0]+.95*np.cos(i*1.257)*(i<5),IV[1]+.9*np.sin(i*1.257)*(i<5)) for i in range(6)]
co=[(CO[0]+(.75+.155*(1.1+i*.72))*np.cos(1.1+i*.72)*1.12,CO[1]+(.75+.155*(1.1+i*.72))*np.sin(1.1+i*.72)*.92) for i in range(13)]
st=lambda q,e,r0: tube([(e[0],e[1],11.5),((q[0]*2+e[0])/3,(q[1]*2+e[1])/3,6.8),(q[0],q[1],3.0)],r0,16,14)
parts=[('bone',sub(0),(10.5,6.4,7)),('fac',sub(1),(-5.9,5.1,.3)),('sva',sub(2),(4.1,3.7,-.9)),('coa',sub(3),(-3.0,-4.9,-.9)),('iva',sub(4),(3.0,-3.2,-.7)),('fs',sub(5),(6.9,-4.0,.0)),('tc',sub(6),(6.2,.45,2.4)),('vc',sub(7),(-.35,4.6,1.8)),
 ('n7',nv(FC,1.35,(-3.2,3.0),(-1.2,.9)),(-3.4,3.2,9)),('nsv',join([st(SV,(3.0,2.6),[1.7,1.65,1.35]),fan(SV,sv,.2)]),(3.2,2.8,9)),('nco',join([st(CO,(-3.0,-2.9),[2.0,1.95,1.6]),fan(CO,co,.14)]),(-3.2,-3.0,9)),('niv',join([st(IV,(2.9,-2.6),[1.35,1.3,1.0]),fan(IV,iv,.18)]),(2.9,-2.7,9)),('nsi',tube([(3.6,-3.0,7.5),(5.4,-3.7,4.6),(6.9,-4.0,2.2),(6.9,-4.0,.6),(7.7,-4.3,-3)],[.42,.42,.4,.38,.38],20,9),(5.6,-3.75,4.4))]
if __name__=='__main__': pack('iamf',parts); [print(i,len(m_.faces),m_.bounds.round(1).tolist()) for i,m_,_ in parts]
