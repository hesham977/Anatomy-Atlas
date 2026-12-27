from rep import *
SFX='^Sacrum and coccyx$'
add(T(8),'Superior vertebral notch','L',262,112); add(T(8),'Annular epiphysis','T',310,572); add(T(8),'Intervertebral surface','T',310,470); add(T(8),'Vertebral arch','B',215,300)
add(C(4),'Annular epiphysis','T',310,560); add(C(4),'Intervertebral surface','T',310,480); add(C(4),'Superior vertebral notch','L',424,212); add(C(4),'Inferior vertebral notch','L',436,322); add(C(4),'Vertebral arch','T',385,215)
COST=('Superior costal facet','Inferior costal facet','Transverse costal facet','Costal facet')
for a,b in [(4,3),(4,5),(5,6)]: carry(C(a),C(b))
carry(C(6),C(7),skip=('Anterior tubercle of transverse process',))
carry(C(4),'Axis',only=('Inferior vertebral notch','Vertebral foramen','Pedicle of vertebral arch'))
for a,b in [(8,7),(7,6),(6,5),(5,4),(4,3),(3,2),(2,1),(8,9),(9,10),(10,11),(11,12)]: carry(T(a),T(b),skip=COST)
for a,b in [(3,2),(2,1),(3,4),(4,5)]: carry(L(a),L(b))
carry(L(1),T(12),only=('Mammillary process','Accessory process'))
# joint facets by contact: articular processes
chain=[C(i) for i in range(3,8)]+[T(i) for i in range(1,13)]+[L(i) for i in range(1,6)]
for i,n in enumerate(chain):
    H=have(n)
    if 'Inferior articular facet of vertebra' in H and i>=17: continue      # lumbar: carried
    # the facet is the front of the inferior articular process: straight through the process from its back
    p=H['Inferior articular process']; _,u,_=snap(n,p); d=-u; d=d/np.linalg.norm(d); hit=[]
    for dd in (d,(d+[0,0,1])/np.linalg.norm(d+[0,0,1]),np.array([0,-.35,1])/np.linalg.norm([0,-.35,1])):
        loc,_,tr=q(n).ray.intersects_location([p+dd*.4],[dd]); k=np.linalg.norm(loc-p,axis=1) if len(loc) else np.array([])
        if len(k): a=k.argmin(); hit.append((k[a],loc[a],q(n).face_normals[tr[a]]))
    hit=[h for h in hit if h[0]>1.2] or hit; a=min(hit,key=lambda h:h[0]); NEW.setdefault(n,{})['Inferior articular facet of vertebra']=(a[1],a[2]); print(n[:9],round(a[0],1),a[2].round(1),end='; ')
# ribs: facets of the bodies and of the transverse processes
for n in range(1,13):
    H=have(T(n)); tp=H['Transverse process']; v=q(T(n)).vertices; r=RB(n); k=NEW.setdefault(T(n),{}); yc=(v[:,1][v[:,2]>np.median(v[:,2])]).mean(); mid=lambda P,x=tp[0]*.62:P[:,0]>x
    if n!=1 and n!=8: cont(T(n),'Costal facet' if n>=10 else 'Superior costal facet',r,box=lambda P,x=tp[0]*.62:P[:,0]>x)
    if n<=10 and n not in(1,8): cont(T(n),'Transverse costal facet',r,box=lambda P,x=tp[0]*.62:P[:,0]<=x)
    if n<=8 and n!=8: cont(T(n),'Inferior costal facet',RB(n+1),box=lambda P,x=tp[0]*.62:P[:,0]>x)
for t in ('Costal facet',): NEW.get(T(12),{}).pop(t,None)
for b,f in FIT.items(): print(b,f,end='; ')
pickle.dump(NEW,open('/home/claude/lm/rep_v.pkl','wb')); print('\n',{n:len(v) for n,v in NEW.items()})
g=lambda n,s:('^'+re.escape(n)+'$',s,None,list(have(n).items()),n.split()[0][:3]+' '+str(s)[:1])
sheet('/tmp/r1.jpg',[g(n,'U') for n in chain[:17]]+[g(T(6),(-.5,-.4,1))],6)
