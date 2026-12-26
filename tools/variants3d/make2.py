from lib import *
import pickle
OUT=[]; YEL='#ffd23f'
def add(k,n,m,col,obs=None): 
    OUT.append((k,n,m[0],m[1],col))
    if obs is not None: rep(n,m[0],obs)
# Meckel
v,f=M('FJ2586'); m=v[(abs(v[:,0]-.2)<1.2)]; s=m[m[:,2].argmax()]; print('ileum front',s)
C,R=path([s-[0,0,.6],s+[.1,-.5,.25],s+[.6,-1.6,.35],s+[1.2,-2.8,.25],s+[1.8,-4.0,-.1]],50,[.8,.72,.74,.8,.78]); add('mck','Ileal (Meckel) diverticulum (variation)',tube(C,R,28),YEL,Obs(ids('rectus abdominis','musc')+[f'FJ{n}' for n in(2587,2588,2589,2590,2584,2583,2592)]))
# appendix
B0=[-8.7,95.75,1.6]; CE=['FJ2566','FJ2599','FJ3152']; TI=['FJ2598','FJ2597','FJ2595','FJ2594']; WL=ids('^sacrum|(fourth|fifth) lumbar v','skel')
for k,n,pts,c in(('apr','retrocecal, behind the cecum',[B0,[-8.9,94.9,.3],[-9.0,95.4,-.7],[-9.2,97.2,-1.25],[-9.2,99.2,-1.35],[-9.4,101.2,-1.35]],YEL),('aps','subcecal, below the cecum',[B0,[-8.9,94.8,1.5],[-9.7,94.2,1.4],[-10.8,93.9,1.5],[-11.8,94.0,1.8]],'#58bb77'),
 ('app','pelvic, over the pelvic brim',[B0,[-8.5,94.9,1.0],[-7.4,93.8,.4],[-5.4,92.9,.6],[-3.9,91.6,.2],[-3.0,90.2,-1.2],[-2.8,88.9,-2.0]],'#4aa3e2'),('apa','pre-ileal, in front of the terminal ileum',[B0,[-8.6,95.0,2.8],[-8.4,95.3,4.2],[-7.3,96.4,4.9],[-6.0,97.8,4.9],[-5.0,99.0,4.6]],'#df6fa4'),('apo','post-ileal, behind the terminal ileum',[B0,[-8.3,95.2,.9],[-7.4,96.0,.9],[-6.4,97.2,.7],[-5.6,98.5,.9],[-4.9,99.6,1.2]],'#a877d8')):
    C,R=path(pts,70,[.4,.34,.33,.33]); C=relax(C,R,Obs(CE+TI+WL),-.0,200,5); add(k,f'Appendix: {n} (position)',tube(C,R,18),c,Obs(CE+TI+WL))
# obturator from the inferior epigastric
HB=['FJ3152']; O=Obs(HB+['FJ3568','FJ3567']); C,R=path([[-5.2,91.75,2.05],[-4.7,92.2,2.4],[-3.9,91.7,2.2],[-3.35,90.6,1.6],[-3.2,89.5,.8],[-3.55,89.0,-.05],[-4.0,88.85,-.4],[-4.44,88.55,-.5]],70,[.17,.16,.15,.13]); C=relax(C,R,O,.03,200,4,.2); add('obt','Right obturator artery from the inferior epigastric artery (variation)',join(tube(C,R,14),cut('ZA_Obturator_artery_R',lambda v:88.85-v[:,1])),YEL,O)
# sciatic parts and piriformis
PI=M('FJ1428'); v,f=M('ZN_Sciatic_nerve_R')
def cen(y,h=.5): w=v[abs(v[:,1]-y)<h]; return w.mean(0)
SC=np.array([cen(y) for y in(56.3,60,64,68,72,76,80,84,86.2)]); print(np.round(SC,1).tolist())
TB=[c+[ .16,0,0] for c in SC[1:-2]]; T=[[-7.5,55.7,-3.45]]+[list(c) for c in TB]+(np.load('/home/claude/v3d/TR.npy')[6::9]+[.1,0,0]).tolist()+[[-4.2,93.5,-4.45],[-3.3,94.7,-4.6]]
O=Obs(['FJ1417','FJ1416','FJ1426','FJ1428','FJ3152']); C,R=path(T,130,[.24,.3,.34,.38,.4]); C=relax(C,R,O,.03,120,14,.2); add('tib','Tibial part of right sciatic nerve, below piriformis (variation)',tube(C,R,18),'#f0a93f',O); TC=C
Fb=[[-7.5,55.8,-3.5]]+[list(c-[.42,0,0]) for c in SC[1:]]; Fb=Fb[:-1]+[[-6.6,87.0,-7.95],[-6.55,89.0,-8.2],[-6.45,91.0,-8.1],[-6.2,92.2,-7.3],[-5.7,92.95,-6.1],[-5.1,93.7,-4.9],[-4.0,94.7,-4.3]]
C,R=path(Fb,130,[.2,.25,.27,.29,.3]); O=Obs(['FJ1417','FJ1416','FJ1426','FJ3152']); C=relax(C,R,O,.03,120,14,.2); d,_=cKDTree(TC).query(C); print('gap between parts',d[8:-8].min().round(2)); add('cfn','Common fibular part of right sciatic nerve, through piriformis (variation)',tube(C,R,16),YEL,O)
d,_,_=Obs(['FJ1428']).sd(C); print('inside piriformis',[(np.round(c,1).tolist(),round(float(x),2)) for c,x in zip(C,d) if x<0][::4])
# high division of the brachial artery
O=Obs(ids('^right (coraco)?brachialis|(short|long) head of right biceps','musc')+['ZN_Median_nerve_R','FJ2271']); u,_=M('FJ2271')
p=[[-15.75,130.4,-2.1],[-16.1,129.6,-1.4],[-17.0,127,-1.1],[-17.6,124,-.8],[-18.0,120.5,-.5],[-18.6,117,-.3],[-19.4,113.5,-.1],[-20.6,110.6,.1],[-22.2,108.6,-.1],[-23.3,107.4,-.6],[-24.2,106.3,-.7]]
C,R=path(p,110,[.3,.25,.22,.21]); C=relax(C,R,O,.03,150,6,.25); vr,_=M('FJ2294'); e=vr[abs(vr[:,1]-106.3)<.3].mean(0); print('radial at 106.3',e); C[-8:]+=np.linspace(0,1,8)[:,None]*(e-C[-1]); C=smo(C,2); add('rad','Right radial artery from the upper part of the brachial artery (variation)',join(tube(C,R,16),cut('FJ2294',lambda v:106.4-v[:,1])),YEL,O)
pickle.dump(OUT,open('o2.pkl','wb')); print(len(OUT))
