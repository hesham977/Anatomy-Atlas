from rep import *
# ribs
PT={2:((62,120),(120,110),(225,90),(120,72),(400,112)),3:((40,95),(100,95),(200,95),(100,42),(430,115)),4:((55,75),(120,92),(200,80),(125,27),(450,140)),5:((65,70),(125,70),(200,105),(130,38),(470,150)),
7:((85,70),(145,85),(205,130),(140,33),(510,260)),8:((95,70),(135,80),(180,110),(140,45),(500,300)),9:((115,60),(140,82),(215,140),(157,57),(480,300)),10:((135,60),(170,112),(235,165),(180,87),(480,290)),11:((125,70),None,None,None,(470,330)),12:((None),None,None,None,None)}
NM=('Head of rib','Neck of rib','Tubercle of rib','Crest of neck of rib','Angle of rib')
for n,L_ in PT.items():
    for t,p in zip(NM,L_ or ()):
        if p: add(RB(n),t,'B',p[0],p[1],(0,0,400))
MOVED={(RB(6),'Crest of neck of rib'):pick('^'+RB(6)+'$','B',95,30)}
for a,b in [(6,5),(5,4),(4,3),(3,2),(6,7),(7,8),(8,9),(9,10),(10,11),(11,12)]: carry(RB(a),RB(b),only=('Body of rib',))
v=q(RB(12)).vertices; m=v[v[:,0]>v[:,0].max()-7].mean(0); NEW[RB(12)]['Head of rib']=snap(RB(12),m+[0,0,-8])[:2]
for n in range(1,13):
    cont(RB(n),'Articular facets of head of rib' if 2<=n<=9 else 'Articular facet of head of rib',T(n),box=lambda P:P[:,0]>P[:,0].max()-9)
    if 2<=n<=9 and n!=6: P,u=NEW[RB(n)]['Articular facets of head of rib']; NEW[RB(n)]['Crest of head of rib']=snap(RB(n),P+[0,3.,0])[:2]
    if n<=10 and n!=6:
        tb=NEW[RB(n)].get('Tubercle of rib',(have(RB(n)).get('Tubercle of rib'),))[0]; cont(RB(n),'Articular facet of tubercle of rib',T(n),box=lambda P,tb=tb:np.linalg.norm(P-tb,axis=1)<13)
for n in list(range(2,12)):
    H=have(RB(n)); a=H['Angle of rib']; h=H['Head of rib']; d=a-h; d[1]=0; d/=np.linalg.norm(d); v=q(RB(n)).vertices; s=(v-a)@d; k=np.abs(s-9)<4; r=v[k&(np.linalg.norm(v-a,axis=1)<30)]; lo=r[r[:,1]<np.quantile(r[:,1],.35)]; c=lo[np.argmin(np.hypot(lo[:,0],lo[:,2]-30))]
    if n!=6: NEW[RB(n)]['Costal groove']=snap(RB(n),c)[:2]
add(RB(1),'Body of rib','T',120,330)
NEW.pop(RB(6),None)
# long bones of hand and foot: along the axis
def axis(n,prox): 
    v=q(n).vertices; c=v.mean(0); a=np.linalg.svd(v-c,full_matrices=False)[2][0]; pc=q(prox).vertices.mean(0)
    if (pc-c)@a>0: a=-a
    s=(v-c)@a; return c,a,s.min(),s.max()
def at(n,prox,t,f,side):
    c,a,lo,hi=axis(n,prox); s=lo+(hi-lo)*f; v=q(n).vertices; k=np.abs((v-c)@a-s)<(hi-lo)*.05; m=v[k].mean(0); d=np.array(side,float); d-=a*(d@a); d/=np.linalg.norm(d)
    loc,_,tr=q(n).ray.intersects_location([m+d*60],[-d]); i=np.linalg.norm(loc-(m+d*60),axis=1).argmin(); H=have(n)
    if t not in H: NEW.setdefault(n,{})[t]=(loc[i],q(n).face_normals[tr[i]])
def tip(n,prox,t):
    c,a,lo,hi=axis(n,prox); v=q(n).vertices; i=((v-c)@a).argmax(); P,u,_=snap(n,v[i]); NEW.setdefault(n,{}).setdefault(t,(P,u))
wr='Right capitate'; ft='Right cuboid bone'
for i,o in enumerate(['first','second','third','fourth','fifth']):
    n=f'Right {o} metacarpal bone'; [at(n,wr,t,f,(0,0,1)) for t,f in (('Metacarpal base',.05),('Body of metacarpal bone',.5),('Head of metacarpal bone',.93))]
    n=f'Right {o} metatarsal bone'; [at(n,ft,t,f,(0,1,0)) for t,f in (('Base of metatarsal bone',.06),('Body of metatarsal bone',.5),('Head of metatarsal bone',.93))]
for hand,L_ in ((1,['thumb','index finger','middle finger','ring finger','little finger']),(0,['big toe','second toe','third toe','fourth toe','little toe'])):
    w='hand' if hand else 'foot'; sd=(0,0,1) if hand else (0,1,0)
    for i,d in enumerate(L_):
        o=['first','second','third','fourth','fifth'][i]; mc=f'Right {o} meta{"carpal" if hand else "tarsal"} bone'
        P=[f'Proximal phalanx of right {d}']+([f'Middle phalanx of right {d}'] if i else [])+[f'Distal phalanx of right {d}']
        for k,n in enumerate(P):
            if n not in mi: print('NO',n); continue
            pr=mc if k==0 else P[k-1] if P[k-1] in mi else P[0]
            at(n,pr,f'Base of phalanx of {w}',.07,sd); at(n,pr,f'Body of phalanx of {w}',.5,sd)
            if k<len(P)-1: at(n,pr,f'Head of phalanx of {w}',.88,sd); tip(n,pr,f'Trochlea of phalanx of {w}')
            else: at(n,pr,f'Tuberosity of distal phalanx of {w}',.95,sd)
pickle.dump((NEW,MOVED),open('/home/claude/lm/rep_r.pkl','wb')); print({n:len(v) for n,v in NEW.items()})
g=lambda n,s:('^'+re.escape(n)+'$',s,None,list(have(n).items()),n.replace('Right ','')[:5]+' '+str(s)[:1])
g2=lambda n:('^'+RB(n)+'$','B',(0,0,400),list(have(RB(n)).items()),RB(n)[6:9])
sheet('/tmp/r2.jpg',[g2(n) for n in (2,3,4,5,7,8,9,10,11,12)]+[g(RB(4),'U'),g(RB(9),'U')],4)
