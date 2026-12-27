# third review: every muscle only on the bones and levels that Gray, Moore and Snell give, and the missing levels added on the named process
import re,numpy as np
from scipy.spatial import cKDTree
O='first second third fourth fifth sixth seventh eighth ninth tenth eleventh twelfth'.split()
def lv(r,k): return '(?i)^(?!.*left).*\\b('+'|'.join(O[i-1] for i in r)+') '+k
R_=lambda a,b:range(a,b+1); TV='thoracic vertebra'; CV='cervical vertebra'; LV='lumbar vertebra'; RB='rib'; CC='costal cartilage'
OK={('cerv','Iliocostalis cervicis','i'):lv(R_(4,6),CV),('cerv','Levator scapulae','o'):lv(R_(3,4),CV),('cerv','Scalenus anterior','o'):lv(R_(3,6),CV),('cerv','Scalenus posterior','o'):lv(R_(4,6),CV),
('cerv','Semispinalis capitis','o'):lv(R_(4,7),CV),('cerv','Longus capitis','o'):lv(R_(3,6),CV),('cerv','Semispinalis cervicis','i'):lv(R_(3,5),CV),('lumb','Quadratus lumborum','i'):lv(R_(1,4),LV),
('ribs','Diaphragm','o'):lv(R_(7,12),'(rib|costal)'),('ribs','Longissimus thoracis','i'):lv(R_(3,12),RB),('ribs','Transversus abdominis','o'):lv(R_(7,12),'(rib|costal)'),
('hand','Adductor pollicis','i'):'thumb',('hand','Extensor digitorum','i'):'(Middle|Distal)',('foot','Adductor hallucis, oblique head','o'):'metatarsal',('foot','Flexor digitorum longus','i'):'Distal',('foot','Plantaris','i'):'calcaneus',
('skull','Longus capitis','i'):'Occipital',('skull','Obliquus capitis superior','i'):'Occipital',('skull','Rectus capitis posterior minor','i'):'Occipital',('skull','Procerus','o'):'^Right nasal'}
FACES=[None]
def rules(sc,V,Nn,B,R):
    n=len(V); Z=lambda:np.zeros(n,bool); has=lambda rx:np.array([bool(re.search(rx,x)) for x in B]); X=np.unique(B)
    def add(k,s): R[k]=R.get(k,Z())|s
    def take(k,rx): 
        if k in R: R[k]=R[k]&~has(rx)
    def spot(k,ok,p,r,nr=None,c=.15):
        i=np.nonzero(ok&((Nn@nr>c) if nr is not None else True))[0]; p=np.atleast_2d(np.array(p,float)); j=np.unique(i[cKDTree(V[i]).query(p)[1]]); d,q=cKDTree(V[j]).query(V); add(k,ok&(d<r)&((Nn[j][q]*Nn).sum(1)>.1))
    def line(p,m=14): p=np.array(p,float); return np.vstack([p[i]+(p[i+1]-p[i])*t for i in range(len(p)-1) for t in np.linspace(0,1,m)]) if len(p)>1 else p
    if sc=='hand' and ('Adductor pollicis','i') in R: pass
    if sc=='foot':
        k=('Adductor hallucis, oblique head','o'); s=R[k]&has('cuboid'); add(('Flexor hallucis brevis','o'),s)
    if sc=='skull':
        k=('Nasalis','o'); s=R.pop(k); add(('Procerus','o'),s)
    if sc=='ribs':
        k=('Iliocostalis thoracis','i'); lo=has(lv(R_(7,12),RB)); s=R[k]; R[k]=s&~lo; up=has(lv((8,11,12),RB)); add(('Iliocostalis lumborum','i'),s&up); add(('Iliocostalis thoracis','o'),s&lo&~up); R.pop(('Pectoralis major, abdominal part','o'),0)
    for (s_,a,r),rx in OK.items():
        if s_==sc and (a,r) in R: R[(a,r)]&=has(rx)
    # spinous processes: from the tip forwards, superficial muscle first; the right side
    if sc in('cerv','thor','lumb'):
        SP=[('Semispinalis cervicis','i',{'cerv':(3,4,5)},0),('Trapezius, middle fibres','o',{'cerv':(7,),'thor':(1,2,3)},0),('Trapezius, lower fibres','o',{'thor':R_(4,12)},0),('Rhomboid minor','o',{'cerv':(7,),'thor':(1,)},1),('Rhomboid major','o',{'thor':R_(2,5)},1),('Latissimus dorsi','o',{'thor':R_(7,12),'lumb':R_(1,5)},{'thor':1,'lumb':0}),
        ('Serratus posterior superior','o',{'cerv':(7,),'thor':(1,2,3)},2),('Serratus posterior inferior','o',{'thor':(11,12),'lumb':(1,2)},{'thor':2,'lumb':1}),('Splenius capitis','o',{'cerv':(7,),'thor':(1,2,3)},3),('Splenius cervicis','o',{'thor':R_(3,6)},{3:4,4:2,5:2,6:1})]
        kd={'cerv':CV,'thor':TV,'lumb':LV}[sc]
        for a,r,w,la in SP:
            R.pop((a,r),0)
            for q in w.get(sc,()):
                b=has(lv((q,),kd)); W=V[b]; m=np.abs(W[:,0])<5; t=W[m][W[m][:,2].argmin()]; l=la if not isinstance(la,dict) else la.get(sc,la.get(q,0)); g=3.3 if sc!='lumb' else 6
                near=W[(np.abs(W[:,0])<4)&(np.linalg.norm(W-t,axis=1)<24)&(np.linalg.norm(W-t,axis=1)>16)]; near=near[near[:,2]>t[2]+6]; ax=near.mean(0)-t; ax[0]=0; ax/=np.linalg.norm(ax); al=(V-t)@ax; s=b&(V[:,0]<-.2)&(al>g*l-(1 if l else 9))&(al<g*(l+1)-.6)&(al<20)
                add((a,r),s)
    if sc=='thor':
        k=('Semispinalis capitis','o'); R.pop(k,0)
        for q in R_(1,6):
            b=has(lv((q,),TV)); W=V[b]; t=W[W[:,0].argmin()]; spot(k,b,[t+[4.5,1.5,-3]],2.4,np.array([0,.3,-1.]))
    if sc=='lumb':
        b=has(lv((3,),LV)); W=V[b]; spot(('Quadratus lumborum','i'),b,[W[W[:,0].argmin()]+[2.5,0,2]],3.2,np.array([-.4,0,1.]))
    # longus colli: no mesh in the source, put on the fronts of the bodies and the tubercle that the books name
    body=lambda b:(lambda W:W[(np.abs(W[:,0]+5)<1.6)])(V[b&(Nn[:,2]>.5)])
    def front(k,b,r,x=-5):
        i=np.nonzero(b&(Nn[:,2]>.4)&(np.abs(V[:,0]-x)<2))[0]; W=V[i]; z=W[:,2]; f=W[z>z.max()-7]; y0,y1=np.percentile(f[:,1],[25,75]); spot(k,b,line([(x,y0,z.max()),(x,y1,z.max())]),r,np.array([0,0,1.]),.3)
    if sc=='axis': front(('Longus colli','i'),has('Axis'),2.4,-4)
    if sc=='atlas': i=np.nonzero((np.abs(V[:,0]+1.5)<2))[0]; t=V[i][V[i][:,2].argmax()]; spot(('Longus colli','i'),has('Atlas'),[t+[-2,-1,0]],2.6)
    if sc=='cerv':
        for q in(3,4,5,6):
            b=has(lv((q,),CV))&(V[:,0]<-13); W=V[b]; a=W[(W[:,2]-.25*W[:,0]).argmax()]; po=W[(-W[:,0]-.6*W[:,2]).argmax()]
            if q<5: spot(('Longus capitis','o'),b,[a+[2.2,0,.5]],2.2)
            if q==3: spot(('Scalenus anterior','o'),b,[a+[-1.5,-1.5,-.5]],1.9)
            if q>4: spot(('Iliocostalis cervicis','i'),b,[po+[1,1,-2]],2)
        for q in(3,4): front(('Longus colli','i'),has(lv((q,),CV)),2.4)
        for q in(5,6,7): front(('Longus colli','o'),has(lv((q,),CV)),2.4)
    if sc=='thor':
        for q in(1,2,3): front(('Longus colli','o'),has(lv((q,),TV)),2.4)
    if sc=='skull':
        oc=has('^Occipital'); tm=has('^Right temporal')
        for k in [('Trapezius, upper fibres','o'),('Semispinalis capitis','i'),('Obliquus capitis superior','i'),('Rectus capitis posterior major','i')]: R.pop(k,0)
        N=np.array([-.2,-.5,-1.])
        spot(('Trapezius, upper fibres','o'),oc,line([(-1.5,1580,-98),(-10,1579,-95),(-19,1580,-93)]),2.6,N); spot(('Semispinalis capitis','i'),oc,line([(-6,1575,-92),(-14,1575,-91),(-23,1573,-86)]),3,N)
        spot(('Sternocleidomastoid','i'),oc|tm,line([(-30,1581,-89),(-43,1582,-83),(-52,1583,-70),(-58,1583,-62)]),2.4,N); spot(('Splenius capitis','i'),oc|tm,line([(-41,1576.5,-81),(-50,1577,-70),(-56,1577,-62)]),2.2,N)
        spot(('Obliquus capitis superior','i'),oc,line([(-32,1572,-80),(-42,1571,-70)]),3,N); spot(('Rectus capitis posterior major','i'),oc,line([(-26,1565,-76),(-35,1564,-66)]),3,N)
        R[('Rectus capitis posterior minor','i')]&=V[:,0]>-19
        mx=has('^Right maxilla'); spot(('Nasalis','o'),mx,line([(-15,1553,74),(-14,1557,73)]),2.4,np.array([-.4,0,1.]))
        sp=has('^Sphenoid'); i=np.nonzero(sp&(Nn[:,0]<-.4)&(V[:,0]<-17)&(V[:,0]>-36)&(V[:,1]>1558)&(V[:,1]<1581)&(V[:,2]>11)&(V[:,2]<29))[0]; T=cKDTree(V[i][:,1:]); out=[a for a,nb in zip(i,T.query_ball_point(V[i][:,1:],2.5)) if V[a,0]<V[i[nb],0].min()+2.2]; s=Z(); s[out]=True; k=('Lateral pterygoid','o'); R.pop(k,0); add(k,s)
        s=sp&(Nn[:,1]<-.45)&(V[:,0]<-29)&(V[:,0]>-46)&(V[:,1]>1582)&(V[:,1]<1600)&(V[:,2]>8)&(V[:,2]<26); add(k,s)
    # fingers and toes: base of the phalanx, palmar or plantar side
    def ph(k,rx,side,f,r,axis):
        b=has(rx); W=V[b]; c=W.mean(0); ax=np.linalg.svd(W-c,full_matrices=False)[2][0]; ax*=np.sign(ax@np.array(axis,float)); h=(W-c)@ax; nr=np.array(side,float); nr-=ax*(nr@ax); nr/=np.linalg.norm(nr); pts=[]
        for g in np.atleast_1d(f):
            q=np.abs(h-(h.min()+g*np.ptp(h)))<.05*np.ptp(h)+.5; D=W[q]; pts.append(D[(D@nr).argmax()])
        spot(k,b,line(pts) if len(pts)>1 else pts,r,nr,.1)
    if sc=='hand':
        for q in('ring','little'): ph(('Flexor digitorum profundus','i'),f'Distal phalanx of right {q}',(0,.5,1),.3,2.7,(0,-1,.6))
        R.pop(('Extensor indicis','i'),0); ph(('Extensor digitorum','i'),'Distal phalanx of right index',(0,-.3,-1),.2,2.5,(0,-1,.6)); ph(('Extensor digitorum','i'),'Distal phalanx of right middle',(0,-.3,-1),.2,2.5,(0,-1,.6)); ph(('Extensor digitorum','i'),'Distal phalanx of right ring',(0,-.3,-1),.2,2.5,(0,-1,.6)); ph(('Extensor digitorum','i'),'Distal phalanx of right little',(0,-.3,-1),.2,2.5,(0,-1,.6))
        ph(('Extensor indicis','i'),'Proximal phalanx of right index',(.35,-.3,-1),.2,2.2,(0,-1,.4))
        ph(('Dorsal interossei of hand','o'),'Right fifth metacarpal',(-1,0,-.8),(.3,.45,.6,.7),1.8,(0,-1,0))
    if sc=='foot':
        ph(('Adductor hallucis, oblique head','o'),'Right second metatarsal',(0,-1,0),(.1,.2),2.6,(0,0,1))
        for q in('third','fourth','little'): ph(('Flexor digitorum brevis','i'),f'Middle phalanx of right {q}',(0,-1,0),.35,2,(0,-.3,1))
        ph(('Flexor digitorum longus','i'),'Distal phalanx of right fourth',(0,-1,0),.25,1.8,(0,-.3,1))
    if sc=='ribs':
        k=('Serratus anterior','o'); a=R[k]; c2=V[a&has(lv((2,),RB))].mean(0); c4=V[a&has(lv((4,),RB))].mean(0); L=np.array([-1.,.1,.3]); spot(k,has(lv((3,),RB)),line([(c2+c4)/2,(c2+c4)/2+[0,-1,5]]),4,L,.2); spot(k,has(lv((1,),RB)),[c2+[3,9,0]],3.6,L,.1)
        b=has(lv((10,),RB)); W=V[b]; f=W[:,2]>np.percentile(W[:,2],72); e=W[f&(Nn[b][:,1]<-.6)]; e=e[np.argsort(e[:,2])]; spot(('Internal oblique','i'),b,e[len(e)//4:],1.8,np.array([0,-1.,0]),.3)
    if sc=='hand':
        R[('Extensor digitorum','i')]&=~has('Middle phalanx of right little'); ph(('Extensor digiti minimi','i'),'Middle phalanx of right little',(0,-.3,-1),(.2,.35),2.2,(0,-1,.6)); R.pop(('Extensor indicis','i'),0); ph(('Extensor indicis','i'),'Middle phalanx of right index',(.7,-.3,-1),(.15,.3),1.7,(0,-1,.5))
        for sd in(-.8,.8): ph(('Flexor digitorum superficialis','i'),'Middle phalanx of right little',(sd,.4,1),(.3,.45),1.4,(0,-1,.6))
    if sc=='forearm': spot(('Flexor digitorum superficialis, humeroulnar head','o'),has('ulna'),[(-203,1107,-28)],3.6)
    if sc=='ribs':
        k=('Diaphragm','o')
        for q in(11,12):
            b=has(lv((q,),RB)); W=V[b]; c=W.mean(0); ax=np.linalg.svd((W-c)[::7],full_matrices=False)[2][0]; ax*=-np.sign(ax[1]); h=(V-c)@ax; R[k]&=~(b&(h<np.percentile((W-c)@ax,50)))
    if sc=='lumb': R[('Longissimus thoracis','i')]&=V[:,0]<-10
    if sc=='mandible':
        i=np.nonzero((V[:,0]<-25)&(V[:,1]>1536)&(V[:,1]<1585))[0]; by=((V[i,1]-1536)/2).astype(int); c=V[i,2]>12; mxz=np.array([V[i][c&(by==b)][:,2].max() if (c&(by==b)).any() else 0 for b in range(by.max()+1)]); g=mxz[by]-V[i,2]
        s=Z(); s[i]=((Nn[i,0]>.1)&(V[i,1]>1550)&(g<12)&(V[i,2]>14))|((V[i,1]>1540)&(g<2.6)&(V[i,2]>14)); b=R[('Masseter','i')]; add(('Temporalis','i'),s&~b)
    if sc=='humerus': spot(('Supinator','o'),has('humerus'),[(-240,1125,-37)],2.8)
    if sc=='skull':
        b=has('^Right temporal')&(V[:,0]<-20)&(V[:,0]>-42); W=V[b&(V[:,1]<1566)]; t=W[W[:,1].argmin()]
        if t[1]<1562: spot(('Styloglossus','o'),b,[t+[0,3,2]],2.6); spot(('Stylopharyngeus','o'),b,[t+[1.5,14,0]],2.4,np.array([1.,0,0]),0)
        print('styloid tip',t.round())
    from paint import paint; paint(sc,V,FACES[0],Nn,B,R)
    for k in [k for k in R if not R[k].any()]: del R[k]
