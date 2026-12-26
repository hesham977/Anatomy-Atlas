"""Wall of the jejunum. Unit: 1 = 0.2 mm. y points to the lumen; the front face (z = 0) is a cut through all layers."""
from sdf import *
g=Grid((-8.2,-6.4,-7.2),(8.2,6.3,.35),.075); x,y,z=g.x,g.y,g.z; box=I(np.abs(x)-8,-7-z,z); nz=.10*noise(g,.9,2); front=z
# villi: fingers on a hexagonal pattern; the first row is cut open
sx,sz=2.0,1.75; V=[(i*sx+(j%2)*sx/2,-j*sz,3.5+.45*np.sin(i*1.7+j*2.3)) for j in range(0,5) for i in range(-5,6) if abs(i*sx+(j%2)*sx/2)<7.6]
def fingers(e): 
    o=np.full(g.n,9.,np.float32)
    for cx,cz,h in V: 
        lean=.22*np.sin(cx*1.3+cz)*np.clip(y/3.5,0,1)**2; rr=np.sqrt(((x-cx-lean)/1.0)**2+((z-cz)/.86)**2); t=np.clip(y,0,h-.62); o=np.minimum(o,np.sqrt(rr**2+(y-t)**2)-(.70+.05*np.sin(y*3.1+cx)-e))
    return o
base=y-0.0; F0=fingers(0); F1=fingers(.24)
cr=[(cx+sx/2,cz+dz) for cx,cz,_ in V for dz in (0,)]+[(cx,cz-sz/2-.0) for cx,cz,_ in V]
def crypts(r): 
    o=np.full(g.n,9.,np.float32)
    for cx,cz in cr: o=np.minimum(o,np.sqrt((x-cx-.05*np.sin(y*2))**2+(z-cz)**2+(y-np.clip(y,-1.75,1))**2)-r)
    return o
c0,c1=crypts(.16),crypts(.40); surf=sU(F0,base,.35); surf1=sU(F1,base+.24,.35)
muc=I(surf,box,-(y+2.25)); epi=I(U(I(surf,-surf1),I(c1,surf)),-c0,box,-(y+2.25)); lp=I(surf1,-c1,box,-(y+2.22))
gob=[]; rs=np.random.RandomState(3)
L=lambda a,b,f=0: I(y-a-nz,-(y-b-nz),box)
mm=L(-2.22,-2.62); sub=L(-2.62,-4.02); circ=L(-4.02,-5.02); lon=L(-5.14,-5.92); ser=L(-5.92,-6.14); aue=L(-5.02,-5.14)
# muscle bundles: circular fibres run along x, longitudinal ones along z (cut across in front)
circ=I(circ,-(.05-np.abs(((y+4.02)/.33)%1-.5)*.33)); bun=np.sqrt((((x/.62)%1-.5)*.62)**2+((y+5.53)/1.15)**2)-.30; lon=I(lon,bun)
brun=None
sm=lambda f: g.mesh(f,30000)
vfront=[v for v in V if v[1]==0]
lac=[tube([(cx+.22*np.sin(cx*1.3)*np.clip(q/3.5,0,1)**2,q,-.02) for q in (-2.0,-.6,.6,h*.5,h-1.0)],[.12,.13,.14,.15,.17],10,5) for cx,_,h in vfront]; lac+=[tube([(cx,-2.0,-.02),(cx*.98,-2.6,-.05),(cx*.92+.2,-3.25,-.1)],[.12,.13,.15],8,5) for cx,_,_ in vfront]+[tube([(-7.9,-3.30,-.12),(-3,-3.22,-.1),(2,-3.32,-.12),(7.9,-3.25,-.12)],.2,10,10)]
art=[];ven=[];cap=[]
for cx,_,h in vfront:
    ln=lambda q: cx+.22*np.sin(cx*1.3)*np.clip(q/3.5,0,1)**2; art.append(tube([(cx-.36,-3.55,-.06),(cx-.34,-2.6,-.03),(ln(-1)-.31,-1.0,0),(ln(1)-.30,.8,0),(ln(h*.6)-.30,h*.6,0),(ln(h)-.18,h-.75,0)],[.10,.09,.075,.065,.055,.045],8,5)); ven.append(tube([(cx+.38,-3.75,-.06),(cx+.36,-2.6,-.03),(ln(-1)+.33,-1.0,0),(ln(1)+.31,.8,0),(ln(h*.6)+.30,h*.6,0),(ln(h)+.18,h-.75,0)],[.12,.11,.09,.075,.065,.05],8,5))
    for q in np.linspace(.4,h-.72,7): cap.append(tube([(ln(q)-.29,q,.0),(ln(q)-.12,q+.10,.05),(ln(q)+.12,q+.03,.05),(ln(q)+.30,q+.12,0)],.032,6,4))
    cap.append(tube([(ln(h)-.18,h-.76,0),(ln(h),h-.52,.0),(ln(h)+.18,h-.76,0)],.036,6,5))
art+=[tube([(-7.9,-3.52,-.12),(-2,-3.58,-.1),(3,-3.5,-.12),(7.9,-3.56,-.12)],.17,10,10),tube([(-5.2,-6.25,-1.4),(-5.1,-5.4,-.4),(-4.9,-4.4,-.12),(-4.6,-3.55,-.1)],[.24,.22,.2,.17],10,8)]
ven+=[tube([(-7.9,-3.80,-.12),(-1,-3.76,-.1),(4,-3.82,-.12),(7.9,-3.78,-.12)],.21,10,10),tube([(5.4,-6.25,-1.4),(5.3,-5.4,-.4),(5.1,-4.5,-.12),(4.9,-3.8,-.1)],[.3,.28,.25,.21],10,8)]
def gang(c,r):
    m=join([trimesh.creation.icosphere(2,r*.5).apply_translation(np.array([dx,dy,dz])*r) for dx,dy,dz in ((-.75,0,.0),(0,.18,.1),(.75,-.05,0),(.35,-.3,.15),(-.35,-.25,.1))]); m.apply_translation(c); return m
mei=join([gang((cx,-3.05+.1*np.sin(cx),.02),.27) for cx in (-6.4,-2.1,2.2,6.3)]+[tube([(-7.9,-3.0,-.03),(-6.4,-3.05,0),(-2.1,-3.05,0),(2.2,-3.0,0),(6.3,-3.05,0),(7.9,-3.0,-.03)],.045,6,8)])
au=join([gang((cx,-5.08,.03),.33) for cx in (-7.0,-2.7,1.2,6.6)]+[tube([(-7.9,-5.08,0),(-2.7,-5.09,.02),(1.2,-5.07,.02),(7.9,-5.08,0)],.055,6,10)]+[tube([(cx,-5.08,0),(cx+.1,-5.08,-3.4),(cx,-5.08,-6.9)],.055,6,5) for cx in (-7.0,-2.7,1.2,6.6)])
for cx,_,h in vfront:
    ln=lambda q: cx+.22*np.sin(cx*1.3)*np.clip(q/3.5,0,1)**2
    for q in rs.uniform(-.0,h-.8,6): s=rs.choice([-1,1]); m=trimesh.creation.icosphere(2,.085); m.apply_scale([1.25,.95,1]); m.apply_translation((ln(q)+s*(.60),q,.01)); gob.append(m)
pan=[]
for cx,cz in cr:
    if cz==0 and abs(cx)<7.8:
        for a in (-2.35,-1.57,-.8): m=trimesh.creation.icosphere(2,.085); m.apply_translation((cx+.29*np.cos(a),-1.75+.29*np.sin(a),.01)); pan.append(m)
nod_c=(3.0,-3.0,-.6)
E1=[v for v in vfront]; 
parts=[('epi',g.mesh(epi,120000),(vfront[1][0]-.62,2.2,0)),('lp',g.mesh(lp,50000),(vfront[6][0]+.45,1.7,0)),('crypt',g.mesh(I(c1,-c0,box,-(y+2.25),y+.35),30000),(vfront[4][0]+sx/2+.3,-1.2,0)),('goblet',join(gob),gob[2].vertices.mean(0)),('paneth',join(pan),pan[7].vertices.mean(0)),('lacteal',join(lac),(vfront[4][0]+.1,1.4,.1)),('art',join(art),(-7.5,-3.52,.05)),('vein',join(ven),(7.5,-3.78,.1)),('cap',join(cap),cap[20].vertices.mean(0)),('mm',sm(mm),(-7.2,-2.42,0)),('sub',sm(sub),(.2,-3.42,0)),('meiss',mei,(2.2,-3.0,.15)),('circ',g.mesh(circ,40000),(6.9,-4.5,0)),('auer',au,(1.2,-5.08,.2)),('long',g.mesh(lon,50000),(-5.6,-5.55,0)),('sero',sm(ser),(3.4,-6.04,0))]
epi_no=I(U(I(surf,-surf1)),-c1,box); parts[0]=('epi',g.mesh(epi_no,130000),(vfront[1][0]-.62,2.2,0))
if __name__=='__main__': pack('gut',parts); [print(i,len(m.faces),m.bounds.round(1).tolist()) for i,m,_ in parts]
