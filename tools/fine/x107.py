"""Third molars, cartilages of ribs 8 to 10, palpebral arcades: drawn on the male body, both sides; pk.py carries them to the female body"""
from br import *; sys.path.insert(0,'/home/claude/w/Anatomy-Atlas/tools/models'); from sdf import tube as stube
from scipy.interpolate import CubicSpline
A=lambda *a:np.array(a,float); O=[]; X0=-.65
def mir(v,f,x0): w=v*[-1,1,1]; w[:,0]+=2*x0; return w,f[:,::-1]
nz=lambda v:v/np.linalg.norm(v)
def both(k,n,v,f,c,x0,own=None):
    O.append((k+'_R',n,v,f,c)); l,g=mir(v,f,x0) if own is None else own; O.append((k+'_L',n.replace('Right','Left').replace('right','left'),l,g,c))
# third molars: from the second molars, one place behind, a little smaller, roots drawn together
def m3(side,j):
    s='Right' if side<0 else 'Left'; T=lambda o:B.m(f'{s} {j} {o} permanent molar tooth'); v2,f=T('second'); c1,c2=T('first')[0].mean(0),v2.mean(0); pm=B.m(f'{s} {j} second permanent premolar tooth')[0].mean(0)
    d=nz(nz(c2-c1)*1.25-nz(c1-pm)*.25); up=1 if j=='upper' else -1; y0=(v2[:,1].min() if j=='upper' else v2[:,1].max()); h=np.abs(v2[:,1]-y0)/np.ptp(v2[:,1])
    m=np.ptp((v2-c2)@d); r=np.clip((h-.42)/.58,0,1); q=v2-c2; q=q*[1,1,1]; q=q-np.outer(q@d,d)*(.10+.22*r)[:,None]; b=nz(np.cross(d,[0,1,0])); q=q-np.outer(q@b,b)*(.06+.20*r)[:,None]
    q[:,1]=(v2[:,1]-y0)*(1-.16*r*(1))*.93; o=c2+d*m*.93; o=o*[1,0,1]+[0,y0,0]
    q=q+np.outer(h**2*(2.2 if j=='upper' else .6),d) if 1 else q                                                                                                               # roots lean backwards
    w=o+q; w[:,1]+= (.9 if j=='upper' else 1.2); return w,f
for j,k in (('upper','T3U'),('lower','T3D')):
    v,f=m3(-1,j); both(k,f'Right {j} third permanent molar tooth',v,f,'#efe6d0',X0,m3(1,j))
# costal cartilages
def sweep(P,H,W_,n=70,k=22):
    P=np.array(P,float); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; t=np.linspace(0,s[-1],n); C=CubicSpline(s,P)(t); D=CubicSpline(s,P)(t,1); D/=np.linalg.norm(D,axis=1)[:,None]; h=np.interp(t,s,H)/2; w=np.interp(t,s,W_)/2
    N=C*[1,0,1]; N/=np.linalg.norm(N,axis=1)[:,None]; N-=(N*D).sum(1)[:,None]*D; N/=np.linalg.norm(N,axis=1)[:,None]; U=np.cross(D,N); a=np.linspace(0,2*np.pi,k,endpoint=False)
    e=lambda c,p:np.sign(c)*np.abs(c)**p; V=(C[:,None]+U[:,None]*(h[:,None]*e(np.cos(a),.85))[...,None]+N[:,None]*(w[:,None]*e(np.sin(a),.85))[...,None]).reshape(-1,3); F=[]
    for i in range(n-1):
        for j in range(k): p,q=i*k+j,i*k+(j+1)%k; F+=[(p,q,p+k),(q,q+k,p+k)]
    V=np.vstack([V,C[0],C[-1]]); F+=[(n*k,(j+1)%k,j) for j in range(k)]+[(n*k+1,(n-1)*k+j,(n-1)*k+(j+1)%k) for j in range(k)]; m=trimesh.Trimesh(V,np.array(F),process=False); 
    if m.volume<0: m.invert()
    return np.array(m.vertices),np.array(m.faces)
CC={'8':([(-118.2,1166.2,51),(-117,1163.6,57.5),(-112.5,1161.4,68),(-102,1161,83),(-88,1165.5,95.5),(-73,1174,104.5),(-62,1182.5,108.5)],[21.5,20.5,17,14,12,9.5,6],[9.5,9.5,9,8.5,7.5,6.5,5]),
    '9':([(-121.0,1137.8,27),(-120.2,1136.2,32),(-117.6,1135,42),(-111,1136,56.5),(-103,1142.5,69.5),(-95,1151.5,80.5),(-90,1156.5,86.5)],[17,16,13.5,11.5,9.5,7.5,5],[9.5,9.5,8.5,7.5,6.5,5.5,4]),
    '10':([(-119.0,1111.2,9.5),(-118.4,1110,14),(-116.5,1110.2,23),(-113.5,1114.5,35),(-110,1121.5,46),(-107.4,1127.5,53)],[15.5,14.5,12,9.5,7.5,4.5],[9.5,9,7.5,6.5,5.5,4])}
for r,(P,H,W_) in CC.items(): v,f=sweep(P,H,W_); both('CC'+r,f"Right {dict([('8','eighth'),('9','ninth'),('10','tenth')])[r]} costal cartilage",v,f,'#9fc4dd',0.)
# palpebral arteries and arcades on the front of the tarsal plates
def front(n,x,y):
    v=B.m(n)[0]; d=(v[:,0]-x)**2+(v[:,1]-y)**2; k=np.argsort(d)[:14]; return v[k,2].max()
def arc(n,off,top,xs):
    v=B.m(n)[0]; P=[]
    for x in xs: k=np.abs(v[:,0]-x)<.9; lo,hi=v[k][:,1].min(),v[k][:,1].max(); y=(hi-off if top else lo+off); P.append((x,y,front(n,x,y)+.42))
    return P
U,Lw='Tarsal plate of right upper eyelid','Tarsal plate of right lower eyelid'; op=B.m('Right ophthalmic artery')[0]; e=op[op[:,2]>58]; print('ophthalmic end',e.mean(0).round(1),e.max(0).round(1)); a0=A(-12.3,1603.6,61.6)
j=np.argmin(np.linalg.norm(op-a0,axis=1)); a0=op[np.linalg.norm(op-op[j],axis=1)<1.6].mean(0); print('origin',a0)
um=arc(U,2.6,False,[-41,-38,-34,-30,-26,-22.5]); upk=arc(U,-.55,True,[-41,-38,-34,-30,-26,-22.5]); lm_=arc(Lw,2.3,True,[-41,-38,-34,-30,-26,-22])
ms=[a0,A(-13.6,1601.8,64.3),A(-16.0,1599.6,65.9),A(-18.6,1598.7,66.0)]; mi=[a0,A(-13.0,1599.6,64.6),A(-14.4,1595.6,65.8),A(-16.2,1591.6,65.4),A(-18.8,1590.2,64.4)]
ls=[A(-44.6,1602.6,57.0),A(-44.9,1600.0,58.9),A(-43.4,1598.0,60.4)]; li=[A(-44.6,1601.4,57.0),A(-45.6,1597.6,58.6),A(-44.9,1593.4,58.8),A(-43.2,1590.9,59.6)]
T=lambda P,r,n=60: (lambda m:(np.array(m.vertices),np.array(m.faces)))(stube([tuple(p) for p in P],r,n,8))
col='#e03a3a'
for k,n,P,r,m in (('PAMS','Right superior medial palpebral artery',ms,[.45,.42,.38,.34],24),('PAMI','Right inferior medial palpebral artery',mi,[.42,.4,.38,.35,.32],30),('PALS','Right superior lateral palpebral artery',ls,[.34,.32,.3],16),('PALI','Right inferior lateral palpebral artery',li,[.34,.32,.3,.28],24),
  ('PAUM','Marginal arterial arcade of right upper eyelid (superior palpebral arch)',[ls[-1]]+um+[ms[-1]],.3,70),('PAUP','Peripheral arterial arcade of right upper eyelid',[ls[-1]]+upk+[ms[-1]],.24,70),('PALM','Marginal arterial arcade of right lower eyelid (inferior palpebral arch)',[li[-1]]+lm_+[mi[-1]],.3,70)):
    v,f=T(P,r,m); both(k,n,v,f,col,X0)
pickle.dump(O,open('extra107.pkl','wb')); print(len(O),[(o[0],len(o[3])) for o in O])
if 'pic' in sys.argv:
    g={o[0]:(o[2],o[3],o[4]) for o in O}; from cc1 import scn
    e=[g[k] for k in ('CC8_R','CC9_R','CC10_R')]; I=[scn(B,'Right',(-.5,0,1),(-90,1170,60),85,e),scn(B,'Right',(-1,0,.3),(-90,1170,60),85,e)]
    t=[g[k] for k in g if k[:2]=='T3' and k[-1]=='R']; t=[(v,f,'#ff7a5c') for v,f,_ in t]; te=B.P('Right (upper|lower) .*tooth','#f0ead6'); mn=B.P('^Mandible$','#b9a98a')
    I+= [scene(te+t,A(-1,0,.5),A(-24,1537,45),32,700),scene(te+t+mn,A(0,1,.05),A(-10,1530,40),45,700)]
    ey=B.P('Tarsal plate of right|Right eyeball|right eyeball|Right lacrimal gland|Right ophthalmic artery','#e8d8c8'); P7=[g[k] for k in g if k[:2]=='PA' and k[-1]=='R']
    I+= [scene(ey+P7,A(-.1,0,1),A(-29,1597,62),20,700),scene(ey+P7,A(-.8,.2,.8),A(-29,1597,62),20,700)]; grid('/tmp/x107.png',[cv2.resize(i,(560,560)) for i in I],3)
