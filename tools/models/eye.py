"""Right eyeball, upper half taken away, seen from above. Unit: 1 = 1 mm. -x to the front (cornea), y to the temporal side, z up towards the viewer; the cut is z = 0."""
from sdf import *
A=np.array
g=Grid((-14.6,-13.6,-13.3),(13.4,13.6,.14),.115); x,y,z=g.x,g.y,g.z; cut=z; rr=np.sqrt(y*y+z*z); R=np.sqrt(x*x+y*y+z*z); th=np.arctan2(rr,-x)      # th: angle from the front pole
RC=7.85; cx=-5.55; cor=np.sqrt((x-cx)**2+rr*rr)                       # sphere of the cornea
globe=sU(R-12.0,cor-RC,.6)                                              # outer surface
limb=np.radians(29.5); ck=x+10.35                                          # plane of the limbus: x = -10.35
scl_t=1.0-.42*np.exp(-((th-1.45)/.42)**2)+.12*np.clip(th-2.2,0,1); inner=sU(R-12+scl_t,cor-(RC-.72),.6)
# optic nerve leaves 3.6 mm to the nasal side (-y) of the hind pole
nx,ny=11.3,-3.7; dr=A([.93,-.37]); s_=(x-nx)*dr[0]+(y-ny)*dr[1]; q_=np.sqrt((-(x-nx)*dr[1]+(y-ny)*dr[0])**2+z*z)
canal=I(q_-(.88+.55*np.clip(s_/1.2,0,1)),-s_-3)
corn=I(globe,-inner,ck,cut); scl=I(globe,-inner,-ck,-canal,cut)
cho=I(R-(12-scl_t),-(R-(12-scl_t-.38)),-(x+7.2),-canal,cut); thr=.34+.10*np.exp(-((th-np.pi)/.5)**2); ya=y-.6; fov=.24*np.exp(-(np.sqrt(ya**2+z**2)/.62)**2)
ri=12-scl_t-.38; ret=I(R-ri,-(R-(ri-thr+fov*(x>0))),-(x+6.6),-I(q_-.95,-s_-3),cut); mac=I(R-ri+.02,-(R-(ri-thr+fov-.04)),np.sqrt(ya**2+z**2)-1.5,-x,cut)
disc=I(R-(ri+.35),-(R-(ri-thr-.12+.34*np.exp(-(q_/.42)**2))),q_-.92,-x,cut)
# nerve with its sheath
pia=q_-1.42; nerve=I(pia,-s_-3,-(R-(ri+.35)),s_-7.6,cut+0); dura=I(q_-2.25,-s_-2,-(q_-1.78),-(R-11.9),s_-7.6,cut); 
# lens, zonule, iris, ciliary body
lx=-6.05; ls=np.where(x<lx,(np.sqrt(((x-lx)/1.62)**2+(rr/4.6)**2)-1)*1.62,(np.sqrt(((x-lx)/2.35)**2+(rr/4.6)**2)-1)*2.0); lcap=I(ls,-(ls+.16),cut); lcor=I(ls+.16,-(ls+.85),cut+.01); lnuc=I(ls+.85,cut+.02)
ir=np.abs(x+8.02+.085*(rr-1.7)-.10*np.cos(rr*2.1))-(.22+.11*np.sin(np.clip((rr-1.7)/4.3,0,1)*np.pi)); phi=np.arctan2(z,y); ir=I(ir-.05*np.cos(phi*60)*(rr>2.4),1.75-rr,rr-5.75,cut)
cb=I(R-(12-scl_t-.02),-(x+9.45),x+5.9,cut); prof=np.clip((x+9.45)/3.5,0,1); thick=1.65*np.clip(np.sin(np.clip(prof*1.02,0,1)**.62*np.pi),0,1)**.9*(1-.25*prof)+.28; cb0=I(cb,-(R-(12-scl_t-thick)),5.55-rr); proc=I(cb,-(R-(12-scl_t-thick-.75*np.clip(np.cos(phi*36),0,1)**.8*np.exp(-((x+8.05)/.85)**2))),4.95-rr)
cmus=I(cb,-(R-(12-scl_t-thick*.58)),-(x+9.2)); cproc=I(U(cb0,proc),-(R-(12-scl_t-thick*.58)-.02))
trab=I(np.sqrt((x+9.72)**2+(rr-5.55)**2)-.34,cut,globe+.75); schl=[ (np.array(p)) for p in ()]
aq=I(inner+.10,x+8.35-.0*rr,cut+.10,-(ir-.08),x+9.95-0*x if 0 else x+8.3,-9.+0*x); post=I(inner+.1,-(ir-.05),-(x+8.0),-(ls-.05),x+6.6,5.4-0*rr if 0 else rr-5.2,-(U(cb0,proc)-.05),cut+.10,1.9-rr)
vit=I(R-(ri-thr-.10),-(ls-.10),-(x+6.4+.22*(rr-4)*(rr>4)),-(U(cb0,proc)-.12),cut+.16); vit=I(vit,-(disc-.05))
conj=I(globe-.24,-(globe),-(x+10.25),x+6.6,cut); conj=I(conj,-I(globe-.16,-(x+10.25),x+9.7))
D=lambda f,n=30000: g.mesh(f,n)
zon=[]
for ph in np.linspace(np.pi+.06,2*np.pi-.06,46):
    c,s=np.cos(ph),np.sin(ph)
    for x0,xl,r0 in ((-8.0,lx-.62,5.55),(-7.5,lx+.35,5.75)): zon.append(tube([(x0,c*r0,s*r0),(xl,c*4.32,s*4.32)],.045,5,1))
sch=join([tube([(-9.78,c*5.98,s*5.98) for c,s in ((np.cos(p),np.sin(p)) for p in np.linspace(np.pi+.015,2*np.pi-.015,40))],.17,8,2)])
def wall(a,off=.03): r=ri-.34-off; return (r*np.cos(a),r*np.sin(a))
def arc(a0,a1,zz0,zz1,r0,r1,n=12):
    P=[]
    for k in np.linspace(0,1,n): a=a0+(a1-a0)*k; zz=zz0+(zz1-zz0)*k; r=np.sqrt(max(.1,(12-(1.0-.42*np.exp(-((np.pi-abs(a)-1.45)/.42)**2))-.38-.36)**2-zz*zz)); P.append((r*np.cos(a),r*np.sin(a),zz))
    return tube(P,np.linspace(r0,r1,n),8,4)
a0=np.arctan2(-3.55,10.4); art=[arc(a0,a0-1.55,-.25,-2.6,.13,.05),arc(a0,a0+.75,-.35,-3.6,.13,.09,8),arc(a0+.72,a0+1.75,-3.55,-2.4,.09,.04),arc(a0,a0-1.1,-.4,-6.5,.12,.04),arc(a0+.1,a0+.9,-.7,-7.2,.10,.04)]
ven=[arc(a0,a0-1.6,-.55,-3.4,.17,.06),arc(a0,a0+.72,-.75,-4.4,.17,.11,8),arc(a0+.7,a0+1.8,-4.35,-3.3,.11,.05),arc(a0,a0-1.05,-.8,-7.4,.15,.05),arc(a0+.1,a0+.85,-1.1,-8.1,.13,.05)]
P0=A([nx-.9*dr[0],ny-.9*dr[1],0]); nz=A([-dr[1],dr[0],0]); al=lambda s,o,zz:tuple(P0+A([dr[0],dr[1],0])*s+nz*o+A([0,0,zz])); art.append(tube([al(9,-.9,.32),al(7.6,-.35,.08),al(6.6,-.17,.02),al(3,-.17,.02),al(.7,-.15,-.02),al(-.15,-.1,-.2)],[.17,.16,.15,.14,.14,.13],9,6)); ven.append(tube([al(9,.95,.32),al(7.6,.4,.08),al(6.6,.20,.02),al(3,.20,.02),al(.7,.17,-.05),al(-.15,.1,-.4)],[.2,.19,.18,.17,.17,.16],9,6))
def rec(sg):
    L=[]; 
    for k,(a,w) in enumerate(((2.45,.24),(2.1,.42),(1.75,.62),(1.35,.95),(1.0,1.15),(.72,1.1))): r=12.0+.28+(.55 if k>1 else .1)+(.25*(k-2) if k>2 else 0); L.append((r*np.cos(a),sg*r*np.sin(a),-1.0,w))
    m=tube([l[:3] for l in L]+[(12.8,sg*8.6,-1.0)],[.25,.36,.55,.95,1.05,1.0,.9],14,8); return m
nv=nerve
parts=[('cornea',D(corn),(-13.2,1.2,0)),('sclera',D(scl,40000),(11.5*np.cos(.75),11.5*np.sin(.75),0)),('choroid',D(cho,40000),(10.85*np.cos(1.25),10.85*np.sin(1.25),0)),('retina',D(ret,40000),(10.55*np.cos(-1.3),10.55*np.sin(-1.3),0)),('macula',D(mac,8000),(10.33,.95,0)),('disc',D(disc,8000),(10.25,-3.35,0)),('conj',D(conj,20000),(-9.4,7.75,0)),
 ('iris',D(ir,30000),(-8.2,3.9,0)),('cmus',D(cmus,24000),(-8.15,7.6,0)),('cproc',D(cproc,60000),(-7.7,-6.05,0)),('zon',join(zon),(-7.1,5.0,-.35)),('lcap',D(lcap,20000),(lx+2.27*.86,-2.2,0)),('lcor',D(lcor,20000),(lx-.1,3.55,0)),('lnuc',D(lnuc,16000),(lx+.1,.4,0)),('trab',D(trab,9000),(-9.72,-5.55,0)),('schl',sch,(-9.78,-5.98,-.05)),
 ('aq',D(aq,16000),(-10.6,-1.4,-.1)),('pch',D(post,12000),(-7.55,-3.6,-.1)),('vit',D(vit,40000),(2.4,3.0,-.16)),('nerve',D(nerve,16000),al(5.2,.85,.0)),('dura',D(dura,16000),al(5.8,-2.0,0)),('cra',join(art),al(4.2,-.17,.14)),('crv',join(ven),al(3.0,.2,.17)),('lr',rec(1),(3.2,13.1,-.2)),('mr',rec(-1),(3.2,-13.1,-.2))]
print('empty:',[i for i,m,_ in parts if m is None])
if __name__=='__main__': pack('eye',parts); [print(i,len(m.faces),m.bounds.round(1).tolist()) for i,m,_ in parts]
