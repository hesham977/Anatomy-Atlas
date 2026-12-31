exec(open('se4.py').read().split("B=flood(S,1-As)")[0])
from matplotlib.path import Path
pt=np.load('ser/pth.npz');H=1-As
f_=np.array([0,-.35,1.]);f_/=np.linalg.norm(f_);u_=np.array([0,1.,0]);u_-=f_*(u_@f_);u_/=np.linalg.norm(u_);r_=np.cross(u_,f_);X2=V@r_;Y2=V@u_;Z2=V@f_
lo=np.array([X2.min(),Y2.min()]);sc=(1300-8)/max(np.ptp(X2),np.ptp(Y2));Hh=int(np.ptp(Y2)*sc+8);D=lambda P:np.array([[(x-4)/sc+lo[0],(Hh-4-y)/sc+lo[1]] for x,y in P])
L_=[(588,706),(470,692),(330,655),(215,580),(150,460),(125,330),(140,235),(160,165)];R_=[(724,712),(830,705),(960,680),(1090,620),(1165,490),(1190,370),(1165,250),(1100,140)]
psf=D(L_[::-1]+R_);P2=np.c_[X2,Y2]
def pri(k):
    q=pt[k];x=np.convolve(X2[q],np.ones(25)/25,'valid')[::12];y=np.convolve(Y2[q],np.ones(25)/25,'valid')[::12];return np.c_[x,y]
pm=D([(612,560),(540,512),(440,466),(340,416),(270,342),(212,272),(168,196),(140,140)][::-1]+[(705,548),(770,508),(850,440),(940,352),(1000,252),(1050,170),(1082,100)])
top=D([(-50,-50),(1350,-50)])
def dens(a): return np.concatenate([np.linspace(p,q,max(2,int(np.hypot(*(q-p))/.2)),endpoint=False) for p,q in zip(a,a[1:])]+[a[-1:]])
# the top side only: what is seen from above
from scipy.ndimage import maximum_filter
ij=((P2-lo)/.4).astype(int);zb=np.full(ij.max(0)+1,-1e9);np.maximum.at(zb,(ij[:,0],ij[:,1]),Z2);zb=maximum_filter(zb,5);up=Z2>zb[ij[:,0],ij[:,1]]-6
dP=cKDTree(dens(pm)).query(P2)[0];dS=cKDTree(dens(psf)).query(P2)[0]
front=lambda a:Path(np.r_[a,[[a[-1][0]+3,a[-1][1]+40],[a[0][0]-3,a[0][1]+40]]]).contains_points(P2)
iP=front(pm);iS=front(psf);band=np.abs(V[:,0]-.3)<13
S[up&np.isin(S,(1,2,3,4))&~(iP&band)]=0
S[up&iP&(S==0)&False]=2
S[up&iP&(S==3)]=0;S[up&~iP&(S<=2)&(S>0)]=0
c=up&(A>.12);S[c&~iP&iS&(dP>1.3)&(dS>1.6)]=3;back=np.isin(g[T.query(V,workers=2)[1]],(3,4,0));S[c&~iS&(dS>1.6)&back&(Y2>psf[:,1].min()-1)&(S==0)]=4
S[c&iP&(dP>1.1)&(dP<4.5)&(~(ver>0))]=2
B=flood(S,H)
ob=np.array([G[a] for a in L]);tr={l:cKDTree(X[ob==l]) for l in range(1,12)}
far=np.zeros(len(V),bool)
for l in range(1,12):
    q=np.where((B==l)&~up)[0];far[q]=tr[l].query(V[q],workers=2)[0]>(2. if l==11 else 5)
q=np.where((B==11)&up)[0];far[q]=tr[11].query(V[q])[0]>2.
far&=ver==0;nz=ob>0;B[far]=ob[nz][cKDTree(X[nz&((ob!=11)|True)]).query(V[far],workers=2)[1]]
exec("print('lob'"+open('se4.py').read().split("print('lob'")[1])
