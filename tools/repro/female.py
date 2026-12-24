from sdf import *
import male as M_
OUT=[]; X=[1,0,0]; x0=-12.5
def add(id,n,g,col): v,f=g; OUT.append((id,n,np.asarray(v,float),np.asarray(f),col))
neg=lambda h:S(lambda p:-h(p),h.lo,h.hi)
Mt=np.array([-1.,1,1])
C=dict(per='#e8c9bd',myo='#c9656a',endo='#a92f45',basal='#cf5a66',cer='#d98a8c',muc='#e8a0a0',vag='#dd8f94',tube='#e59a94',ov='#f0ddcf',lig='#e6cfae',art='#d8382f',vei='#3f67c8',mem='#efd9cf',sk='#e3b79c',skd='#d39a86',mus='#b2473f',bone='#e3d3ab',erec='#b0506e',ur='#f2c14e',bl='#e6b08e',fat='#f1dc9a')
# ---------------------------------------------------------------- uterus in its own axes: u side, t long axis from the external os, n front
from scipy.interpolate import PchipInterpolator as PC
Wt=PC([-3,-1.5,0,6,16,26,31,40,50,58],[4,8,10.2,11.6,11.2,10.8,11.8,16.5,22.4,25.5]); Ht=PC([-3,-1.5,0,6,16,26,31,40,50,58],[4,7.6,9.6,10.6,9.8,9.4,10.2,13,15.8,16.6])
def cap(t,f,t0,h): return np.where(t>t0,f(t0)*np.sqrt(np.clip(1-((t-t0)/h)**2,.0004,1)),f(np.clip(t,-3,t0)))
def prof(W,H,lo,hi,k=.85): 
    def f(p):
        w=np.maximum(W(p[:,1]),.05);h=np.maximum(H(p[:,1]),.05); q=np.sqrt((p[:,0]/w)**2+(p[:,2]/h)**2); g=np.sqrt((p[:,0]/w**2)**2+(p[:,2]/h**2)**2); d=np.where(q<1e-3,-np.minimum(w,h),q*(q-1)/np.maximum(g,1e-5)); return np.maximum(d*k,np.maximum(lo[1]-p[:,1],p[:,1]-hi[1]))
    return S(f,lo,hi)
UTE=prof(lambda t:cap(t,Wt,58,17),lambda t:cap(t,Ht,58,17),(-27,-3,-18),(27,75,18))
Wc=PC([-3,0,2,12,22,26,30,40,52,60,62.5,64],[1.3,1.3,1.8,3.4,2,1.1,1.6,4.2,9.5,15.5,16.5,16.8]); Hc=PC([-3,0,2,12,22,26,30,40,60,64],[1.1,1.1,1.3,1.9,1.2,.8,.8,.95,1.0,.7]); cc=lambda f:lambda t:f(np.clip(t,-3,64))
CAV=prof(cc(Wc),cc(Hc),(-17,-4,-3),(17,63.2,3))
T=lambda a,b:S(lambda p:np.maximum(a-p[:,1],p[:,1]-b),[-999]*3,[999]*3)
def uterus(pre,cut,put,extra,q=1.0,x=None):
    o=lambda id,n,s,c,h=.45,fc=6000:add(pre+id,n,put(solid(s&cut if cut else s,h*q,fc)),c)
    ex=extra; U=UTE-ex; c=CAV; f1=c.grow(2.2);f2=c.grow(3.3); per=UTE.shell(.7)&T(22,99)
    o('cav0','Endometrium: functional layer',(f1-c)&T(26,99)&UTE,C['endo'],.35); o('cav1','Endometrium: basal layer',(f2-f1)&T(26,99)&UTE,C['basal'],.35)
    o('per','Perimetrium (serosa)',per-ex,C['per'],.35,8000); m=U-f2-per; o('myo','Myometrium',m&T(32,99),C['myo'],.5,8000); o('ist','Isthmus of uterus (lower uterine segment)',m&T(25,32),'#b9666e')
    cm=c.grow(1.3); o('cmu','Mucosa of cervical canal (endocervix)',(cm-c)&T(-3,26)&UTE,C['muc'],.3,4000); cv=UTE-cm-per; o('csu','Cervix: supravaginal part',cv&T(9,25),C['cer']); o('cva','Cervix: vaginal part (ectocervix)',cv&T(-3,9),'#efb3ae')
# ---------------------------------------------------------------- opened uterus, upright, seen from behind
OP=np.array([x0,790.,-55]); 
def put_op(g): v,f=g; return v+OP,f
KEEP=half((0,0,-1),0)     # the front half stays
def mirr(g): v,f=g; return v*Mt,f[:,::-1]
TBP=[(17,60.5,0),(25,62.5,0),(36,63.5,0),(48,68,0),(60,73,0),(71,72.5,0),(78.5,65,0),(79.5,55,-1),(75.5,46.5,-2.5)]; TR=[2.6,2.7,2.4,2.9,4.2,5,5.2,5.2,7.2]; TL=[.45,.45,.5,.9,2.2,3.1,3.4,3.6,6.4]
TUBE=tube(TBP,TR,n=170); TLUM=tube(TBP+[(73.5,42.5,-3.5)],TL+[7],n=190); tC=curve(TBP,170)
def tseg(k0,k1):
    Tn=np.gradient(tC,axis=0);Tn/=np.linalg.norm(Tn,axis=1)[:,None]; r=tube(tC[max(0,k0-2):k1+2:2],9,n=60)
    if k0>2: r=r&half(-Tn[k0],-(tC[k0]@Tn[k0]))
    if k1<167: r=r&half(Tn[k1],tC[k1]@Tn[k1])
    return r
kx=lambda u:int(np.abs(tC[:120,0]-u).argmin()); SEGS=[('tin','uterine tube: intramural (uterine) part',0,kx(24.5),'#c9766f'),('tis','uterine tube: isthmus',kx(24.5),kx(43),'#e59a94'),('tam','uterine tube: ampulla',kx(43),137,'#dd8078'),('tif','uterine tube: infundibulum',137,169,'#cf6660')]
rng=np.random.default_rng(4)
def fimb(c,d,r0,n=15,L=11,side=None):  # finger-like processes round the mouth of the tube
    d=np.array(d,float)/np.linalg.norm(d); u=np.cross(d,[0,0,1.]);u/=np.linalg.norm(u);w=np.cross(d,u); G=[]
    for i in range(n):
        for lay,(ll,rr) in enumerate(((1,1),(.72,.72))):
            a=2*np.pi*(i+.5*lay)/n; e=np.cos(a)*u+np.sin(a)*w; l=L*ll*(1+.25*np.sin(i*2.1)); p=[np.array(c)-d*1.5+e*r0*rr*.96,np.array(c)+d*l*.35+e*r0*rr*1.12,np.array(c)+d*l*.75+e*r0*rr*(1.18+.15*np.sin(i*1.7)),np.array(c)+d*l+e*r0*rr*(.95+.2*np.cos(i*2.9))]; G.append(pipe(p,[1.05,1.1,.75,.25],14,8))
    return join(G)
OVc=np.array([56,45.5,-7.]); OVR=np.array([(.985,.17,0),(-.17,.985,0),(0,0,1)]); OV=ell(OVc,(17,10,8),OVR); ol=lambda a,b,c=0:OVc+OVR.T@np.array([a,b,c],float)
def vessels_op(pre,put,sidefix,both=True):
    J={}
    ua=[(88,10,6),(70,0,6),(48,3,5),(30,8,4),(16.5,10,2)]; 
    asc=M_.coil([(16.5,10,2),(16.5,20,1),(16.8,30,1),(21.5,41,1),(26.5,51,1),(28,57.5,0)],10,1.5,0,pts=300); A=[pipe(ua,[1.9,1.8,1.7,1.6,1.5],40,8),pipe(asc,np.linspace(1.4,.9,300),0,7)]
    for t,l in((16,8),(24,8),(34,10),(42,12),(50,14)): k=int(np.abs(asc[:,1]-t).argmin()); s=asc[k]; A.append(pipe([s,s+[-l*.4,1.2,-.3],s+[-l,.4,-.5]],[.7,.55,.2],12,5))
    A.append(pipe([(17,9,2),(17.5,-4,1),(16,-22,0),(15,-44,0)],[1.1,1,.8,.4],30,6))                  # vaginal branch
    A.append(pipe([(28,57.5,0),(38,59,-1),(50,61.5,-1),(62,64,-1),(70,62,-1)],[.8,.7,.7,.6,.4],40,6)); A.append(pipe([(27,54,-1),(36,53.5,-3),(44,54,-4),(56,56.4,-5)],[.8,.8,.8,.8],30,6))
    for u in(36,46,56,65): A.append(pipe([(u,59.5+.09*(u-36),-1),(u+1.5,63+.14*(u-36),-1),(u+2,65.5+.12*(u-36),-.5)],[.4,.35,.15],8,5))
    J['ua']=('uterine artery and its branches',A,C['art'])
    J['oa']=('ovarian artery',[pipe([(104,88,-3),(94,72,-4),(82,59,-5),(70,57.5,-5),(56,56.4,-5)],[1.1,1.1,1,.9,.8],50,7)]+[pipe([(u,56.9,-5),(u-.5,54.5,-6.2)],[.45,.35],5,5) for u in(50,54,58,62,66)],'#ef6a4c')
    J['vn']=('ovarian vein',[pipe([(106.5,88,-3),(96.5,71.5,-4),(84,56.5,-5),(71,54.6,-5.2),(60,54.6,-5.4)],[1.5,1.4,1.3,1.2,.8],50,7)],C['vei'])
    vv=[pipe([(88,6,7),(70,-4,7),(48,-1,6),(30,4,5),(19.5,8,3)],[2.2,2.1,2,1.9,1.7],40,8),pipe(M_.coil([(19.5,8,3),(19.8,20,2),(20,30,2),(25,41,2),(30.5,52,1)],7,1.2,1,pts=220),np.linspace(1.5,.8,220),0,7),pipe([(20,7,3),(20.5,-6,2),(19,-24,1),(17.5,-42,1)],[1.2,1.1,.9,.4],30,6)]; J['uv']=('uterine vein (venous plexus)',vv,C['vei'])
    J['ii']=('internal iliac artery',[pipe([(94,46,5),(90,28,6),(88,10,6),(87,-8,6)],[3.2,3.1,3,2.7],30,10)],'#c22f28'); J['ur']=('ureter (passes below the uterine artery)',[pipe([(98,52,1),(84,24,2),(58,-2,2),(34,0,1.5),(20,-1,6),(12,-10,12)],2.2,60,9)],'#efe0a0')
    for k,(n,L,c) in J.items(): g=join(L); add(pre+k+'_R','Left '+n,put(g),c); add(pre+k+'_L','Right '+n,put(mirr(g)),c)
def opened():
    pre='RO_'; put=put_op; tb=TUBE|TUBE.mir(); tl_=TLUM|TLUM.mir()
    uterus(pre,KEEP,put,tl_)
    pf=[]
    for i in range(9):          # palmate folds of the cervical canal
        t=5+i*2.1; w=float(Wc(t)); z=float(Hc(t))*.8
        for sx in(-1,1): pf.append(pipe([(0,t,z),(sx*w*.45,t+.9,z*.9),(sx*w*.85,t+2.1,z*.45)],[.35,.32,.15],8,5))
    add(pre+'pal','Palmate folds of cervical canal',put(join(pf)),'#f4c0bd')
    # vagina: the cervix projects into its upper end, so the fornices form a ring around it
    Wv=PC([-74,-66,-45,-15,0,6,11],[7,9,11.5,14,15.6,15.8,14.6]); Hv=PC([-74,-66,-45,-15,0,6,11],[4,5.5,8,10.5,13,13.5,12.6]); vf=lambda W,k:(lambda t:cap(np.clip(t,-74,99),W,6,k))
    VL=prof(vf(Wv,6),vf(Hv,6),(-19,-74.5,-17),(19,12,17)); rug=S(lambda p:VL(p)+.42*np.maximum(0,np.sin(p[:,1]*2*np.pi/3.1+.5*np.sin(p[:,0]*.5)))*np.clip((-p[:,1]-6)/10,0,1),VL.lo,VL.hi); VO=VL.grow(3.6)&T(-73,99)
    o=lambda id,n,s,c,h=.4,fc=7000:add(pre+id,n,put(solid(s,h,fc)),c)
    o('vmu','Vagina: mucosa with rugae',((VL.grow(1.1)-rug)-UTE)&KEEP&T(-73,99),'#e8878d',.35,14000); o('vwa','Vagina: muscular wall',((VO-VL.grow(1.1))-UTE)&KEEP,C['vag'])
    hy=[]; 
    for i in range(9): a=np.pi*(i+.5)/9; w=float(Wv(-72)); h=float(Hv(-72)); hy.append(tuple(np.array(put(solid(ell((np.cos(a)*w*.9,-72,np.sin(a)*h*.9),(1.3,.9,1.3)),.3,160))[0:2],dtype=object)))
    add(pre+'hym','Hymen (carunculae hymenales)',join(hy),'#f4b8b4')
    # left tube and ovary opened, right side whole
    cutT=half((0,0,-1),0)
    for i,n,a,b,c in SEGS:
        g=TUBE&tseg(a,b); w=g-TLUM-UTE*1 if 0 else g-TLUM; w=((w&UTE)-CAV.grow(3.3)) if i=='tin' else w-UTE
        add(pre+i+'_R','Left '+n,put(solid((w&S(lambda p:-p[:,2]*-1*0-1e9,[-999]*3,[999]*3) if 0 else w&KEEP),.35,5000)),c)
        if i!='tin': add(pre+i+'_L','Right '+n,put(mirr(solid(g-UTE-TLUM if i=='tif' else g-UTE,.45,4000))),c)
    pl=[pipe(np.array([tC[k]+[0,0,0] for k in range(kx(46),168,3)])+np.stack([np.zeros(41)[:len(range(kx(46),168,3))]]*3,1)+np.outer(np.ones(len(range(kx(46),168,3))),[0,0,1])*np.interp(range(kx(46),168,3),[kx(46),110,168],[.7,2.4,4.6])[:,None]+np.cross(np.gradient(tC,axis=0)[kx(46):168:3]/np.linalg.norm(np.gradient(tC,axis=0)[kx(46):168:3],axis=1)[:,None],[0,0,1])*(o_*np.interp(range(kx(46),168,3),[kx(46),110,168],[.3,1.0,2.0]))[:,None]*1.0,.42,120,5) for o_ in(-1.6,-.8,0,.8,1.6)]
    add(pre+'pli_R','Mucosal folds (plicae) of left uterine tube',put(join(pl)),'#f3b9b2')
    d=tC[-1]-tC[-12]; g=fimb(tC[-1],d,6.6); add(pre+'fim_R','Left fimbriae of uterine tube',put(g),'#d8564f'); add(pre+'fim_L','Right fimbriae of uterine tube',put(mirr(g)),'#d8564f'); g=pipe([tC[-1]+[-4,-3,0],(70.5,42.5,-6),tuple(ol(15.5,1,0))],[1.4,1.2,.9],20,7); add(pre+'fio_R','Left ovarian fimbria',put(g),'#c94640'); add(pre+'fio_L','Right ovarian fimbria',put(mirr(g)),'#c94640')
    # ovary
    cO=S(lambda p:-(p[:,2]-OVc[2]),[-999]*3,[999]*3); add(pre+'ov_L','Right ovary',put(mirr(solid(S(lambda p:OV(p)+.30*np.sin(p[:,0]*.52+1.3*np.sin(p[:,1]*.4))*np.sin(p[:,1]*.61+np.sin(p[:,2]*.7)),OV.lo-.5,OV.hi+.5),.45,5000))),C['ov'])
    med=ell(ol(0,3.0),(9.5,4.0,4),OVR); fol=[]; F=[]
    def fo(id,n,parts,c): add(pre+id+'_R','Left ovary: '+n,put(join(parts)),c)
    gc,lc,ac,hc,s1,s2=(ol(-9.2,-2.6),ol(8.6,-3.2),ol(-1.0,-6.2),ol(12.8,2.2),ol(3.4,-5.6),ol(-3.9,-2.6))
    G3=ell(gc,(3.9,3.9,3.9)); L3=ell(lc,(4.1,3.7,3.9)); A3=ell(ac,(1.9,1.6,1.7)); H3=ell(hc,(1.9,2.3,2)); S1=ell(s1,(1.7,1.7,1.7)); S2=ell(s2,(1.25,1.25,1.25)); sm=[ell(ol(a,b),(.62,.62,.62)) for a,b in((-13.2,2.6),(-11.6,5.0),(1.1,-8.0),(5.2,-8.2),(12.6,-3.4))]; allf=union(G3,L3,A3,H3,S1,S2,*sm)
    s_=lambda q,h=.25,fc=2500:solid(q&cO,h,fc)
    fo('ot','tunica albuginea and surface epithelium',[solid(OV.shell(.7)&cO,.3,5000)],'#f6ece2'); fo('oc','cortex',[solid((OV.grow(-.7)-med-allf)&cO,.35,6000)],'#e6bfa9'); fo('om','medulla',[solid((med-allf)&cO&OV.grow(-.7),.35,3000)],'#cf8a80')
    fo('fg','mature (Graafian) follicle: wall',[s_(G3-ell(gc+[.2,.2,0],(3.1,3.1,3.1)))],'#e58a3c'); cu=gc+OVR.T@np.array([-1.9,-1.4,.3]); fo('fc','cumulus oophorus',[solid(ell(cu,(1.4,1.4,1.2)),.2,900)],'#f2b05a'); fo('fo','oocyte',[solid(ell(cu+[0,0,-.9],(.6,.6,.6)),.12,500)],'#fff6d8'); fo('fa','follicular antrum',[s_(ell(gc+[.2,.2,.9],(3.05,3.05,3.0)))],'#a9cfe6')
    lu=S(lambda p:L3(p)+.45*np.cos(np.arctan2(p[:,1]-lc[1],p[:,0]-lc[0])*9),L3.lo-.5,L3.hi+.5); fo('cl','corpus luteum',[s_(lu-ell(lc,(1.3,1.1,1.3)))],'#f2cf3a'); fo('ca','corpus albicans',[s_(A3)],'#fbfaf4'); fo('ch','corpus haemorrhagicum (after ovulation)',[s_(H3)],'#8c1f2c')
    fo('f2','secondary (antral) follicle',[s_(S1-ell(s1,(.95,.95,.95))),solid(ell(s1+[-.7,-.3,-.1],(.45,.45,.45)),.12,300)],'#eba055'); fo('f1','primary follicles',[s_(S2,.2,900)]+[s_(q,.15,500) for q in sm[:2]],'#e07f4a')
    pm=[solid(ell(ol(16*np.cos(a)*.93,9.2*np.sin(a)*.92),(.33,.33,.33)),.12,160) for a in np.r_[np.linspace(-2.9,-.25,24)]]; fo('f0','primordial follicles',pm,'#7a3b52'); 
    # ligaments
    def LL(id,n,g,c): add(pre+id+'_R','Left '+n,put(g),c); add(pre+id+'_L','Right '+n,put(mirr(g)),c)
    LL('ol','ovarian ligament',solid(tube([(22,55,-4),(32,49,-6),(40.5,43.5,-7)],[1.6,1.7,1.9],n=40)-UTE-OV,.35,1200),C['lig']); LL('sl','suspensory ligament of ovary',solid(tube([(72.5,48.5,-7),(82,58,-6),(94,72,-5),(105,88,-4)],[1.6,2.4,3,3.6],n=50,flat=(.5,(0,0,1))),.45,1800),'#dfc193')
    LL('rl','round ligament of uterus',solid(tube([(22.5,56,4),(38,53,8),(60,38,11),(84,20,14),(97,6,17)],[2.2,2,1.8,1.7,1.7],n=70)-UTE,.4,2500),'#d9b27e')
    up=[tuple(tC[k]-[0,TR[0]*.6,0]) for k in np.linspace(kx(25),150,9).astype(int)]; LL('ms','mesosalpinx',sheet([tuple(np.array(p)+[0,0,1.0]) for p in up],[(27,55,.5),(38,53.4,.0),(47,55,-.5),(56,56.6,-1),(64,56.8,-1),(70,54.6,-1),(73,52,-1)],50,10,.6),'#f0c9b4')
    LL('mm','mesometrium (broad ligament)',sheet([(25.5,54,1),(38,51,1.5),(47,52.5,1.5),(58,54.5,1.5),(70,52,1.5),(84,60,2),(97,74,2)],[(12.5,12,2),(24,4,3),(40,-2,3.5),(58,-2,4),(74,4,4.5),(87,18,5),(98,40,5)],60,16,.7),'#efd9c0')
    LL('mv','mesovarium',sheet([(43,53,-1),(56,56.2,-1),(69,54,-1)],[tuple(ol(-12,6.2)),tuple(ol(0,9.6)),tuple(ol(12,7))],30,6,.6),'#e9b79c')
    LL('eo','epoophoron (vestigial ductules)',join([pipe([(50+3.2*i,63.5+.8*i,.2),(51+3*i,60.5+.3*i,.2),(52+2.5*i,57.8,0)],.32,10,5) for i in range(5)]+[pipe([(47,62.6,.2),(57,65.4,.2),(66,66.8,.2)],.42,20,5)]),'#b98fd0')
    vessels_op(pre,put,None)
    LL('ul','cardinal (transverse cervical) ligament',solid(tube([(11,14,-2),(28,10,-4),(52,8,-6),(76,14,-8)],[3.2,3,3.6,5],n=50,flat=(.4,(0,1,0)))-UTE,.5,1800),'#d2b48c')
# ---------------------------------------------------------------- in its place in the pelvis
Ra=np.array([(1,0,0),(0,.575,.818),(0,-.818,.575)]); Ra[1]/=np.linalg.norm(Ra[1]); Ra[2]/=np.linalg.norm(Ra[2]); O=np.array([x0,808.,-90])
def put_in(g): v,f=g; return v@Ra+O,f
W=lambda a:np.asarray(a,float)@Ra+O
def P(s):   # local solid -> body
    c=np.array([[a,b,d] for a in(s.lo[0],s.hi[0]) for b in(s.lo[1],s.hi[1]) for d in(s.lo[2],s.hi[2])]); w=W(c); return S(lambda p:s((p-O)@Ra.T),w.min(0),w.max(0))
sx=lambda L:[(x0+a,b,c) for a,b,c in L]
SYM=ell((x0,784.5,-32),(7,17,6.2),np.array([X,(0,.55,.835),(0,-.835,.55)]))
BLA=smin(ell((x0,803.5,-31),(26,12,27)),tube(sx([(0,788,-51.5),(0,782,-52)]),[6.5,4.6]),9)-SYM.grow(2)
UP=sx([(0,785,-52),(0,776,-52),(0,764,-52.4),(0,752,-52.6),(0,743.5,-52.6)]); ULU=tube(UP+[(x0,738,-52.6)],[2.4,1.5,1.4,1.5,1.7,1.7],n=60); UWA=tube(UP,[4.4,3.9,3.9,3.7,3.0],n=60)&half((0,-1,0),-743)
VPT=sx([(0,743,-66),(0,756,-69.5),(0,772,-76),(0,788,-84),(0,800,-91),(0,810,-98.5)]); VLU=loft(VPT,[7.5,9.5,12,14,15,12],[1.6,1.6,1.8,2,3,2.6],X); cerv=P(UTE&T(-3,10)); VLT=smin(VLU,P(UTE&T(-3,6)).grow(1.2),2); VRU=S(lambda p:VLT(p)+.35*np.maximum(0,np.sin((p[:,1]-p[:,2]*.4)*2*np.pi/3))*np.clip((798-p[:,1])/8,0,1),VLT.lo,VLT.hi); VWA=(VLT.grow(3.2)&half((0,-1,0),-743.4))
TIP=[(17,60.5,0),(26,62,-1),(38,62,-4),(50,60.5,-9),(59,55,-14),(62.5,46.5,-17.5),(59,39,-20)]; TIR=[2.6,2.7,2.5,3.6,4.8,5.2,7]; TIN=tube(TIP,TIR,n=150); TIL=tube(TIP+[(56.5,35.5,-21)],[.4,.4,.5,1.2,2.4,3.4,6.2,7],n=150); tI=curve(TIP,150)
OVi=np.array([45,44,-17.]); OVI=ell(OVi,(15.5,9.2,8),np.array([(.96,.28,0),(-.28,.96,0),(0,0,1)]))
def insitu():
    pre='RD_'; put=put_in
    U=UTE; a=lambda id,n,s,c,h=.6,fc=5000,p=put:add(pre+id,n,p(solid(s,h,fc)),c)
    a('fun','Fundus of uterus',U&T(60,99),'#d2747a'); a('bod','Body of uterus',U&T(32,60),'#c9656a'); a('isu','Isthmus of uterus',U&T(25,32),'#b9666e'); a('cx','Uterine cervix',U&T(-3,25)&S(lambda p:-CAV(p)*1.0,CAV.lo,CAV.hi)*1 if 0 else (U&T(-3,25))-CAV,'#e0a19c')
    def LL(id,n,g,c): add(pre+id+'_R','Left '+n,put(g),c); add(pre+id+'_L','Right '+n,put(mirr(g)),c)
    k=lambda u:int(np.abs(tI[:100,0]-u).argmin()); Tn=np.gradient(tI,axis=0);Tn/=np.linalg.norm(Tn,axis=1)[:,None]
    def sg(i,j): 
        r=TIN-UTE
        if i: r=r&half(-Tn[i],-(tI[i]@Tn[i]))&tube(tI[max(0,i-2):min(150,j+2)],9,n=40)
        if j<149: r=r&half(Tn[j],tI[j]@Tn[j])&tube(tI[max(0,i-2):j+2],9,n=40)
        return r
    for id,n,i,j,c in(('tis','uterine tube: isthmus',0,k(41),'#e59a94'),('tam','uterine tube: ampulla',k(41),122,'#dd8078'),('tif','uterine tube: infundibulum',122,149,'#cf6660')): LL(id,n,solid(sg(i,j)-(TIL if id=='tif' else TIL.grow(-50)),.45,3500),c)
    LL('fim','fimbriae of uterine tube',fimb(tI[-1],Tn[-1],6.4,13,9),'#d8564f'); LL('ov','ovary',solid(S(lambda p:OVI(p)+.30*np.sin(p[:,0]*.52+1.3*np.sin(p[:,1]*.4))*np.sin(p[:,1]*.61+np.sin(p[:,2]*.7)),OVI.lo-.5,OVI.hi+.5),.5,4000),C['ov'])
    LL('ol','ovarian ligament',solid(tube([(21,55,-8),(27,50,-13),(32.5,42,-16)],[1.6,1.6,1.8],n=30)-UTE-OVI,.35,900),C['lig'])
    loc=lambda y,z,x:(np.array([x0+x,y,z])-O)@Ra.T
    LL('sl','suspensory ligament of ovary',solid(tube([(58,49,-17.5),loc(866,-66,66),loc(884,-68,72),loc(900,-66,75)],[1.6,2.2,2.8,3.2],n=40,flat=(.5,(0,0,1))),.5,1500),'#dfc193')
    LL('rl','round ligament of uterus',solid(tube([(22.5,57,5),loc(836,-22,42),loc(828,-2,58),loc(812,8,62),loc(796,8,54),loc(780,0,42)],[2.2,2,1.8,1.8,1.7,1.5],n=80)-UTE,.45,3000),'#d9b27e')
    LL('us','uterosacral ligament',solid(tube([(9,18,-9),loc(826,-116,20),loc(842,-138,25),loc(856,-152,22)],[2.4,2.4,2.4,3],n=50,flat=(.55,(1,0,0)))-UTE,.5,2000),'#c9b07c'); LL('cl','cardinal (transverse cervical) ligament',solid(tube([(10,14,-1),loc(816,-86,34),loc(818,-92,55),loc(822,-98,70)],[3,3,3.6,5],n=50,flat=(.4,(0,1,0)))-UTE,.5,2000),'#d2b48c')
    LL('bl','broad ligament of uterus',sheet([tuple(tI[q]-[0,1.5,0]) for q in np.linspace(k(25),118,8).astype(int)]+[loc(856,-62,72)],[(12.5,20,0),loc(812,-72,24),loc(808,-72,36),loc(808,-74,48),loc(812,-78,58),loc(818,-82,66),loc(828,-82,72),loc(838,-76,75),loc(846,-68,76)],50,12,.7),'#efd9c0')
    b=lambda id,n,s,c,h=.6,fc=5000:add(pre+id,n,solid(s,h,fc),c); b('vag','Vagina',VWA-VLT-cerv,C['vag'],.6,7000); b('blad','Urinary bladder',BLA,C['bl'],.9,6000); b('ure','Female urethra',UWA-ULU-BLA,C['ur'],.4,2500)
def median():
    H=half((1,0,0),x0); m=lambda id,n,s,c,h=.45,fc=5000:add('RM_'+id,n,solid(s&H,h,fc),c)
    uterus('RM_',half((1,0,0),0),put_in,TIL)
    m('vmu','Vagina: mucosa with rugae',(VLT.grow(.9)-VRU)-P(UTE)&half((0,-1,0),-743.4),'#e8878d',.35,8000); m('vwa','Vagina: muscular wall',VWA-VLT.grow(.9)-P(UTE)-UWA,C['vag'],.45,6000)
    bi=BLA.grow(-3.2); m('bl','Detrusor muscle (wall of urinary bladder)',BLA-bi-UWA,C['bl'],.6,6000); m('bm','Mucosa of urinary bladder',(bi-bi.grow(-.9))-ULU.grow(.6),'#f0a7a0',.45,6000); m('ur','Female urethra',UWA-ULU-bi,C['ur'],.35,2500); m('es','External urethral sphincter',UWA.out(1.7)&half((0,1,0),768)&half((0,-1,0),-754),C['mus'],.4,1500)
    m('sy','Pubic symphysis',SYM,C['bone'],.6,2500); m('ap','Inferior (arcuate) pubic ligament',ell((x0,771.5,-46),(6,2,4),None),'#cfd8dc',.4,700)
    rc=sx([(0,896,-124),(0,876,-131),(0,852,-133),(0,828,-127),(0,807,-117),(0,791,-108.5),(0,781,-105),(0,769,-109),(0,755,-113),(0,739,-115.5)]); ro=loft(rc,[15,16,17,18,18,16,12,8,8,8],[9,10,11,11.5,11,10,8,6.4,6.2,6.2],X); ri=loft(rc,[12,13,14,15,15,13,8,2.2,2,2.4],[6,7,8,8.5,8,7,4.5,1,.9,1.2],X)
    m('re','Rectum',(ro-ri)&half((0,-1,0),-779)&half((0,1,0),890),'#d9958a',.7,6000); m('ac','Anal canal (with internal anal sphincter)',(ro-ri)&half((0,1,0),779),'#c06a62',.5,2500); m('ea','External anal sphincter',loft(rc[-3:],[13,13,12],[10.5,10.5,9.5],X)-ro,C['mus'],.5,2500); m('pr','Puborectalis (behind the anorectal junction)',ell((x0,779,-116.5),(9,4.5,3.6)),'#9c3e38',.4,900)
    m('pb','Perineal body',(ell((x0,751,-87.5),(8,7,9.5))-VWA)-loft(rc[-3:],[13,13,12],[10.5,10.5,9.5],X),'#b98a72',.45,1500)
    L=lambda t,n:tuple(W((0,t,n))[1:]); pe=[(864,30),(842,16),(826,3),(817.6,-14),(817.3,-30),(816,-44)]+[L(30,12.2),L(37,14.2),L(46,17.0),L(56,18.4),L(65,16.6),L(72,11),L(76,1),L(74,-9),L(66,-16.4),L(56,-18.4),L(45,-16.2),L(34,-12.8),L(24,-11),(812,-104.5),(806,-105.6),(806.6,-108.2),(818,-111.6),(832,-115),(852,-120.4),(876,-119.6),(892,-114)]
    up=curve(pe,140); Tn=np.gradient(up,axis=0);Tn/=np.linalg.norm(Tn,axis=1)[:,None];N=np.c_[-Tn[:,1],Tn[:,0]]; m('pt','Peritoneum',slab(np.vstack([up+N*.55,(up-N*.55)[::-1]]),x0-14,x0),'#5fb0c8',.35,3500)
    sk=[(860,52),(838,37),(814,24),(792,14),(772,2),(758,-12),(750,-24),(746.5,-31),(748,-40),(746,-62),(744.5,-74),(741,-82),(737,-98),(736,-112),(735.5,-124),(742,-148),(760,-166),(800,-180),(850,-187),(880,-186),(880,-134),(856,-146),(830,-141),(812,-128)]; fp=np.vstack([sk,[(800,-112),(806,-106.6)],up[(up[:,0]<830)&(up[:,1]>-62)][::-1]*[1,1]-[1,0],[(842,15),(864,29)]])
    vis=union(BLA.grow(.1),ro,VWA,VLT,UWA,UWA.grow(1.7)&T(754,768),tube(sx([(0,768,-40),(0,764,-33),(0,756,-31),(0,749,-34)]),[3.6,3.8,3.2,2.8],n=30),SYM,P(UTE).grow(.4),ell((x0,751,-87.5),(8,7,9.5)),*[]); m('fat','Fat and connective tissue',slab(fp,x0-1.9,x0-.45)-vis,C['fat'],.6,7000)
    # clitoris in the median plane
    m('cl','Body of clitoris',tube(sx([(0,768,-40),(0,764,-33),(0,756,-31),(0,749,-34)]),[3.6,3.8,3.2,2.8],n=30),C['erec'],.35,1500); m('cg','Glans of clitoris',ell((x0,745.6,-36.4),(2.6,2.6,2.6)),'#d9607e',.25,900)
    for id,n,s,c in(('lma','Right labium majus',LMA.mir2,C['sk']),('lmi','Right labium minus',LMI.mir2,'#d88a86')): add('RM_'+id,n,solid(s-VWA,.5,4000),c)
    def R(g): v,f=g; return put_in(mirr(g))
    add('RM_tu','Right uterine tube',R(solid(TIN-UTE,.5,4000)),C['tube']); add('RM_fi','Right fimbriae of uterine tube',R(fimb(tI[-1],tI[-1]-tI[-5],6.4,13,9)),'#d8564f'); add('RM_ov','Right ovary',R(solid(OVI,.5,3000)),C['ov']); add('RM_ol','Right ovarian ligament',R(solid(tube([(21,55,-8),(27,50,-13),(32.5,42,-16)],[1.6,1.6,1.8],n=30)-UTE-OVI,.35,900)),C['lig'])
    loc=lambda y,z,x:(np.array([x0+x,y,z])-O)@Ra.T
    add('RM_rl','Right round ligament of uterus',R(solid(tube([(22.5,57,5),loc(836,-22,42),loc(828,-2,58)],[2.2,2,1.8],n=50)-UTE,.45,2000)),'#d9b27e'); add('RM_sl','Suspensory ligament of right ovary',R(solid(tube([(58,49,-17.5),loc(866,-66,66),loc(884,-68,72)],[1.6,2.2,2.8],n=40),.5,1200)),'#dfc193')
# ---------------------------------------------------------------- vulva and perineum
def dbl(L,r,**k):   # solid on the left side with its mirror image about the model's midline
    s=tube(sx(L),r,**k); s.mir2=S(lambda p:s(np.c_[2*x0-p[:,0],p[:,1:]]),[2*x0-s.hi[0],s.lo[1],s.lo[2]],[2*x0-s.lo[0],s.hi[1],s.hi[2]]); return s
ysur=PC([-150,-128,-112,-98,-85,-60,-38,-24,-12],[742,737,737,738.5,740.5,743,746.5,751.5,759])
LMA=dbl([(5,757,-13),(12,747,-28),(16,741,-46),(15.6,739.6,-62),(11,740.6,-78),(4,741.5,-89)],[6,7.6,7.8,7.4,6,3.4],n=80,flat=(.8,(0,1,0))); LMI=dbl([(2.2,744.5,-33.5),(5.4,740.5,-42),(8.2,738.6,-54),(8.2,739,-66),(5,741.4,-77),(1.2,743,-82)],[2.8,4.6,5.4,5,3.4,1.8],n=80,flat=(.36,(1,.18,0)))
def vulva():
    pre='RV_'; a=lambda id,n,s,c,h=.45,fc=5000:add(pre+id,n,solid(s,h,fc),c)
    def LL(id,n,g,c): v,f=g; add(pre+id+'_R','Left '+n,g,c); add(pre+id+'_L','Right '+n,(np.c_[2*x0-v[:,0],v[:,1:]],f[:,::-1]),c)
    q=lambda p:np.sqrt(((p[:,0]-x0)/36)**2+((p[:,2]+72)/64)**2); an=S(lambda p:np.sqrt((p[:,0]-x0)**2+((p[:,2]+115.5)*.8)**2)-2.4,[-99]*3,[0]*3)
    base=S(lambda p:(lambda ys:np.maximum(np.maximum(ys-p[:,1]+np.exp(-((p[:,0]-x0)**2+(p[:,2]+115.5)**2)/60)*(-1.2+.7*np.cos(12*np.arctan2(p[:,2]+115.5,p[:,0]-x0))),p[:,1]-ys-3.4)*.9,(q(p)-1)*30))(ysur(np.clip(p[:,2],-150,-12))+np.maximum(0,np.abs(p[:,0]-x0)-12)*.12),[x0-37,730,-137],[x0+37,775,-8])
    ves=ell((x0,747,-59.5),(10.5,9,24)); mE=smin(ell((x0,766,-10),(33,12,14),np.array([X,(0,.8,-.6),(0,.6,.8)])),ell((x0,756,-20),(17,7,9)),7); SK=smin(base,mE,9); zc=half((0,0,1),-24); a('sk','Skin of perineum',(SK&zc)-ves-S(an.f,[-99]*3,[99]*3)-LMA-LMA.mir2,C['sk'],.6,9000)
    a('mon','Mons pubis',(SK&neg(zc))-LMA-LMA.mir2,'#e8c0a6',.7,5000)
    LL('lma','labium majus',solid(LMA-LMI.grow(.4),.5,5000),'#dda78d'); LL('lmi','labium minus',solid(S(lambda p:LMI(p)+.12*np.sin(p[:,2]*1.2)*np.clip((744-p[:,1])/4,0,1),LMI.lo,LMI.hi)-ell((x0,745,-37),(3.4,4.2,3.6)),.35,6000),'#d47f7f')
    a('hoo','Prepuce of clitoris',smin(tube(sx([(0,750,-27.5),(0,745.6,-33)]),[2.2,3.9],n=20),ell((x0,745.5,-34.8),(3.9,3.3,3.5)),2)-ell((x0,743.4,-37.8),(3,3.4,3.2)),'#dd9a8e',.3,3000); a('gla','Glans of clitoris',ell((x0,744.4,-37.0),(2.4,2.5,2.4)),'#c94f70',.2,900)
    LL('fre','frenulum of clitoris',pipe(sx([(1,744,-39),(2.4,743.5,-41.5),(3.6,742.6,-44.5)]),[.7,.6,.4],12,6),'#e3a09a')
    vo=S(lambda p:np.sqrt(((p[:,0]-x0)/5.4)**2+((p[:,2]+66.5)/8)**2)*5.4-5.4,[-99]*3,[99]*3); uo=S(lambda p:np.sqrt((p[:,0]-x0)**2+((p[:,2]+52.6)*.8)**2)-1.0,[-99]*3,[99]*3)
    fl=S(lambda p:np.maximum(np.abs(p[:,1]-(745.6-.6*np.cos((p[:,0]-x0)*.3))-.0)-.9,(np.sqrt(((p[:,0]-x0)/9.8)**2+((p[:,2]+60)/22)**2)-1)*9),[x0-10,743,-83],[x0+10,748,-37]); up=S(lambda p:np.sqrt((p[:,0]-x0)**2+((p[:,2]+52.6)*.85)**2+((p[:,1]-745)*1.5)**2)-2.6,[x0-3,742.5,-56],[x0+3,748,-49])
    a('ves','Vestibule of vagina',fl-vo-uo-up,'#e79a9a',.35,4000); a('uro','External urethral orifice',up-uo,'#c24f62',.25,1500)
    a('vor','Vaginal orifice',((S(vo.f,[x0-7,744,-76],[x0+7,760,-57])-S(lambda p:vo(p)+1.2,[-99]*3,[99]*3))&half((0,-1,0),-744.6)),'#b8405a',.3,2500); rg=[ell((x0+np.cos(t)*4.9,744.9+.3*np.sin(3*t),-66.5+np.sin(t)*7.3),(1.3,1.1,1.5)) for t in np.linspace(0,2*np.pi,11)[:-1]]; add(pre+'hym','Hymen (carunculae hymenales)',join([solid(s,.25,220) for s in rg]),'#f0b0aa')
    hidden=[(sg*s,z) for sg in(-1,1) for s,z in((6.9,-72.5),)]; add(pre+'gvo','Openings of ducts of greater vestibular glands',join([solid(ell((x0+u,744.6,z),(.8,.6,.8)),.15,200) for u,z in hidden]),'#6b2036'); add(pre+'puo','Openings of para-urethral ducts',join([solid(ell((x0+u,744.6,-55.4),(.5,.5,.5)),.12,160) for u in(-2.3,2.3)]),'#6b2036')
    a('fou','Frenulum of labia minora (fourchette)',tube(sx([(-3,742.4,-80.5),(0,743.4,-82.6),(3,742.4,-80.5)]),.9,n=20),'#cf8a86',.25,900); a('anu','Anus',S(lambda p:np.maximum(np.abs(np.sqrt((p[:,0]-x0)**2+((p[:,2]+115.5)*.8)**2)-2.6+.5*np.cos(9*np.arctan2(p[:,2]+115.5,p[:,0]-x0)))-1.3,np.abs(p[:,1]-738.8)-1.6),[x0-6,736,-122],[x0+6,742,-109]),'#a95f55',.3,2500)
    add(pre+'rap','Perineal raphe',pipe(sx([(0,740.2,-85),(0,738.6,-94),(0,737.2,-103),(0,736.9,-108.5)]),[.5,.6,.6,.4],20,6),'#b97e6c')
def deep():
    pre='RI_'; a=lambda id,n,s,c,h=.45,fc=4000:add(pre+id,n,solid(s,h,fc),c)
    def LL(id,n,g,c): v,f=g; add(pre+id+'_R','Left '+n,g,c); add(pre+id+'_L','Right '+n,(np.c_[2*x0-v[:,0],v[:,1:]],f[:,::-1]),c)
    cr=dbl([(3,768,-41),(8,765,-48),(17,761,-62),(26,757,-78),(31,755,-88)],[3.2,3.9,3.9,3.3,1.6],n=70); bo=tube(sx([(0,769,-42),(0,766,-34),(0,757,-31),(0,749.5,-34)]),[3.4,4.1,3.5,2.8],n=40)
    a('cb','Body of clitoris',bo-cr-cr.mir2,C['erec'],.35,2500); a('cg','Glans of clitoris',ell((x0,745.6,-36.4),(2.7,2.7,2.7)),'#d9607e',.25,900); LL('cr','crus of clitoris',solid(cr&half((-1,0,0),-x0),.4,2500),'#c4688a')
    bu=dbl([(2.5,751,-43),(7.5,750,-50),(12,749.6,-60),(13.6,749.6,-71)],[1.6,3,4.6,5.6],n=60); LL('bu','bulb of vestibule',solid(bu,.4,3000),'#8a5fc0'); a('bc','Commissure of bulbs',tube(sx([(-2.5,751,-43),(0,750.5,-41),(2.5,751,-43)]),1.4,n=20),'#a07fd0',.3,700)
    gv=ell((x0+13,750,-80.5),(3.4,3,3.8)); LL('gv','greater vestibular (Bartholin) gland',solid(gv,.3,900),'#e6c23c'); LL('gd','duct of greater vestibular gland',pipe(sx([(11.4,748.4,-78.5),(9,746,-75.5),(6.9,744.4,-72.6)]),.5,14,6),'#f4e08a')
    bb=bu.out(2.0)-gv.grow(.4); LL('bs','bulbospongiosus muscle',solid((bb&half((-1,0,0),-(x0+3.2)))&S(lambda p:(p[:,1]-752.5),[-999]*3,[999]*3),.4,4000),'#c1564c'); LL('ic','ischiocavernosus muscle',solid((cr.out(1.9)&S(lambda p:p[:,1]-(763.5-(p[:,2]+50)*-.0),[-999]*3,[999]*3))&half((-1,0,0),-(x0+7)),.45,3000),C['mus'])
    LL('st','superficial transverse perineal muscle',solid(tube(sx([(5,750,-90),(20,752,-92),(37,756,-97)]),[2,2.4,2.1],n=40,flat=(.6,(0,1,0))),.4,1500),'#a03d36'); a('pb','Perineal body',ell((x0,750,-89.5),(6.5,4.2,5)),'#b98a72',.4,1500)
    rc=sx([(0,771,-109),(0,757,-113),(0,741,-115.5)]); a('ea','External anal sphincter',loft(rc,[13.5,13.5,12],[12.5,12.5,11],X)-loft(rc,[7,7,6.5],[6,6,5.6],X),C['mus'],.5,4000); a('an','Anal canal',loft(rc,[6.8,6.8,6.3],[5.8,5.8,5.4],X)-loft(rc,[2,2,3],[1.4,1.4,2.2],X),'#d98f86',.4,2500)
    LL('ra','ischiopubic ramus (outline)',solid(tube(sx([(9,775,-38),(21,768,-54),(34,762,-76),(43,759,-94)]),[5,5.4,6,8],n=50,flat=(.7,(.6,-.3,.6))),.7,2500),C['bone'])
    va=VWA&half((0,1,0),768); u=UWA&half((0,1,0),768); G=S(lambda p:np.maximum(np.abs(p[:,1]-758-np.abs(p[:,0]-x0)*.05-np.maximum(0,p[:,2]+60)*.2)-.5,np.maximum(np.abs(p[:,0]-x0)-(11+.72*(-38-p[:,2])),np.maximum(p[:,2]+38,-90-p[:,2]))),[x0-50,755,-91],[x0+50,767,-37]); a('pm','Perineal membrane',G-VWA.grow(.2)-VLT-UWA.grow(.2),'#c7d6de',.45,5000)
    a('vg','Vagina (cut)',va-VLT,C['vag'],.45,4000); a('ur','Female urethra (cut)',u-ULU,C['ur'],.35,2000); a('us','External urethral sphincter and compressor urethrae',(UWA.out(1.8)&half((0,1,0),767)&half((0,-1,0),-759.5))-VWA,'#8f2f2c',.4,1500)
if __name__=='__main__':
    import time,pickle,sys
    for fn in [globals()[q] for q in sys.argv[1:]] or (insitu,median,opened,vulva,deep):
        t=time.time(); n=len(OUT); fn(); print(fn.__name__,len(OUT)-n,'parts',sum(len(o[2]) for o in OUT[n:]),'verts',round(time.time()-t,1),'s',flush=True)
    pickle.dump(OUT,open('female.pkl','wb')); print(len(OUT),sum(len(o[2]) for o in OUT))
