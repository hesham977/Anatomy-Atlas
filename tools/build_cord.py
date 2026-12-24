# Spinal cord with roots, cauda equina and filum terminale; cranial nerve roots and nuclei; motor and sensory tracts.
# The meshes are drawn by this script (original work for this atlas): the cord, roots and filum follow the vertebral canal and the foramina measured on each model
# (track.py, spine.py); nuclei and tracts are placed by atlas position inside the Allen Human Reference Atlas 3D 2020 brain (CC BY 4.0).
import numpy as np,json,gzip,pickle,re,cv2,sys
from scipy import ndimage as nd
from scipy.spatial import cKDTree
from canal import load,mesh
A='/home/claude/Anatomy-Atlas/'
SP=pickle.load(open('spine.pkl','rb')); VM=json.load(open(A+'data/brain_vol.json'))['m']
Vol=np.load('V.npy'); J=json.load(open('names.json')); NM=J['names']; ORG=np.array(J['org'])
SEG=['C%d'%k for k in range(1,9)]+['T%d'%k for k in range(1,13)]+['L%d'%k for k in range(1,6)]+['S%d'%k for k in range(1,6)]+['Co']
ORDW=['first','second','third','fourth','fifth','sixth','seventh','eighth','ninth','tenth','eleventh','twelfth']
KIND={'C':'cervical','T':'thoracic','L':'lumbar','S':'sacral'}
def curve(P,n):           # smooth curve through the points, n samples
    P=np.asarray(P,float)
    if len(P)==2: t=np.linspace(0,1,n)[:,None]; return P[0]*(1-t)+P[1]*t
    Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); out=[]; m=len(P)-1; t=np.linspace(0,m-1e-9,n)
    for u in t:
        i=int(u); f=u-i; a,b,c,d=Q[i:i+4]; out.append(.5*((2*b)+(-a+c)*f+(2*a-5*b+4*c-d)*f*f+(-a+3*b-3*c+d)*f**3))
    out=np.array(out); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(out,axis=0),axis=1))]; s=np.linspace(0,L[-1],n); return np.c_[[np.interp(s,L,out[:,i]) for i in range(3)]].T
def tube(C,r,k=8,ell=None,up=(0,0,1)):     # closed tube; r may vary; ell=(a,b) factors along the two normals
    C=np.asarray(C,float); n=len(C); r=np.broadcast_to(np.asarray(r,float),(n,)); T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-12
    u=np.cross(T[0],up); 
    if np.linalg.norm(u)<1e-3: u=np.cross(T[0],(1,0,0))
    u/=np.linalg.norm(u); V=[];F=[]; th=np.linspace(0,2*np.pi,k,endpoint=False); ea,eb=ell or (1,1)
    for i in range(n):
        u=u-T[i]*(u@T[i]); u/=np.linalg.norm(u); w=np.cross(T[i],u); V.append(C[i]+r[i]*(np.cos(th)[:,None]*u*ea+np.sin(th)[:,None]*w*eb))
    V=np.vstack(V)
    for i in range(n-1):
        for j in range(k): a=i*k+j; b=i*k+(j+1)%k; F+=[[a,b,b+k],[a,b+k,a+k]]
    c0=len(V); V=np.vstack([V,C[0]-T[0]*r[0]*.5,C[-1]+T[-1]*r[-1]*.5])
    for j in range(k): F+=[[c0,(j+1)%k,j],[c0+1,(n-1)*k+j,(n-1)*k+(j+1)%k]]
    return V,np.array(F)
def blob(c,r,k=12):       # ellipsoid
    V=[];F=[]; m=k//2+1; c=np.array(c,float); r=np.array(r,float)
    for i in range(m+1):
        p=np.pi*i/m
        for j in range(k): t=2*np.pi*j/k; V.append(c+r*[np.sin(p)*np.cos(t),np.cos(p),np.sin(p)*np.sin(t)])
    for i in range(m):
        for j in range(k): a=i*k+j; b=i*k+(j+1)%k; F+=[[a,b,b+k],[a,b+k,a+k]]
    return np.array(V),np.array(F)
def join(L):
    o=0;V=[];F=[]
    for v,f in L: V.append(v); F.append(f+o); o+=len(v)
    return np.vstack(V),np.vstack(F)
def normals(v,f):
    n=np.zeros_like(v); c=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]])
    for i in range(3): np.add.at(n,f[:,i],c)
    return n/(np.linalg.norm(n,axis=1)[:,None]+1e-15)
def orient(v,f):
    if np.einsum('ij,ij->i',v[f[:,0]],np.cross(v[f[:,1]],v[f[:,2]])).sum()<0: f=f[:,::-1]
    return v,f
_d=nd.distance_transform_edt(np.pad(Vol==0,((0,8),(0,0),(0,0)),constant_values=True))*.5; _g=np.indices(_d.shape); _c=[_g[i]*.5+ORG[i] for i in range(3)]
_m=np.where((_c[1]>-7)&(_c[1]<-2)&(_c[2]>-40)&(_c[2]<-32)&(_c[0]<-15),_d,-1); _j=np.unravel_index((np.minimum(_m,3.2)-.02*np.abs(_c[0]+20)).argmax(),_m.shape); GP=[float(_c[i][_j]) for i in range(3)]; print('trigeminal ganglion site',GP,'clearance',_d[_j])
SRC_C='Drawn for this atlas along the vertebral canal and foramina of this model (schematic calibre)'
SRC_N='Drawn for this atlas: schematic shape at its position in the Allen Human Reference Atlas 3D 2020 brain (CC BY 4.0)'
# half width and half depth of the cord (mm): cervical and lumbar enlargements
DIM={'C1':(6,4.6),'C2':(6,4.5),'C3':(6.2,4.4),'C4':(6.6,4.4),'C5':(6.9,4.4),'C6':(6.9,4.4),'C7':(6.6,4.3),'C8':(6.2,4.2),'T1':(5.5,4.1),'T2':(5,3.9),'T3':(4.8,3.8),'T4':(4.7,3.8),'T5':(4.6,3.8),'T6':(4.6,3.8),'T7':(4.6,3.8),'T8':(4.6,3.8),'T9':(4.7,3.9),'T10':(4.8,4),'T11':(5,4.1),'T12':(5.3,4.2),'L1':(5.6,4.4),'L2':(5.8,4.5),'L3':(5.9,4.5),'L4':(5.7,4.4),'L5':(5.3,4.2),'S1':(4.8,3.9),'S2':(4.1,3.5),'S3':(3.4,3),'S4':(2.7,2.5),'S5':(2,1.9),'Co':(1.4,1.4)}
def outline(k=28):        # cross-section of the cord: anterior median fissure, posterior median sulcus
    th=np.linspace(0,2*np.pi,k,endpoint=False); x=np.cos(th); a=np.sin(th); r=1-.20*np.exp(-((th-np.pi/2)/.10)**2)-.07*np.exp(-((th-1.5*np.pi)/.10)**2); return x*r,a*r
def fem_axis():
    M,buf=load('female','nervous'); P=[]; B=[]
    for nme in SEG[:29]:
        z=KIND[nme[0]]; k=int(nme[1:]); w=ORDW[k-1]; p=[p for p in M['parts'] if p['id'].startswith('VH_F_') and re.search(rf'^({nme} segment|{w} {z} spinal)',p['n'],re.I)][0]; v,_=mesh(p,buf); B.append((v,p))
    al=np.vstack([v for v,p in B]); ys=np.arange(al[:,1].max()-.001,al[:,1].min()+.0005,-.001); C=[];hw=[]
    for y in ys: q=al[np.abs(al[:,1]-y)<.0014]; C.append([(q[:,0].min()+q[:,0].max())/2,y,(q[:,2].min()+q[:,2].max())/2]); hw.append((q[:,0].max()-q[:,0].min())/2)
    return nd.gaussian_filter1d(np.array(C),4,axis=0,mode='nearest'),np.array(hw),B
def build(body):
    S=SP[body]; C,T,AN,s,ex=S['C'],S['T'],S['A'],S['s'],dict(S['ex']); parts=[]; X=np.array([1.,0,0])
    def add(id,n,v,f,col,src): v,f=orient(np.asarray(v),np.asarray(f)); parts.append((id,n,v,f,col,src))
    # ---- sacral foramina seen in the frontal projection
    c0,u0,a0=S['sac']; im=(cv2.imread(f'sac_{body}.png',0)==0).astype(np.uint8); lb,n=nd.label(im); H={-1:[],1:[]}
    for i in range(1,n+1):
        q=np.argwhere(lb==i)
        if len(q)>20000 or len(q)<20: continue
        r,cx=q.mean(0); p=c0+X*((cx-320)/4000)+u0*((r-300)/4000); j=np.abs((C-p)@T[np.linalg.norm(C-p,axis=1).argmin()]).argmin(); j=np.linalg.norm(C-p,axis=1).argmin(); H[1 if cx>(320) else -1].append((r,j,p[0]-C[j][0]))
    first=2 if body=='female' else 1
    for k in range(4): 
        ex[f'S{first+k}']=[]
        for sg in(-1,1): r,j,dx=sorted(H[sg])[k]; ex[f'S{first+k}'].append(C[j]+X*dx+AN[j]*.009)
    if body=='female':    # an extra lumbar-type vertebra: the pair below it is S1
        vb=S['VB']; y=(vb[24.5][1][1]+vb[25][2][1])/2; j=np.abs(C[:,1]-y).argmin(); ex['S1']=[C[j]+X*sg*.013+AN[j]*.005 for sg in(-1,1)]
    else:
        vb=S['VB']; j=np.abs(C[:,1]-.996).argmin(); ex['L5']=[C[j]+X*sg*.014+AN[j]*.006 for sg in(-1,1)]
        e=len(C)-45; ex['S5']=[C[e]+X*sg*.007+AN[e]*.001 for sg in(-1,1)]
    e=len(C)-(30 if body=='male' else 6); ex['Co']=[C[e]+X*sg*.005 for sg in(-1,1)]
    # ---- axis of the cord and limits of the segments
    fC,fhw,fB=fem_axis()
    if body=='female': K=fC; D=[(v[:,1].max(),v[:,1].min()) for v,p in fB]; lim=[D[0][0]]+[(D[i][1]+D[i+1][0])/2 for i in range(28)]+[D[28][1]]; segy={n:(lim[i],lim[i+1]) for i,n in enumerate(SEG[:29])}
    else:
        # the same vertebral levels as in the female cord
        fS=SP['female']; mS=S; lev=[L for L in sorted(fS['vs']) if L in mS['vs']]; fv=[np.interp(fS['vs'][L],fS['s'],fS['C'][:,1]) for L in lev]; mv=[np.interp(mS['vs'][L],mS['s'],mS['C'][:,1]) for L in lev]
        fv=[fC[0][1]]+[q for q in fv if q<fC[0][1]-.012]; mv=[1.553]+mv[-(len(fv)-1):]
        D=[(v[:,1].max(),v[:,1].min()) for v,p in fB]; lim=[D[0][0]]+[(D[i][1]+D[i+1][0])/2 for i in range(28)]+[D[28][1]]; g=lambda y:np.interp(y,fv[::-1],mv[::-1]); lm=[g(y) for y in lim]; tip=lm[-1]
        lm=lm[:26]+list(np.linspace(lm[25],tip,7)[1:]); segy={n:(lm[i],lm[i+1]) for i,n in enumerate(SEG)}
        T3=np.array(VM['male']['L']); med=np.linalg.solve(T3[:,:3],np.array([0,-42.,-70])-T3[:,3]); med[0]=-.0008
        K=C[(C[:,1]<1.553)&(C[:,1]>=tip)]; K=K+AN[(C[:,1]<1.553)&(C[:,1]>=tip)]*.0005; up=curve([med+[0,.0015,-.0006],med+[0,-.004,-.002],K[14],K[24]],26); K=np.vstack([up[:-1],K[24:]]); segy['C1']=(K[0][1],segy['C1'][1])
    KT=np.gradient(K,axis=0); KT/=np.linalg.norm(KT,axis=1)[:,None]; KA=np.cross(KT,X); KA/=np.linalg.norm(KA,axis=1)[:,None]; KA*=np.sign(KA[:,2:3])
    print(body,'cord',K[0].round(4),K[-1].round(4),'segments',{k:round(v[1],3) for k,v in segy.items() if k in('C8','T12','L5','S5','S4')},{L:round(float(np.interp(S['vs'][L],S['s'],C[:,1])),3) for L in S['vs'] if L in(7,17,19,20,21)})
    mid=[np.mean(segy[n]) for n in segy]; hwm=np.array([DIM[n][0] for n in segy])/1000; hdm=np.array([DIM[n][1] for n in segy])/1000
    ky=K[:,1]; hw=np.interp(-ky,-np.array(mid),hwm); hd=np.interp(-ky,-np.array(mid),hdm)
    if body=='female': hw=np.interp(-ky,-fC[:,1],nd.gaussian_filter1d(fhw,4)); hd=hw*.76
    else: hw=nd.gaussian_filter1d(hw,4); hd=nd.gaussian_filter1d(hd,4); q=np.clip((np.arange(len(K))[::-1]+2)/16,0,1)**.6; hw*=np.where(ky<segy['S3'][0],np.minimum(1,q),1); hd*=np.where(ky<segy['S3'][0],np.minimum(1,q),1)
    kt=lambda i,u,v:K[i]+X*u*hw[i]+KA[i]*v*hd[i]       # u: right(-) to left(+), v: posterior(-) to anterior(+), in half widths
    ki=lambda y:int(np.abs(ky-y).argmin())
    CC={'C':'#e8b04a','T':'#6fae8f','L':'#5b93d6','S':'#c77ab8'}
    if body=='male':
        ox,oa=outline()
        for nme in SEG:
            a,b=ki(segy[nme][0]),ki(segy[nme][1]); b=max(b,a+2); R=[np.array([K[i]+X*x*hw[i]+KA[i]*q*hd[i] for x,q in zip(ox,oa)]) for i in range(a,min(b,len(K)-1)+1)]; k=len(ox); V=np.vstack(R); F=[]
            for i in range(len(R)-1):
                for j in range(k): p=i*k+j; q=i*k+(j+1)%k; F+=[[p,q,q+k],[p,q+k,p+k]]
            for e,off in ([(R[0],0)] if nme=='C1' else [])+([(R[-1],(len(R)-1)*k)] if nme=='Co' else []):   # neighbouring segments close each other
                c=len(V); V=np.vstack([V,e.mean(0)]); F+=[[c,off+j,off+(j+1)%k] if off else [c,off+(j+1)%k,off+j] for j in range(k)]
            t=nme if nme!='Co' else 'Coccygeal'; add('CORD_seg_'+nme,f'{t} segment of spinal cord'+(' (conus medullaris)' if nme in('S3','S4','S5','Co') else ''),V,np.array(F),CC[nme[0]] if nme!='Co' else '#a78a6d',SRC_C)
    # one smooth envelope of the cord, shown as glass around the tracts
    ox,oa=outline(24); R=[np.array([K[i]+X*x*hw[i]*1.03+KA[i]*q*hd[i]*1.03 for x,q in zip(ox,oa)]) for i in range(0,len(K),3)]; k=24; F=[[a+q for q in t] for i in range(len(R)-1) for j in range(k) for a in [i*k] for t in ([j,(j+1)%k,(j+1)%k+k],[j,(j+1)%k+k,j+k])]; add('CORD_ghost','Spinal cord (outline)',np.vstack(R),np.array(F),'#e9d9c6',SRC_C)
    # ---- roots
    tipi=len(K)-1; tips=K[-1]; canal=lambda y:int(np.abs(C[:,1]-y).argmin())
    rng=np.random.default_rng(3)
    for si,nme in enumerate(SEG):
        a,b=(ki(segy[nme][0]),ki(segy[nme][1])) if nme in segy else (len(K)-3-(nme=='S5')*2,len(K)-1-(nme=='S5'))
        cau=si>=21; full=(f'{nme}' if nme!='Co' else 'coccygeal')+' spinal nerve'
        for sg,sd,sn in((-1,'L','Right'),(1,'R','Left')):
            E=np.array(ex[nme][0 if sg<0 else 1]); je=int(np.linalg.norm(C-E,axis=1).argmin()); jt=int(np.linalg.norm(C-K[b],axis=1).argmin()); w=E-C[je]; dx=w[0]; wa=w@AN[je]
            small=nme in('S4','S5','Co'); rg=.0012 if small else .0026 if nme in('C5','C6','C7','C8','L3','L4','L5','S1','S2') else .0019; out=np.array([dx,0,0])+AN[je]*wa
            od=out/np.linalg.norm(out); G=C[je]+out; far=G+od*(.004 if small else .008)+T[je]*(.003)
            rank=(si-20)/11                                       # cauda equina: the lower the root, the nearer to the midline
            jj=max(je-7,jt+1)
            for kind,vv,tt in(('Dorsal',-1,'d'),('Ventral',1,'v')):
                L=[]; nr=1 if small else 3; pa=.55 if kind=='Dorsal' else .5
                gg=G+(np.zeros(3) if kind=='Dorsal' else AN[je]*.0016-od*0)+T[je]*(0 if kind=='Dorsal' else .0012)
                off=lambda f:X*sg*(np.clip(.0068-.0052*rank,.0012,.0068) if cau else .0062)*f+AN[je]*vv*(.0022 if cau else .0016)*(1-.3*f)
                path=[]
                if je-jt>14:
                    js=np.linspace(jt+5,jj,max(3,min(9,(je-jt)//16))).astype(int); path=[C[j]+X*sg*((np.clip(.0072-.0056*rank,.0012,.0072)) if cau else .0062)+AN[j]*vv*(.0026 if cau else .0018) for j in js]
                    if cau: path=[p+X*sg*.0004*rng.uniform(-1,1)+AN[jt]*.0006*rng.uniform(-1,1) for p in path]
                conv=path[0] if path else K[b]*.35+gg*.65
                for q in range(nr):
                    i=int(round(a+(b-a)*(q+.5)/nr)); i=min(i,len(K)-1); p0=kt(i,sg*.80*(1 if kind=='Dorsal' else .78),vv*pa)
                    p1=kt(i,sg*1.18,vv*.62)+KT[i]*.002
                    pts=[p0,p1]+(path+[gg-od*.0035] if path else [conv,gg-od*.0035])+[gg]
                    L.append(tube(curve(pts,max(9,min(30,len(pts)*4))),.00042 if not cau else .00048,5 if cau else 5))
                if not small or kind=='Dorsal' or True:
                    v,f=join(L); add(f'CORD_{tt}r_{nme}_{sd}',f'{kind} root of {sn.lower()} {full}'+(' (cauda equina)' if cau else ''),v,f,('#4f8fd8' if kind=='Dorsal' else '#d8574a') if not cau else ('#7fb2ea' if kind=='Dorsal' else '#e98a6c'),SRC_C)
            if nme!='Co':
                v,f=tube(curve([G-od*rg*1.7,G,G+od*rg*1.7],7),[rg*.35,rg*.8,rg*.98,rg,rg*.98,rg*.8,rg*.4],9); add(f'CORD_dg_{nme}_{sd}',f'Dorsal root ganglion of {sn.lower()} {full}',v,f,'#e9a23b',SRC_C)
            dr=G+od*(.007 if not small else .004)-AN[je]*(.007 if not small else .002)
            vr=[G+od*rg*1.2,G+od*rg*2.2+AN[je]*.0006,far,far+od*(.010 if not small else .004)+T[je]*(.004)+AN[je]*(.003)]
            v,f=join([tube(curve(vr,11),rg*.62,8),tube(curve([G+od*rg*2.4,G+od*(rg*2.4+.002)-AN[je]*.0015,dr],7),rg*.36,6)]); add(f'CORD_sn_{nme}_{sd}',f'{sn} {full}',v,f,'#f0d060',SRC_C)
    # ---- filum terminale and spinal part of the accessory nerve
    jt=int(np.linalg.norm(C-tips,axis=1).argmin()); s2=ex['S2'][0]; j2=int(np.linalg.norm(C-s2,axis=1).argmin()); end=len(C)-(14 if body=='male' else 1)
    js=np.linspace(jt+6,j2,9).astype(int); v,f=tube(curve([K[-1]-KT[-1]*.001]+[C[j]-AN[j]*.0002 for j in js],40),np.linspace(.0008,.00045,40),7); add('CORD_filum_int','Filum terminale internum (pial part)',v,f,'#f4f1e6',SRC_C)
    pts=[C[j] for j in np.linspace(j2,end,5).astype(int)]
    if body=='female':
        M,buf=load('female','skeletal'); p=[p for p in M['parts'] if p['n']=='Coccyx'][0]; cv,_=mesh(p,buf); q=cv[cv[:,1]>cv[:,1].max()-.004]; pts=pts[:-1]+[pts[-1],np.array([q[:,0].mean(),q[:,1].mean()-.002,q[:,2].min()-.0005])]
    v,f=tube(curve(pts,20),.0006,7); add('CORD_filum_ext','Filum terminale externum (coccygeal ligament)',v,f,'#cfc6a8',SRC_C)
    mk={'dural':C[j2].round(4).tolist(),'tip':K[-1].round(4).tolist()}
    # ================= brain stem and tracts, in brain millimetres =================
    Mi={}
    for sd in 'LR': T3=np.array(VM[body][sd]); Mi[sd]=(np.linalg.inv(T3[:,:3]),T3[:,3])
    tb=lambda v,sd:(np.asarray(v,float)-Mi[sd][1])@Mi[sd][0].T
    def both(id,n,g,col,src=SRC_N):
        for sd,sn in(('L','Right'),('R','Left')): v,f=g; add(f'CORD_{id}_{sd}',f'{sn} {n}',tb(v,sd),f,col,src)
    t=lambda P,r,n=24,k=9,ell=None:tube(curve(P,n),r,k,ell)
    SE='#5b9be0'; SM='#e0483e'; BM='#e88a3c'; PS='#9a62d0'
    # nuclei: somatic motor red, branchial motor orange, parasympathetic violet, sensory blue
    both('n_ew','accessory oculomotor (Edinger-Westphal) nucleus',t([(-1.1,-26.4,-5),(-1.1,-28.2,-9)],[.4]+[.75]*8+[.4],10),PS)
    both('n_3','nucleus of oculomotor nerve',t([(-1.6,-25.6,-4.4),(-1.7,-27.2,-10)],[.6]+[1.25]*10+[.6],12),SM)
    both('n_4','nucleus of trochlear nerve',blob((-1.8,-30.6,-14),(1.1,1.0,1.3)),SM)
    both('n_5me','mesencephalic nucleus of trigeminal nerve',t([(-3.6,-30,-6),(-4,-33.5,-14),(-5,-36,-22),(-6.8,-37,-29)],.6,20),SE)
    both('n_5m','motor nucleus of trigeminal nerve',blob((-6.4,-35.4,-31),(1.4,1.4,2)),BM)
    both('n_5p','principal (chief) sensory nucleus of trigeminal nerve',blob((-9.4,-36.4,-31),(1.3,1.3,2.2)),SE)
    both('n_5s','spinal nucleus of trigeminal nerve',t([(-9.2,-37.4,-34),(-8.8,-39.5,-42),(-8,-42,-50),(-7,-44,-58),(-5.6,-45.4,-66),(-4.3,-43.4,-70)],[.7]+[1.1]*26+[.8],28),SE)
    both('n_6','nucleus of abducens nerve',blob((-2.2,-39.6,-37.5),(1.2,1.1,1.4)),SM)
    both('n_7','motor nucleus of facial nerve',blob((-6,-36,-42),(1.4,1.4,2)),BM)
    both('n_ss','superior salivatory nucleus',blob((-4.2,-38.4,-41.5),(.8,.8,1.2)),PS)
    both('n_is','inferior salivatory nucleus',blob((-4.4,-41.6,-47.5),(.8,.8,1.1)),PS)
    both('n_8c','cochlear nuclei',join([blob((-12.6,-43.2,-46),(1.3,1.0,1.7)),blob((-13,-40.6,-45),(1.1,1.3,1.6))]),'#2f6fb8')
    both('n_8v','vestibular nuclei',join([blob((-6.6,-38.8,-36),(1.4,1.1,2)),blob((-7.4,-40.4,-40.5),(1.4,1.2,2)),blob((-4.6,-41.6,-44),(1.6,1.1,2.6)),blob((-7,-43.2,-48.5),(1.2,1.1,2.6))]),'#7fb8ee')
    both('n_sol','nucleus of solitary tract',t([(-4.8,-41.2,-46),(-4.4,-43.6,-52),(-3.4,-45.8,-58),(-1.6,-47.2,-63.5)],[.5]+[.85]*20+[.5],22),'#3fb4a8')
    both('n_amb','nucleus ambiguus',t([(-6.2,-39.4,-47.5),(-6.1,-40.2,-54),(-5.6,-41.4,-62)],.65,16),BM)
    both('n_10','dorsal nucleus of vagus nerve',t([(-2.9,-43,-49.5),(-2.7,-44.8,-55),(-1.9,-46.2,-61.5)],[.4]+[.8]*14+[.4],16),PS)
    both('n_12','nucleus of hypoglossal nerve',t([(-1.2,-42.2,-49.5),(-1.2,-43.6,-55),(-1.2,-44.4,-61.5)],[.5]+[.9]*14+[.5],16),SM)
    both('n_gr','gracile nucleus',t([(-1.4,-48.4,-61.5),(-1.3,-47.6,-67)],[.5]+[.95]*8+[.5],10),'#2f86c9')
    both('n_cu','cuneate nucleus',t([(-3.8,-47.6,-60),(-3.6,-47,-66.5)],[.6]+[1.15]*8+[.6],10),'#58b0e6')
    both('fn7','facial nerve: internal genu around the abducens nucleus',t([(-5.4,-37,-41.4),(-2.6,-40.6,-40),(-.9,-41.2,-38),(-1.8,-41.4,-35.8),(-4.6,-39.6,-36),(-8.6,-36.6,-41),(-12.4,-35.6,-46)],.45,36,6),'#f0b060')
    # roots of the cranial nerves; their course through the cisterns avoids the brain tissue of the label volume
    from skimage.graph import route_through_array
    fre=np.pad(Vol==0,((0,8),(0,0),(0,0)),constant_values=True); dist=nd.distance_transform_edt(fre)*.5; COST=np.where(fre,1+6*np.clip(1.6-dist,0,2),60.)
    def course(P,sm=5):
        out=[]
        for a,b in zip(P[:-1],P[1:]):
            q=[tuple(np.clip(np.round((np.array(x)-ORG)/.5).astype(int),0,np.array(COST.shape)-1)) for x in(a,b)]; lo=np.maximum(np.minimum(*map(np.array,q))-24,0); hi=np.minimum(np.maximum(*map(np.array,q))+25,COST.shape)
            w,_=route_through_array(COST[lo[0]:hi[0],lo[1]:hi[1],lo[2]:hi[2]],tuple(np.array(q[0])-lo),tuple(np.array(q[1])-lo),geometric=True); w=(np.array(w)+lo)*.5+ORG; out+=list(w if not out else w[1:])
        w=nd.gaussian_filter1d(np.array(out),sm,axis=0,mode='nearest'); w[0]=P[0]; return w[::4]
    Y='#f2d34a'
    both('cn3','oculomotor nerve (CN III)',t(course([(-1.8,-15,-16),(-9,2,-22)]),1.1,26,9),'#f2d34a')
    both('cn4','trochlear nerve (CN IV)',t(course([(-2.6,-40,-17),(-18,-32,-21),(-12,-1,-25)]),.5,44,7),'#e9b93a')
    G5=np.array(GP)
    both('cn2','optic nerve (CN II)',t(course([(-3,7.5,-19.6),(-12,19,-22.5)]),1.9,20,10),'#f4e6b0')
    v,f=join([t([(-4.6,3,-19.3),(0,5.6,-19.4),(4.6,3,-19.3)],2,14,10,(1,.7)),t([(-3.4,8,-19.6),(0,5.6,-19.4),(3.4,8,-19.6)],1.9,14,10,(1,.75))]); add('CORD_chiasm','Optic chiasm',np.where((v[:,0]<=0)[:,None],tb(np.c_[-np.abs(v[:,0]),v[:,1:]],'L'),tb(np.c_[-np.abs(v[:,0]),v[:,1:]],'R')),f,'#f4e6b0',SRC_N)
    v=t([(0,1,-21.5),(0,1.4,-25),(0,.6,-29)],[1.3]*4+[.8]*8,12,9)[0]; f=t([(0,1,-21.5),(0,1.4,-25),(0,.6,-29)],[1.3]*4+[.8]*8,12,9)[1]; w,g=blob((0,-1.2,-31.6),(5,3.6,2.8),18)
    mid2=lambda v:(lambda m:(m[0]*(1-m[2])+m[1]*m[2]))((tb(v*[1,1,1],'L'),tb(v*[-1,1,1],'R'),np.clip(v[:,0:1]*.25+.5,0,1)))
    add('CORD_infund','Infundibulum (pituitary stalk)',mid2(v),f,'#d08fa4',SRC_N); add('CORD_pituit','Pituitary gland',mid2(w),g,'#c96f86',SRC_N)
    both('cn5','trigeminal nerve (CN V)',join([t(course([(-18.5,-26,-34),G5]),1.9,14,10,(1,1.2)),t(course([(-18,-24.5,-31.6),tuple(np.array(G5)+[1.5,0,1.5])]),.6,14,6)]),'#f6e08a')
    both('g5','trigeminal ganglion',blob(G5,(2.1,2.8,3.4),14),'#e9a23b')
    both('cn5b','trigeminal nerve: ophthalmic (V1), maxillary (V2) and mandibular (V3) divisions',join([t([G5+np.array(q) for q in Q],r_,12,7) for Q,r_ in(([(0,1.5,1.5),(1.5,5,3.5),(2.5,9,5)],.9),([(-.5,2,0),(-.5,6,-.5),(-1,11,-1)],1.1),([(-1,1,-2),(-3,3,-6),(-4,4,-11)],1.3))]),'#f6e08a')
    both('cn6','abducens nerve (CN VI)',t(course([(-4,-27.5,-48.2),(-6,-10.5,-38),(-10,-2,-29)]),.6,30,7),'#d9c04a')
    both('cn7','facial nerve (CN VII)',t(course([(-12.2,-35,-47),(-26,-25,-43)]),.9,16,8),'#f0a83c')
    both('cn7i','intermediate nerve',t(course([(-13,-36.2,-47.6),(-26,-26.2,-43.6)]),.33,16,6),'#c9862c')
    both('cn8','vestibulocochlear nerve (CN VIII)',t(course([(-13.8,-38,-47.6),(-26,-27.6,-44.6)]),1.15,16,9),'#8fd0c8')
    def rl(P,end,r,mid=None): return join([t([p,(np.array(p)*.45+np.array(mid if mid is not None else end)*.55),end],r,10,5) for p in P])
    e9=(-18.5,-35.5,-50); e10=(-18.5,-36.5,-53.5); e11=(-18,-37,-57.5); e12=(-13.5,-28.5,-57.5)
    both('cn9','glossopharyngeal nerve (CN IX)',join([rl([(-10.2,-39.6,-49),(-10.2,-39.8,-50.4)],e9,.35),t([e9,(-24,-31,-51),(-29,-27,-55)],.75,12,7)]),'#7cc46a')
    both('cn10','vagus nerve (CN X)',join([rl([(-10.2,-40.2,-52+0.0-q*1.3) for q in range(5)],e10,.35),t([e10,(-23.5,-31.5,-55.5),(-27.5,-28,-61)],1.15,12,8)]),'#4fa85a')
    # accessory nerve: spinal rootlets of C1-C5 run up beside the cord
    for sg,sd,sn in((-1,'L','Right'),(1,'R','Left')):
        ii=[ki(np.mean(segy[n])) for n in('C5','C4','C3','C2','C1')]; pth=[kt(i,sg*1.02,-.05)+X*sg*.0009 for i in ii]; tops=tb([(-11,-41.5,-64),e11],sd); g=[tube(curve(pth+list(tops)+list(tb([(-22.5,-32.5,-59),(-26,-29.5,-65)],sd)),46),np.r_[np.linspace(.00025,.0007,20),np.full(26,.0008)],7)]
        for i in range(ii[4]-4,ii[0],4): j=np.argmin(np.linalg.norm(np.array(g[0][0])-kt(max(i-4,0),sg*1.1,-.05),axis=1)); g.append(tube(curve([kt(max(i,0),sg*.9,-.06),g[0][0][j]],4),.00022,5))
        v,f=join(g); add(f'CORD_cn11_{sd}',f'{sn} accessory nerve (CN XI) with its spinal root',v,f,'#b98ad6',SRC_C)
        i0,i1=ki(segy['C1'][0])+2,ki(segy['C5'][1]); v,f=tube(curve([kt(i,sg*.42,.12) for i in np.linspace(i0,i1,8).astype(int)],24),.0007,7); add(f'CORD_n_11_{sd}',f'{sn} nucleus of accessory nerve (C1–C5)',v,f,BM,SRC_C)
    both('cn12','hypoglossal nerve (CN XII)',join([rl([(-5.9,-32.4+q*-.75,-50.5-q*1.9) for q in range(6)],e12,.33),t([e12,(-18.5,-25.5,-59),(-23,-23,-61)],.85,12,7)]),'#e07a9a')
    # ---- corticospinal and corticobulbar tract
    ur=lambda i:max(0,min(len(K)-1,int(i)))
    def cordrun(u,v,y0,y1,n): return [kt(i,u,v) for i in np.linspace(ki(y0),ki(y1),n).astype(int)]
    def _z2(PB,sd,bodypts,r,n=120,k=9): return tube(curve(list(tb(PB,sd))+bodypts,n),r,k)
    bot=lambda nme:segy[nme][1] if nme in segy else K[-3][1]
    for sg,sd,sn,cm,cs in((-1,'L','Right','#e0402f','#2f6fd0'),(1,'R','Left','#f59a23','#2aa79a')):
        o={'L':'R','R':'L'}[sd]; osn={'Right':'left','Left':'right'}[sn]
        FB=[('leg','leg area',(-6,-26,64),(-16,-23,42),(-23.5,-19,20),(-21.5,-17.5,8),(-17.5,-17.5,-14)),('trunk','trunk area',(-18,-20,66),(-21,-20,44),(-24.5,-17,20),(-20.5,-13.5,8),(-15.5,-16.5,-14)),('arm','upper limb area',(-36,-19,55),(-29,-17,40),(-25.5,-14.5,20),(-19.5,-10,8),(-13.5,-15.5,-14)),('head','head and neck area (corticobulbar)',(-51,-3,34),(-36,-9,28),(-25.5,-9,18),(-17.5,-5.5,8),(-11,-14,-14))]
        for key,lab,*P in FB:
            pons=(-7+{'leg':-2,'trunk':-.7,'arm':.7,'head':2}[key],-24,-33); shade={'leg':0,'trunk':1,'arm':2,'head':3}[key]
            col=[['#b3261c','#d63a2c','#ee6a56','#f7a08c'],['#c26a08','#e8861a','#f6a84a','#fbcf90']][sg>0][shade]
            if key=='head': Q=P+[(-9.5,-18,-22),pons,(-4.6,-30.5,-44),(-4,-32.5,-50)]; br=[t([(-6,-24,-33+0),(-3.2,-32,-35),(-5.5,-35,-32)],.35,10,5),t([(-4.4,-31.5,-46.5),(-4.4,-35.5,-44),(-5.6,-36,-42.6)],.35,10,5),t([(-4,-32.5,-50),(-3,-38,-52),(-1.4,-43,-54)],.35,10,5)]
            else: Q=P+[(-9.5-{'leg':3,'trunk':2,'arm':1}[key],-19,-22),pons,(-4.2+{'leg':-.8,'trunk':0,'arm':.8}[key],-30.5,-44),(-3.2+{'leg':-.7,'trunk':0,'arm':.7}[key],-33.6,-56),(-2.8+{'leg':-.6,'trunk':0,'arm':.6}[key],-37.4,-63.5)]; br=[]
            rr=np.interp(np.linspace(0,1,64),[0,.12,.3,1],[1.5,1.3,1.05,.95]); v,f=join([t(Q,rr,64,8)]+br)
            fan=[]; b0=np.array(P[0]); d=(np.array(P[1])-b0)/np.linalg.norm(np.array(P[1])-b0); side=np.cross(d,(0,1,0)); side/=np.linalg.norm(side)
            for q in(-1,1): fan.append(t([b0+side*q*4,b0+d*7+side*q*2.4,b0+d*16],.7,10,6))
            v,f=join([(v,f)]+fan); add(f'CORD_cst_{key}_{sd}',f'{sn} '+('corticobulbar (corticonuclear) fibres, head area' if key=='head' else f'corticospinal tract: fibres from the {lab}'),tb(v,sd),f,col,SRC_N)
        # decussation: about nine tenths of the fibres cross to the lateral column of the other side
        c1=ki(segy['C1'][0]); st=tb([(-2.8,-37.4,-63.5),(-2,-39.4,-66.5)],sd); y1=np.mean(segy['C2']); L=[]
        for q in(-1,0,1): L.append(tube(curve([st[0]+KT[0]*q*.0012,st[1]+KT[0]*q*.0012]+[kt(ur(c1+2+q),-sg*.18,-.05)]+[kt(ur(c1+7+q),-sg*.42,-.3)]+[kt(ur(c1+12),-sg*.60,-.32)],22),.0007,7))
        v,f=join(L); add(f'CORD_dec_{sd}',f'Decussation of pyramids: fibres of the {sn.lower()} corticospinal tract',v,f,'#d63a2c' if sg<0 else '#e8861a',SRC_N)
        yt=K[ur(c1+12)][1]; ye=bot('S4') if body=='female' else np.mean(segy['S4']); pts=[kt(i,-sg*.60,-.32) for i in np.linspace(c1+12,ki(ye),26).astype(int)]; hh=np.interp([p[1] for p in curve(pts,120)][::-1],ky[::-1],hw[::-1])[::-1]; v,f=tube(curve(pts,120),np.linspace(.26,.12,120)*hh,9)
        add(f'CORD_lcst_{o}',f"{osn.capitalize()} lateral corticospinal tract (crossed, from the {sn.lower()} hemisphere)",v,f,'#d63a2c' if sg<0 else '#e8861a',SRC_C)
        v,f=tube(curve(list(tb([(-2.4,-37.2,-64)],sd))+[kt(i,sg*.15,.62) for i in np.linspace(c1+5,ki(segy['T6'][0]),14).astype(int)],70),np.linspace(.00075,.0004,70),7); add(f'CORD_acst_{sd}',f'{sn} anterior corticospinal tract (uncrossed)',v,f,'#ff9a8a' if sg<0 else '#ffd08a',SRC_C)
        # ---- posterior column - medial lemniscus
        cg,cc=('#2457b8','#4f93e8') if sg<0 else ('#12857a','#3fc4b4')
        yb=bot('S5') if 'S5' in segy else K[-4][1]; gr=[kt(i,-sg*.15,-.66) for i in np.linspace(ki(yb),ur(c1+2),24).astype(int)]; ng=tb([(-1.4,-48,-65)],o); cu=[kt(i,-sg*.40,-.62) for i in np.linspace(ki(segy['T6'][0]),ur(c1+2),16).astype(int)]; nc=tb([(-3.6,-47,-64)],o)
        v,f=tube(curve(gr+list(ng),110),np.linspace(.0004,.00085,110),8); add(f'CORD_fg_{o}',f'{osn.capitalize()} gracile fasciculus (lower limb and lower trunk)',v,f,cg,SRC_C)
        v,f=tube(curve(cu+list(nc),70),np.linspace(.0005,.0012,70),8); add(f'CORD_fc_{o}',f'{osn.capitalize()} cuneate fasciculus (upper limb and upper trunk)',v,f,cc,SRC_C)
        L=[]
        for q in range(4):
            z=-65+q*1.4; a1=tb([(-2.4,-47,z),(-3.6,-44,z+.3),(-1.4,-40.6,z+.6)],o); a2=tb([(-.9,-39.2,z+1.2),(-1,-38.6,z+4)],sd); L.append(tube(curve(list(a1)+list(a2),18),.00035,6))
        v,f=join(L); add(f'CORD_iaf_{o}',f'Internal arcuate fibres of the {osn} gracile and cuneate nuclei (sensory decussation)',v,f,'#8fc1ff' if sg<0 else '#9fe6dc',SRC_N)
        v,f=t([(-1,-38.8,-62),(-1.1,-37.4,-55),(-1.8,-34.6,-47),(-4.4,-34.4,-38),(-6.6,-33,-28),(-9.4,-26.5,-16),(-13,-24.5,-7),(-17,-21.5,1)],[.9]*10+[1.1]*50,60,9,(1,1.3)); add(f'CORD_ml_{sd}',f'{sn} medial lemniscus',tb(v,sd),f,'#3a78dc' if sg<0 else '#22a497',SRC_N)
        for key,lab,P in(('leg','leg area of the postcentral gyrus',[(-17.6,-21.5,4),(-22.5,-23.5,16),(-18,-30,42),(-6,-35,63)]),('arm','upper limb area of the postcentral gyrus',[(-17.6,-21,4),(-24.5,-21.5,18),(-31,-26,38),(-40,-27,54)]),('face','face area of the postcentral gyrus (from the ventral posteromedial nucleus)',[(-13.8,-20.5,2.6),(-22,-19,12),(-31,-17,24),(-54,-14,34)])):
            v,f=t(P,1.05,40,8); add(f'CORD_tcr_{key}_{sd}',f'{sn} thalamocortical fibres to the {lab}',tb(v,sd),f,{'leg':'#7fa9f0','arm':'#9cc0f8','face':'#c2d8fc'}[key] if sg<0 else {'leg':'#6fcabf','arm':'#93dbd2','face':'#bdebe5'}[key],SRC_N)
        # ---- spinothalamic tract
        cv_='#8a4fc0' if sg<0 else '#c04f9a'; y0=segy['L4'][0]; L=[]; pts=[kt(i,sg*.62,.38) for i in np.linspace(ki(y0),ur(c1+2),24).astype(int)]
        for nme in('L4','L1','T10','T6','T2','C6','C3'):
            i=ki(np.mean(segy[nme])); L.append(tube(curve([kt(ur(i+3),-sg*.95,-.52),kt(ur(i+2),-sg*.42,-.38),kt(i,0,.16),kt(ur(i-3),sg*.62,.38)],14),.0004,6))
        v,f=join([tube(curve(pts+list(tb([(-7.6,-40.4,-60),(-8.6,-41.2,-52)],sd)),100),np.r_[np.linspace(.0005,.0009,100)],8)]+L); add(f'CORD_stt_{sd}',f'{sn} spinothalamic tract (pain and temperature, touch and pressure) crossing in the anterior white commissure',v,f,cv_,SRC_C)
        v,f=t([(-8.6,-41.2,-52),(-9,-39.4,-44),(-9.6,-36.6,-34),(-10.4,-32.5,-22),(-11,-28.5,-12),(-15,-25,-4),(-18.4,-22.5,1)],.95,40,8); add(f'CORD_sl_{sd}',f'{sn} spinal lemniscus (spinothalamic tract in the brain stem)',tb(v,sd),f,cv_,SRC_N)
        # ---- posterior spinocerebellar tract
        v,f=tube(curve([kt(i,sg*.84,-.30) for i in np.linspace(ki(segy['L2'][0]),ur(c1+2),24).astype(int)]+list(tb([(-9,-45,-60),(-11,-43,-48),(-11.6,-42.6,-40),(-11,-48,-34),(-8,-58,-34)],sd)),110),np.linspace(.0004,.00085,110),8); add(f'CORD_psc_{sd}',f'{sn} posterior spinocerebellar tract',v,f,'#b8a23a',SRC_C)
    return parts,mk,dict(K=K,hw=hw,hd=hd,segy=segy)
def write(body,parts,mk):
    buf=bytearray(); E=[]
    def put(a):
        while len(buf)%4: buf.append(0)
        o=len(buf); buf.extend(a.tobytes()); return o
    for id,n,v,f,col,src in parts:
        assert np.isfinite(v).all() and len(v)<65536,id
        nr=normals(v,f); lo,hi=v.min(0),v.max(0); p=dict(id=id,n=n,c='',s='cord',vc=len(v),ic=int(f.size)); p['po']=put(np.round((v-lo)/np.maximum(hi-lo,1e-9)*65535).astype(np.uint16)); p['no']=put(np.round(nr*127).astype(np.int8)); p['io']=put(f.astype(np.uint16))
        p['b']=[round(float(x),4) for x in(*lo,*hi)]; p['q']=1; p['qb']=[round(float(x),6) for x in(*lo,*hi)]; p['i2']=1; p['src']=src; p['col']=col; E.append(p)
    d='data' if body=='male' else 'data-female'; M=json.load(open(A+d+'/manifest.json')); M['parts']=[p for p in M['parts'] if p['s']!='cord']+E; z=gzip.compress(bytes(buf),9,mtime=0)
    M['systems']['cord']=dict(file=d+'/cord.bin.gz',raw=len(buf),gz=len(z),count=len(E)); open(A+d+'/cord.bin.gz','wb').write(z); json.dump(M,open(A+d+'/manifest.json','w'),ensure_ascii=False,separators=(',',':'))
    print(body,len(E),'parts',sum(p['vc'] for p in E),'vertices',round(len(z)/1e6,2),'MB'); assert len({p['id'] for p in E})==len(E)
if __name__=='__main__':
    MK={}; ALL={}
    for body in('male','female'): P,mk,ax=build(body); write(body,P,mk); MK[body]=mk; ALL[body]=P
    d=json.load(open(A+'data/brain_vol.json')); d['cord']=MK; json.dump(d,open(A+'data/brain_vol.json','w'),ensure_ascii=False,separators=(',',':')); pickle.dump(ALL,open('cord_parts.pkl','wb'))
