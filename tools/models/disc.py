"""Two lumbar vertebrae with their disc, cut in the midline. x: the right half of the body is kept (x < 0), y up, z forwards. Unit: 1 = 5 mm. Look from +x at the cut."""
from sdf import *
A=np.array; g=Grid((-7.6,-7.4,-9.4),(.12,7.4,6.2),.075); x,y,z=g.x,g.y,g.z; cut=x; nb=noise(g,1.2,3)
el=lambda cx,cy,cz,a,b,c:(np.sqrt(((x-cx)/a)**2+((y-cy)/b)**2+((z-cz)/c)**2)-1)*min(a,b,c)
sm=lambda L,k: __import__('functools').reduce(lambda a,b:sU(a,b,k),L)
plan=lambda k=1.: (((np.abs(x)/(4.7*k))**2.3+(np.abs(z-2.35)/(3.35*k))**2.3)**(1/2.3)-1)*3.3; kid=lambda f: sI(f,-(np.sqrt((x/1.9)**2+((z+2.6)/1.9)**2)-1)*1.9,.4)
Y0=[3.55,-3.55]; cort=[];sp=[];ep=[];arc=[]
for c in Y0:
    q=np.clip(np.abs(y-c)/2.55,0,1.3); b=kid(plan(1.)+.42*(1-q**2)); body=sI(b,np.abs(y-c)-2.55,.35)
    ped=capsule(g,(-2.75,c+1.0,-.4),(-2.95,c+.75,-3.0),.92,.85); lam=sm([capsule(g,(-2.7,c+.4,-3.3),(-1.2,c-.5,-4.6),.62,.55),capsule(g,(-1.2,c-.5,-4.6),(0,c-.75,-5.1),.6,.6),capsule(g,(-2.4,c-.3,-3.6),(-.7,c-1.3,-4.75),.5,.5)],.35); spn=I(sU(np.sqrt((x/ (.42))**2+0*y)*.42-.42,np.abs(x)-.42,.1),(np.sqrt(((y-c+1.05)/1.35)**2+((z+6.9)/2.35)**2)-1)*1.35); spn=sU(spn,capsule(g,(0,c-1.1,-5),(0,c-1.1,-8.4),.42,.62),.3)
    tr=capsule(g,(-3.1,c+.7,-2.9),(-7.0,c+.85,-3.7),.62,.45); sup=capsule(g,(-3.35,c+1.2,-3.3),(-3.35,c+2.75,-3.45),.78,.62); inf=capsule(g,(-2.35,c-.9,-4.35),(-2.45,c-3.05,-4.25),.62,.66)
    v=sm([body,ped,lam,tr,sup,inf],.4); v=sU(v,spn,.35); v=I(v,-(np.sqrt((x/2.15)**2+((z+2.75)/1.55)**2)-1)*1.55-0*y); v=np.maximum(v,np.where(z>-3.9,-9.,-9.)); cort.append(I(v,cut)); sp.append(v)
    ep.append(I(kid(plan(.90)),np.abs(np.abs(y-c)-2.66)-.13,cut))
gy=np.abs(gyroid(g,2.9)+.5*nb)-.42; V=U(*sp); jt=np.minimum(0,0); shell=I(V,-(V+.24),cut); spong=I(V+.24,-(V+3.2)*0-9.,gy,cut+.03); marrow=None
# joint gap between the articular processes
gapf=np.sqrt((x+2.9)**2+(y+.15)**2+(z+3.85)**2)
r=kid(plan(1.03)); lay=((r+3.1)/3.1); bulge=.12; dsc=I(r-.10*np.cos(np.clip(y,-1,1)*1.5),np.abs(y)-.90+.0*z,cut); nuc=I((np.sqrt((x/2.35)**2+((z-1.75)/1.45)**2+(y/.80)**2)-1)*.8,cut); anr=I(dsc,-(nuc-.03),-I(np.abs(((r*2.05+.35*y*y)%1)-.5)-.10,cut-.0-(-.10) if 0 else -(x+.09)))
all_=I(np.abs(kid(plan(1.0)+.0)-.22+.30*(1-np.clip(np.abs(np.abs(y)-3.55)/2.55,0,1)**2)*1)-.13,-(z-3.6),np.abs(x)-2.1,np.abs(y)-6.6,cut); post_=I(np.abs(z+.62+.10*np.cos(np.clip(np.abs(y)-1,0,2)))-.09,np.abs(x)-(.55+.75*np.exp(-(y/.9)**2)),np.abs(y)-6.9,cut)
fl=I(np.abs(z+4.45+.12*(y+.2)+.26*np.abs(x)*-1.0)-.22,np.abs(y+.25)-1.95,-x-1.75,cut,-(V-.02)); isp=I(np.abs(x)-.14,(np.sqrt(((y+.95)/2.1)**2+((z+6.7)/1.95)**2)-1)*1.9,-(V-.02),cut); ssp=I(np.sqrt((x/.32)**2+((z+8.95-.22*np.cos(y*.9))/.24)**2)*.24-.24,np.abs(y)-6.3,cut,-(V-.0))
dural=np.sqrt((x/1.55)**2+((z+2.55)/1.12)**2)-1; dur=I(np.abs(dural*1.12)-.06,np.abs(y)-7.1,cut); fat=I((np.sqrt((x/2.05)**2+((z+2.75)/1.5)**2)-1)*1.5,-(dural*1.12-.09),np.abs(y)-6.7,cut+.05,-(V-.03),-(post_-.02),-(fl-.03))
rs=np.random.RandomState(4); cauda=[]
for i in range(26):
    a=rs.uniform(pi_:=np.pi/2,3*np.pi/2); q=np.sqrt(rs.rand()); X=1.3*q*np.cos(a)-.06; Z=-2.55+.88*q*np.sin(a); cauda.append(tube([(X+rs.uniform(-.05,.05)*k%1*0,yy,Z+.05*np.sin(yy+i)) for k,yy in enumerate((-7.1,-3,1,4,7.1))],.10,7,5))
cauda=[c for c in cauda if c.bounds[1][0]<=.12]
def root(c): return [tube([(-1.35,c+2.6,-2.35),(-2.2,c+1.3-1.0,-2.2),(-2.9,c-.75,-1.95),(-3.7,c-1.3,-1.6)],[.17,.2,.3,.3],10,7)]
gan=[];spv=[]
for c in (0.95+0,): pass
for c,yy in ((3.55,1.35),(-3.55,-5.75)):
    spv.append(tube([(-1.4,yy+1.9,-2.3),(-2.3,yy+.95,-1.95),(-3.1,yy+.1,-1.75),(-4.4,yy-.8,-1.1),(-6.2,yy-2.0,-.2) if yy>0 else (-5.2,yy-1.3,-.7)],[.26,.28,.42,.4,.38],12,8)); m=trimesh.creation.icosphere(3,1.); m.apply_scale([.72,.48,.45]); m.apply_translation((-2.95,yy+.12,-2.0)); gan.append(m)
cap=I((np.sqrt(((x+2.9)/1.25)**2+((y-.05)/1.5)**2+((z+3.85)/1.15)**2)-1)*1.15,-(V-.02),cut)
D=lambda f,n: g.mesh(f,n)
parts=[('cort',D(shell,90000),(.0,-2.3,5.3)),('spong',D(spong,110000),(0,4.2,2.6)),('endp',D(U(*ep),20000),(0,1.0,4.4)),('anul',D(anr,70000),(0,-.1,4.6)),('nuc',D(nuc,14000),(0,.1,1.8)),('all',D(all_,20000),(0,4.4,5.55)),('pll',D(post_,14000),(0,-4.2,-.62)),('flav',D(fl,14000),(0,-.5,-4.5)),('isp',D(isp,14000),(0,-1.3,-6.6)),('ssp',D(ssp,12000),(0,.6,-8.75)),('dura',D(dur,20000),(0,5.2,-1.45)),('fat',D(fat,20000),(0,-2.6,-4.0)),('cauda',join(cauda),(-.05,3.4,-2.5)),('gan',join(gan),(-2.95,1.45,-1.6)),('spn',join(spv),(-4.4,.55,-.8)),('fac',D(cap,14000),(-3.9,.2,-3.6))]
print('empty:',[i for i,m,_ in parts if m is None])
if __name__=='__main__': pack('disc',parts); [print(i,len(m.faces),m.bounds.round(1).tolist()) for i,m,_ in parts]
