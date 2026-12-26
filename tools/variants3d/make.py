from lib import *
from skimage.measure import marching_cubes
OUT=[]                                                     # key, name, v, f, colour
def add(k,n,m,col,obs=None,r=0): 
    OUT.append((k,n,m[0],m[1],col)); 
    if obs is not None: rep(n,m[0],obs)
def P1(n): return ids('^'+re.escape(n)+'$')
RED,YEL,BLU,TEAL='#e0483e','#ffd23f','#3b6fd6','#3cb7ae'
VT=ids(r'(cervical|thoracic|lumbar) vertebra|sacrum','^skeletal$'); ARCH=['FJ3411','FJ3413']; OES=['FJ2563']; TR=['FJ2541']
# 1 cervical rib
O=Obs(VT+['FJ3334']); C,R=path([[-2.75,146.05,-2.75],[-3.8,145.75,-2.7],[-5.2,144.9,-2.2],[-6.2,143.7,-1.2],[-6.45,142.7,-.45],[-6.1,141.95,.15]],50,[.5,.36,.33,.33,.36,.45])
C=relax(C,R*.7,Obs(['FJ3334','FJ3158']),.05,80,8); add('crib','Right cervical rib (variation)',tube(C,R,24,(.55,[-.45,1,0])),YEL)
CR=OUT[-1]; O=Obs([('rib',CR[2],CR[3]),'FJ3334'])
S=path(np.array([[-1.4,141.34,.79],[-2.5,142.41,-.1],[-3.52,142.85,-.1],[-4.55,143.05,.1],[-5.65,143.0,.45],[-6.69,142.2,.6],[-7.91,140.99,.15],[-8.2,140.75,0]]),60); r=np.interp(np.linspace(0,1,60),[0,.5,1],[.43,.36,.28]); S=relax(S,r,O,.03,120,4); add('crsc','Right subclavian artery over the cervical rib (variation)',tube(S,r),RED,O)
v,f=M('ZN_Inferior_trunk_of_brachial_plexus_R'); print('lower trunk',cl_:=[np.round(v[abs(v[:,0]-x)<.25].mean(0),2).tolist() for x in(-5.5,-6.2,-7,-7.8)],'arch front of vert',Obs(VT).sd(np.array([[0,139.5,-3.2],[0,140.5,-2.6],[.8,110.5,1.6]]))[0])
r=np.full(40,.17); S=relax(path([[-5.35,143.75,-1.6],[-6.2,143.6,-1.2],[-7.2,142.9,-1.2],[-8.05,141.85,-1.45]],40),r,O,.03,120,3); add('crlt','Inferior trunk of right brachial plexus over the cervical rib (variation)',tube(S,r,14),'#f0cf55',O)
# 2 left common carotid from the brachiocephalic trunk
LCC,RCC,BCT,RSC,LSC='FJ3483','FJ3564','FJ3417','FJ3579','FJ3479'
C,R=path([[.95,139.5,1.35],[1.25,140.2,1.05],[1.5,141.0,.55],[1.57,142.0,.45],[1.72,143.0,.6]],36,[.42,.4,.4,.4,.39]); up=lambda y:(lambda v:v[:,1]-y)
add('bov','Left common carotid artery from the brachiocephalic trunk (variation)',join(tube(C,R),cut(LCC,up(142.4))),YEL,Obs(TR+VT))
# 3 left vertebral from the arch
w=lambda v:np.clip((141.2-v[:,1])/2.6,0,1)[:,None]; w2=lambda v:w(v)**2*(3-2*w(v))
v,f=M(LSC); sel=(v[:,0]<3.2)[:,None]; LS=(v+w2(v)*[.1,-.12,-.62]*sel,f); add('lsc2','Left subclavian artery (with left vertebral from the arch)',LS,'#a9cb5f')
v,f=M(LCC); LC=(v+w2(v)*[-.05,0,.22],f); add('lcc2','Left common carotid artery (with left vertebral from the arch)',LC,'#ee9a3d')
O=Obs([('LSC',)+LS,('LCC',)+LC]+TR+VT+OES); C,R=path([[2.05,138.5,-.72],[2.3,139.9,-.5],[2.35,141.5,-.6],[2.2,144,-1.1],[1.9,146.3,-1.5],[1.65,147.6,-1.9],[1.59,148.6,-1.97]],60,[.24,.21,.19,.18]); C=relax(C,R,O,.03,150,6); add('lva','Left vertebral artery from the arch of the aorta (variation)',tube(C,R,16),YEL,O)
# 4 right subclavian last branch
v,f=M('FJ2563'); g=np.exp(-((v[:,1]-140.2)/2.0)**2)[:,None]; OE=(v+g*[0,0,.38],f); add('oes','Esophagus (pushed forward by the artery)',OE,'#c9a07a')
O=Obs([('oes',)+OE]+VT+['FJ3334']); C,R=path([[2.1,138.2,-2.6],[1.7,139.1,-3.15],[.6,139.9,-3.05],[-.6,140.6,-2.7],[-1.8,141.6,-1.9],[-2.6,142.35,-.75],[-3.4,142.75,-.2],[-4.2,142.75,-.1]],70,[.55,.46,.42,.4,.38,.37,.36]); C=relax(C,R,O,.02,200,5,.15); add('arsa','Right subclavian artery as the last branch, behind the esophagus (variation)',join(tube(C,R),cut(RSC,lambda v:-3.7-v[:,0])),YEL,O)
C,R=path([[1.15,138.2,1.05],[1.05,139.2,1.32],[.5,140.0,1.5],[-.5,140.9,1.42],[-1.35,142.0,1.2],[-1.79,143.19,1.18],[-1.75,143.9,1.18]],40,[.48,.42,.4,.39]); C=relax(C,R,Obs(TR),.03,100,3); add('rcc','Right common carotid artery from the arch of the aorta (variation)',join(tube(C,R),cut(RCC,up(143.5))),'#ee9a3d',Obs(TR+VT))
# 5 persistent left superior vena cava
PV=['FJ2924','FJ2966','FJ2925','FJ2933','FJ2944','FJ2950','FJ2955','FJ2438','FJ2450','FJ3411','FJ3479','FJ3483','FJ3413']+ids('left auricle|left ventric','cardiac')
O=Obs(PV); C,R=path([[2.75,142.7,1.75],[3.3,141.6,1.5],[4.0,140,.9],[4.6,138,.6],[5.0,136,.9],[5.6,134,.4],[6.0,132,-.8],[5.4,130,-1.9],[4.2,129.0,-2.0],[3.77,128.8,-1.75]],90,[.6,.62,.6,.58,.55,.55,.6,.65]); C=relax(C,R,O,.03,260,5,.45); C=smo(C,7); add('lsvc','Persistent left superior vena cava (variation)',tube(C,R),YEL,O); LSV=C
C,R=path([[3.77,128.8,-1.7],[2.54,127.95,-1.35],[1.19,127.75,-.1],[.2,128.6,.85],[-.3,129.1,1.4]],40,[.68,.75,.85,.95,.9]); add('csin','Large coronary sinus (receives the left superior vena cava)',tube(C,R),'#4aa3e2')
# 6 double inferior vena cava
v,f=M('FJ3465'); O=Obs(VT+['FJ1932','FJ3464','FJ1431M','FJ3476','FJ3477']); C,R=path([[2.05,98.3,-1.35],[2.3,99.5,-.7],[2.55,101,.0],[2.6,103,.9],[2.65,105,1.5],[2.6,107,1.75],[2.5,109,1.6],[2.35,111.0,1.0]],70,[.62,.6,.58,.6]); C=relax(C,R,Obs(VT+['FJ1932','FJ3464','FJ1431M']),.03,200,4); add('livc','Left inferior vena cava (variation)',join(tube(C,R),cut('FJ3465',lambda v:98.9-v[:,1])),YEL,O)
# 7 retro-aortic left renal vein
O=Obs(VT+['FJ1932']); C,R=path([[3.0,111.45,-.9],[2.55,110.6,.3],[2.0,109.9,1.25],[1.0,109.2,1.75],[.0,109.0,1.95],[-.9,109.0,2.15]],50,[.62,.55,.5,.46,.46,.5]); C=relax(C,R*.45,O,.02,200,4,.2); add('rlrv','Left renal vein behind the aorta (variation)',tube(C,R,24,(.5,[-.35,0,1])),YEL,O)
# 8 accessory renal arteries
O=Obs(['FJ3659','FJ3577','FJ3578','FJ3147','FJ3146']); C,R=path([[.45,107.6,2.8],[-.3,107.5,3.35],[-1.2,107.3,3.45],[-2.4,107.0,2.7],[-3.4,106.6,1.5],[-4.3,106.4,.75],[-4.7,106.4,.3]],50,[.2,.17,.15]); C=relax(C,R,Obs(['FJ3659']),.03,150,4); add('acr','Accessory right renal artery to the inferior pole (variation)',tube(C,R,14),YEL,O)
O=Obs(['FJ1431M','FJ3478','FJ3472','FJ3467','FJ3145']); C,R=path([[1.5,114.3,1.3],[2.4,114.75,.7],[3.4,115.2,-.6],[4.4,115.6,-1.8],[5.1,115.7,-2.4]],50,[.19,.16,.14]); C=relax(C,R,Obs(ids('(first|second) lumbar vert|twelfth thoracic vert','^skeletal$')+['FJ1431M']),.03,150,4); add('acl','Accessory left renal artery to the superior pole (variation)',tube(C,R,14),YEL,O)
# 9 horseshoe kidney
AX=path([[-5.7,111.2,-1.5],[-5.35,109,-.9],[-4.6,106.9,.1],[-3.3,105.0,1.8],[-1.6,103.6,3.7],[.3,103.1,4.15],[2.2,103.6,3.7],[3.9,105.0,1.6],[5.2,106.9,-.2],[5.9,109,-1.2],[6.2,111.2,-1.8]],160); q=np.linspace(-1,1,160); a=np.abs(q)
wd=np.interp(a,[0,.18,.35,.55,.75,.92,1],[.85,.9,1.35,2.1,2.35,2.15,1.6]); th=np.interp(a,[0,.18,.35,.6,1],[.62,.68,1.05,1.4,1.2])
T=np.gradient(AX,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; ap=np.stack([np.interp(q,[-1,-.4,0,.4,1],[-.45,-.6,0,.6,.45]),np.zeros(160),np.ones(160)],1); ap-=T*(ap*T).sum(1)[:,None]; ap/=np.linalg.norm(ap,axis=1)[:,None]; sd_=np.cross(T,ap)
h=.12; lo=np.array([-9,100.5,-5]); hi=np.array([9.5,114.5,6.5]); g=[np.arange(l,u,h) for l,u in zip(lo,hi)]; G=np.stack(np.meshgrid(*g,indexing='ij'),-1).reshape(-1,3); F=np.full(len(G),9.)
kt=cKDTree(AX); d,j=kt.query(G,k=1,distance_upper_bound=3.6); ok=np.where(np.isfinite(d))[0]; e=G[ok]-AX[j[ok]]; jj=j[ok]; X=(e*sd_[jj]).sum(1)/wd[jj]; Y=(e*ap[jj]).sum(1)/th[jj]; Z=(e*T[jj]).sum(1)/np.where((jj==0)|(jj==159),1.3,9.); F[ok]=np.sqrt(X**2+Y**2+Z**2)-1
for s,c in((-1,[-3.35,108.3,1.0]),(1,[3.75,108.3,.7])): F=np.maximum(F,-(np.sqrt((((G-np.array(c))/[1.15,1.5,1.0])**2).sum(1))-1)*.9)
from scipy.ndimage import gaussian_filter
V=gaussian_filter(F.reshape([len(x) for x in g]).astype(np.float32),1.6); v,f,_,_=marching_cubes(V,0,spacing=(h,)*3,step_size=2); v=v+lo; vol=np.einsum('ij,ij->i',v[f[:,0]],np.cross(v[f[:,1]],v[f[:,2]])).sum(); f=f if vol>0 else f[:,::-1]
O=Obs(VT+['FJ1932','FJ3659','FJ1431','FJ1431M']); 
for _ in range(25):                                        # the kidney lies on the vessels and muscles, not in them
    d,n,_w=O.sd(v); p=np.maximum(.05-d,0)*(d>-1.2); 
    if p.max()<.03: break
    v=v+n*p[:,None]*.7
add('hsk','Horseshoe kidney (variation)',(v,f),'#a8483f',O); HK=('hk',v,f)
O=Obs([HK,'FJ1932']); C,R=path([[1.0,105.9,2.8],[1.25,105.35,4.0],[1.45,104.2,5.1],[1.55,102.8,4.95],[1.5,101.6,3.7],[1.25,100.9,2.95],[1.15,100.6,2.8]],50,[.3,.24,.21]); C=relax(C,R,O,.05,150,4); add('ima','Inferior mesenteric artery in front of the isthmus',join(tube(C,R,16),cut('FJ3442',lambda v:100.95-v[:,1])),YEL,O)
for s,k,nm,pts,c in((-1,'hur','right',[[-3.7,108.6,.5],[-3.1,107.6,1.5],[-3.2,106.0,2.4],[-3.2,104.3,3.3],[-3.0,102.6,2.6],[-3.15,100.6,1.6],[-3.27,99.3,1.5]],'FJ3146'),(1,'hul','left',[[4.1,108.6,.2],[3.5,107.6,1.2],[3.6,106.0,2.3],[3.6,104.3,3.3],[3.3,102.6,2.6],[3.05,100.9,1.85],[2.94,99.9,1.68]],'FJ3144')):
    C,R=path(pts,70,[.75,.5,.27,.2,.2,.2]); C=relax(C,np.minimum(R,.3),Obs([HK]),.05,150,8); add(k,f'{nm.capitalize()} renal pelvis and ureter in front of the isthmus',join(tube(C,R,16),cut(c,lambda v,y=99.8:y-v[:,1])),'#f3c553',Obs([HK]))
for k,nm,pts,r in(('hra','Right renal artery to the horseshoe kidney',[[.2,109.6,2.4],[-1.0,109.0,1.15],[-2.2,108.7,.6],[-3.6,108.6,.3],[-4.2,108.6,0]],[.3,.26,.24]),('hla','Left renal artery to the horseshoe kidney',[[1.3,109.6,2.4],[2.3,109.2,1.7],[3.4,108.8,.6],[4.5,108.7,-.1]],[.3,.26,.24]),('his','Artery to the isthmus, from the aorta (variation)',[[.75,104.9,2.95],[.7,104.5,3.4],[.5,103.9,3.9]],[.2,.18,.16])):
    C,R=path(pts,40,r); O=Obs(VT+['FJ3659','FJ1431','FJ1431M']); C=relax(C,R,O,.02,150,3); add(k,nm,tube(C,R,14),'#e0483e' if k!='his' else '#ff9f43',O)
# 10, 11 hepatic arteries
O=Obs(['FJ1853','FJ3659','FJ3079','FJ3655']); C,R=path([[.45,113.1,2.1],[-.3,113.3,2.15],[-1.2,113.9,2.35],[-2.2,115.2,2.55],[-3.0,117.0,2.9],[-3.2,118.3,3.9],[-2.9,118.93,4.65],[-2.8,118.95,4.75]],60,[.26,.22,.2,.17]); C=smo(relax(C,R,O,.02,250,4,.15),2.5); add('rhs','Right hepatic artery from the superior mesenteric artery (variation)',tube(C,R,16),YEL,O)
C,R=path([[1.8,120.15,3.6],[1.55,120.45,4.3],[1.1,120.65,5.0],[.6,120.75,5.55],[.25,120.65,5.8],[-.1,120.25,5.7]],40,[.2,.19,.2]); v,f=M('FJ3499'); d,j=cKDTree(v).query(C[0]); C[:8]+= (v[j]-C[0])*np.linspace(1,0,8)[:,None]; add('lhg','Left hepatic artery from the left gastric artery (variation)',tube(C,R,16),YEL)
import pickle; pickle.dump(OUT,open('o1.pkl','wb')); print(len(OUT))
