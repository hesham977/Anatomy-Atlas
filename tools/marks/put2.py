# writes the landmarks of all vertebrae, ribs, metacarpals, metatarsals and phalanges (rep_v.pkl, rep_r.pkl) into the two bodies
import subprocess
from fem import *; from rep import C as CV,T as TV,L as LV
g=lambda f:json.loads(subprocess.check_output(['git','-C',W,'show','origin/main:'+f]))
mj=g('data-les/marks-male.json'); fj=g('data-les/marks-female.json')
for i in (3,5,6): MAP[CV(i)]=[f'VH_F_cervical_vertebra_{i}']
for i in range(1,13): MAP[TV(i)]=[f'VH_F_thoracic_vertebra_{i}']
for i in range(1,6): MAP[LV(i)]=[f'VH_F_lumbar_vertebra_{i}']
V=pickle.load(open('/home/claude/lm/rep_v.pkl','rb')); R,MV=pickle.load(open('/home/claude/lm/rep_r.pkl','rb')); O={}
for D in (V,R):
    for n,d in D.items(): O.setdefault(n,{}).update(d)
try: 
    for n,d in pickle.load(open('/home/claude/lm/rare.pkl','rb')).items(): O.setdefault(n,{}).update(d)
except FileNotFoundError: print('no rare')
r3=lambda q:[round(float(x)/1000,4) for x in q]; r2=lambda q:[round(float(x),2) for x in q]
fem_v={}; far=[]
def both(n,t,P,u,move=False):
    i=mi[n]['id']; s='r' if n.startswith('Right') or 'right' in n else ''; d,j,c,w=fem(n,P); fem_v.setdefault(n,[]).append((t,c,j))
    if d>4: far.append((n,t,round(d,1)))
    for J,b,p,nn in ((mj,i,P,u),(fj,j,c,w)):
        h=[x for x in J if x['t']==t and x['b']==b]
        if h and not move: print('dup',n,t); continue
        x=h[0] if h else {'t':t,'p':0,'b':b,'s':s}; x['p']=r3(p); x['n']=r2(nn)
        if not h: J.append(x)
for (n,t),(P,u) in MV.items(): both(n,t,P,u,True)
for n,d in O.items():
    for t,(P,u) in d.items(): both(n,t,P,u)
for f,J in (('male',mj),('female',fj)): json.dump(J,open(W+f'data-les/marks-{f}.json','w'),ensure_ascii=False,separators=(',',':')); print(f,len(J))
print('far',far); pickle.dump(fem_v,open('/home/claude/lm/fem2.pkl','wb'))
