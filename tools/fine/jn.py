"""joints, sutures, intervertebral foramina and sulci as named points: the place where two parts meet, at the rim that faces the reader"""
from br import *; from scipy.spatial import cKDTree
BB={'m':Bd('dm'),'f':Bd('df')}; G='/home/claude/w/Anatomy-Atlas/data-les/'
O=['','First','Second','Third','Fourth','Fifth','Sixth','Seventh','Eighth','Ninth','Tenth','Eleventh','Twelfth']
C=lambda i:'Atlas' if i==1 else 'Axis' if i==2 else 'Seventh cervical vertebra (vertebra prominens)' if i==7 else O[i]+' cervical vertebra'
T=lambda i:O[i]+' thoracic vertebra'; Lm=lambda i:O[i]+' lumbar vertebra'
COL=[(C(i),f'C{i}') for i in range(1,8)]+[(T(i),f'T{i}') for i in range(1,13)]+[(Lm(i),f'L{i}') for i in range(1,6)]
IDS={k:f'VH_F_{r}_vertebra_{i}' for r,g,n in(('cervical',C,7),('thoracic',T,12),('lumbar',Lm,5)) for i in range(1,n+1) for k in[g(i)]}
FM={'Right hip bone':['Right ilium (compact bone)','Right ischium (compact bone)','Right pubis (compact bone)'],'Body of sternum':['Sternum'],'Xiphoid process':['Sternum'],'Sacrum and coccyx':['Sacrum'],
 'Right femur':['Right femur','Medial condyle of right femur (sup)','Lateral condyle of right femur (sup)','Medial condyle of right femur (inf)','Lateral condyle of right femur (inf)','Lateral condyle of right femur (frontal)','Patellar surface of right femur']}
def parts(sx,n):
    Bx=BB[sx]
    if sx=='m': return [Bx.I.get(n) or Bx.N[n]] if n!='Sacrum and coccyx' else [Bx.N[n]]
    if n in IDS and IDS[n] in Bx.I: return [Bx.I[IDS[n]]]
    return [Bx.N[k] for k in FM.get(n,[n])]
_s={}
def smp(sx,x):
    k=(sx,x['id'])
    if k not in _s: m=trimesh.Trimesh(*BB[sx].m(x),process=False); _s[k]=np.asarray(m.sample(int(min(60000,max(4000,m.area*3))),seed=1)); _s[k]=_s[k][:]
    return _s[k]
DR={'F':(0,0,1),'B':(0,0,-1),'L':(-1,0,0),'M':(1,0,0),'T':(0,1,0),'U':(0,-1,0)}
def dirv(s): v=sum(np.array(DR[c],float) for c in s); return v/np.linalg.norm(v)
def meet(sx,A,Bn,dr,tol=1.6,box=None,pen=.45):
    PA=parts(sx,A); PB=parts(sx,Bn); b=np.vstack([smp(sx,x) for x in PB]); kt=cKDTree(b); a=np.vstack([smp(sx,x) for x in PA]); own=np.concatenate([[i]*len(smp(sx,x)) for i,x in enumerate(PA)])
    if box is not None: k=box(a); a=a[k]; own=own[k]
    d,j=kt.query(a); lo=np.quantile(d,.0005); k=d<lo+tol; a,d,j,own=a[k],d[k],j[k],own[k]; v=dirv(dr); mid=(a+b[j])/2; ce=np.median(mid,0); e=mid-ce; s=e@v-pen*np.linalg.norm(e-np.outer(e@v,v),axis=1); i=np.argmax(s); return mid[i],v,PA[own[i]]['id'],float(lo),mid
