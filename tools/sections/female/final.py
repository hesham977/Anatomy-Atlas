# all names of the female: CT bones, automatic organs, hand outlines, muscle models, brain
import sys; sys.path[:0]=['/home/claude/vf','/home/claude/ss']
import json,pickle,os,re
from grid import *
import importlib.util as iu, parts, fossa_f as F
G=np.load('g_bone.npy',mmap_mode='r'); A=np.load('g_ph.npy',mmap_mode='r'); BM=np.load('g_m.npy',mmap_mode='r'); bn=json.load(open('bones.json')); R=pickle.load(open('man.pkl','rb')); AS=np.load('arms.npz')
src=open('/home/claude/vh/final.py').read(); a=src.index('ORD='); b=src.index('labels=[None]'); exec(src[a:b])
f2=open('/home/claude/vh/final2.py').read(); a=f2.index('SB={'); b=f2.index('mp=np.zeros'); exec(f2[a:b]); a=f2.index('def mus('); b=f2.index('def apply('); exec(f2[a:b])
new=[None]; ix={}
def lab(n,p,s):
    if n not in ix: ix[n]=len(new); new.append({'n':n,'p':p,'s':s})
    return ix[n]
FL={'Liver':['Liver','Quadrate lobe of liver','Caudate lobe of liver'],'Pancreas':['Head of pancreas','Neck of pancreas','Body of pancreas','Tail of pancreas'],'Small intestine':['Jejunum','Ileum'],'Colon':['Ascending colon','Transverse colon','Descending colon','Sigmoid colon'],'Right kidney':['Right outer cortex of kidney'],'Left kidney':['Left outer cortex of kidney'],'Spleen':['Spleen','Hilum of spleen'],'Portal and splenic veins':['Hepatic portal vein','Splenic vein'],'Inferior vena cava':['Inferior vena cava (a)','Inferior vena cava (b)'],'Right atrium':['Right cardiac atrium'],'Left atrium':['Left cardiac atrium'],'Right ventricle':['Heart right ventricle'],'Left ventricle':['Heart left ventricle'],'Uterus':['Fundus of uterus','Body of uterus','Isthmus of uterus','Cervix: supravaginal part','Cervix: vaginal part (ectocervix)'],'Vagina':['Vagina'],'Female urethra':['Urethra','Female urethra'],'Trachea':['Trachea','Trachea cartilage'],'Rectum':['Rectum'],'Anal canal':['Anal canal']}
lk=lambda n: FL.get(n) or LINK.get(n) or [n]
if __name__=='__main__':
    V=np.zeros((NZ,GH,GW),np.uint16)
    TS[0]={k:v for k,v in TS[0].items()}; TS[3]={k:v for k,v in TS[3].items() if k in('spinal_cord','autochthon_left','autochthon_right')}
    from totalsegmentator.map_to_binary import class_map_5_parts as cm5
    seg={j:np.load(f'seg{j}.npy') for j in TS}; want={}
    for j,d in TS.items():
        inv={v:k for k,v in cm5[PART[j]].items()}
        for k,n in d.items(): want[(j,inv[k])]=lab(n,lk(n),'muscle' if 'muscle' in n else 'organ')
    for (j,c),_ in want.items():
        m=seg[j]==c; l,n=nd.label(m)
        if n>1: nm=cm5[PART[j]][c]; s=np.bincount(l.ravel()); s[0]=0; f=.5 if 'lung' in nm or 'liver' in nm else .04; bad=s<f*s.max(); bad[0]=False; seg[j][bad[l]]=0
    bmap=np.zeros(256,np.uint16); arm={'LEFT':[],'RIGHT':[]}; dub=set()
    AR=('HUMERUS','RADIUS','ULNA','CAPIT','HAMATE','LUNATE','PISI','SCAPHOID','TRAPEZ','TRIQ','METACARPAL','PHALANGE_HAND')
    for k,v in bn.items():
        if v=='VERTEBRA_L6': n,l='Sixth lumbar-type vertebra (L6, a normal variation)',['Fifth lumbar vertebra']
        else: n,l=bone(v)
        bmap[int(k)]=lab(n,l,'bone')
        if v.startswith(AR): arm[v.split('_')[-1]].append(int(k))
    Z=seg[0].shape[0]
    for i in range(NZ):
        o=np.zeros((GH,GW),np.uint16); im=A[i].astype(np.int16); fat=(im[...,1]>150)&(im[...,2]>175); fat=cv2.morphologyEx(fat.astype(np.uint8),cv2.MORPH_OPEN,np.ones((2,2),np.uint8))>0; body=np.asarray(BM[i])>0
        k=ck(i); z=(k+.5)/1.5-.5
        if z<Z-1:
            z0=int(max(np.floor(z),0)); z1=z0+1; f=float(np.clip(z-z0,0,1)); best=np.full((GH,GW),.45,np.float32)
            for (j,c),v in want.items():
                a=seg[j][z0]==c; b=seg[j][z1]==c
                if not(a.any() or b.any()): continue
                q=cv2.GaussianBlur(a.astype(np.float32)*(1-f)+b.astype(np.float32)*f,(0,0),.8); q=fromct(q,i,cv2.INTER_LINEAR,mm=1.5)
                if new[v]['n']!='Spinal cord': q[fat]=0
                w=q>best; o[w]=v; best[w]=q[w]
            for v in np.unique(o)[1:]:
                m=(o==v).astype(np.uint8); n,l,s,_=cv2.connectedComponentsWithStats(cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))); keep=s[:,4]>30; keep[0]=False; o[(m>0)&~keep[l]]=0
        if i+1001>=1838: o[(o==ix['Small intestine'])|(o==ix['Colon'])]=0     # the automatic outlines wander into the fat below this level
        g=np.asarray(G[i]).copy()
        for sd,ids in arm.items():
            m=np.isin(g,ids)
            if not m.any(): continue
            t=np.where(m,g,0).astype(np.uint8); g[m]=0
            if sd=='RIGHT' and (1502<=i+1001<=1572 or 1704<=i+1001<=1738): continue
            dy,dx=AS[sd][i]; t=cv2.warpAffine(t,np.float32([[1,0,dx],[0,1,dy]]),(GW,GH),flags=0); g[t>0]=t[t>0]
        for nm in list(R):
            if nm=='Uterus': continue
            m=R[nm].get(1001+i)
            if m is not None: o[m>0]=lab(nm,lk(nm),'organ')
        m=R['Uterus'].get(1001+i)
        if m is not None: o[m>0]=lab('Uterus',lk('Uterus'),'organ')
        b=bmap[g]; o[b>0]=b[b>0]; o[~body]=0; V[i]=o
    # muscle models of the lower limbs
    fs=iu.spec_from_file_location('ffit','/home/claude/duf/fit.py'); Q=iu.module_from_spec(fs); fs.loader.exec_module(Q)
    tab=np.zeros(256,np.uint16); kill=set()
    for q,n in enumerate(Q.n):
        if not n: continue
        _,s,k,m=n.split('_')
        if k=='Muscle': a,b=mus(s,m); tab[q]=lab(a,b,'muscle')
        elif k=='Ligament': a=f'{s} {LG[m]}'; tab[q]=lab(a,[a],'bone')
        elif m in SB: a=f'{s} {SB[m]}'; tab[q]=lab(a,[a],'bone'); kill.add(ix[a])
        elif m in('Sacrum','Coccyx'): a='Sacrum and coccyx'; tab[q]=lab(a,[a],'bone'); kill.add(ix[a])
    kill=np.array(sorted(kill),np.uint16); xs=[0,700,900,1000,1200,1328,1329,1400,1730]
    P=np.array([[1731,-1,-3,1,0],[1731,-1,-3,1,0],[1731,-1.2,-2.9,1,0],[1733,-2.5,-2.3,1,0],[1732,-2.7,-1.6,1,0],[1726,-2.6,-2.6,1.003,0],[1734,-5,-4,.997,-.03],[1734.5,-5.4,-3.4,.995,-.034],[1734,-6,-3.8,.99,-.038]],float)
    for i in range(540,NZ):
        p=[np.interp(i,xs,P[:,j]) for j in range(5)]
        if 1200<i<1250: p[0]=1731.
        L=tab[cv2.warpAffine(Q.sl(int(round(p[0]))-i),Q.mat(p[1:]),(GW,GH),flags=cv2.INTER_NEAREST)]
        if i>=1200: V[i][np.isin(V[i],kill)]=0
        elif (L>0).any(): V[i][np.isin(V[i],kill)]=0
        V[i][L>0]=L[L>0]; V[i][np.asarray(BM[i])==0]=0
    # brain
    L=np.load('/home/claude/ss/f_lab.npy').copy(); z0,y0,x0=8,0,174; S=parts.S; st=S.index(16); cb=[S.index(k) for k in(7,8,46,47,16,15)]; cut=lambda m: m[y0:y0+256,x0:x0+192]; X=np.arange(192)[None]+x0; ctx=[S.index(k) for k in(2,3,41,42,4,5,43,44)]
    for z in range(100,166):
        t=L[z-z0]; t[np.isin(t,cb)]=0; g=cv2.GaussianBlur(A[z,y0:y0+256,x0:x0+192].astype(np.float32),(0,0),.8)@np.array([.3,.5,.2],np.float32); full=np.zeros(t.shape,bool)
        for D in (F.cbl,F.ton):
            if z in D: full|=cut(D[z])
        if z>=136: t[:]=0
        if full.any():
            f=full&(g>62); t[f]=np.where(X<267,S.index(47),S.index(8)).repeat(256,0)[f]
        if z in F.stem: t[cut(F.stem[z])]=st
        if z in F.ven: t[cut(F.ven[z])]=S.index(15)
    Pm=parts.split(L,(127-y0,119-z0,.10),(144-y0,147-z0,-.25)); sub=V[z0:z0+192,y0:y0+256,x0:x0+192]; bone_=np.isin(sub,[ix[n] for n in ix if new[ix[n]]['s']=='bone'])
    for n,m in Pm.items(): sub[m&~bone_]=lab(n,parts.link(n),'organ')
    ce=lab('Cauda equina',['Cauda equina'],'organ'); low=V[1593-1001:]; low[low==ix['Spinal cord']]=ce     # the cord ends at the upper part of L2 (photograph 1592)
    np.save('g_lab.npy',V); json.dump(new,open('labels.json','w')); print(len(new))
