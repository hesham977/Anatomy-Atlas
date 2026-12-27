# the same landmarks on every vertebra, rib, metacarpal, metatarsal and phalanx: carried from bone to neighbouring bone, joint facets from the contact with the rib
import sys; sys.path.insert(0,'/home/claude/lm')
from fem import *; import lm
W_='/home/claude/w/Anatomy-Atlas/'
O=['','First','Second','Third','Fourth','Fifth','Sixth','Seventh','Eighth','Ninth','Tenth','Eleventh','Twelfth']
C=lambda n:{1:'Atlas',2:'Axis',7:'Seventh cervical vertebra (vertebra prominens)'}.get(n,O[n]+' cervical vertebra'); T=lambda n:O[n]+' thoracic vertebra'; L=lambda n:O[n]+' lumbar vertebra'; RB=lambda n:f'Right {O[n].lower()} rib'
NEW={}      # bone -> {name: (point, normal)}
Q=lambda n:trimesh.Trimesh(*raw(mi[n]),process=False)
_q={}
def q(n):
    if n not in _q: _q[n]=Q(n)
    return _q[n]
def snap(n,P):
    c,d,t=trimesh.proximity.closest_point(q(n),P[None]); return c[0],np.array(q(n).face_normals[t[0]]),float(d[0])
def have(n): r={t:p for t,p in old(n)}; r.update({t:v[0] for t,v in NEW.get(n,{}).items()}); return r
FIT={}
def carry(a,b,skip=(),only=None):
    """landmarks of bone a onto bone b"""
    A=q(a).sample(9000,seed=1); B=q(b).sample(9000,seed=2); P,e=rbf_icp(A,B); FIT[b]=(a,round(float(np.mean(cKDTree(B).query(P)[0])),2),round(float(np.mean(cKDTree(P).query(B)[0])),2)); k=cKDTree(A); H=have(b)
    for t,p in have(a).items():
        if t in H or t in skip or (only and t not in only): continue
        d,j=k.query(p,k=12); w=1/(d+.05); g=p+((P[j]-A[j])*w[:,None]).sum(0)/w.sum(); c,u,dd=snap(b,g); NEW.setdefault(b,{})[t]=(c,u)
        if dd>3: print('  far',b,t,round(dd,1))
def add(n,t,side,x,y,crop=None):
    P,u=pick('^'+re.escape(n)+'$',side,x,y,crop); NEW.setdefault(n,{})[t]=(P,u)
def cont(n,t,other,**k):
    P,u,d=contact('^'+re.escape(n)+'$','^'+re.escape(other)+'$',**k); NEW.setdefault(n,{})[t]=(P,u)
    if d>2.5: print('  gap',n,t,round(d,1))
if __name__=='__main__':
    # what the model vertebrae still lack
    add(T(8),'Superior vertebral notch','L',262,112); add(T(8),'Annular epiphysis','T',310,585); add(T(8),'Intervertebral surface','T',310,470); add(C(4),'Annular epiphysis','T',310,585); add(C(4),'Intervertebral surface','T',310,480)
    sheet('/tmp/r0.jpg',[('^'+re.escape(n)+'$',s,None,[(t,v) for t,v in have(n).items()]) for n in (T(8),C(4),L(3)) for s in 'LTB'],3)
