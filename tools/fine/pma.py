from br import *; import ast
src=open('/home/claude/w/Anatomy-Atlas/tools/variants3d/lib.py').read(); from scipy.interpolate import PchipInterpolator,CubicSpline
exec('def path'+src.split('def path')[1].split('def relax')[0]); exec('def tube'+src.split('def tube')[1].split('def cut')[0])
c=lambda *a:np.array(a,float); nv=B.m('Right median nerve')[0]; ul=B.m('Right ulnar artery')[0]
o=ul[np.linalg.norm(ul-c(-213.5,1078,-20),axis=1)<6].mean(0); at=lambda y:nv[np.abs(nv[:,1]-y)<2.5].mean(0)
P=[o,c(-212.5,1068,-14)]
for y in (1050,1030,1008,985,960,935,912,890,872): q=at(y); P.append(q+c(1.9,0,1.0 if y>930 else 1.6))
e=c(-259,852,40); P+=[c(-254,861,36),e]; print(np.round(P,1)); m1=tube(*path(P,150,[1.3,1.3,1.2,1.15,1.1,1.0,.9]),14)
# two common palmar digital branches
cp=[x for x in B.X if x['n']=='Common palmar digital branches of right median nerve'][0]; print('digital',B.m(cp)[0].min(0),B.m(cp)[0].max(0))
def J(*L):
    V=[];F=[];n=0
    for v,f in L: V.append(v);F.append(f+n);n+=len(v)
    return np.vstack(V),np.vstack(F)
br_=[tube(*path([e,c(x1,838,43),c(x2,822,45)],30,[.85,.75,.5]),10) for x1,x2 in ((-257,-252.5),(-267,-274))]
pickle.dump(J(m1,*br_),open('pma.pkl','wb'))
A=B.P; g='#d9cdb4'; bn=A('^right (radius|ulna|humerus|.*metacarpal bone)|right (lunate|scaphoid|capitate|hamate|trapez|triq|pisi)','#d9cdb4','skel'); me=[(*B.m('Right median nerve'),'#58bb77'),(*B.m(cp),'#58bb77')]; ar=A('^right (ulnar|radial|brachial|common interosseous|anterior interosseous) artery|superficial palmar arch','#e0483e','arter',ex='left'); q=[(*J(m1,*br_),'#ffd23f')]
grid('/tmp/v7.jpg',[ax(scene(bn+me+ar+q,(0,0,1),c(-235,985,0),130),(0,0,1),c(-235,985,0),130),ax(scene(bn+me+ar+q,(0,0,1),c(-250,870,30),55),(0,0,1),c(-250,870,30),55),ax(scene(me+ar+q,(0,0,1),c(-215,1060,0),40),(0,0,1),c(-215,1060,0),40)],3)
