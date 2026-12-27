"""writes the new points (jn1 joints and sutures, jn2 sulci, jn3 bone points, and joints between two existing points) into both bodies"""
import sys; sys.path.insert(0,'/home/claude/lm'); import subprocess,os
from fem import *; import fem as FE
from rep import C as CV,T as TV,L as LV
for i in (3,5,6): MAP[CV(i)]=[f'VH_F_cervical_vertebra_{i}']
for i in range(1,13): MAP[TV(i)]=[f'VH_F_thoracic_vertebra_{i}']
for i in range(1,6): MAP[LV(i)]=[f'VH_F_lumbar_vertebra_{i}']
os.chdir('/home/claude/fine'); import jn, jn2
g=lambda f:json.loads(subprocess.check_output(['git','-C',W,'show','origin/main:'+f])); J={'m':g('data-les/marks-male.json'),'f':g('data-les/marks-female.json')}; n0={k:len(v) for k,v in J.items()}
r3=lambda q:[round(float(x)/1000,4) for x in q]; r2=lambda q:[round(float(x),2) for x in q]
def put(sx,t,p,b,s,n):
    if any(x['t']==t and x['b']==b for x in J[sx]): print('dup',sx,t); return
    J[sx].append({'t':t,'p':r3(p),'b':b,'s':s,'n':r2(n)})
P1=pickle.load(open('jn1.pkl','rb')); P2=pickle.load(open('jn2.pkl','rb')); P3=pickle.load(open('jn3.pkl','rb'))
sd=lambda h:'r' if 'ight' in h else ''
for (sx,t),(p,v,i,lo,h,_) in P1.items():
    if re.search('costovertebral|costotransverse|Median atlanto',t) or (sx=='f' and 'Lumbosacral' in t): continue
    put(sx,t,p,i,sd(h),v)
# sulci: right as computed, left computed on the left parts
for (sx,t),(p,v,i,lo,h,_) in P2.items(): put(sx,t,p,i,'r',v)
MD={'L':'M','M':'L'}; Lf=lambda n:'Left'+n[5:] if n.startswith('Right') else 'Right'+n[4:]
for sx in 'mf':
    for n,h,o,d,k in jn2.J:
        if 'Longitudinal' in n: continue
        p,v,i,lo,_=jn.meet(sx,Lf(h),Lf(o),''.join(MD.get(c,c) for c in d),**k); q=P2[sx,n][0]
        if np.linalg.norm(p*[-1,1,1]-q)>14: print('left/right differ',sx,n,np.round(p),np.round(q))
        put(sx,n,p,i,'',v)
# bone points
for b in {b for b,_ in P3}:
    if b not in MAP and 'H_'+mi[b]['id'] not in fi: MAP[b]=[x['id'] for x in jn.parts('f',b)]; print('map',b,MAP[b],[i in fi for i in MAP[b]])
far=[]
for (b,t),(p,n) in P3.items():
    if 'Palatovaginal' in t: continue
    put('m',t,p,mi[b]['id'],sd(b),n); d,j,c,w=fem(b,p); put('f',t,c,j,sd(b),w)
    if d>4: far.append((b,t,round(d,1)))
print('far',far)
# joints and foramina between two points that are there already
for sx in 'mf':
    I=jn.BB[sx].I; by={}
    for x in J[sx][:n0[sx]]:
        if x['b'] in I: by[I[x['b']]['id'],x['t']]=x
    ID=lambda n:[x['id'] for x in jn.parts(sx,n)]
    def get(n,*T):
        for t in T:
            for i in ID(n):
                if (i,t) in by: return np.array(by[i,t]['p'])*1000,np.array(by[i,t]['n']),i
        return None
    miss=[]
    def mid(t,a,b,d=None):
        if a is None or b is None: miss.append(t); return
        p=(a[0]+b[0])/2; gap=np.linalg.norm(a[0]-b[0])
        if gap>22: miss.append((t,'gap %.0f'%gap)); return
        put(sx,t,p,a[2],by_side.get(t,''),d if d is not None else a[1])
    by_side={}
    def same(a,b,n):
        if not(a and b): return b
        c=np.vstack([jn.BB[sx].m(x)[0] for x in jn.parts(sx,n)])[:,0]; c=(c.min()+c.max())/2
        return (np.array([2*c-b[0][0],b[0][1],b[0][2]]),b[1],b[2]) if (a[0][0]-c)*(b[0][0]-c)<0 else b
    N=[n for n,_ in jn.COL]; K=[k for _,k in jn.COL]
    for i in range(1,len(N)):
        if i+1<len(N):
            t=f'Zygapophysial (facet) joint {K[i]}–{K[i+1]}'; A=get(N[i],'Inferior articular facet of vertebra','Inferior articular process'); B_=get(N[i+1],'Superior articular facet of vertebra','Superior articular process of vertebra','Superior articular process'); 
            B_=same(A,B_,N[i])
            mid(t,A,B_,(0,0,-1))
            t=f'Intervertebral foramen {K[i]}–{K[i+1]}'; A=get(N[i],'Inferior vertebral notch'); B_=get(N[i+1],'Superior vertebral notch','Superior articular process of vertebra')
            B_=same(A,B_,N[i])
            mid(t,A,B_,(-1 if A and A[0][0]<0 else 1,0,0))
    x=get('Atlas','Facet for dens'); y=get('Axis','Anterior articular facet of dens axis'); mid('Median atlanto-axial joint',x,y,(0,1,0))
    for i in range(1,13):
        o=jn.O[i]; r=f'Right {o.lower()} rib'; a=get(r,'Articular facets of head of rib','Articular facet of head of rib','Head of rib'); 
        if a: put(sx,f'Joint of head of {o.lower()} rib (costovertebral)',a[0],a[2],'r',a[1])
        else: miss.append(r)
        if i<11:
            a=get(r,'Articular facet of tubercle of rib','Tubercle of rib')
            if a: put(sx,f'{o} costotransverse joint',a[0],a[2],'r',a[1])
            else: miss.append((r,'tub'))
    for i in range(1,8):
        o=jn.O[i]; a=get('Manubrium of sternum' if i==1 else 'Body of sternum',f'{o} costal notch') or get('Manubrium of sternum',f'{o} costal notch')
        if a: put(sx,'First sternocostal joint (synchondrosis)' if i==1 else f'{o} sternocostal joint',a[0],a[2],'',a[1])
        else: miss.append(('notch',i))
    print(sx,'missing',miss)
# xiphisternal joint
p,v,i,lo,_=jn.meet('m','Body of sternum','Xiphoid process','F'); put('m','Xiphisternal joint',p,i,'',v)
for k,f in (('m','male'),('f','female')): json.dump(J[k],open(W+f'data-les/marks-{f}.json','w'),ensure_ascii=False,separators=(',',':')); print(f,n0[k],'->',len(J[k]))
