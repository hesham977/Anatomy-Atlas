import sys; sys.path[:0]=['/home/claude/vh','/home/claude/ss','/home/claude/du']; sys.argv=['x']
import numpy as np,json,cv2,re
import parts
V=np.load('/home/claude/vh/g_lab.npy'); np.save('/home/claude/vh/g_lab0.npy',V) if not __import__('os').path.exists('/home/claude/vh/g_lab0.npy') else None
V=np.load('/home/claude/vh/g_lab0.npy'); lb=json.load(open('/home/claude/vh/labels.json')); lb=json.load(open('/home/claude/vh/labels0.json')) if __import__('os').path.exists('/home/claude/vh/labels0.json') else lb; json.dump(lb,open('/home/claude/vh/labels0.json','w'))
BM=np.load('/home/claude/vh/g_m.npy',mmap_mode='r'); PH=np.load('/home/claude/vh/g_ph.npy',mmap_mode='r')
new=[None]; ix={}
def lab(n,p,s):
    if n not in ix: ix[n]=len(new); new.append({'n':n,'p':p,'s':s})
    return ix[n]
drop={'Brain','Left iliopsoas','Right iliopsoas','Left obturator internus','Right obturator internus'}|{f'{s} gluteus {m}' for s in('Left','Right') for m in('maximus','medius','minimus')}
SB={'Femur':'femur','Tibia':'tibia','Fibula':'fibula','Patella':'patella','Pelvis':'hip bone','Talus':'talus','Calcaneous':'calcaneus','Cuboid':'cuboid bone','Navicular':'navicular bone','IntermediateCuneiform':'intermediate cuneiform bone','LateralCuneiform':'lateral cuneiform bone','MedialCuneiform':'medial cuneiform bone'}
mp=np.zeros(256,np.uint16); bone={}
for i,l in enumerate(lb):
    if not l: continue
    if l['n'] in drop: continue
    mp[i]=lab(l['n'],l['p'],l['s'])
W=mp[V]
def mus(s,m):
    S,x=s,s.lower(); D={'BicepsFemorisLong':(f'{S} biceps femoris, long head',[f'Long head of {x} biceps femoris']),'BicepsFemorisShort':(f'{S} biceps femoris, short head',[f'Short head of {x} biceps femoris']),'GastrocnemiusLateral':(f'{S} gastrocnemius, lateral head',[f'Lateral head of {x} gastrocnemius']),'GastrocnemiusMedial':(f'{S} gastrocnemius, medial head',[f'Medial head of {x} gastrocnemius']),
     'InferiorGemellus':(f'{S} inferior gemellus',[f'{S} gemellus inferior']),'SuperiorGemellus':(f'{S} superior gemellus',[f'{S} gemellus superior']),'PeroneusLongus':(f'{S} fibularis longus and brevis',[f'{S} fibularis longus',f'{S} fibularis brevis']),'Illiacus':(f'{S} iliacus',[f'{S} iliacus'])}
    m=re.sub('LongHead$|Longus$','Long',m) if 'Biceps' in m else m; m=re.sub('ShortHead$','Short',m).replace('Hallicus','Hallucis').replace('donosus','dinosus').replace('Quadratis','Quadratus')
    if m in D: return D[m]
    n=re.sub(r'(?<!^)([A-Z])',lambda q:' '+q[1].lower(),m).lower(); return f'{S} {n}',[f'{S} {n}']
LG={'ACL':'anterior cruciate ligament','PCL':'posterior cruciate ligament','LCL':'fibular collateral ligament','MCL':'tibial collateral ligament'}
def apply(O,names,M,dz,z0,cut=None):
    sacr='Sacrum and coccyx'; tab=np.zeros(256,np.uint16); kill=set()
    for i,n in enumerate(names):
        if not n: continue
        _,s,k,m=n.split('_')
        if k=='Muscle': a,b=mus(s,m); tab[i]=lab(a,b,'muscle')
        elif k=='Ligament': a=f'{s} {LG[m]}'; tab[i]=lab(a,[a],'bone')
        elif m in SB: a=f'{s} {SB[m]}'; tab[i]=lab(a,[a],'bone'); kill.add(ix[a])
        elif m in('Sacrum','Coccyx'): tab[i]=lab(sacr,[sacr],'bone'); kill.add(ix[sacr])
    kill=np.array(sorted(kill),np.uint16)
    for z in range(O.shape[0]):
        i=z+z0+dz
        if not 0<=i<len(W) or not O[z].any(): continue
        L=tab[cv2.warpAffine(O[z],M,(581,359),flags=cv2.INTER_NEAREST)]; w=W[i]; w[np.isin(w,kill)]=0
        if i+1001<1700 or True: pass
        w[L>0]=L[L>0]; w[np.asarray(BM[i])==0]=0
if __name__=='__main__':
    from fit import mat
    O=np.load('/home/claude/du/ras.npy'); apply(O,json.load(open('/home/claude/du/ras.json')),mat([.55,-.35,.99,0]),455,120)
    L=np.load('/home/claude/ss/m_lab.npy').copy(); import fossa_m as F
    v=np.load('/home/claude/ss/var.npz'); Q=sum(v[k].astype(np.float32) for k in ('plain','mask','red','blue')); L2=Q.argmax(0); S=parts.S; q=L[40:200-0][:160]; q=L[40:192]; L2=L2[:len(q)]; cb=[S.index(k) for k in(7,8,46,47,16)]
    q[np.isin(L2,cb)]=L2[np.isin(L2,cb)]
    PH_=np.load('/home/claude/vh/g_ph.npy',mmap_mode='r'); mid=lambda z,y: 290.
    st=S.index(16); L[L==st]=0; L[L==S.index(15)]=0
    cut=lambda m: m[34:290,194:386]
    for z in range(100,164):
        t=L[z-20]; g=cv2.GaussianBlur(PH_[z,34:290,194:386].astype(np.float32),(0,0),.8)@np.array([.3,.5,.2],np.float32)
        full=np.zeros(t.shape,bool)
        for D in (F.cbl,F.ton,F.lft):
            if z in D: full|=cut(D[z])
        if full.any():
            X=np.arange(192)[None]+194; body=full&(g>95); w=g>188
            old=np.isin(t,[S.index(k) for k in(2,3,41,42)]) if z<133 else np.zeros(t.shape,bool)
            if z>=133: t[np.isin(t,[S.index(k) for k in(2,3,41,42)])&(np.indices(t.shape)[0]+34>172)&(np.abs(X-289)<50)]=0
            f=body&~old; t[f&(X<289)]=np.where(w,S.index(46),S.index(47))[f&(X<289)]; t[f&(X>=289)]=np.where(w,S.index(7),S.index(8))[f&(X>=289)]
        if z in F.stem: m=cut(F.stem[z]); t[m]=st
        if z in F.ven: m=cut(F.ven[z]); t[m]=S.index(15)
    np.save('/home/claude/ss/m_lab2.npy',L)
    P=parts.split(L,(157-34,118-20,.12),(172-34,147-20,-.28)); sub=W[20:212,34:290,194:386]
    for n,m in P.items(): sub[m]=lab(n,parts.link(n),'organ')
    np.save('/home/claude/vh/g_lab.npy',W); json.dump(new,open('/home/claude/vh/labels.json','w')); print(len(new),[l['n'] for l in new[1:]])
