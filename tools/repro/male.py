from sdf import *
rng=np.random.default_rng(5)
OUT=[]
def add(id,n,g,col,src=None): v,f=g; OUT.append((id,n,np.asarray(v,float),np.asarray(f),col)); 
def cat(*L): return join(list(L))
X=[1,0,0]
# ------------------------------------------------ shapes (whole)
UR=[(0,868,-17),(0,862,-17.2),(0,856,-16.2),(0,849,-16.8),(0,844,-17),(0,838,-16.2),(0,832,-11.5),(0,829.5,-4),(0,831,8),(0,838,22),(0,845.5,36),(0,848.5,49),(0,845,60),(0,836,69),(0,820,76.5),(0,803,80.5),(0,791,82.5),(0,786,83)]
UC=curve(UR,300); UT=np.gradient(UC,axis=0); UT/=np.linalg.norm(UT,axis=1)[:,None]; dorsal=np.cross([1,0,0],UT); 
iU=lambda y,z:int(np.linalg.norm(UC[:,1:]-[y,z],axis=1).argmin())
i_neck,i_ap,i_bulb,i_shaft,i_nav,i_end=0,iU(844,-17),iU(836,-15.2),iU(847.5,54),iU(794,82),299
if dorsal[iU(820,76.5)][2]<0: dorsal=-dorsal
bladder=smin(ell((0,889,-9),(33,18.5,33)),ell((0,893,12),(13,9,17)),14); neck=tube([(0,874,-16.5),(0,868,-17)],[7,5]); bladder=smin(bladder,neck,8)
sym=ell((0,877,21.5),(7,14.5,5.4),np.array([X,(0,.74,.67),(0,-.67,.74)])); bladder=bladder-sym.grow(2)
def frame(k): T=UT[k]; return T
prost=smin(smin(ell((0,862.5,-20.5),(20,10.5,13)),ell((0,852,-19),(12.5,9.5,9.5)),7),ell((0,867,-25),(15,4.5,7)),4)
sv={}; amp={}; dd={}
def coil(P,n,a,r,seed=0,k=9,pts=None,axis=(1,0,0)):   # wavy tube round a course
    C=curve(P,pts or n*14); T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]; u=np.cross(T,axis);u/=np.linalg.norm(u,axis=1)[:,None]; w=np.cross(T,u); t=np.linspace(0,n*2*np.pi,len(C)); a=along(P,a,len(C)) if not np.isscalar(a) else a; a=np.broadcast_to(a,(len(C),))
    return C+(np.sin(t)*a)[:,None]*w+(np.sin(t*2.3+seed)*a*.55)[:,None]*u
svP=[(3.5,870,-31),(9,875,-35),(17,881,-38.5),(25,887,-40),(31,892,-39)]
svol=[ell(p,(r,r*.9,r*.8)) for p,r in zip(coil(svP,7,2.6,1,pts=46),np.r_[np.linspace(2.2,4.4,14),np.full(24,4.6),np.linspace(4.4,3,8)])]
SVs=svol[0]
for q in svol[1:]: SVs=smin(SVs,q,1.0)
DL=[(12.2,893.3,-43.5),(17,900,-38),(28,909,-29),(41.8,919.3,-19.8),(51.8,923.7,-7.1),(67.4,925.4,2.6),(81.4,927.3,8),(93,929.5,18),(98,931.5,30),(92.6,927.5,43),(82.7,918.3,48.5),(68.7,909.2,48.5),(54.3,902.1,51.6),(40.8,894.1,53),(29.9,882,52.6),(24,866.9,50.2),(20.1,850.9,47),(18,836.2,44),(16.8,824,41.5),(15.2,812,39.5),(14,798,36.6),(13.6,786,35),(14.6,776,36.5)]
AMP=[(1.8,870,-31.5),(4,876,-36),(7.5,884,-41),(12.2,893.3,-43.5)]
duct=tube(DL,1.45,n=170); ampu=tube(AMP,[1.5,2.6,3.1,1.6],n=50)
ejac=tube([(1.8,870,-31.5),(1.4,864,-25),(1,858,-19),(.9,856.4,-17.2)],[1.0,.8,.6,.5],n=30)
# corpora
k0,k1=iU(831,10),iU(803,80.5)
def offs(k,d): return UC[k]+dorsal[k]*d
CP=[(30,843.5,-33),(26.5,845,-22),(19.5,848,-7),(11,850.5,6)]+[tuple(offs(k,9.6)+[5.2,0,0]) for k in np.linspace(iU(841,27),k1,8).astype(int)]
CR=[1.6,4.2,5.4,6.0,6.5,6.7,6.7,6.7,6.7,6.6,6.2,4.2]
cavL=tube(CP,CR,n=150); cav=smin(cavL,cavL.mir(),1.2)
SPc=[(0,832.5,-19)]+[tuple(UC[k]+dorsal[k]*o) for k,o in zip(np.r_[iU(832,-11.5),np.linspace(iU(829.5,-4),k1,9).astype(int)],[-2.5,-2.2,-1.6,-1,-.6,-.3,0,0,0,0])]
SPr=[2.2,7.2,8.8,8.2,6.6,5.8,5.4,5.2,5.1,5.0,4.8]
spong=tube(SPc,SPr,n=150)
gax=np.array(UC[iU(803,80.5)]-UC[-1]); gax/=np.linalg.norm(gax); gfr=np.array([X,gax,np.cross(X,gax)])
glans=smin(ell((0,797.5,86.5),(13.6,12.2,11.8),gfr),ell((0,804,88),(15.2,6.6,13.0),np.array([X,(0,.93,.37),(0,-.37,.93)])),4)&half((0,-.0,.0) if 0 else (0,.90,-.30),.90*806.5-.30*84)
coreCS=cav|spong
cavT=cav.shell(1.1)     # tunica albuginea
ucan=tube(UR,1,n=160)
urad=lambda t:tube(UR,[2.6,2.3,3.0,2.4,1.9,1.5,2.6,3.2,2.6,2.2,2.1,2.1,2.1,2.1,2.0,2.2,3.0,1.7],n=200)
lumen=tube(UR,[2.4,2.1,2.6,2.2,1.6,1.3,2.2,2.8,2.2,1.9,1.8,1.8,1.8,1.8,1.8,2.0,3.0,1.6],n=200)
def seg(i,j,g):       # part of the urethra between two stations
    a=half(-UT[i],-(UC[i]@UT[i])) ; b=half(UT[j],UC[j]@UT[j]); c=tube(UC[max(0,i-1):j+2],7,n=max(8,j-i+3)); return g&c&a&b
ulin=lumen.grow(1.0)
PRE=iU(862,-17.2)
USEG=[('intra','Intramural (preprostatic) part of male urethra',0,PRE,'#f2c14e'),('prost','Prostatic urethra',PRE,i_ap,'#f29a4e'),('memb','Intermediate (membranous) part of male urethra',i_ap,i_bulb,'#e2574c'),('bulb','Spongy urethra: bulbous part',i_bulb,iU(847,42),'#d65fa0'),('pend','Spongy urethra: penile (pendulous) part',iU(847,42),i_nav,'#a878d8'),('nav','Navicular fossa of urethra',i_nav,299,'#6f8fe0')]
esph=(tube(UC[iU(847,-17):iU(837,-15.7)],5.6,n=20)-ulin)&half((0,1,0),846.5)
bug=ell((5.5,838.5,-20.5),(3,3,3))
membr=slab([(16.5,835.2),(-8,835.5),(-24,840),(-24,841.4),(-8,837.2),(16.5,837)],-30,30,ax=0) # y,z order handled below
# testis (left body); posterior border faces back
TC=np.array([17,790.5,52.2]); Rt=np.array([[1,0,0],[0,.985,.174],[0,-.174,.985]]); tst=ell(TC,(11.2,19.2,12.8),Rt)
tl=lambda x,y,z:TC+Rt.T@np.array([x,y,z],float)       # local testis coordinates: y long axis, z front
EPp=[tuple(tl(-1,20.5,5)),tuple(tl(1,21.5,-2)),tuple(tl(3,17,-10.5)),tuple(tl(4.2,8,-14.2)),tuple(tl(4,-3,-15)),tuple(tl(2,-13,-13.6)),tuple(tl(-1.5,-18.2,-9.5))]
EPr=[2.6,4.8,3.8,2.3,2.0,2.8,2.4]
epi=tube(EPp,EPr,n=90)-tst.grow(.15)
ec=curve(EPp,90); cutA=half(Rt[1],Rt[1]@tl(0,13.5,0)); cutB=half(Rt[1],Rt[1]@tl(0,-9.5,0)); neg=lambda h:S(lambda p:-h(p),h.lo,h.hi)
app_t=ell(tl(-2,20.6,7.8),(1.3,1.5,1.3)); app_e=tube([tl(1,25.5,1),tl(1.5,28.5,3)],[.6,1.2],n=10)
Mtx=np.array([-1.,1,1])
def LR(id,n,g,col,flip=False):   # g given for the left side of the body
    v,f=g; add(id+'_R','Left '+n,(v,f),col); add(id+'_L','Right '+n,(v*Mtx,f[:,::-1]),col)
C=dict(blad='#e6b08e',pros='#c98a5e',sv='#e2b85a',dd='#e9dcb4',cav='#c9605e',spo='#b583c9',gl='#e58fa0',te='#ead9c4',ep='#d9925a',sk='#e8c3a6',bone='#e3d3ab',mus='#b2473f',mem='#d8e2ea',art='#d8382f',vei='#3f67c8',ner='#f1d24a',fat='#f1dc9a')
def organs():
    add('RD_blad','Urinary bladder',solid(bladder,1,6000),C['blad'])
    add('FJ3139','Prostate',solid(prost,.6,5000),C['pros'])
    g=solid(SVs,.5,5000); LR('RD_sv','seminal vesicle',g,C['sv'])
    LR('RD_dd','ductus deferens',solid(duct,.6,9000),C['dd']); LR('RD_amp','ampulla of ductus deferens',solid(ampu,.5,1800),'#d9c58a')
    g=solid(cav,.7,9000); add('FJ3132','Corpora cavernosa of penis',g,C['cav']); add('FJ3133','Corpus spongiosum of penis',solid(spong,.7,6000),C['spo'])
    add('FJ3134','Glans penis',solid(glans-lumen,.5,6000),C['gl'])
    add('RD_ur_memb','Membranous urethra with external sphincter',solid(esph,.4,2500),'#b2473f'); LR('RD_bug','bulbo-urethral gland',solid(bug,.4,700),'#e0c34a')
    LR('RD_te','testis',solid(tst,.6,4000),C['te'])
    for i,n,a,c in(('RD_eh','head of epididymis',lambda e:e&neg(cutA),'#d98a4a'),('RD_eb','body of epididymis',lambda e:(e&cutA)&neg(cutB),'#e2a866'),('RD_et','tail of epididymis',lambda e:e&cutB,'#c9743a')): LR(i,n,solid(a(epi),.4,2600),c)
    LR('RD_at','appendix of testis',solid(app_t,.3,400),'#e9b3a4')
def vessels():
    # spermatic cord from the superficial inguinal ring to the testis; the coverings are cut at different levels
    cord=[(29.9,882,55.6),(24.5,866.9,53.5),(20.6,850.9,50.5),(18.4,836.2,47.5),(17.4,824,45),(16.6,815,43.5)]; cc=curve(cord,60)
    def around(r,ph,tw,p=cc,n=60): 
        T=np.gradient(p,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];u=np.cross(T,[0,0,1.]);u/=np.linalg.norm(u,axis=1)[:,None];w=np.cross(T,u);a=ph+np.linspace(0,tw,len(p)); return p+r*(np.cos(a)[:,None]*u+np.sin(a)[:,None]*w)
    lay=[('Internal spermatic fascia',5.4,0,24,'#efe2c8'),('Cremaster muscle and fascia',6.3,0,16,'#b9554a'),('External spermatic fascia',7.2,0,8,'#dcc9a8')]
    for i,(n,r,a,b,c) in enumerate(lay):
        s=tube(cc[a:b+1],r,n=40).shell(.75)&half([0,1,0],cc[0][1]-.8); T=cc[b]-cc[b-1];T/=np.linalg.norm(T); s=s&half(T,cc[b]@T); add(f'RD_cf{i}_R',f'Left {n[0].lower()+n[1:]}',solid(s,.4,5000),c)
    # whole coverings on the right side, down to the scrotal sac
    s=smin(tube(cord,7.2,n=60),ell(TC+[0,3.4,-2.5],(14.6,26.5,18.6),Rt),8).shell(.8)&half([0,1,0],cc[0][1]-.8); v,f=solid(s,.7,9000); add('RD_cfw_L','Right spermatic cord and testis in the external spermatic fascia',(v*Mtx,f[:,::-1]),'#dcc9a8')
    ta=np.vstack([around(1.4,1.2,1.5)[::3],[tl(-1.5,22,-8),tl(-3,12,-13.5),tl(-4,4,-13.2)]]); LRv=[]
    G=pipe(ta,.75,70,7); LR('RD_ta','testicular artery',G,C['art'])
    pl=[]; 
    for j in range(7): 
        q=around(3.3,j*.9,(-1)**j*2.6); q=q+rng.normal(0,.35,(len(q),1))*0+np.c_[np.sin(np.linspace(0,14+j,60))*.5,np.zeros(60),np.cos(np.linspace(0,11+j,60))*.5]; e=tl(-2+2.4*np.cos(j*.9),17-4*j,-13.6-1.2*np.sin(j)); m=(q[-1]+e)/2+[(-1)**j*1.2,0,-1.5]; pl.append(pipe(np.vstack([q[::4],[m,e]]),np.r_[np.linspace(.75,.95,15),.7,.5],50,6))
    LR('RD_pp','pampiniform venous plexus',join(pl),C['vei'])
    LR('RD_da','artery to ductus deferens',pipe([np.array(p)+[1.7,0,1] for p in DL[13:22]],.4,60,6),'#ef7a5a')
    LR('RD_gn','genital branch of genitofemoral nerve',pipe(around(7.6,-.6,.6)[::6],.5,40,6),C['ner'])
    # dorsal vessels of the penis and deep arteries
    ks=np.linspace(iU(846,38),iU(806,80),12).astype(int); D=lambda dx,d,r:pipe([UC[k]+dorsal[k]*(d-abs(dx)*.28)+[dx,0,0] for k in ks],r,60,7)
    add('RD_ddv','Deep dorsal vein of penis',D(0,16.2,1.0),C['vei']); LR('RD_dda','dorsal artery of penis',D(2.6,17,.7),C['art']); LR('RD_ddn','dorsal nerve of penis',D(4.6,17,.6),C['ner'])
    add('RD_sdv','Superficial dorsal vein of penis',D(.4,19.2,.8),'#6f92e0')
def median():
    H=half((1,0,0),0); bw=bladder-bladder.grow(-3.4); mu=bladder.grow(-3.4)-bladder.grow(-4.4); lum=bladder.grow(-4.4)|lumen
    Z=dict(faces=5000)
    def m(id,n,s,col,h=.45,fc=5000): add('RM_'+id,n,solid(s&H,h,fc),col)
    m('bl','Detrusor muscle (wall of urinary bladder)',bw-lum-ulin-tube([(0,872,-16.8),(0,866,-17)],6.2,n=10),C['blad'],.7,6000); m('bm','Mucosa of urinary bladder',mu-lum,'#f0a7a0',.5,6000)
    isp=tube([(0,872,-16.8),(0,866,-17)],6.2,n=10)-ulin-bladder.grow(-3.3); m('is','Internal urethral sphincter',isp-lum,'#8f3f3a',.4,1500)
    P=prost-ulin-isp-ejac.grow(.15)-esph; 
    afs=half((0,0,-1),-(-13.2)); tz=ell((0,862.5,-16.5),(9,6.2,7.4)); cz=(lambda a:a)(slab([(872.5,-34),(872.5,-21),(868,-19.6),(857.3,-18.8),(857,-20.6),(866,-33.5)],-14,14,ax=0))
    a=P&half((0,0,-1),12.6); m('afs','Anterior fibromuscular stroma of prostate',a,'#a8584a'); r=P-half((0,0,-1),12.6); z=r&tz; m('tz','Transition zone of prostate',z,'#e0b24c'); r=r-tz; m('cz','Central zone of prostate',r&cz,'#6fb08a'); m('pz','Peripheral zone of prostate',r-cz,'#d08a58')
    m('ej','Right ejaculatory duct',ejac.mir(),'#f4ecc6',.25,900); ut=tube([(0,856.8,-17.6),(0,860,-21),(0,862,-22.5)],[.6,1,.7],n=16); m('utr','Prostatic utricle',ut,'#f7d0c4',.25,600); m('sc','Seminal colliculus (verumontanum)',ell((0,856.6,-18.0),(1.6,3.2,1.6))-ut,'#c95f7a',.25,700)
    for i,n,a,b,c in USEG: m('u_'+i,n,seg(a,b,ulin-lumen)-bladder.grow(-3.3),c,.35,2600)
    m('es','External urethral sphincter',esph,'#8f2f2c',.35,1500)
    sp=spong-ulin; sp=sp-esph; m('bulb','Bulb of penis',sp&half((0,0,1),17),'#a873c0',.5); m('spo','Corpus spongiosum',sp-half((0,0,1),17)-glans,C['spo'],.5)
    m('gl','Glans penis',glans-ulin,C['gl'],.45); ci=cav-glans.grow(.1)-spong.grow(.2); m('ta','Tunica albuginea of corpus cavernosum',ci&cavT,'#f0e6d6',.45,7000); m('cav','Corpus cavernosum of penis',ci-cavT,C['cav'],.5)
    cutx=half((1,0,0),0)
    gl=glans
    # skin and prepuce
    sh=tube([offs(k,5.2) for k in np.linspace(iU(847.5,54),299,9).astype(int)],[14.2,14.2,14,14,14,14.5,15.2,14.5,10],n=80); core=(sh.grow(-1.9)|gl.grow(.7)|cav.grow(1)|spong.grow(1))
    m('sk','Skin of penis and prepuce',(smin(sh,gl.grow(2.6),5)-core-tube([UC[285],UC[-1]+(UC[-1]-UC[285])*2],5.5,n=10))&half((0,.45,-.89),.45*868-.89*62),C['sk'],.5)
    # neighbours
    m('sy','Pubic symphysis',sym,C['bone'],.6,2500)
    m('ap','Arcuate (inferior) pubic ligament',ell((0,864.5,10.5),(6,2.0,4.0)),'#cfd8dc',.4,700)
    rec=[(0,952,-60),(0,930,-66),(0,905,-68),(0,880,-60),(0,862,-52),(0,850,-47),(0,843,-51),(0,834,-58),(0,822,-65)]; ro=loft(rec,[15,16,18,20,19,12,8,8,8],[9,10,12,13,12,8,6.4,6.2,6.2],X); ri=loft(rec,[12,13,15,17,16,8,2.2,2,2.4],[6,7,9,10,9,4.5,1,.9,1.2],X)
    top=half((0,1,0),944)
    m('re','Rectum',(ro-ri)&half((0,-1,0),-848)&top,'#d9958a',.7,6000); an=(ro-ri)&half((0,1,0),848); ia=loft(rec,[1,1,1,1,1,1,6,6,6],[1,1,1,1,1,1,4.6,4.4,4.4],X)
    m('ac','Anal canal (with internal anal sphincter)',an,'#c06a62',.5,2500); m('ea','External anal sphincter',loft(rec[-3:],[13,13,12],[10.5,10.5,9.5],X)-ro,C['mus'],.5,2500)
    m('pr','Puborectalis (behind the anorectal junction)',ell((0,846,-60.5),(9,4.5,4)),'#9c3e38',.4,900)
    m('df','Rectoprostatic (Denonvilliers) fascia',slab([(873.5,-42),(862,-36.8),(850,-32.5),(842,-28),(841.5,-29.2),(849.5,-34),(861.5,-38.2),(873.2,-43.4)],-10,0),'#dfe7ea',.35,900)
    m('pm','Perineal membrane',slab([(838.6,10),(838,-9),(838.6,-22),(840.4,-26),(841.6,-25),(839.9,-21),(839.3,-9),(840,10)],-12,0)-ulin,'#c7d6de',.35,900)
    m('pb','Perineal body',ell((0,836,-34.5),(7,5,7.5))-spong,'#b98a72',.45,1500)
    m('bs','Bulbospongiosus muscle',(spong.out(2)&half((0,0,1),20))-half((0,-1,0),-834)-half((0,0,1),-24),C['mus'],.45,2500)
    # peritoneum over the bladder and down to the rectovesical pouch
    pe=[(921,46),(912,27),(908.6,8),(909,-12),(906,-30),(898,-43),(889,-48.5),(886,-51.5),(889,-54.4),(900,-57.2),(922,-57.6)]; up=curve(pe,60); T=np.gradient(up,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];N=np.c_[-T[:,1],T[:,0]]; poly=np.vstack([up+N*.55,(up-N*.55)[::-1]]); m('pt','Parietal and visceral peritoneum',slab(poly,-16,0),'#5fb0c8',.35,2500)
    body_=[(922,96),(900,88),(884,79),(870,73),(864,60),(861,40),(858,14),(851,4),(845,-1),(836,-1),(826,8),(826,-2),(822,-16),(822,-30),(824,-44),(816,-58),(814,-72),(826,-84),(850,-92),(880,-100),(922,-104),(922,-70),(884,-62),(882,-50),(896,-43),(904,-31),(908,-12),(907.5,8),(911,27),(920,46)]
    m('fat','Fat and connective tissue',slab(body_,-2,-.45)-union(bladder.grow(.1),ro,prost,spong.grow(2),cav,SVs.mir(),duct.mir(),ampu.mir(),sym,esph,ulin),C['fat'],.6,7000)
    # scrotum: wall and septum with the right testis in place
    SCO=smin(ell((0,791,47.5),(31.5,23.5,20.5)),ell((0,812,44),(20,17,14)),8); m('scr','Scrotum (skin and dartos)',SCO.shell(2.4)&half((0,1,0),822),C['sk'],.6,6000)
    for i,n,g,c in(('RM_te','Right testis',solid(tst.mir(),.6,3500),C['te']),('RM_ep','Right epididymis',solid(epi.mir(),.45,3500),C['ep']),('RM_sv','Right seminal vesicle',solid(SVs.mir(),.5,4000),C['sv']),('RM_am','Ampulla of right ductus deferens',solid(ampu.mir(),.5,1500),'#d9c58a'),('RM_dd','Right ductus deferens',solid(duct.mir(),.6,6000),C['dd']),('RM_bg','Right bulbo-urethral gland',solid(ell((-5.5,838.5,-21.5),(3,3,3)),.4,700),'#e0c34a')): add(i,n,g,c)
def testis():             # the right testis opened from the lateral side
    M=lambda g:(g[0]*Mtx,g[1][:,::-1]); cut=half((1,0,0),TC[0]-.0)       # keeps the medial half (left-side coordinates)
    a=lambda id,n,s,c,h=.3,fc=6000,k=cut: add('RT_'+id,n,M(solid(s&k if k else s,h,fc)),c)
    a('ta','Tunica albuginea',tst.shell(1.0),'#f3ece0',.35,6000)
    inn=tst.grow(-1.0); Rl=lambda p:(p-TC)@Rt.T; med=S(lambda p:(lambda q:np.sqrt((q[:,1]/11)**2+((q[:,2]+12.2)/4.6)**2+(q[:,0]/5.5)**2)*4-4)(Rl(p)),TC-14,TC+14)
    a('me','Mediastinum testis',(inn&med)-tst.grow(-1)*0 if 0 else (inn&med),'#e6cfae',.3,2500)
    body=inn-med; ang=np.linspace(-1.42,1.42,12); hub=np.array([0,-14.5])   # septa radiate from the mediastinum
    def aang(p): q=Rl(p); return np.arctan2(q[:,1],q[:,2]-hub[1]),np.hypot(q[:,1],q[:,2]-hub[1])
    sep=S(lambda p:(lambda A:(np.abs(A[0][:,None]-ang[None])*A[1][:,None]).min(1)-.22)(aang(p)),inn.lo,inn.hi); a('se','Septa of testis (septula)',body&sep,'#f3ece0',.25,7000)
    lob=body-sep; a('lo','Lobules of testis',lob&half((1,0,0),TC[0]-.9),'#e2b27a',.35,7000)
    # convoluted seminiferous tubules on the cut face, straight tubules, rete, efferent ductules
    L=[];St=[]
    for i in range(11):
        t0=(ang[i]+ang[i+1])/2; w=(ang[1]-ang[0])/2; P=[]; r=7.2+ (1.2 if abs(t0)>1 else 0)
        def edge(t):
            u=np.linspace(4,30,120); q=np.c_[np.zeros(120),u*np.sin(t),hub[1]+u*np.cos(t)]; v=(q[:,1]/18.2)**2+(q[:,2]/11.8)**2<.93; return u[v].max() if v.any() else 0
        R1=edge(t0)-.4; k=0; rr=r+.8
        while rr<R1:      # serpentine across the lobule
            s=(w*rr-.62)*(1 if k%2 else -1); P+=[(rr,t0-s/rr*.55),(rr+.18,t0),(rr,t0+s/rr)]; rr+=.92; k+=1
        if len(P)>4:
            P=np.array(P); q=np.array([tl(-.35+.3*np.sin(j*1.7),a_*np.sin(t),hub[1]+a_*np.cos(t)) for j,(a_,t) in enumerate(P)]); L.append(pipe(q,.40,len(q)*5,6))
            St.append(pipe([tl(-.2,(r+.6)*np.sin(t0),hub[1]+(r+.6)*np.cos(t0)),tl(-.2,(r-1.2)*np.sin(t0),hub[1]+(r-1.2)*np.cos(t0)),tl(-.2,4.6*np.sin(t0)*.95,-11.0)],.3,10,6))
    add('RT_st','Convoluted seminiferous tubules',M(join(L)),'#c9803c'); add('RT_tr','Straight tubules (tubuli recti)',M(join(St)),'#f2cf6a')
    rn=[]; nodes=[tl(-.1+.2*rng.uniform(-1,1),y,-10.9+1.0*rng.uniform(-1,1)) for y in np.linspace(-6.5,8,26)]
    for i in range(26):
        for j in (i+1,i+2,i+3):
            if j<26 and (j==i+1 or rng.random()<.6): m_=(nodes[i]+nodes[j])/2+rng.normal(0,.35,3)*[.3,1,1]; rn.append(pipe([nodes[i],m_,nodes[j]],.28,7,5))
    rn=[(v,f) for v,f in rn if (inn(v)<.1).mean()>.9]
    add('RT_rt','Rete testis',M(join(rn)),'#5fa9d8')
    ef=[]
    for i in range(9): 
        t=i/8; p0=tl(-.2,8.5+t*2.2,-11.2+t*1.6); p2=np.array(ec[int(4+i*2.7)])+[0,-1.4,0]; m_=(p0+p2)/2; ef.append(pipe(coil([p0,m_,p2],4,[.2,.7,1.0],.2,seed=i,pts=60)*[0,1,1]+[TC[0]-.3,0,0],.27,0,5))
    add('RT_ef','Efferent ductules',M(join(ef)),'#e8635a')
    ew=epi.shell(.45); hA=lambda e:e&neg(cutA); hB=lambda e:(e&cutA)&neg(cutB); hC=lambda e:e&cutB
    ce=half((1,0,0),TC[0]+1.2)
    for i,n,fn,c in(('eh','Head of epididymis',hA,'#d98a4a'),('eb','Body of epididymis',hB,'#e2a866'),('et','Tail of epididymis',hC,'#c9743a')): add('RT_'+i,n,M(solid(fn(ew)&ce,.25,4500)),c)
    dn=60; de=coil(EPp,dn,[1.0,3.0,2.6,1.35,1.1,1.7,1.2],.3,pts=dn*12); de=np.c_[np.minimum(de[:,0],TC[0]+1.6),de[:,1:]]; q=tst.grow(.7)(de); de=de[q>0]; add('RT_de','Duct of epididymis',M(pipe(de,.36,0,5)),'#f7d49a')
    add('RT_dd','Ductus deferens',M(solid(tube([EPp[-1],tl(-4.5,-19.5,-11)]+DL[:16:-1][0:0]+[(13.6,776,36),(13.4,786,34.2),(13.8,798,35.6),(15.2,812,39.0),(16.8,824,41.5),(18,836,44)],[1.0,1.2,1.4,1.45,1.45,1.45,1.45,1.45],n=90),.35,5000)),C['dd'])
    # tunica vaginalis: serous sac in front and at the sides; its cavity is drawn a little opened
    sac=ell(TC+Rt.T@np.array([0,1,1.2]),(13.6,22,14.8),Rt); bk=half(-Rt[2],-(Rt[2]@tl(0,0,-9))); sm=smin(sac,tube([tl(1,20,-1),tl(1,24,-2)],7.5,n=8),5)
    a('tv','Tunica vaginalis: parietal layer',(sm.shell(.55)&bk),'#8fc3d6',.35,6000); a('tw','Tunica vaginalis: visceral layer',(tst.out(.35)&bk)-epi.grow(.2),'#b7dbe6',.25,6000)
    a('ap','Appendix of testis',app_t,'#e9b3a4',.25,500,None); a('ae','Appendix of epididymis',app_e,'#e9b3a4',.2,400,None)
    add('RT_ar','Testicular artery',M(pipe([(18,836,48.5),(17.2,824,46.5),tl(-1.2,24.5,-9),tl(-.8,16,-14.8),tl(-.6,8,-13.4)],.75,50,7)),C['art'])
    pv=[pipe([(18+1.6*np.cos(j),836,46.5+1.9*np.sin(j)),(17+1.6*np.cos(j+1),826,44.5+1.6*np.sin(j+1)),tl(-1+1.4*np.cos(j+2),25,-12+1.8*np.sin(j+2)),tl(-1,17-3*j,-14.4-.5*(j%2)),tl(-.7,12-3.4*j,-12.9)],[.8,.9,.8,.6,.4],40,6) for j in range(5)]; add('RT_vp','Pampiniform plexus',M(join(pv)),C['vei'])
def penis():              # dissected: the left cavernous body is cut back, the skin is off, the urethra is opened from in front in 'urethra'
    kcut=iU(838,67); T=UT[kcut]; near=half(T,UC[kcut]@T); 
    a=lambda id,n,s,c,h=.45,fc=6000:add('RP_'+id,n,solid(s,h,fc),c)
    kc2=iU(845,59); T2=UT[kc2]; prox=half(T2,UC[kc2]@T2)
    # shaft in steps: fascia, tunica, erectile tissue, urethra
    allc=smin(cav,spong,2.5); bf=allc.out(.9)-spong.grow(.2)*1 if 0 else allc.out(.9)
    st=lambda k:half(UT[k],UC[k]@UT[k]); kA,kB,kC,kD=iU(848,50),iU(841,65),iU(828,73.6),iU(812,78.5)
    a('bf','Deep fascia of penis (Buck fascia)',bf&st(kA)&half((0,0,-1),-14),'#dfe3d6')
    shsk=allc.grow(3.4)-allc.grow(1.6); kS=iU(846.5,40); a('sk','Skin and superficial (dartos) fascia of penis',shsk&st(kS)&half((0,0,-1),-22),C['sk'])
    a('ta','Tunica albuginea of corpora cavernosa',(cavT-spong)&st(kB),'#f3ece0',.4,8000); ci=cav-cavT-spong; dpL=[tuple(np.array(p)) for p in CP[1:-1]]; dp=tube(dpL,.75,n=120); a('cc','Corpora cavernosa: erectile tissue',(ci-dp-dp.mir())&st(kC),C['cav'],.45,8000)
    a('sep','Septum of penis',(ell((0,840,60),(.45,60,60))&cav.grow(-.6))&st(kC)&half((0,0,-1),-20) ,'#f3ece0',.3,2500)
    v,f=solid(dp&st(kD),.3,3000); add('RP_dp','Deep arteries of penis',join([(v,f),(v*Mtx,f[:,::-1])]),C['art'])
    a('sp','Corpus spongiosum with bulb',(spong-ulin)&st(kD),C['spo'],.45,7000); a('ur','Spongy urethra',(ulin-lumen)&half((0,-1,0),-0)&half(-UT[i_bulb],-(UC[i_bulb]@UT[i_bulb])),'#f0a0a8',.35,7000)
    a('gl','Glans penis',glans-ulin,C['gl'],.4,7000)
def perineum():
    LR('RI_ic','ischiocavernosus muscle',solid((cavL.out(1.9)&half((0,0,1),12))-spong-half((0,0,-1),0)*1 if 0 else ((cavL.out(1.9)&half((0,0,1),9))-spong.grow(.3)-half((1,0,0),4)),.5,3500),C['mus'])
    bsm=((spong.out(2.1)&half((0,0,1),22))-half((0,-1,0),-836)-cav.grow(1.9))-S(lambda p:np.abs(p[:,0])-.45,[-1,700,-60],[1,900,90]); add('RI_bs','Bulbospongiosus muscle',solid(bsm,.45,6000),'#c1564c')
    add('RI_mr','Median raphe of bulbospongiosus',solid(((spong.out(1.7)&half((0,0,1),22))-half((0,-1,0),-836)-cav.grow(1.9))&S(lambda p:np.abs(p[:,0])-.42,[-1,700,-60],[1,900,90]),.3,1500),'#e9d3c0')
    LR('RI_st','superficial transverse perineal muscle',solid(tube([(4,834,-34),(20,836,-36),(38,840,-40)],[2.2,2.6,2.2],n=40,flat=(.6,(0,1,0))),.45,1500),'#a03d36')
    add('RI_pb','Perineal body',solid(ell((0,835,-34),(6.5,4,5)),.4,1500),'#b98a72')
    q=[(0,843,-51),(0,834,-58),(0,822,-65)]; add('RI_ea','External anal sphincter',solid(loft(q,[13.5,13.5,12],[12.5,12.5,11],X)-loft(q,[7,7,6.5],[6,6,5.6],X),.5,4000),C['mus']); add('RI_an','Anal canal',solid(loft(q,[6.8,6.8,6.3],[5.8,5.8,5.4],X)-loft(q,[2,2,3],[1.4,1.4,2.2],X),.4,2500),'#d98f86')
    LR('RI_ra','ischiopubic ramus (outline)',solid(tube([(8,863,12),(20,852,-4),(33,845,-24),(42,841,-40)],[5,5.4,6,8],n=50,flat=(.7,(.6,-.3,.6))),.7,2500),C['bone'])
    G=S(lambda p:np.maximum(np.abs(p[:,1]-839.2-np.abs(p[:,0])*.12-np.maximum(0,p[:,2])*.35)-.5,np.maximum(np.abs(p[:,0])-(9+.80*(12-p[:,2])),np.maximum(p[:,2]-12,-30-p[:,2]))),[-42,833,-31],[42,853,13]); add('RI_pm','Perineal membrane',solid(G-ulin.grow(.3)-prost,.4,4000),'#c7d6de')
def uretop():              # posterior urethra opened from in front
    F=half((0,0,1),-17.0); w=lambda s:s&S(lambda p:p[:,2]-(-16.6-np.maximum(0,(p[:,1]-866))*0),[-BIG]*3,[BIG]*3)
    a=lambda id,n,s,c,h=.35,fc=6000:add('RU_'+id,n,solid(s,h,fc),c); fr=lambda s:s&S(lambda p:p[:,2]+16.4,[-BIG]*3,[BIG]*3)
    lp=tube([(0,874,-16.6),(0,868,-16.6),(0,862,-16.6),(0,856,-16.6),(0,849,-16.6),(0,844,-16.6),(0,838,-16.4),(0,833,-16.2)],[6.5,2.6,3.2,4.6,3.2,2,1.5,1.7],n=80); lin=lp.grow(.9)
    vb=bladder-bladder.grow(-3.4)
    a('bl','Bladder wall (detrusor)',fr((vb-lin)&half((0,1,0),898)&half((0,-1,0),-866.5)),C['blad'],.6,6000); a('bm','Mucosa of bladder',fr(((bladder.grow(-3.4)-bladder.grow(-4.3))-lp)&half((0,1,0),898)),'#f0a7a0',.45,6000)
    tr=S(lambda p:np.maximum(np.abs(bladder(p)+4.2)-.5,np.maximum(np.abs(p[:,0])-(p[:,1]-868)*1.15,p[:,1]-883)),[-20,866,-45],[20,884,-12]); a('tg','Trigone of bladder',fr(tr),'#e07f86',.35,2500)
    zz=np.linspace(-44,-14,601); qq=np.c_[np.full(601,12.5),np.full(601,881.2),zz]; zi=zz[np.abs(bladder(qq)+4.6)[:300].argmin()]
    uo=[ell((sx*12.5,881.2,zi+.4),(2.3,1.2,1.6)) for sx in(-1,1)]; a('uo','Ureteric orifices',uo[0]|uo[1],'#7a2f3a',.3,900)
    Pp=prost-lin-ejac-ejac.mir()-bladder-tube([(0,845.5,-16.6),(0,837.2,-16.4)],[6.5,6.5],n=10); g=S(lambda p:p[:,2]*0,[0]*3,[0]*3)
    a('pp','Prostate',fr(Pp),C['pros'],.45,6000); gl=[]
    for sx in(-1,1):
        for j in range(9): t=(j-4)/4; gl.append(pipe([(sx*3.4,857+t*4.5,-16.4),(sx*8,857.5+t*7,-16.3),(sx*(15.5-abs(t)*3),858+t*9.5,-16.3)],[.3,.38,.55],12,6))
    add('RU_dg','Prostatic ducts and glands',join(gl),'#f3d48a'); 
    segs=[('pr','Prostatic urethra',871,844.5,'#f29a4e'),('me','Intermediate (membranous) urethra',844.5,836.5,'#e2574c'),('sp','Spongy urethra (bulb)',836.5,833,'#d65fa0')]
    for i,n,y1,y0,c in segs: a(i,n,fr((lin-lp)&half((0,1,0),y1)&half((0,-1,0),-y0))-bladder.grow(-3.3),c,.3,2500)
    a('uc','Urethral crest',fr(tube([(0,867,-19.3),(0,862,-19.9),(0,856,-20.6),(0,849,-19.6),(0,845,-18.6)],[.4,.6,.8,.5,.3],n=30))-S(lambda p:-(np.linalg.norm(p-np.array([0,856,-19.6]),axis=1)-3),[0]*3,[0]*3)*1 if 0 else tube([(0,867,-19.2),(0,862,-19.7),(0,856,-20.4),(0,849,-19.4),(0,845,-18.4)],[.4,.6,.8,.5,.3],n=30),'#f7c9a8',.2,1200)
    col=ell((0,856,-19.4),(1.9,3.6,2.3)); ho=ell((0,857,-17.2),(.55,.9,1)); eo=ell((1.15,854.9,-17.6),(.45,.55,.9))
    a('co','Seminal colliculus (verumontanum)',col-ho-eo-eo.mir(),'#c95f7a',.2,2500); a('ut','Opening of prostatic utricle',ell((0,857,-18.1),(.6,.95,.7)),'#5a2430',.15,300); a('eo','Openings of ejaculatory ducts',ell((1.15,854.9,-18.3),(.5,.6,.7))|ell((-1.15,854.9,-18.3),(.5,.6,.7)),'#3f1a24',.15,500)
    ps=[pipe([(sx*2.7,862-j*1.9,-18.0),(sx*2.9,862-j*1.9,-17.6)],.33,3,6) for sx in(-1,1) for j in range(7)]; add('RU_si','Prostatic sinuses with openings of prostatic ducts',join(ps),'#6a3340')
    a('es','External urethral sphincter',fr(tube([(0,845.5,-16.6),(0,837.2,-16.4)],[6.5,6.5],n=10)-lin),C['mus'],.4,2000)
    LR('RU_bg','bulbo-urethral gland (opened view)',solid(ell((9.4,840.5,-18.6),(2.7,2.7,2.7)),.3,700),'#e0c34a'); add('RU_bd','Ducts of bulbo-urethral glands',join([pipe([(sx*8.6,838,-18),(sx*6,834,-17.4),(sx*2.4,831.5,-16.8)],.35,14,5) for sx in(-1,1)]),'#f3e08a')
    a('pm','Perineal membrane',fr(S(lambda p:np.maximum(np.abs(p[:,1]-836.8)-.5,np.maximum(np.abs(p[:,0])-19,np.abs(p[:,2]+20)-6)),[-19,836,-26],[19,838,-14])-lin),'#c7d6de',.3,900)
    a('bu','Bulb of penis',fr(ell((0,830.5,-15),(8.6,5.6,9))-lin-lp)&half((0,1,0),836.2),C['spo'],.4,2500); LR('RU_cr','crus of penis',solid(fr(ell((19,840.5,-16),(5,3.4,6))),.4,900),C['cav'])
def sections():          # cross-sections, cut face to the front
    o=np.array([0,820.,80.]); lk=lambda x,y,z:S(lambda p:np.maximum(np.abs(p[:,2]-o[2])-z,0*p[:,2]-9),[-99]*3,[99]*3)
    th=lambda s,z=3:s&S(lambda p:np.abs(p[:,2]-o[2])-z,[-999]*3,[999]*3)
    rod=lambda x,y,a,b=None:S(lambda p:(lambda q:q*(q-1)/np.maximum(np.sqrt(((p[:,0]-o[0]-x)/a**2)**2+((p[:,1]-o[1]-y)/(b or a)**2)**2),1e-6))(np.sqrt(((p[:,0]-o[0]-x)/a)**2+((p[:,1]-o[1]-y)/(b or a))**2)),o+[x-a,y-(b or a),-9],o+[x+a,y+(b or a),9])
    a=lambda id,n,s_,c,z=3,h=.22,fc=5000:add('RX_'+id,n,solid(th(s_,z),h,fc),c)
    cc_=smin(rod(-5.6,1.5,6.8,6.6),rod(5.6,1.5,6.8,6.6),1.6); sp_=rod(0,-7.6,5.4,4.9); al=smin(cc_,sp_,1.6); bf=al.grow(.9); tn=cc_.shell(1.1)
    sept=S(lambda p:np.maximum(np.abs(p[:,0])-.4,-(np.mod(p[:,1]*1.0,2.2)-.5)),[-1,-1e3,-1e3],[1,1e3,1e3])&cc_.grow(-.8)
    dv=[rod(0,11.6,1.15),rod(3.2,11.0,.8),rod(-3.2,11.0,.8),rod(5.4,10.0,.65),rod(-5.4,10.0,.65)]; sk_=smin(rod(0,0,15.5,15.6),rod(0,2,14.5,15.2),3); sv_=rod(.5,14.6,.9); circ=[rod(x,y,.45) for x,y in((-12.9,-2.5),(12.9,-2.5),(9.3,-8.6),(-9.3,-8.6))]
    dvS=union(*dv); bfa=smin(bf,rod(0,10.9,7,2.2),2.5)
    a('sk','Skin of penis',sk_.shell(.9),C['sk'],3); a('df','Superficial (dartos) fascia: loose tissue',sk_.grow(-.9)-bfa-sv_,'#f3dcc4',2.7); a('bf','Deep fascia of penis (Buck fascia)',(bfa-al)-dvS-sv_-union(*circ),'#cdd9c4',2.9)
    a('ta','Tunica albuginea of corpora cavernosa',tn-sp_,'#f7f1e6',3.2,.2); dps=rod(-5.4,1.8,.75)|rod(5.4,1.8,.75)
    a('cc','Corpora cavernosa',S(lambda p:cc_.grow(-1.1)(p)+.35*np.maximum(0,np.sin(p[:,0]*2.6)*np.sin(p[:,1]*2.9)-.55),cc_.lo,cc_.hi)-sept-dps.grow(.5),C['cav'],3); a('se','Septum of penis',sept,'#f7f1e6',3.2,.2)
    a('da','Deep arteries of corpora cavernosa',dps,C['art'],4,.2,900); a('st','Tunica albuginea of corpus spongiosum',sp_.shell(.4)-cc_,'#eee0ea',3.1,.18); ure=smin(rod(0,-7.4,2.8,.55),rod(0,-7.4,1,1),.5); a('cs','Corpus spongiosum',sp_.grow(-.4)-cc_-ure.grow(.7),C['spo'],3); a('ur','Spongy urethra',ure.grow(.7)-ure,'#f0a0a8',3.2,.16)
    for id,n,g,c in(('ddv','Deep dorsal vein of penis',dv[0],C['vei']),('dda','Dorsal arteries of penis',dv[1]|dv[2],C['art']),('ddn','Dorsal nerves of penis',dv[3]|dv[4],C['ner']),('sdv','Superficial dorsal vein of penis',sv_,'#6f92e0'),('cv','Circumflex veins',union(*circ),C['vei'])): a(id,n,g,c,4,.2,1200)
    o[:]=[0,820,80]; k=1.35; R=lambda x,y,a_,b=None:rod(x*k,y*k,a_*k,(b or a_)*k)
    a=lambda id,n,s_,c,z=3,h=.22,fc=5000:add('RC_'+id,n,solid(th(s_,z),h,fc),c)
    E=R(0,0,9.6,9.0); a('ex','External spermatic fascia',E.shell(.9),'#dcc9a8',3); f1=E.grow(-.9); mus=S(lambda p:np.maximum(f1.shell(1.6)(p),-(np.cos(np.arctan2(p[:,1]-820,p[:,0])*11)*2.4+1.5)),f1.lo,f1.hi); a('cr','Cremaster muscle in the cremasteric fascia',mus,C['mus'],3.1); a('cf','Cremasteric fascia',f1.shell(1.6)-mus,'#e5bdb0',2.8); f2=f1.grow(-1.6); a('in','Internal spermatic fascia',f2.shell(.7),'#efe2c8',3)
    dd_=R(-1.6,-2.7,1.75); dl=R(-1.6,-2.7,.4); ta_=R(1.7,1.0,.8); ad=R(.7,-3.4,.4); vs=[R(3.4,2.2,.75),R(2.2,3.2,.85),R(.6,3.3,.7),R(.3,1.9,.65),R(1.4,-.6,.6),R(3.1,.1,.8),R(3.6,-1.5,.65),R(2.4,-2.1,.7)]; vd=R(-3.6,-3.3,.4)|R(-.2,-4.6,.35); pv=R(-2.4,1.6,1.1,.45); ly=R(-3.9,.2,.4)|R(-1.0,4.2,.4)|R(4.4,1.0,.35); nv=R(-.2,-1.0,.28)|R(.6,.3,.25)|R(-3.1,-1.1,.25)
    inside=union(dd_,ta_,ad,vd,pv,ly,nv,*vs); a('fa','Loose connective tissue and fat',f2.grow(-.7)-inside,C['fat'],2.6)
    for id,n,g,c in(('dd','Ductus deferens: muscular coat',dd_-dl,C['dd']),('dl','Ductus deferens: lumen',dl,'#6b4a3a'),('ta','Testicular artery',ta_,C['art']),('ad','Artery to ductus deferens',ad,'#ef7a5a'),('vd','Veins of ductus deferens',vd,'#6f92e0'),('pp','Pampiniform plexus of veins',union(*vs),C['vei']),('pv','Vestige of processus vaginalis',pv,'#a9cfe6'),('ly','Lymphatic vessels',ly,'#5fae6a'),('nv','Testicular (autonomic) nerve plexus',nv,C['ner'])): a(id,n,g,c,3.6 if id!='dl' else 3.3,.2,2500)
    er=R(-7.0,-6.2,.42); a('gn','Genital branch of genitofemoral nerve',R(-4.9,-5.0,.45),C['ner'],4,.2,500); a('ca','Cremasteric artery and vein',R(5.3,-4.6,.5),'#e0584a',4,.2,500); a('il','Ilio-inguinal nerve (outside the cord coverings)',R(3.5,9.6,.5),'#f7e07a',4,.2,500)
if __name__=='__main__':
    import time,pickle,sys
    for fn in([globals()[q] for q in sys.argv[1:]] or (organs,vessels,median,testis,penis,perineum,uretop,sections)):
        t=time.time(); n=len(OUT); fn(); print(fn.__name__,len(OUT)-n,'parts',sum(len(o[2]) for o in OUT[n:]),'verts',round(time.time()-t,1),'s',flush=True)
    pickle.dump(OUT,open('male.pkl','wb')); print(len(OUT),sum(len(o[2]) for o in OUT))
