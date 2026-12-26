# Neuroanatomy pathways for the brain study view: cerebral and spinal arteries, dural folds, venous sinuses and deep veins, association, commissural and projection
# fibres, visual, auditory and olfactory pathways, cerebellar nuclei and connections, brain-stem tracts, hypothalamic nuclei and the reticular formation.
# Original drawings for this atlas: every course is defined below in millimetres of the Allen Human Reference Atlas 3D 2020 brain (CC BY 4.0) and carried to each body.
import os,sys
from build_cord import *
from skimage.graph import route_through_array
if not os.path.exists('ax.pkl'): pickle.dump({b:build(b)[2] for b in('male','female')},open('ax.pkl','wb'))
AX=pickle.load(open('ax.pkl','rb'))
FRE=np.pad(Vol==0,((0,8),(0,0),(0,0)),constant_values=True); DI=nd.distance_transform_edt(FRE)*.5; XX=np.arange(FRE.shape[0])*.5+ORG[0]
N1=[i for i,n in enumerate(NM) if n]; isn=lambda rx:np.isin(Vol,[i for i in N1 if re.search(rx,NM[i])])
SRC='Drawn for this atlas: schematic course and calibre, placed in the Allen Human Reference Atlas 3D 2020 brain (CC BY 4.0)'
def route(P,r=1.,sm=4,step=3):      # course through the cisterns and sulci, close to the brain surface
    C_=np.where(FRE,1+7*np.clip(r+.4-DI,0,2)+.5*np.clip(DI-r-1.2,0,8),70.); C_[XX>-.2]=300
    out=[]
    for a,b in zip(P[:-1],P[1:]):
        q=[]
        for x in(a,b):
            i=np.clip(np.round((np.array(x)-ORG)/.5).astype(int),0,np.array(C_.shape)-1)
            if C_[tuple(i)]>30:                       # inside tissue: the nearest free place
                lo=np.maximum(i-18,0); hi=i+19; s=C_[lo[0]:hi[0],lo[1]:hi[1],lo[2]:hi[2]]; g=np.argwhere(s<4)+lo; i=g[((g-i)**2).sum(1).argmin()]
            q.append(tuple(i))
        lo=np.maximum(np.minimum(*map(np.array,q))-26,0); hi=np.minimum(np.maximum(*map(np.array,q))+27,C_.shape)
        w,_=route_through_array(C_[lo[0]:hi[0],lo[1]:hi[1],lo[2]:hi[2]],tuple(np.array(q[0])-lo),tuple(np.array(q[1])-lo),geometric=True); w=(np.array(w)+lo)*.5+ORG; out+=list(w if not out else w[1:])
    out=np.array(out); w=nd.gaussian_filter1d(out,sm,axis=0,mode='nearest'); w[0]=out[0]; return w[::step]
def T(P,r,n=None,k=8,ell=None): P=np.asarray(P,float); n=n or max(8,min(60,len(P)*5 if len(P)<12 else len(P))); return tube(curve(P,n),np.interp(np.linspace(0,1,n),np.linspace(0,1,len(np.atleast_1d(r))),np.atleast_1d(r)),k,ell)
def vessel(P,r0,r1,k=8,**kw): w=route(P,r0,**kw); return tube(w,np.linspace(r0,r1,len(w)),k)
def bundle(P,n,sp,r,seed=1,k=5,flare=0,m=None):       # a bundle of separate fibres; flare: spread at both ends
    g=np.random.default_rng(seed); P=np.asarray(P,float); L=[]; u=np.linspace(0,1,len(P))[:,None]
    for i in range(n):
        d=g.normal(size=3); d/=np.linalg.norm(d); d*=sp*np.sqrt(g.random()); e0=g.normal(size=3)*flare; e1=g.normal(size=3)*flare
        L.append(T(P+d+e0*np.clip(1-3*u,0,1)+e1*np.clip(3*u-2,0,1),[r*.7,r,r,r*.7],m or max(14,len(P)*5),k))
    return join(L)
def build_n(body):
    parts=[]; ax=AX[body]; K,hw,hd,segy=ax['K'],ax['hw'],ax['hd'],ax['segy']; X=np.array([1.,0,0]); KT=np.gradient(K,axis=0); KT/=np.linalg.norm(KT,axis=1)[:,None]; KA=np.cross(KT,X); KA/=np.linalg.norm(KA,axis=1)[:,None]; KA*=np.sign(KA[:,2:3])
    kt=lambda i,u,v:K[i]+X*u*hw[i]+KA[i]*v*hd[i]; ki=lambda y:int(np.abs(K[:,1]-y).argmin()); Mi={}
    for sd in'LR': T3=np.array(VM[body][sd]); Mi[sd]=(np.linalg.inv(T3[:,:3]),T3[:,3])
    tb=lambda v,sd:(np.asarray(v,float)-Mi[sd][1])@Mi[sd][0].T
    def mid(v):                                 # shapes that cross the midline: x is signed (+ = left), both halves are blended near the midline
        v=np.asarray(v,float); w=np.clip(v[:,0:1]*.25+.5,0,1); return tb(v,'L')*(1-w)+tb(v*[-1,1,1],'R')*w
    def add(id,n,v,f,col,src=SRC): v,f=orient(np.asarray(v),np.asarray(f)); parts.append((id,n,v,f,col,src))
    def both(id,n,g,col):
        for sg,sd,sn in((-1,'L','Right'),(1,'R','Left')): v,f=g; add(f'NV_{id}_{sd}',f'{sn} {n}',tb(v,sd),f,col)
    def one(id,n,g,col): add('NV_'+id,n,mid(g[0]),g[1],col)
    def cross(id,n,P,r,cols,fan=None,cordpts=None,k=8,nn=70):   # P in mm, start in the half given by x<0; may pass to the other side and go on into the cord
        for sg,sd,sn in((-1,'L','right'),(1,'R','left')):
            Q=[]; 
            for p in P: p=np.array(p,float); s=-sg if p[0]>0 else sg; Q.append(tb([[-abs(p[0]),p[1],p[2]]],'L' if s<0 else 'R')[0] if abs(p[0])>.6 else mid([[ -p[0]*sg if sg>0 else p[0],p[1],p[2]]])[0])
            if cordpts: Q+=cordpts(sg)
            v,f=tube(curve(Q,nn),np.interp(np.linspace(0,1,nn),np.linspace(0,1,len(np.atleast_1d(r))),np.atleast_1d(r))/1000,k)
            if fan: v,f=join([(v,f)]+[(tb(a,sd),b) for a,b in fan])
            add(f'NV_{id}_{sd}',n.replace('@',sn).replace('#',{'right':'left','left':'right'}[sn]),v,f,cols[sg>0])
    # tb() takes the half x<0 for either side: the matrix of the left half of the body carries the mirrored brain
    # ============================================================ arteries
    AC,MC,PC,VB,IC='#e8604f','#4f8fe0','#3fae6a','#c98a2e','#d23b32'
    A=lambda id,n,g,c:both('a_'+id,n,g,c)
    A('ica','internal carotid artery',T([(-27,-16,-72),(-27,-17,-57),(-24,-14,-47),(-15,-7,-40),(-11.5,-1,-36),(-11,8,-32.5),(-12,12,-28),(-11.5,7,-23),(-11,3.5,-19)],[2.3,2.3,2.2,2,1.8],54,11),IC)
    A('oph','ophthalmic artery',T([(-12,12,-27.5),(-14,20,-31),(-18,32,-34),(-22,44,-36)],[.75,.55],18,7),'#f08a7a')
    A('pcom','posterior communicating artery',T([(-10.8,4,-21),(-9.5,-4,-22.2),(-8,-14,-21.5)],.65,14,7),'#b05cc8')
    A('acha','anterior choroidal artery',vessel([(-11.5,3,-20),(-15,-9,-14),(-20,-21,-13)],.55,.4,7),'#d678c0')
    A('a1','anterior cerebral artery',join([T([(-11,3.5,-19),(-7,8,-18),(-2.6,11.5,-16.8),(-1.1,14,-14),(-1.1,21,-10),(-1.1,31,-5),(-1.1,37,3),(-1.1,36,14),(-1.1,28,24),(-1.1,14,31),(-1.1,0,33),(-1.1,-20,32),(-1.1,-35,29),(-1.1,-43,22)],[1.4,1.3,1.1,.7],80,9)]),AC)
    A('a_cm','callosomarginal artery',join([T([(-1.1,35.5,14),(-1.2,43,20),(-1.2,42,31),(-1.2,32,42),(-1.2,18,48),(-1.2,2,49),(-1.2,-10,55),(-1.2,-16,68),(-3,-18,79)],[1.30,0.65],46,7),T([(-1.2,42,31),(-1.2,50,38),(-3,53,46)],[0.72,0.51],12,6),T([(-1.2,25,46),(-1.2,28,58),(-3,26,68)],[0.72,0.51],12,6),T([(-1.2,5,49),(-1.2,6,62),(-3,4,75)],[0.72,0.51],12,6)]),'#f28a70')
    A('a_fr','orbitofrontal and frontopolar branches of anterior cerebral artery',join([T([(-1.1,18,-11.5),(-1.3,32,-22),(-1.4,50,-24)],[0.72,0.51],14,6),T([(-1.1,36,0),(-1.2,52,0),(-1.3,68,4)],[0.72,0.51],14,6)]),'#f2a088')
    A('a_ip','internal parietal (precuneal) branches of anterior cerebral artery',join([T([(-1.1,-35,29),(-1.2,-46,42),(-1.2,-52,58),(-2.5,-55,70)],[0.80,0.51],16,6),T([(-1.1,-41,24),(-1.2,-54,36),(-1.2,-66,48)],[0.72,0.51],14,6)]),'#f2a088')
    A('heub',"recurrent artery (of Heubner)",T([(-1.6,13.5,-15.5),(-7,11.5,-15.5),(-12,8.5,-13.5),(-13.5,10,-6),(-14,12,4)],[.5,.3],22,6),'#ffb199')
    one('a_acom','Anterior communicating artery',T([(-1.2,13,-15.4),(1.2,13,-15.4)],.8,6,8),'#ffd24a')
    A('m1','middle cerebral artery (M1, sphenoidal part)',vessel([(-11,3.5,-19),(-22,5,-17),(-34,6,-15),(-38,4,-11)],1.5,1.25,9),MC)
    M2=[(-39,4,-11),(-41,8,-3)]; M2b=[(-39,3,-11),(-41,-8,0),(-40,-22,7)]
    A('m2','middle cerebral artery: insular part (M2)',join([vessel(M2+[(-41,2,6)],1.05,.8,8),vessel(M2b,1.05,.8,8)]),'#6ba6ee')
    MB=[('orb','lateral orbitofrontal branch',[(-41,8,-3),(-46,26,-6),(-46,42,-10)]),('pf','prefrontal branches',[(-41,8,-2),(-50,20,12),(-52,30,24),(-44,42,32)]),('prc','artery of precentral sulcus',[(-41,2,6),(-56,6,14),(-58,2,32),(-46,4,54)]),('cen','artery of central sulcus',[(-41,-2,7),(-62,-6,20),(-58,-14,38),(-44,-24,62)]),('poc','artery of postcentral sulcus',[(-40,-16,8),(-64,-20,22),(-60,-32,42),(-42,-42,64)]),
        ('pp','posterior parietal branch',[(-40,-22,8),(-64,-34,24),(-58,-52,42),(-40,-66,54)]),('ang','angular branch',[(-40,-22,8),(-64,-40,18),(-58,-60,26),(-46,-76,30)]),('to','temporo-occipital branch',[(-40,-22,7),(-66,-38,10),(-62,-58,2),(-48,-78,0)]),('pt','posterior temporal branch',[(-41,-12,2),(-66,-22,2),(-68,-34,-8),(-60,-48,-16)]),('mt','middle temporal branch',[(-41,-4,-2),(-62,-6,-4),(-68,-14,-16),(-60,-24,-30)]),('at','anterior temporal and temporopolar branches',[(-39,4,-11),(-52,8,-14),(-58,2,-26),(-48,8,-40)])]
    for q,nme,P in MB: A('m_'+q,'middle cerebral artery: '+nme,vessel(P,1.15,.65,7,sm=3),'#7fb4f4')
    A('len','lenticulostriate (lateral striate) arteries',join([T([(-15-2.6*i,4.6,-17+.4*i),(-16.5-2.4*i,3,-10),(-21.5-1.6*i,1-2*i,0),(-23-.8*i,-1-3.4*i,11),(-19-.6*i,-2-3.6*i,19)],[.42,.25],24,5) for i in range(5)]),'#ffcf4f')
    one('a_bas','Basilar artery',T([(0,-25,-50),(0,-18.5,-43),(0,-12.6,-35),(0,-11.6,-28),(0,-12.4,-22)],[1.75,1.65],26,10),VB)
    A('vert','vertebral artery',T([(-21,-55,-80),(-15,-46,-73),(-10.5,-37,-67),(-6,-29.5,-58),(-.6,-25.2,-50.4)],[1.6,1.45],26,10),'#dda044')
    A('pica','posterior inferior cerebellar artery (PICA)',join([vessel([(-9.6,-35.6,-66),(-15,-44,-62),(-9,-52,-52),(-10,-66,-58),(-10,-82,-50)],.85,.5,7),vessel([(-10,-66,-60),(-24,-72,-62),(-36,-68,-60)],.55,.35,6)]),'#e8b765')
    A('aica','anterior inferior cerebellar artery (AICA)',vessel([(-1,-21,-46.5),(-12,-24,-47),(-22,-31,-47),(-28,-42,-50),(-38,-52,-56)],.75,.45,7),'#b9782c')
    A('lab','labyrinthine (internal auditory) artery',T([(-19,-28,-48),(-24,-25,-45.6),(-30,-21,-44)],[.35,.28],12,6),'#ffe08a')
    A('pon','pontine arteries',join([vessel([(-.8,y,z),(-8,y-1.5,z),(-15,y-8,z)],.38,.26,5) for y,z in((-19.5,-43),(-14.4,-38),(-12.4,-33),(-12,-28.5))]),'#d9a860')
    A('sca','superior cerebellar artery (SCA)',join([vessel([(-1,-12,-25),(-13,-17,-22.5),(-19,-31,-18),(-17,-46,-11),(-20,-60,-12),(-26,-74,-18)],.85,.45,7),vessel([(-15,-42,-12),(-5,-50,1),(-4,-68,-8)],.5,.35,6)]),'#8fbf4a')
    A('p1','posterior cerebral artery',join([vessel([(-.8,-12.4,-22),(-8,-14.5,-20.8),(-17,-21,-18),(-19,-32,-9),(-14,-44,-3),(-13,-58,2)],1.15,.85,8)]),PC)
    A('p_cal','calcarine branch of posterior cerebral artery',T([(-13,-56,1.5),(-8,-61,7.5),(-1.5,-66,12.3),(-.95,-74,11),(-.95,-82,5.3),(-.95,-90,.2),(-2,-96,-1.5)],[1.0,.8,.55],30,7),'#6ccf8d')
    A('p_po','parieto-occipital branch of posterior cerebral artery',T([(-13,-56,2),(-8,-61,9),(-1.4,-66,18),(-.95,-70,24),(-.95,-74,31),(-.95,-78,38),(-2,-82,43)],[1.0,.8,.55],30,7),'#6ccf8d')
    A('p_t','temporal branches of posterior cerebral artery',join([vessel([(-18,-24,-16),(-27,-26,-27),(-36,-16,-38)],0.80,0.51,6),vessel([(-18,-33,-11),(-30,-44,-20),(-42,-58,-20)],0.87,0.51,6)]),'#6ccf8d')
    A('p_c','thalamoperforating, thalamogeniculate and posterior choroidal arteries',join([T([(-3,-12.8,-20.5),(-3.6,-12.5,-12),(-5,-11,-2),(-6,-11,5)],[.35,.22],16,5),T([(-5,-13.6,-20.4),(-5.4,-13,-11),(-8,-13,0)],[.35,.22],14,5),T([(-18.6,-27,-14),(-17.6,-25,-7),(-15.5,-22,2)],[.38,.24],14,5),vessel([(-17,-36,-7),(-9,-34,2),(-3,-26,9)],.4,.26,5)]),'#a5e2b4')
    # spinal arteries
    one_s=lambda id,n,L,c:add('NV_'+id,n,*join(L),c); y0=ki(segy['C1'][0]); yl=len(K)-6; idx=np.linspace(y0+2,yl,60).astype(int)
    L=[tube(curve([kt(i,0,1.13) for i in idx],150),np.linspace(.00085,.0005,150),7)]
    for sd in'LR': L.append(tube(curve(list(tb([(-4.8,-28.4,-56.5),(-2,-32.4,-61),(-.6,-36.4,-67)],sd))+[kt(y0+2,0,1.13)],16),.0005,6))
    one_s('a_asa','Anterior spinal artery',L,'#ff5f50')
    for sg,sd,sn in((-1,'L','Right'),(1,'R','Left')): add(f'NV_a_psa_{sd}',f'{sn} posterior spinal artery',*tube(curve(list(tb([(-10,-38,-66),(-9,-45,-66)],sd))+[kt(i,sg*.58,-1.0) for i in idx],150),np.linspace(.00055,.00035,150),6),'#ff9a5c')
    def rad(nme,sg,r,sweep): i=ki(np.mean(segy[nme])); j=ki(np.mean(segy[nme]))+sweep; j=min(j,len(K)-4); return tube(curve([kt(j,sg*3.0,.35),kt(j,sg*1.6,.5),kt(max(i,0),sg*.35,1.2),kt(max(i,0),0,1.13)],18),r,6)
    one_s('a_rad','Anterior radicular (segmental medullary) arteries',[rad('C4',-1,.0004,2),rad('C6',1,.00045,3),rad('T4',-1,.00038,5)],'#ff8a7a')
    i=ki(np.mean(segy['T10'])); one_s('a_adam','Great anterior radicular artery (of Adamkiewicz), usually on the left',[tube(curve([kt(i+18,3.1,.5),kt(i+14,1.7,.55),kt(i-3,.35,1.3),kt(i-5,0,1.24),kt(i+2,0,1.2)],26),.0007,7)],'#ffd24a')
    # ============================================================ dural folds, sinuses and veins
    VE='#4f77d6'; one('v_sss','Superior sagittal sinus',T([(0,64,-20),(0,73,0),(0,70.5,28),(0,57,50),(0,36,67),(0,12,78),(0,-14,83),(0,-40,82),(0,-62,72),(0,-84,49),(0,-100,20),(0,-105,-6),(0,-103,-19)],[.9,1.4,1.9,2.4,2.7],90,9,(1.2,.9)),VE)
    one('v_iss','Inferior sagittal sinus',T([(0,46,20),(0,38,34),(0,20,41),(0,0,42),(0,-20,41),(0,-36,35),(0,-47,22),(0,-50,12)],[.6,1],40,7),'#6d92ea')
    one('v_gal','Great cerebral vein (of Galen)',T([(0,-40,5),(0,-45,4),(0,-50,9),(0,-51,12)],[1.3,1.6],12,9),'#7f6be0')
    one('v_str','Straight sinus',T([(0,-50.5,12),(0,-66,4),(0,-84,-8),(0,-102,-19)],[1.6,2],26,9),'#3f63c4')
    one('v_conf','Confluence of sinuses',blob((0,-103.5,-20),(3.6,2.4,3),14),'#2f52b4')
    B=lambda id,n,g,c:both('v_'+id,n,g,c)
    B('tra','transverse sinus',T([(-1.5,-103.5,-20.5),(-18,-101,-22),(-36,-92,-23),(-50,-76,-25),(-58,-60,-27),(-60,-50,-30)],[2.2,2.5],44,9,(1,1.25)),VE)
    B('sig','sigmoid sinus',T([(-60,-50,-30),(-59,-44,-37),(-54,-41,-47),(-46,-40,-56),(-37,-34,-60),(-31,-28,-66)],[2.5,2.3],34,9,(1,1.25)),'#5b86e4')
    B('cav','cavernous sinus',T([(-13.5,12,-29),(-14.5,4,-31),(-15,-4,-34)],[1.6,3,1.6],16,10,(.8,1.2)),'#6a5fd0')
    B('sps','superior petrosal sinus',T([(-15,-5,-33.5),(-28,-15,-34),(-44,-32,-34),(-58,-47,-33)],[.7,.9],26,7),'#86a6f0')
    B('ips','inferior petrosal sinus',T([(-14,-7,-36),(-15,-14,-46),(-22,-22,-57),(-29.5,-27,-64)],[.8,1],22,7),'#86a6f0')
    one('v_occ','Occipital sinus',T([(0,-103,-22),(0,-98,-38),(0,-84,-56),(0,-70,-68)],[.9,.6],22,7),'#86a6f0')
    one('v_ics','Intercavernous sinuses',join([T([(-13,8,-32),(0,9,-33.5),(13,8,-32)],.6,12,6),T([(-13.6,-5,-34),(0,-7,-34.5),(13.6,-5,-34)],.6,12,6)]),'#86a6f0')
    B('icv','internal cerebral vein',T([(-2.2,-1,10.4),(-1.3,-8,12.4),(-1.3,-16,13.8),(-1.3,-23,12.4),(-1.2,-30,6.6),(-1,-36,4.6),(-.6,-41,4.6)],[.6,.95],28,7),'#8b6fe6')
    B('bas','basal vein (of Rosenthal)',vessel([(-13,3,-15),(-15,-12,-14),(-19,-28,-8),(-12,-39,0),(-1.5,-42,4)],.6,1,7),'#a084ee')
    B('scv','superior cerebral veins',join([vessel([(-34,24,54),(-20,24,64),(-6,20,73),(-2,16,77)],0.72,1.16,6),vessel([(-50,-34,48),(-34,-36,68),(-12,-32,80),(-2,-26,84)],0.72,1.16,6),vessel([(-46,-62,38),(-30,-66,52),(-10,-64,66),(-2,-58,75)],0.72,1.16,6)]),'#7da0ea')
    B('mcv','superficial middle cerebral vein',vessel([(-62,-28,14),(-60,-6,4),(-50,12,-8),(-32,10,-22),(-18,7,-28)],0.87,1.30,7),'#7da0ea')
    B('tro','superior anastomotic vein (of Trolard)',vessel([(-60,-6,6),(-62,-18,26),(-50,-26,54),(-26,-28,74),(-2,-22,84)],1.09,1.30,7),'#93b4f4')
    B('lab','inferior anastomotic vein (of Labbé)',vessel([(-62,-14,8),(-68,-32,-2),(-62,-50,-16),(-56,-60,-25)],1.09,1.30,7),'#93b4f4')
    # falx cerebri: a sheet between the line of the superior sagittal sinus and its free lower edge
    O=curve([(0,62,-22),(0,72,0),(0,69,28),(0,56,49),(0,35,66),(0,12,77),(0,-14,82),(0,-40,81),(0,-62,71),(0,-83,49),(0,-99,20),(0,-104,-6),(0,-102,-19)],72); I_=curve([(0,56,-18),(0,56,2),(0,50,18),(0,40,33),(0,22,40),(0,0,41),(0,-20,40),(0,-36,34),(0,-47,21),(0,-50.5,12),(0,-66,4),(0,-84,-8),(0,-101,-19)],72)
    def sheet(A_,B_,m=10,th=.25,ax=(1,0,0)):
        G=[A_*(1-t_)+B_*t_ for t_ in np.linspace(0,1,m)]; n=len(A_); V=np.vstack(G); V=np.vstack([V+np.array(ax)*th,V-np.array(ax)*th]); o=n*m; F=[]
        for i in range(m-1):
            for j in range(n-1): a=i*n+j; F+=[[a,a+1,a+n],[a+1,a+n+1,a+n],[o+a,o+a+n,o+a+1],[o+a+1,o+a+n,o+a+n+1]]
        return V,np.array(F)
    def put_raw(id,n,g,col): parts.append(('NV_'+id,n,mid(g[0]),g[1],col,SRC))
    put_raw('d_falx','Falx cerebri',sheet(O,I_),'#e6d7ae')
    put_raw('d_fcb','Falx cerebelli',sheet(curve([(0,-103,-22),(0,-98,-38),(0,-84,-56),(0,-72,-66)],24),curve([(0,-97,-22),(0,-91,-36),(0,-79,-50),(0,-71,-63)],24),4),'#d8c594')
    put_raw('d_sell','Diaphragma sellae',(lambda n:(np.vstack([[(0,-1,-28.4)],np.c_[9*np.cos(n),-1+7*np.sin(n),np.full(len(n),-28.4)],[(0,-1,-28.8)],np.c_[9*np.cos(n),-1+7*np.sin(n),np.full(len(n),-28.8)]]),np.array([[0,1+i,1+(i+1)%24] for i in range(24)]+[[25,26+(i+1)%24,26+i] for i in range(24)])))(np.linspace(0,2*np.pi,24,endpoint=False)),'#d8c594')
    # tentorium: the space between the cerebellum and the hemispheres, from the notch to the transverse sinus and the petrous ridge
    cb=isn('cerebell')&~isn('peduncle'); ce=(Vol>0)&~cb&~isn('pons|medulla|midbrain|peduncle|ventricle|collicul|aqueduct|olive|yramid|hindbrain|nigra|red nuc'); nz=Vol.shape[2]; zz=np.arange(nz)*.5+ORG[2]
    top=np.where(cb.any(2),zz[nz-1-cb[:,:,::-1].argmax(2)],np.nan); bot_=np.where(ce.any(2),zz[ce.argmax(2)],np.nan); bot_[(bot_>5)]=np.nan
    H=np.where(~np.isnan(top)&~np.isnan(bot_),(top+bot_)/2,np.where(~np.isnan(top),top+1.2,np.nan)); xs=np.arange(H.shape[0])*.5+ORG[0]; ys=np.arange(H.shape[1])*.5+ORG[1]
    rim=curve([(-1,-103,-20),(-18,-100.5,-21.5),(-36,-91.5,-22.5),(-50,-75.5,-24.5),(-58,-59.5,-26.5),(-59,-48,-31),(-44,-33,-32.5),(-28,-16,-32.5),(-15,-3,-31)],60); notch=curve([(-.2,-51,12),(-6,-50,8),(-13,-45,1),(-19,-36,-8),(-21.5,-26,-16),(-20,-14,-23),(-15,-1,-29)],60)
    hv=~np.isnan(H); ixn=nd.distance_transform_edt(~hv,return_distances=False,return_indices=True); Hf=nd.gaussian_filter(H[tuple(ixn)],3)
    G=[]; m=16
    for t_ in np.linspace(0,1,m):
        P=notch*(1-t_)+rim*t_; h=nd.map_coordinates(Hf,[(P[:,0]-ORG[0])*2,(P[:,1]-ORG[1])*2],order=1,mode='nearest'); w=np.sin(np.pi*t_)**.6; P=P.copy(); P[:,2]=P[:,2]*(1-w)+np.clip(h,P[:,2]-9,P[:,2]+12)*w; G.append(P)
    G=np.array(G); G[:,:,2]=nd.gaussian_filter(G[:,:,2],(1,1.2),mode='nearest'); V=G.reshape(-1,3); n=60; F=[]
    for i in range(m-1):
        for j in range(n-1): a=i*n+j; F+=[[a,a+1,a+n],[a+1,a+n+1,a+n]]
    F=np.array(F); V2=np.vstack([V+[0,0,.2],V-[0,0,.2]]); F2=np.vstack([F,F[:,::-1]+len(V)])
    for sd,sn in(('L','right'),('R','left')): 
        v=tb(V2,sd); f=F2 if np.cross(v[F[0][1]]-v[F[0][0]],v[F[0][2]]-v[F[0][0]])[1]>0 else F2[:,::-1]; parts.append((f'NV_d_tent_{sd}',f'Tentorium cerebelli ({sn} half)',v,f,'#d9bf86',SRC))
    g=np.random.default_rng(2); B('gra','arachnoid granulations',join([blob((-g.uniform(2.2,5),y+g.uniform(-2,2),z+g.uniform(-1.2,.2)),(g.uniform(.8,1.3),)*3,8) for y,z in((38,63.5),(24,71),(10,77),(-4,80),(-18,82),(-32,82),(-46,78),(-58,72.5))]),'#f0c6cf')
    # ============================================================ white matter
    W=lambda id,n,g,c:both('w_'+id,n,g,c)
    W('slf','superior longitudinal fasciculus',bundle([(-36,34,24),(-37,14,32),(-37,-10,33),(-37,-34,32),(-37,-56,28),(-33,-78,20)],16,3.2,.5,1,flare=2.5),'#e0584f')
    W('arc','arcuate fasciculus (Broca to Wernicke)',bundle([(-48,18,10),(-43,6,20),(-39,-12,26),(-38,-32,25),(-41,-46,14),(-49,-42,2),(-57,-32,-4)],14,2.4,.5,2,flare=2),'#f2a03a')
    W('unc','uncinate fasciculus',bundle([(-22,46,-10),(-26,30,-10),(-29,14,-10),(-33,6,-15),(-35,6,-24),(-38,10,-33)],13,2,.5,3,flare=2),'#3fb4a8')
    W('cin','cingulum',bundle([(-7,20,-7),(-8,36,-2),(-8.5,40,12),(-8,32,27),(-8,14,36),(-8,-8,37.5),(-8,-28,36),(-9,-42,28),(-13,-48,14),(-20,-40,-2),(-24,-26,-16),(-24,-12,-25)],12,1.3,.48,4,flare=1),'#8d62cf')
    W('ilf','inferior longitudinal fasciculus',bundle([(-26,-90,0),(-36,-70,-3),(-42,-46,-8),(-44,-24,-16),(-43,-4,-26),(-40,8,-34)],13,2.4,.5,5,flare=2.5),'#4f9de0')
    W('fof','inferior fronto-occipital fasciculus',bundle([(-30,48,6),(-30,30,2),(-31,10,-4),(-34,-10,-5),(-36,-34,0),(-33,-58,6),(-24,-82,8)],13,2.2,.5,6,flare=2.5),'#6fbf55')
    W('per','perpendicular (vertical occipital) fasciculus',bundle([(-34,-66,38),(-38,-68,20),(-40,-68,2),(-40,-62,-14)],11,3,.5,7,flare=2),'#d96aa8')
    W('uf','short association (arcuate) fibres',join([bundle(P,5,1.2,.42,8+i) for i,P in enumerate(([(-44,-12,58),(-42,-15,44),(-42,-24,44),(-44,-30,58)],[(-40,14,52),(-37,14,40),(-38,28,34),(-42,34,40)],[(-64,-24,-2),(-54,-24,-2),(-52,-26,-14),(-64,-26,-18)],[(-34,-60,60),(-32,-58,48),(-38,-68,40),(-46,-70,44)]))]),'#e8d06a')
    def com(id,n,P,k,sp,r,c,sd=9,flare=2): P=[np.array(p,float) for p in P]; full=[p for p in P[::-1]]+[p*[-1,1,1] for p in P[1:]]; one(id,n,bundle(full,k,sp,r,sd,flare=flare,m=60),c)
    com('w_fmin','Forceps minor (fibres of the genu)',[(0,30,10),(-7,34,10),(-13,43,11),(-15,54,12),(-14,64,12)],22,3.4,.5,'#f0dcb0')
    com('w_fmaj','Forceps major (fibres of the splenium)',[(0,-39,14),(-9,-45,15),(-17,-58,15),(-16,-74,11),(-10,-90,8)],22,3.2,.5,'#e8cf94',10)
    com('w_ros','Fibres of the rostrum of corpus callosum',[(0,22,-1),(-6,24,-3),(-12,30,-10),(-16,38,-16)],9,1.2,.45,'#d9bf86',11,1.5)
    for i,(y,zc,y1,y2) in enumerate(((17,25,24,30),(11,27,15,18),(5,28,7,7),(-2,28.5,-3,-5),(-9,28.5,-13,-18),(-16,28,-24,-32),(-23,26.5,-34,-46),(-29,25,-42,-58))): com(f'w_tr{i}','Fibres of the trunk of corpus callosum',[(0,y,zc),(-10,y,zc+3),(-22,y1,37),(-30,y2,52),(-34,y2,62)],9,2.4,.45,'#f6e8c8',12+i,2.5)
    com('w_tap','Tapetum (fibres of the splenium to the temporal lobe)',[(0,-35,18),(-10,-37,22),(-23,-42,22),(-33,-45,10),(-38,-38,-4),(-42,-26,-14)],14,1.8,.45,'#c98f5a',17,2)
    com('w_ac','Anterior commissure: anterior and posterior bundles',[(0,2.2,-3.8),(-8,2.6,-5.4),(-17,1.4,-8),(-26,-2,-10.5),(-34,-4,-15),(-42,-6,-22)],10,.9,.42,'#58c4d8',18,1.5)
    both('w_ac2','anterior bundle of anterior commissure (to the olfactory tract)',bundle([(-5,2.6,-4.8),(-8,6,-9),(-10,9,-15)],4,.5,.35,19),'#8fdcea')
    com('w_pc','Posterior commissure',[(0,-27.6,-2.4),(-3,-27.8,-3),(-5.5,-29,-5)],6,.5,.35,'#e86a8c',20,.4); com('w_hc','Habenular commissure',[(0,-27.6,1.2),(-2,-26,1.6),(-3.4,-24,2.4)],6,.45,.32,'#f0a04a',21,.3)
    com('w_fc','Hippocampal commissure (commissure of the fornix)',[(0,-25.6,16.6),(-4,-26.6,16.6),(-9,-29.4,14.4)],8,.8,.38,'#b48ae6',22,.6)
    L=[]
    for i,(y,yi,x1,z1) in enumerate(((56,2,-28,24),(38,0,-34,38),(20,-3,-38,48),(4,-7,-42,54),(-12,-11,-44,58),(-28,-15,-44,56),(-46,-19,-42,48),(-62,-23,-36,40),(-78,-25,-28,24))): 
        xi=np.interp(yi,[-25,-7,2],[-25,-18,-19]); L.append(bundle([(x1,y,z1),(x1*.86,y*.78+yi*.22,z1*.78),(x1*.6+xi*.4,y*.35+yi*.65,z1*.45+6),(xi,yi,8),(xi*.86,yi*.6-7,-4)],6,2.4,.42,30+i,flare=2.5))
    W('cr','corona radiata (projection fibres fanning out of the internal capsule)',join(L),'#f2c7a0')
    # ============================================================ visual pathway: fibres coloured by the half of the visual field
    LF,RF='#3f7fe6','#f0913a'; S=lambda id,n,g,c:both('s_'+id,n,g,c); LG=(-22.7,-24.6,-6.8)
    S('eye','eyeball',blob((-31,60,-37),(11.6,11.8,11.6),24),'#cfe0ee')
    S('ret','retina (nasal and temporal halves)',(lambda s:(s[0],s[1][np.all(s[0][s[1]][:,:,1]<62,axis=1)]))(blob((-31,60,-37),(11.2,11.4,11.2),24)),'#e9a07a')
    on=[(-28.6,49,-37),(-22,37,-32.5),(-12.5,19,-24.5),(-4.6,8,-20)]
    for sg,sd in((-1,'L'),(1,'R')):       # sd: the hemisphere that the fibres reach
        o={'L':'R','R':'L'}[sd]; hs,he=('right','left') if sg<0 else ('left','right'); c=LF if sg<0 else RF; field=he
        unc=on+[(-6,3.6,-19.4),(-10,-3,-18),(-16,-13,-14.5),(-20.6,-20.5,-10),LG]; v,f=T([np.array(p)+[-.75,0,0] for p in unc],.62,60,7); add(f'NV_s_unc_{sd}',f'Fibres from the temporal half of the {hs} retina (uncrossed, {field} half of the visual field)',tb(v,sd),f,c)
        P=[np.array(p)+[1.0,0,0] for p in on]; q=list(tb(P,o))+[mid([[0,5.6,-19.5]])[0]]+list(tb([(-4.8,2.6,-18.6),(-9,-3,-17),(-15,-13,-13.4),(-19.8,-20.5,-9),LG],sd)); v,f=tube(curve(q,70),.00062,7); add(f'NV_s_crs_{sd}',f'Fibres from the nasal half of the {he} retina (crossed in the chiasm, {field} half of the visual field)',v,f,c)
        both_=lambda id,n,g,cc:add(f'NV_s_{id}_{sd}',f'{hs.capitalize()} {n}',tb(g[0],sd),g[1],cc)
        both_('lg','lateral geniculate body',blob(LG,(3.2,3.8,3.4),14),'#d9b23a')
        both_('orp','optic radiation, upper fibres to the cuneus (lower quadrant of the field)',bundle([LG,(-29,-32,2),(-33,-46,12),(-28,-66,17),(-15,-82,13),(-6,-88,10)],9,1.5,.45,40,flare=1),'#7fb0f6' if sg<0 else '#f7b77c')
        both_('orl',"optic radiation, Meyer's loop to the lingual gyrus (upper quadrant of the field)",bundle([LG,(-30,-17,-7),(-38,-9,-11),(-42,-16,-12),(-41,-36,-6),(-34,-60,-2),(-18,-80,-3),(-7,-88,-3)],9,1.3,.45,41,flare=1),'#1f52b0' if sg<0 else '#c0661a')
        both_('orm','optic radiation, macular fibres to the occipital pole',bundle([LG,(-32,-28,-2),(-38,-46,4),(-32,-70,5),(-18,-92,3),(-10,-100,2)],5,.8,.45,42,flare=.5),'#c9defc' if sg<0 else '#fbdcbc')
    S('pt','fibres to the pretectal nucleus (light reflex)',T([(-18.6,-19.6,-10),(-17,-27,-9.4),(-11,-32.5,-6),(-5,-30,-3.6)],.4,24,6),'#3fd08a')
    S('ptn','pretectal nucleus',blob((-4,-29.6,-3.4),(1.5,1.3,1.1),12),'#2fae6d')
    com('s_ptc','Fibres from the pretectal nuclei to both Edinger-Westphal nuclei',[(0,-27.8,-3.2),(-2,-28.6,-3.4),(-4,-29.6,-3.4)],3,.3,.28,'#6fe0a8',43,0)
    S('cg','ciliary ganglion',blob((-27,40,-36),(1.6,2,1.4),12),'#e94f8c'); S('cn3','parasympathetic fibres of the oculomotor nerve to the ciliary ganglion',T([(-1.2,-27,-7),(-2.2,-20,-11),(-3.4,-15,-17),(-9,-4,-23),(-14,10,-28),(-22,28,-34),(-27,40,-36)],.42,46,6),'#e94f8c'); S('scn','short ciliary nerves',join([T([(-27,41,-36),(-27+dx,46,-36+dz),(-31+dx*2.2,51,-37+dz*2.2)],.26,12,5) for dx,dz in((-1.6,0),(1,2),(1,-2),(-1,1.6))]),'#f490b8')
    S('sc','superior colliculus',blob((-4.6,-34.2,-5.4),(3.2,2.8,2.6),14),'#7fb58a')
    # auditory pathway
    AU=['#d9a01e','#8a6fe0']; hel=[(-37+3.4*np.cos(t_)*(1-t_/22),-15.5+t_*.22,-49+3.4*np.sin(t_)*(1-t_/22)) for t_ in np.linspace(0,5*np.pi,46)]
    S('coc','cochlea (scheme)',T(hel,[1.15,.6],90,7),'#8fd0c8'); S('spg','spiral ganglion',T([(-37,-15.4,-49),(-37,-12.6,-49)],[1.5,.9],8,9),'#e9a23b')
    S('cnc','cochlear nerve',T([(-36,-16.5,-49),(-28,-25,-47.6),(-19,-34.5,-46.6),(-13.4,-41,-46)],.85,24,8),'#8fd0c8')
    S('cnu','cochlear nuclei (anterior and posterior)',join([blob((-12.8,-43.4,-46),(1.5,1.1,1.8),12),blob((-13.2,-40.4,-45),(1.2,1.4,1.7),12)]),'#d98a1e')
    S('sol','superior olivary nucleus',blob((-7,-34.6,-39),(1.3,1.1,1.6),12),'#c0566a')
    cross('s_tz','Trapezoid body: fibres of the @ cochlear nuclei crossing to the left lateral lemniscus'.replace('left','#'),[(-12.6,-40.6,-44),(-8,-35.4,-39.8),(0,-33.2,-39),(7,-34.6,-38.4),(9.4,-36,-32)],.55,AU,k=7,nn=40)
    S('ips','uncrossed cochlear fibres',T([(-12.6,-40.6,-44.6),(-9.6,-36.6,-41),(-7.4,-34.8,-38)],.4,16,6),'#f0cf80')
    S('ll','lateral lemniscus',T([(-7.4,-34.8,-38),(-8.6,-35.6,-31),(-8.8,-36,-23),(-7.4,-37.6,-15),(-6,-38.4,-11)],.8,34,8),'#e0b040')
    S('ic','inferior colliculus',blob((-5.6,-38.6,-10.4),(3,2.4,2.4),14),'#7dbb8a')
    S('bic','brachium of inferior colliculus',T([(-7.6,-37.4,-9.4),(-12,-33.4,-7.6),(-16,-27.6,-6)],[.9,.7],16,8),'#e0b040')
    S('mg','medial geniculate body',blob((-16.2,-26.6,-5.9),(2.6,2.4,2.6),14),'#8f77b5')
    S('acr','acoustic radiation (sublentiform part of the internal capsule) to the transverse temporal gyrus',bundle([(-16.2,-26.6,-5.9),(-24,-26,-5),(-32,-25,0),(-40,-22,7),(-47,-20,9)],10,1.3,.45,44,flare=1.2),'#f0b63c')
    # olfactory pathway
    S('onv','olfactory nerves (fila olfactoria)',join([T([(-3.2+dx,43+dy,-36.6),(-3.4+dx*1.4,43+dy*1.2,-41),(-3.4+dx*1.8,42+dy*1.5,-46)],[.3,.18],9,5) for dx,dy in((-1.4,-4),(0,-4),(1,-3),(-1.4,0),(.4,0),(-1.2,3.6),(.4,4))]),'#f0d98a')
    S('ob','olfactory bulb and tract',join([blob((-3.2,42.6,-35.2),(2.2,5.4,1.7),14),vessel([(-3.6,38,-34.6),(-6,26,-31),(-9,14,-21)],1.0,1.0,8)]),'#f2c94c')
    S('los','lateral olfactory stria',T([(-9.4,13,-20),(-14,10,-19),(-20,7,-19.4),(-25,3.4,-21.5)],.6,20,7),'#e88a3c'); S('mos','medial olfactory stria',T([(-8.8,13,-19.6),(-5.6,12,-16),(-3,8,-10),(-1.4,3.4,-5)],.45,20,7),'#e0607a')
    S('pir','primary olfactory cortex (prepiriform and periamygdaloid areas, uncus)',join([blob((-24.5,2.6,-21),(6,2.4,3),14),blob((-17,-4,-20),(3,4.4,2.6),14)]),'#c06ac0'); S('ent','entorhinal area (BA 28)',blob((-23,-8,-30.5),(6,9,3),16),'#8f86e0')
    # ============================================================ limbic
    Lb=lambda id,n,g,c:both('l_'+id,n,g,c)
    Lb('st','stria terminalis',T([(-22,-7,-15),(-28,-16,-11),(-30.5,-28,-2),(-25,-34.5,12),(-19,-26,18),(-14,-12,18.5),(-9,-2,14),(-6,2.4,5),(-4.6,2,-4)],[.55,.7],70,7),'#f0a04a')
    Lb('vaf','ventral amygdalofugal pathway',bundle([(-22,-4,-18),(-15,-1.5,-13),(-8,-2.5,-10)],5,.8,.32,50),'#e0c060')
    Lb('fx','hippocampus to mammillary body: alveus, fimbria, crus, body and column of fornix',T([(-26,-20,-13),(-27,-30,-7),(-23,-38,4),(-13,-37.5,15),(-4,-27,20),(-1.8,-12,20),(-1.6,-2.5,14),(-2,.6,5),(-2.6,-2.6,-5),(-3,-7.6,-11.6)],[.7,1.1,1.3,1.2,1],80,9),'#5b9be0')
    Lb('mb','mammillary body',blob((-2.9,-8.8,-13.6),(2.1,2.1,1.9),14),'#d9608a')
    Lb('mtt','mammillothalamic tract',T([(-2.1,-9.6,-11.4),(-2.6,-10.3,-8.4),(-4,-10.1,-5),(-5.7,-9.1,-2),(-6.2,-8.2,1),(-6.2,-7.1,5),(-6.2,-6.1,9.6)],.7,22,8),'#e8c83c')
    Lb('atr','thalamocingulate fibres (anterior thalamic nuclei to the cingulate gyrus)',bundle([(-5,-6,12),(-12,4,17),(-14,16,22),(-9,22,32)],6,1,.38,51,flare=1),'#7fc46a')
    Lb('sm','stria medullaris of thalamus and habenular nuclei',join([T([(-3.4,1,-3),(-2.6,-3,5),(-2.6,-13,11.4),(-3,-22,4.6)],.5,26,7),blob((-3.1,-23.5,2.5),(1.4,1.8,2),12)]),'#d98f5a')
    # hypothalamic nuclei and the pituitary links
    H_=lambda id,n,c,r,cc:both('h_'+id,n,blob(c,r,12),cc)
    H_('po','preoptic area',(-2.4,3.2,-8.6),(1.5,1.5,2.2),'#f2c14e'); H_('so','supraoptic nucleus',(-5.6,1.4,-15.6),(1.5,1.4,.9),'#e0483e'); H_('sch','suprachiasmatic nucleus',(-2.5,2.8,-15.4),(.7,.9,.9),'#ffe04a'); H_('an','anterior nucleus',(-2.2,.2,-11),(1.2,1.2,1.4),'#f08a3c')
    H_('pv','paraventricular nucleus',(-2.1,-1.8,-5.4),(.7,1.7,2.4),'#4f8fe0'); H_('dm','dorsomedial nucleus',(-2.4,-4.6,-8),(1.2,1.4,1.3),'#62b56a'); H_('vm','ventromedial nucleus',(-2.7,-4,-12.4),(1.4,1.6,1.7),'#2f9f86'); H_('arc','arcuate (infundibular) nucleus',(-1,-3.2,-16.4),(.65,1.3,.7),'#c98fe6')
    H_('ph','posterior nucleus',(-2.2,-8.6,-7),(1.3,1.5,1.7),'#a55fd0'); H_('la','lateral hypothalamic area',(-6,-3.6,-10.6),(1.2,4,2.6),'#b9a27a'); H_('tm','tuberomammillary and lateral tuberal nuclei',(-4.6,-6.6,-15),(1,1.6,.8),'#8fa3b8'); H_('mb','mammillary body',(-2.9,-10,-14.6),(1.9,1.8,1.7),'#d9608a')
    Hh=lambda id,n,g,c:both('h_'+id,n,g,c)
    Hh('sht','supraopticohypophysial and paraventriculohypophysial tract',join([T([(-5.4,1.2,-16),(-3,.2,-18.6),(-.7,.6,-23),(-.6,-.4,-28),(-1.4,-3.4,-31.4)],.32,26,6),T([(-1.4,-1.8,-8),(-1.6,-1.2,-14.5),(-1,.2,-20),(-.8,-.2,-27),(-2,-3.6,-31.8)],.32,28,6)]),'#ff7a66')
    one('h_post','Posterior lobe of pituitary (neurohypophysis)',blob((0,-3.7,-31.8),(3.6,1.8,2.4),16),'#e9b4a0'); one('h_ant','Anterior lobe of pituitary (adenohypophysis)',blob((0,.9,-31.6),(5.4,2.8,2.9),18),'#c96f86'); one('h_inf','Infundibulum and median eminence',T([(0,.6,-18.6),(0,.9,-22),(0,.4,-28.6)],[2.2,1.2,1],14,10),'#d08fa4')
    Hh('sha','superior hypophysial artery',T([(-10.6,4.4,-21),(-6,3.6,-20.6),(-2.2,2.2,-20)],[.45,.35],12,6),'#e0483e')
    Hh('por','hypophysial portal veins',join([T([(-1.6-.5*i,2-.6*i,-20.4),(-1.8-.4*i,2.2-.4*i,-25),(-2.2-.7*i,1.8-.4*i,-30)],.28,14,5) for i in range(3)]),'#5b7fe0')
    # ============================================================ cerebellum
    Cc=lambda id,n,g,c:both('c_'+id,n,g,c); th=np.linspace(0,2*np.pi,46,endpoint=False)
    def dent():      # crumpled sheet open towards the midline and front
        V=[];F=[]; m=15; n=30
        for i in range(m):
            p=np.pi*(.12+.76*i/(m-1))
            for j in range(n): a=-2.35+4.7*j/(n-1); r=1+.13*np.cos(9*a)*np.sin(p); V.append((-14.5-4.6*r*np.sin(p)*np.cos(a)*.9-1,-56+8.2*r*np.sin(p)*np.sin(a),-32+4.6*r*np.cos(p)))
        for i in range(m-1):
            for j in range(n-1): a=i*n+j; F+=[[a,a+1,a+n],[a+1,a+n+1,a+n]]
        V=np.array(V); c=V.mean(0); W2=c+(V-c)*.88; F=np.array(F); return np.vstack([V,W2]),np.vstack([F,F[:,::-1]+len(V)])
    v,f=dent()
    for sd,sn in(('L','Right'),('R','Left')): parts.append((f'NV_c_den_{sd}',f'{sn} dentate nucleus',tb(v,sd),f if np.linalg.det(Mi[sd][0])>0 else f[:,::-1],'#e07a3c',SRC))
    Cc('emb','emboliform nucleus',T([(-10,-49.5,-30),(-10.4,-54,-30.6),(-10.2,-59,-31.2)],[.9,1.6,.8],12,9),'#f2c14e'); Cc('glo','globose nuclei',join([blob((-7.6,-52,-29.4),(1.0,1.4,1.0),10),blob((-7.8,-55.6,-29.4),(1.0,1.3,1.0),10)]),'#62b56a'); Cc('fas','fastigial nucleus',blob((-4.6,-52,-27),(1.5,2.4,1.4),12),'#4f8fe0')
    RD=['#e0483e','#f59a5a']; BL=['#3f7fe6','#5fb8e0']
    cross('c_dtt','Dentatothalamic pathway from the @ dentate nucleus (superior cerebellar peduncle, crossed) to the # thalamus and motor cortex',[(-13,-52,-31),(-7.4,-46,-27.5),(-4.6,-39.5,-21),(-2.4,-33,-15.5),(0,-29,-13.4),(3.4,-24,-10.6),(6,-17,-4),(12,-13,6),(20,-14,20),(30,-17,44),(34,-18,60)],[1.1,1,.9],RD,nn=90)
    cross('c_ger','Globose-emboliform-rubral pathway from the @ side to the # red nucleus',[(-8.6,-53,-29.8),(-6,-46,-26),(-3.4,-38,-19),(0,-30.6,-14.4),(4.2,-21.6,-9.4)],.5,['#f2b04e','#f6d08a'],nn=44)
    cross('c_cpc','Corticopontocerebellar pathway: @ cerebral cortex, pontine nuclei, # middle cerebellar peduncle',[(-34,24,44),(-26,14,24),(-18,3,9),(-10,-10,-10),(-8.4,-14.6,-18),(-6,-19,-31),(0,-17.4,-35),(10,-21,-37),(20,-33,-38),(26,-46,-38),(33,-60,-34)],[.9,.9,1.1],BL,nn=100)
    cross('c_oli','Olivocerebellar (climbing) fibres from the @ inferior olive to the # cerebellum',[(-5,-36,-53),(0,-39.6,-52.4),(8,-43.6,-51),(11.4,-43.4,-43),(14,-52,-40),(24,-64,-46)],.6,['#8d62cf','#c094ea'],nn=50)
    Cc('ves','vestibulocerebellar fibres to the flocculonodular lobe',join([T([(-18,-35.4,-47),(-13,-40.6,-45.6),(-15,-45,-45),(-22,-42,-46)],.45,20,6),T([(-6.4,-41.6,-41),(-6,-46.6,-38),(-3,-50,-40)],.45,16,6)]),'#7fd0c4')
    Cc('fab','fastigial efferents to the vestibular nuclei and reticular formation',join([T([(-4.6,-51,-27.6),(-7.6,-47.6,-32),(-8.8,-43.6,-37),(-7,-41,-41)],.45,20,6),T([(-4.6,-50.6,-28.2),(-7,-46.4,-34),(-6,-41,-44),(-4,-39,-50)],.4,20,6)]),'#7fa9f0')
    ur=lambda i:max(0,min(len(K)-1,int(i))); c1=ki(segy['C1'][0])
    def asc(id,n,u,vv,y,BP,r,cols,nn=120):           # cord to brain
        for sg,sd,sn in((-1,'L','Right'),(1,'R','Left')):
            pts=[kt(i,sg*u,vv) for i in np.linspace(ki(y),ur(c1+2),20).astype(int)]; v,f=tube(curve(pts+list(tb(BP,sd)),nn),np.linspace(r*.5,r,nn)/1000,8); add(f'NV_{id}_{sd}',f'{sn} {n}',v,f,cols[sg>0])
    asc('c_psc','posterior spinocerebellar tract (inferior cerebellar peduncle)',.84,-.30,segy['L2'][0],[(-9,-45,-60),(-11,-43.6,-49),(-11.4,-44,-41),(-9,-52,-32),(-6,-66,-24)],.9,['#b8a23a','#d9c24a'])
    asc('c_asc','anterior spinocerebellar tract (superior cerebellar peduncle)',.90,.12,segy['L4'][0],[(-9.6,-40.4,-58),(-10.6,-37.4,-44),(-11.4,-36.4,-32),(-9,-38.6,-22),(-6.4,-44,-24.6),(-5,-56,-20),(-4,-64,-14)],.8,['#7fae3a','#a7cf5a'])
    Cc('ccb','cuneocerebellar tract from the accessory cuneate nucleus',join([blob((-6,-45.4,-60.5),(1.2,1.1,2.2),12),T([(-6.4,-45,-59),(-10,-43.8,-51),(-12,-44,-42),(-11,-53,-34),(-16,-66,-28)],.6,34,7)]),'#e0d070')
    # ============================================================ other brain-stem and spinal tracts
    dn=lambda u,vv,y1,opp=False,n=16:(lambda sg:[kt(i,(-sg if opp else sg)*u,vv) for i in np.linspace(ur(c1+3),ki(y1),n).astype(int)])
    cross('t_rub','Rubrospinal tract from the @ red nucleus (crossed)',[(-4.4,-21,-9.6),(0,-19.6,-11.6),(6,-26,-21),(8.6,-34,-36),(8.6,-39,-52),(7,-41.6,-62)],[.9,.7,.45],['#e0574c','#f59a5a'],cordpts=dn(.70,-.09,segy['C6'][1],True),nn=110)
    cross('t_tec','Tectospinal tract from the @ superior colliculus (crossed)',[(-4.6,-33,-6),(-3.4,-27,-9),(0,-25,-10.4),(1.2,-29,-19),(1.4,-37,-36),(1.4,-41,-52),(1.2,-41,-64)],[.8,.6,.4],['#d9608a','#f09ab8'],cordpts=dn(.18,.80,segy['C6'][1],True),nn=110)
    cross('t_ves','Lateral vestibulospinal tract from the @ vestibular nuclei (uncrossed)',[(-7.6,-40.4,-41),(-7,-39.6,-48),(-5.6,-38.6,-58),(-4,-38.4,-66)],[.9,.7,.4],['#3f9f86','#7fcfb4'],cordpts=dn(.40,.80,segy['S1'][1] if 'S1' in segy else K[-5][1]),nn=130)
    cross('t_prs','Pontine (medial) reticulospinal tract, @ side (uncrossed)',[(-3.4,-34.6,-33),(-3,-37.4,-44),(-2.4,-39.6,-56),(-2,-39.4,-66)],[.8,.6,.35],['#8d62cf','#b794ea'],cordpts=dn(.20,.52,segy['L2'][1]),nn=130)
    cross('t_mrs','Medullary (lateral) reticulospinal tract, @ side',[(-4.6,-39.4,-50),(-4.6,-40.4,-58),(-3.8,-40.6,-66)],[.8,.6,.35],['#5b6fd0','#93a4ee'],cordpts=dn(.50,.10,segy['L2'][1]),nn=130)
    cross('t_ttl','Trigeminothalamic tract (trigeminal lemniscus) from the @ trigeminal nuclei to the # VPM nucleus of the thalamus',[(-6.4,-43.6,-60),(-3,-41.4,-55),(0,-39.6,-51),(4,-37.4,-42),(8,-33.4,-28),(10.6,-27.6,-14),(12.2,-22.6,-5),(12.3,-20.0,.6)],[.6,.75],['#2f86c9','#58c0b0'],fan=[T([(-9.4,-36.4,-31),(-4,-34.6,-31),(0,-34,-29.5)],.45,14,6)],nn=100)
    both('t_mlf','medial longitudinal fasciculus',T([(-1,-24.6,-6),(-1,-28,-13),(-1.1,-34.4,-24),(-1.1,-40.4,-37),(-1.1,-42.6,-50),(-1,-42.4,-62),(-.9,-41,-68)],.55,50,7),'#f2d34a')
    asc('t_ste','spinotectal and spinoreticular fibres',.66,.55,segy['L4'][0],[(-7,-39.4,-60),(-7.4,-37.6,-46),(-8.4,-34.6,-30),(-8.6,-33.6,-16),(-5.6,-33.6,-7)],.6,['#c077d0','#dca6e8'])
    asc('t_sol','spino-olivary tract',.72,.72,segy['T6'][0],[(-6.6,-36.4,-60),(-6,-35.4,-55)],.5,['#4fae9a','#8fd6c8'],80)
    # reticular formation
    Rr=lambda id,n,g,c:both('r_'+id,n,g,c)
    one('r_med','Median column of the reticular formation (raphe nuclei)',T([(0,-27,-10),(0,-32,-20),(0,-36,-32),(0,-39,-44),(0,-41,-56)],1.1,40,8),'#e88a3c'); Rr('mdl','medial column of the reticular formation (large neurons)',T([(-3.6,-28,-11),(-3.8,-33,-21),(-4,-36,-32),(-3.8,-39,-44),(-3.4,-40.6,-57)],1.5,40,9),'#4f8fe0'); Rr('lat','lateral column of the reticular formation (small neurons)',T([(-7.4,-30,-12),(-7.4,-34.6,-22),(-7.4,-37,-34),(-6.8,-40,-46),(-5.6,-41.6,-57)],1.1,40,8),'#62b56a')
    Rr('lc','locus coeruleus',T([(-5.2,-39,-24),(-6,-40.4,-29.5)],.7,10,8),'#2f4fd0'); one('r_pag','Periaqueductal (central) grey matter',T([(0,-31.6,-7),(0,-33.6,-13),(0,-36,-18)],3.1,14,12,(1,.8)),'#d9c2a0')
    Rr('ara','ascending reticular activating system to the cortex',join([T([(-3.8,-33,-21),(-5,-24,-6),(-7,-17,5),(-13,-8,20),(-20,10,44),(-24,22,60)],[.8,.5],40,6),T([(-7,-17,5),(-14,-24,20),(-24,-40,46),(-30,-46,62)],[.6,.5],26,6),T([(-7,-17,5),(-16,-30,16),(-26,-62,24),(-28,-84,22)],[.6,.5],26,6),T([(-5,-24,-6),(-7,-8,-9),(-14,10,-4),(-18,40,8),(-20,58,12)],[.6,.5],30,6)]),'#f2d34a')
    # ============================================================ lobules of the cerebellum, choroid plexus, cisterns, way of the cerebrospinal fluid
    from build_csf import add_csf,way
    ch=add_csf(both,one,Vol,NM,ORG,tube,curve,join,blob)
    for k,(n,c,v,f,two) in ch['c'].items(): both('f_z'+k,n,(v,f),c) if two else one('f_z'+k,n[0].upper()+n[1:],(v,f),c)
    W=lambda P,**k:way(tube,curve,join,route(P,1.2,sm=5),**k)
    # lumbar cistern: the dural sac below the conus, from the second lumbar to the second sacral vertebra
    Cc_=SP[body]['C']; mk=json.load(open('/home/claude/Anatomy-Atlas/data/brain_vol.json'))['cord'][body]; ja,jb=[int(np.linalg.norm(Cc_-np.array(mk[q]),axis=1).argmin()) for q in('tip','dural')]; I=np.linspace(ja-4,jb,60).astype(int); t_=np.linspace(0,1,60)
    v,f=tube(nd.gaussian_filter1d(Cc_[I],2,axis=0,mode='nearest'),np.interp(t_,[0,.04,.1,.6,.9,1],[.0062,.0074,.0076,.0070,.0045,.0012]),18,(1.,.84)); add('NV_f_lum','Lumbar cistern (L2 to S2)',v,f,'#5aa9ff')
    both('f_6','cerebral hemisphere: flow of cerebrospinal fluid through the subarachnoid space',join([W([(-4,-3,-20),(-16,4,-19),(-32,4,-14),(-52,-8,8),(-60,-22,28),(-46,-26,58),(-20,-30,80),(-7,-32,86)],gap=17),W([(-2.4,8,-20),(-2.4,38,-4),(-2.4,44,18),(-2.4,16,38),(-2.4,8,60),(-4,8,77)],gap=17)]),'#36c5f0')
    # ============================================================ tractology: one pathway at a time, neuron by neuron
    from build_tract import add_tracts
    cp_={q[0]:np.asarray(q[2]) for q in pickle.load(open('cord_parts.pkl','rb'))[body]}; DG={l:cp_[f'CORD_dg_{l}_L'].mean(0) for l in('C4','C6','C7','C8','T1','L3','L4')}; DG['g5']=cp_['CORD_g5_L'].mean(0)
    global EXTRA; EXTRA=add_tracts(add,tb,mid,kt,ki,ur,segy,K,hd,tube,curve,join,blob,DG,body)
    return parts
def write_n(body,parts):
    buf=bytearray(); E=[]
    def put(a):
        while len(buf)%4: buf.append(0)
        o=len(buf); buf.extend(a.tobytes()); return o
    for id,n,v,f,col,src in parts:
        v=np.asarray(v); f=np.asarray(f); assert np.isfinite(v).all() and len(v)<65536,(id,len(v))
        nr=normals(v,f); lo,hi=v.min(0),v.max(0); p=dict(id=id,n=n,c='',s='neuro',vc=len(v),ic=int(f.size)); p['po']=put(np.round((v-lo)/np.maximum(hi-lo,1e-9)*65535).astype(np.uint16)); p['no']=put(np.round(nr*127).astype(np.int8)); p['io']=put(f.astype(np.uint16))
        p['b']=[round(float(x),4) for x in(*lo,*hi)]; p['q']=1; p['qb']=[round(float(x),6) for x in(*lo,*hi)]; p['i2']=1; p['src']=src; p['col']=col; E.append(p)
    d='data' if body=='male' else 'data-female'; M=json.load(open(A+d+'/manifest.json')); M['parts']=[p for p in M['parts'] if p['s']!='neuro']+E; z=gzip.compress(bytes(buf),9,mtime=0)
    M['systems']['neuro']=dict(file=d+'/neuro.bin.gz',raw=len(buf),gz=len(z),count=len(E)); open(A+d+'/neuro.bin.gz','wb').write(z); json.dump(M,open(A+d+'/manifest.json','w'),ensure_ascii=False,separators=(',',':'))
    print(body,len(E),'parts',sum(p['vc'] for p in E),'vertices',round(len(z)/1e6,2),'MB'); assert len({p['id'] for p in E})==len(E)
if __name__=='__main__':
    for body in('male','female'): write_n(body,build_n(body))
