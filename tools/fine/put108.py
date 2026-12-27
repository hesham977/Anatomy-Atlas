"""small named points of ui108: male positions from the shape of the part, female through the matching surface (fem)"""
import sys; sys.path.insert(0,'/home/claude/lm')
import jn; from jn import *; import fem as FE
from fem import fem,MAP,mi,fi
import subprocess
W='/home/claude/w/Anatomy-Atlas/'; J={k:json.loads(subprocess.check_output(['git','-C',W,'show',f'HEAD:data-les/marks-{f}.json'])) for k,f in (('m','male'),('f','female'))}; PT={}
B0=BB['m']; F0=BB['f']; NM={x['id']:x['n'] for x in B0.X}
def put(sx,t,p,b,s,n):
    n=np.array(n,float); n/=np.linalg.norm(n); J[sx]=[x for x in J[sx] if not(x['t']==t and x['b']==b)]
    J[sx].append({'t':t,'p':[round(float(v)/1000,4) for v in p],'b':b,'s':s,'n':[round(float(v),2) for v in n],'j':2 if b.startswith(('FJ3','H_FJ3')) or 'vertebra' in b or 'sacrum' in b else 1}); PT.setdefault((sx,t),[]).append((np.array(p),b,n))
T={}
def tm(sx,i):
    if (sx,i) not in T: T[sx,i]=trimesh.Trimesh(*BB[sx].m(i),process=False)
    return T[sx,i]
def snap(sx,i,q,n=None,wt=(1,1,1),c0=.2):
    m=tm(sx,i); C=m.triangles_center; k=np.arange(len(C))
    if n is not None: n=np.array(n,float); n/=np.linalg.norm(n); k=np.where(m.face_normals@n>c0)[0]
    j=k[np.argmin((((C[k]-q)*wt)**2).sum(1))]; return C[j],m.face_normals[j]
far=[]
def fem2(i,b,p,v):
    if 'H_'+i not in F0.I and b in mi:
        if b not in MAP: MAP[b]=[x['id'] for x in jn.parts('f',b)]
        return fem(b,p)
    j='H_'+i if 'H_'+i in F0.I else i if i in F0.I else next(x['id'] for x in F0.X if x['n']==b); A,B=B0.m(i)[0],F0.m(j)[0]
    if len(A)==len(B):
        d,k=cKDTree(A).query(p,k=6); w=1/(d+.05); q=p+((B[k]-A[k])*w[:,None]).sum(0)/w.sum(); kind='same'
    else:
        if b in mi:
            if b not in MAP: MAP[b]=[x['id'] for x in jn.parts('f',b)]
            return fem(b,p)
        q=(p-(A.min(0)+A.max(0))/2)/(A.max(0)-A.min(0))*(B.max(0)-B.min(0))+(B.min(0)+B.max(0))/2; kind='box'
    c,u=snap('f',j,q,v,c0=0); print('  ',b,kind,np.linalg.norm(c-q).round(1)); return np.linalg.norm(c-q),j,c,u
def add(t,i,q,n=None,off=0,nn=None,fq=None,wt=(1,1,1),s=None,c0=.2,host_f=None):
    """q: target near the male part i; off: distance in front of the surface (spaces, thin layers)"""
    p,u=snap('m',i,np.array(q,float),n,wt,c0); v=np.array(nn if nn is not None else (n if n is not None else u),float); v/=np.linalg.norm(v); b=NM[i]; sd=s if s is not None else('r' if 'ight' in b else '')
    put('m',t,p+v*off,i,sd,v)
    if fq is not None: j,qf=fq; c,w=snap('f',j,np.array(qf,float),n,wt,c0); d=0
    else:
        d,j,c,w=fem2(i,b,p,v)
    put('f',t,c+v*off,j,sd,v); 
    if d>4: far.append((t,round(d,1)))
mk=lambda sx,t,b:next(np.array(x['p'])*1000 for x in J[sx] if x['t']==t and x['b']==b)
V=lambda i:B0.m(i)[0]; VF=lambda i:F0.m(i)[0]
# diaphragm: opening for the aorta, under the median arcuate ligament
for sx,i in(('m','FJ3131'),('f','H_FJ3131')):
    v=BB[sx].m(i)[0]; a=BB[sx].m('FJ1932' if sx=='m' else 'VH_F_descending_aorta_b')[0]; top=a[a[:,1]>a[:,1].max()-8].mean(0); print('aorta top',sx,top.round(), v[:,1].min().round())
# nutrient foramina (Patake 1977; Mysorekar 1979; Donders 2020; Gray)
def shaft(i,f=.5):
    v=V(i); c=v.mean(0); a=np.linalg.svd(v-c,full_matrices=False)[2][0]; a=a if a[1]>0 else -a; t=(v-c)@a; return c,a,v,t,t.min()+(t.max()-t.min())*f
mc=[V(f'FJ33{k}').mean(0) for k in(50,52,54,56,58)]; ph=[V(k).mean(0) for k in('FJ3322','FJ3325','FJ3326','FJ3323')]
uln=lambda c,a,n:(lambda e:e/np.linalg.norm(e))((n-c)-a*((n-c)@a))
c,a,v,t,h=shaft('FJ3352',.55); u=uln(c,a,mc[2]); add('Nutrient foramen of second metacarpal bone','FJ3352',c+a*h+u*6,u)
MID={'FJ3325':'FJ3306','FJ3326':'FJ3292'}
for i,nx,nm in(('FJ3325',ph[2],'middle'),('FJ3326',ph[3],'ring')):
    c,a,v,t,h=shaft(i,.5); u=uln(c,a,nx); add(f'Nutrient foramen of proximal phalanx',i,c+a*h+u*6,u)
s=V('FJ3384'); add('Nutrient foramen of scapula','FJ3384',(-105,1397,-62),(0,.35,-1))
h=V('FJ3152'); add('Nutrient foramen of ilium','FJ3152',(-52,966,-20),(1,.3,.5))
# thumb
i=next(x['id'] for x in B0.X if x['n']=='Proximal phalanx of right thumb'); c,a,v,t,h=shaft(i,.0); 
m1=V('FJ3350').mean(0); base=c+a*(t.max() if np.linalg.norm(c+a*t.max()-m1)<np.linalg.norm(c+a*t.min()-m1) else t.min()); ax_=c-base; ax_/=np.linalg.norm(ax_); u=uln(c,ax_,mc[1]+(ph[0]-mc[1])*.3); add('Ulnar tubercle of base of proximal phalanx of thumb',i,base+ax_*4+u*9,u)
# rectus sheath: arcuate line midway between umbilicus and pubic symphysis, behind the muscle
for sx in 'mf':
    r='ZA_Rectus_abdominis_muscle_R'; v=BB[sx].m(r)[0]; lo,hi=v[:,1].min(),v[:,1].max(); print('rectus',sx,v.min(0).round(),v.max(0).round())
for t,k in(('Arcuate line of rectus sheath (linea arcuata)',.0),):
    q=[]
    for sx in 'mf':
        v=BB[sx].m('ZA_Rectus_abdominis_muscle_R')[0]; lo,hi=v[:,1].min(),v[:,1].max(); y=lo+(hi-lo)*.21; b=v[np.abs(v[:,1]-y)<6]; q.append([(b[:,0].min()+b[:,0].max())/2,y,b[:,2].min()-5])
    add(t,'ZA_Rectus_abdominis_muscle_R',q[0],(0,0,-1),1,fq=('ZA_Rectus_abdominis_muscle_R',q[1]))
exec(open('/home/claude/fine/put108b.py').read())
print('far',far)
if '--write' in sys.argv:
    for k,f in (('m','male'),('f','female')): json.dump(J[k],open(W+f'data-les/marks-{f}.json','w'),ensure_ascii=False,separators=(',',':')); print(f,len(J[k]))
json.dump({f'{a}|{b}':[[*map(float,p)] for p,_,_ in v] for (a,b),v in PT.items()},open('/tmp/pt108.json','w'))
