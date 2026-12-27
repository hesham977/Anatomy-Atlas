"""Vessels and ligaments the model lacked, drawn on its own bones, muscles and vessels (right side, mm)"""
from br import *; from digit import tubeg,norm,solid
sys.path.insert(0,'/home/claude/w/Anatomy-Atlas/tools/variants3d')
from scipy.interpolate import PchipInterpolator,CubicSpline
exec(open('/home/claude/w/Anatomy-Atlas/tools/variants3d/lib.py').read().split('def path')[1].join(['def path','']).split('def relax')[0])
src=open('/home/claude/w/Anatomy-Atlas/tools/variants3d/lib.py').read(); exec('def tube'+src.split('def tube')[1].split('def cut')[0])
c=lambda *a:np.array(a,float); V={x['n']:x for x in B.X}; LEFT='L' in sys.argv[1:]
if LEFT:                                               # the left side is drawn in a mirror, on its own left parts
    _m=B.m
    def mm(n):
        q=n.replace('Right ','Left ').replace('right ','left ') if isinstance(n,str) else n
        v,f=_m(q if q in V else n); return v*[-1,1,1],f[:,::-1]
    B.m=mm
T=lambda n:trimesh.Trimesh(*B.m(n),process=False)
def cen(n,p,r=5):                                      # centre of a vessel near a point
    v=B.m(n)[0]; i=np.argmin(np.linalg.norm(v-p,axis=1)); k=np.linalg.norm(v-v[i],axis=1)<r; return v[k].mean(0)
def off(C,R,M,gap=.12,it=60,ends=2):
    C=C.copy(); n=len(C); w=np.minimum(np.arange(n),np.arange(n)[::-1]); w=np.clip(w/ends,0,1)
    for _ in range(it):
        q,d,t=trimesh.proximity.closest_point(M,C); g=C-q; sg=np.sign((g*M.face_normals[t]).sum(1)); d=d*np.where(sg==0,1,sg); u=g/np.maximum(np.linalg.norm(g,axis=1),1e-6)[:,None]*np.where(sg==0,1,sg)[:,None]
        p=np.maximum(R+gap-d,0); C=C+u*(p*w)[:,None]*.6; L=np.zeros_like(C); L[1:-1]=(C[:-2]+C[2:])/2-C[1:-1]; C=C+.25*L*w[:,None]
    return C
OUT=[]
def add(k,n,m,col): OUT.append((k,n,m[0],m[1],col))
AR,VE,LG='#e03a3a','#3f72dc','#d8cfa4'
def J(*L):
    P=[];F=[];n=0
    for v,f in L: P.append(v);F.append(f+n);n+=len(v)
    return np.vstack(P),np.vstack(F)
def vs(P,r,M=None,n=50,**k):
    C,R=path(P,n,r); C=C if M is None else off(C,R,M,**k); return tube(C,R,12)
# internal iliac artery: its two divisions
I='Right internal iliac artery'; a=cen(I,c(-31,972,-8)); b=cen('Right superior gluteal artery',c(-37,965,-32),3); d=cen('Right inferior gluteal artery',c(-34,953,-32),3); e=cen(I,c(-33,958,-24)); print('iliac',a,b,d,e)
add('ILP','Posterior division of right internal iliac artery',vs([e,(e+b)/2+c(0,1.5,1),b],[2.2,2.1,1.9]),AR)
add('ILA','Anterior division of right internal iliac artery',vs([cen(I,c(-33,955,-30)),(cen(I,c(-33,955,-30))+d)/2+c(0,-.8,0),d+c(0,-1.5,-1)],[2.2,2.1,1.9]),AR)
# sural arteries: from the popliteal artery behind the knee into the deep surface of the two heads of gastrocnemius
pa=cen('Right popliteal artery',c(-73,472,-40)); 
for k,h,s in (('SUM','Medial head of right gastrocnemius','medial'),('SUL','Lateral head of right gastrocnemius','lateral')):
    v=B.m(h)[0]; m1=v[np.abs(v[:,1]-440)<4].mean(0); m2=v[np.abs(v[:,1]-405)<4].mean(0); front=v[(np.abs(v[:,1]-440)<4)][:,2].max(); q=c(m1[0]*.6+pa[0]*.4,447,min(pa[2]-1,front+.5)); print(h,m1,m2,front,pa)
    add(k,f'Right {s} sural artery',vs([pa,(pa+q)/2+c(0,2,0),q,m1,m2],[1.3,1.25,1.1,.8,.4]),AR)
# mylohyoid branch of the inferior alveolar artery, beside its nerve
nv=B.m('Right nerve to mylohyoid muscle')[0]; P=[]
for z in np.linspace(nv[:,2].min()+.5,nv[:,2].max()-1.5,14): k=np.abs(nv[:,2]-z)<1.4; P.append(nv[k].mean(0))
P=np.array(P); st=cen('Right inferior alveolar artery',P[0]+c(0,6,0),3); print('mylo',P[0],P[-1],st); P=P+c(1.1,-1.0,0); add('MYL','Mylohyoid branch of right inferior alveolar artery',vs([st]+list(P),[.55,.5,.4,.28],T('Mandible') if 'Mandible' in V else None,70),AR)
# sphenopalatine artery and its branches
pb=B.m('Right palatine bone')[0]; k=(pb[:,1]>1583); print('palatine top',pb[k].min(0),pb[k].max(0)); mx=cen('Right maxillary artery',c(-27,1580,27),3); print('maxillary',mx)
N=trimesh.util.concatenate([T(x) for x in ('Ethmoid bone','Vomer','Right palatine bone','Right inferior nasal concha','Sphenoid bone','Right maxilla')])
fo=c(-11.5,1588.5,25.5); inn=c(-7.5,1587.5,25.5)
add('SPH','Right sphenopalatine artery',vs([mx,(mx+fo)/2+c(0,2,0),fo,inn],[1.0,.95,.8,.7],N,40),AR)
la=J(vs([inn,c(-7,1582,28),c(-5.5,1579.5,36),c(-5,1580.5,46),c(-5.5,1583,55)],[.55,.5,.42,.3,.2],N),vs([inn,c(-7.5,1577,27.5),c(-7.5,1569,32),c(-6.6,1566,42),c(-6.6,1567.5,52),c(-8,1569,61)],[.6,.55,.5,.4,.3,.2],N),vs([c(-7.5,1572,29.5),c(-8.5,1564,31),c(-8.5,1559.5,36)],[.4,.32,.2],N,24))
add('SPL','Posterior lateral nasal branches of right sphenopalatine artery',la,AR)
add('SPS','Posterior septal branches of right sphenopalatine artery',J(vs([inn,c(-4,1589.5,24),c(-1.9,1585,27),c(-1.7,1574,37),c(-1.7,1564,50),c(-1.8,1557.5,61)],[.6,.55,.5,.42,.32,.22],N),vs([c(-1.8,1580,31.5),c(-1.7,1580,42),c(-1.8,1582,52)],[.42,.34,.2],N,30)),AR)
# ethmoidal arteries, beside their nerves, and their branches to the nose
S=trimesh.util.concatenate([N,T('Septal nasal cartilage')]) if 'Septal nasal cartilage' in V else N
add('AEA','Right anterior ethmoidal artery',vs([c(-18,1607,42.5),c(-12,1607.2,42.5),c(-6,1605.5,46),c(-3.4,1604,54)],[.6,.58,.5,.45],N,40),AR)
add('AES','Anterior septal branches of right anterior ethmoidal artery',vs([c(-3.4,1604,54),c(-2.6,1599,57),c(-2.2,1590,60),c(-2.6,1581,66),c(-2.8,1573,72)],[.42,.4,.35,.28,.18],S),AR)
add('AEL','Anterior lateral nasal branches of right anterior ethmoidal artery',vs([c(-3.4,1604,54),c(-4.5,1598,58),c(-6,1590,62),c(-7.5,1580,65),c(-9,1573,66)],[.42,.4,.35,.28,.18],N),AR)
add('PEA','Right posterior ethmoidal artery',vs([c(-18,1607,34.6),c(-12,1607,34.6),c(-6,1605,34),c(-3.2,1603,33)],[.45,.42,.38,.34],N,40),AR)
add('PES','Septal branches of right posterior ethmoidal artery',vs([c(-3.2,1603,33),c(-2.2,1598,33),c(-1.8,1592,36),c(-1.8,1587,41)],[.32,.3,.25,.16],N),AR)
# posterior vein of the left ventricle, on the wall of the ventricle
W=T('Wall of ventricle'); cs=cen('Coronary sinus',c(33,1284,-14),4); print('sinus',cs)
if not LEFT: add('PVL','Posterior vein of left ventricle',vs([cs,cs+c(4,-5,3),c(44,1270,-6),c(52,1262,4),c(59,1258,14)],[1.2,1.15,1,.75,.4],W,60,it=150),VE)
# meniscofemoral ligaments
LM=B.m('Right lateral meniscus')[0]; PC=B.m('Right posterior cruciate ligament')[0]; FE=T('Right femur'); h=LM[(LM[:,0]>-88)&(LM[:,2]<-24)].mean(0)
for k,n,dz,t in (('MFP','Posterior meniscofemoral ligament (of Wrisberg)',-1,c(-62.5,460,-33)),('MFA','Anterior meniscofemoral ligament (of Humphrey)',1,c(-63,456,-23))):
    q=PC[np.abs(PC[:,0]+73)<1.5]; mid=c(-73,0,0); 
    y=455.5; q2=q; m=c(-73.5,q[:,1].mean()+(1 if dz<0 else -3.5),(q[:,2].min()-1.4 if dz<0 else q[:,2].max()+.6)); f,_,_=trimesh.proximity.closest_point(FE,t[None]); print(n,h,m,f[0]); add(k,f'Right {n[0].lower()+n[1:]}',(lambda C_:tube(C_[0],C_[1],14))(path([h+c(0,.5,dz*.5),m,f[0]],36,[1.5,1.0,1.7])),LG)
if LEFT: OUT=[(k,n.replace('Right ','Left ').replace('right ','left '),v*[-1,1,1],f[:,::-1],q) for k,n,v,f,q in OUT]
pickle.dump(OUT,open('ves_out'+('L' if LEFT else '')+'.pkl','wb')); print(len(OUT))
