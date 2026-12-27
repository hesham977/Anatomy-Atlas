# all names of one body put together: earlier names + arms, shoulders, neck, abdominal wall + hand-segmented organs (male).  build.py m|f
import sys; b=sys.argv[1]; sys.path.insert(0,'/home/claude/arm'); sys.path.insert(0,'/home/claude/sio')
import json,os,re,numpy as np,cv2,prop,refine as rf
from prop import setup,E_
setup(b); W=prop.W; GH,GW=prop.GH,prop.GW
if not os.path.exists(W+'g_lab_ui90.npy'): os.system(f'cp {W}g_lab.npy {W}g_lab_ui90.npy; cp {W}labels.json {W}labels_ui90.json')
V=np.load(W+'g_lab_ui90.npy').astype(np.uint16); new=json.load(open(W+'labels_ui90.json')); ix={l['n']:i for i,l in enumerate(new) if l}; NZ=len(V); BM=np.load(W+'g_m.npy',mmap_mode='r')
def lab(n,p,s='muscle'):
    if n not in ix: ix[n]=len(new); new.append({'n':n,'p':p,'s':s})
    return ix[n]
S2=('Right','Left')
def side(n,p,s='muscle'): return {S:lab(f'{S} {n}',[q.format(S=S,s=S.lower()) for q in p],s) for S in S2}
M={'BB':('biceps brachii',['Long head of {s} biceps brachii','Short head of {s} biceps brachii']),'BRA':('brachialis',['{S} brachialis']),'TLA':('triceps brachii, lateral head',['Lateral head of {s} triceps brachii']),'TME':('triceps brachii, medial head',['Medial head of {s} triceps brachii']),'TLO':('triceps brachii, long head',['Long head of {s} triceps brachii']),
'DEL':('deltoid',['Acromial part of {s} deltoid','Clavicular part of {s} deltoid','Spinal part of {s} deltoid']),'ANC':('anconeus',['{S} anconeus']),'BR':('brachioradialis',['{S} brachioradialis']),'ECRL':('extensor carpi radialis longus',['{S} extensor carpi radialis longus']),'ECRB':('extensor carpi radialis brevis',['{S} extensor carpi radialis brevis']),'ED':('extensor digitorum and extensor digiti minimi',['{S} extensor digitorum','{S} extensor digiti minimi']),'ECU':('extensor carpi ulnaris',['{S} extensor carpi ulnaris']),'SUP':('supinator',['{S} supinator']),'PT':('pronator teres',['Humeral head of {s} pronator teres','Ulnar head of {s} pronator teres']),
'FCR':('flexor carpi radialis',['{S} flexor carpi radialis']),'FDS':('flexor digitorum superficialis and palmaris longus',['{S} flexor digitorum superficialis','{S} palmaris longus']),'FCU':('flexor carpi ulnaris',['Humeral head of {s} flexor carpi ulnaris','Ulnar head of {s} flexor carpi ulnaris']),'FDP':('flexor digitorum profundus',['{S} flexor digitorum profundus']),'FPL':('flexor pollicis longus',['{S} flexor pollicis longus']),'APE':('abductor pollicis longus and extensor pollicis brevis',['{S} abductor pollicis longus','{S} extensor pollicis brevis']),'EPI':('extensor pollicis longus and extensor indicis',['{S} extensor pollicis longus','{S} extensor indicis']),'FLX':('common origin of the superficial flexors',['{S} flexor carpi radialis','{S} palmaris longus','{S} flexor digitorum superficialis','Humeral head of {s} flexor carpi ulnaris']),
'PQ':('pronator quadratus',['{S} pronator quadratus']),'THE':('thenar muscles',['{S} abductor pollicis brevis','{S} opponens pollicis','{S} flexor pollicis brevis','Superficial head of {s} flexor pollicis brevis']),'HYP':('hypothenar muscles',['{S} abductor digiti minimi of hand','{S} abductor digiti minimi','{S} opponens digiti minimi','{S} flexor digiti minimi brevis of hand']),'ADP':('adductor pollicis',['{S} adductor pollicis','Oblique head of {s} adductor pollicis','Transverse head of {s} adductor pollicis']),'DI1':('first dorsal interosseous of hand',['{S} first dorsal interosseous of hand','First dorsal interosseous of {s} hand']),'INT':('interossei and lumbricals of hand',[]),'FTE':('flexor tendons in the carpal tunnel and palm',['{S} flexor digitorum superficialis','{S} flexor digitorum profundus']),'EDM':('extensor digiti minimi',['{S} extensor digiti minimi']),'ED1':('extensor digitorum',['{S} extensor digitorum']),'SSP':('supraspinatus',['{S} supraspinatus']),'INF':('infraspinatus and teres minor',['{S} infraspinatus muscle','{S} teres minor']),'SUB':('subscapularis',['{S} subscapularis']),'LTM':('latissimus dorsi and teres major',['{S} latissimus dorsi','{S} teres major']),'LAT':('latissimus dorsi',['{S} latissimus dorsi']),'PMA':('pectoralis major',['Clavicular part of {s} pectoralis major','Sternocostal part of {s} pectoralis major','Abdominal part of {s} pectoralis major']),'PMI':('pectoralis minor',['{S} pectoralis minor']),'SER':('serratus anterior',['{S} serratus anterior']),'RHO':('rhomboids',['{S} rhomboid major','{S} rhomboid minor']),'TRA':('trapezius',['Descending part of {s} trapezius','Transverse part of {s} trapezius','Ascending part of {s} trapezius']),'LEV':('levator scapulae',['{S} levator scapulae']),'CBB':('coracobrachialis and short head of biceps brachii',['{S} coracobrachialis','Short head of {s} biceps brachii']),
'SCM':('sternocleidomastoid',['{S} sternocleidomastoid']),'SCA':('anterior scalene',['{S} scalenus anterior','{S} anterior scalene']),'SCM2':('middle scalene',['{S} scalenus medius','{S} middle scalene']),'SCP':('posterior scalene',['{S} scalenus posterior','{S} posterior scalene']),'PRV':('prevertebral muscles',['{S} longus colli','{S} longus capitis']),'IHY':('infrahyoid muscles',['{S} sternohyoid','{S} sternothyroid','{S} thyrohyoid','{S} omohyoid']),
'MAS':('masseter',['Superficial part of {s} masseter','Deep part of {s} masseter','{S} masseter']),'TEM':('temporalis',['{S} temporalis']),'LPT':('lateral pterygoid',['{S} lateral pterygoid','Superior head of {s} lateral pterygoid','Inferior head of {s} lateral pterygoid']),'MPT':('medial pterygoid',['{S} medial pterygoid']),'DIG':('digastric',['{S} digastric','Anterior belly of {s} digastric','Posterior belly of {s} digastric']),
'RAB':('rectus abdominis',['{S} rectus abdominis']),'EOB':('external oblique',['{S} external oblique']),'IOB':('internal oblique',['{S} internal oblique']),'TAB':('transversus abdominis',['{S} transversus abdominis']),'QLU':('quadratus lumborum',['{S} quadratus lumborum']),'ISC':('ischiocavernosus',['{S} ischiocavernosus','{S} ischiocavernosus muscle'])}
BN={'hum':'humerus','rad':'radius','uln':'ulna','sca':'scaphoid','lun':'lunate','cap':'capitate','tra':'trapezium'}
code=lambda c,S: lab(f'{S} {BN[c]}',[f'{S} {BN[c]}'],'bone') if c in BN else side(*M[c])[S]
kind=lambda: np.array([0]+[{'muscle':1,'bone':2}.get(l['s'],3) for l in new[1:]],np.uint8)
def grid(d,z):             # a hand-outlined picture (half millimetres) on the common grid
    i=z-int(d['z0']); L=d['L'][i]; o=d['o'][i]; return cv2.warpAffine(L,np.float32([[2,0,-2*o[0]+.5],[0,2,-2*o[1]+.5]]),(GW,GH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP)
arm=np.zeros(V.shape,np.uint16)
def put(name,S,over=False,drop=None):
    d=np.load(f'/home/claude/arm/{name}.npz'); n=[str(x) for x in d['n']]; T=np.zeros(len(n),np.uint16)
    for i,c in enumerate(n):
        if c: T[i]=code({'TMA':'LTM'}.get(c,c),S)
    for i in range(len(d['L'])):
        z=int(d['z0'])+i; t=T[grid(d,z)]
        if drop: t=drop(z,t)
        q=arm[z-1001]; m=(t>0) if over else (t>0)&(q==0); q[m]=t[m]
sub=lambda y,zz: (lambda z,t: np.where((t==side(*M['SUB'])['Right'])|(t==side(*M['SUB'])['Left']),np.where((np.arange(GH)[:,None]<y)&(z<zz),0,t),t).astype(np.uint16))
if b=='m': put('keys_msr','Right',drop=sub(205,1303)); put('keys_msl','Left',drop=sub(205,1303)); put('keys_mtr','Right'); put('keys_mtl','Left'); A=[('keys_mr','Right'),('keys_ml','Left')]
else: put('keys_fsr','Right'); put('keys_fsl','Left'); tm=lambda z,t: np.where((t==side(*M['LAT'])['Right'])&(z<1388),side(*M['LTM'])['Right'],np.where((t==side(*M['LAT'])['Left'])&(z<1388),side(*M['LTM'])['Left'],t)).astype(np.uint16); put('keys_ftr','Right',drop=tm); put('keys_ftl','Left',drop=tm); put('keys_far','Right'); put('keys_fal','Left'); A=[('keys_fr','Right'),('keys_fl','Left'),('keys_fw','Right'),('keys_flw','Left')]
for k,S in A:              # inside the range of the arm outlines the earlier arm bones give way
    d=np.load(f'/home/claude/arm/{k}.npz'); z0=int(d['z0']); old=[ix[f'{S} {n}'] for n in ('humerus','radius','ulna') if f'{S} {n}' in ix]; q=V[z0-1001:z0-1001+len(d['L'])]; q[np.isin(q,old)]=0; put(k,S,True)
import handfix; handfix.fix(V,new,b)      # hand bones onto the photographs
# ---- the automatic neck, head and trunk muscles
TS={'778':{'sternocleidomastoid':'SCM','trapezius':'TRA','levator_scapulae':'LEV'},'779':{'anterior_scalene':'SCA','middle_scalene':'SCM2','posterior_scalene':'SCP','sterno_thyroid':'IHY','thyrohyoid':'IHY','prevertebral':'PRV'},'777':{'masseter':'MAS','temporalis':'TEM','lateral_pterygoid':'LPT','medial_pterygoid':'MPT','digastric':'DIG'},'952':{'pectoralis_major':'PMA','rectus_abdominis':'RAB','serratus_anterior':'SER','trapezius':'TRA','external_oblique':'EOB','internal_oblique':'IOB','quadratus_lumborum':'QLU'}}
if b=='f': TS['952']={k:v for k,v in TS['952'].items() if v not in('EOB','IOB','RAB')}
import glob; auto=np.zeros(V.shape,np.uint16)
for ds,m in TS.items():
    fs=sorted(glob.glob(f'/home/claude/ts/{b}{ds}*.npz'))
    if not fs: print('missing',b,ds); continue
    N=json.load(open(glob.glob(f'/home/claude/ts/Dataset{ds}_*/*/dataset.json')[0]))['labels']; T=np.zeros(64,np.uint16)
    for n,i in N.items():
        q=n.rsplit('_',1)
        if q[0] in m: T[i]=code(m[q[0]],q[1].capitalize())
        if n=='tongue': T[i]=lab('Tongue',['Tongue','Intrinsic muscles of tongue'],'organ')
    for j,f in enumerate(fs):      # parts of one run overlap by 20 photographs: each gives up its last ten
        d=np.load(f); L=d['L']; u,v=(10 if j else 0),(len(L)-10 if j<len(fs)-1 else len(L)); z=int(d['z0'])-1001; L=T[L[u:v]]; q=auto[z+u:z+v]; k=(q==0)&(L>0); q[k]=L[k]
# ---- hand-segmented organs of the male
if b=='m':
    from names import N as SN
    SL=np.load('/home/claude/sio/lab.npy',mmap_mode='r'); T=np.zeros(20000,np.uint16); X={'liver':'Liver','gallbladder':'Gallbladder','spleen':'Spleen','pancreas':'Pancreas','small intestine':'Small intestine','caecum':'Caecum','ascending colon':'Ascending colon','right colic flexure':'Right colic flexure','transverse colon':'Transverse colon','left colic flexure':'Left colic flexure','descending colon':'Descending colon','sigmoid colon':'Sigmoid colon','rectum':'Rectum','duodenum (retroperitoneal part)':'Duodenum','ampulla':'Duodenum','urinary bladder':'Urinary bladder','prostate':'Prostate','seminal gland':'Seminal glands','testis':'Testes','corpus cavernosum penis':'Corpora cavernosa of penis','corpus spongiosum penis':'Corpus spongiosum of penis','diaphragm':'Diaphragm','pelvic diaphragm':'Pelvic diaphragm','azygos vein':'Azygos vein','inferior vena cava':'Inferior vena cava','superior vena cava':'Superior vena cava','portal vein':'Portal and splenic veins','splenic vein':'Portal and splenic veins','superior mesenteric vein':'Superior mesenteric vein','brachiocephalic vein':'Brachiocephalic veins','abdominal aorta':'Abdominal aorta','arch of aorta':'Arch of aorta','ascending aorta':'Ascending aorta','descending aorta':'Descending thoracic aorta','thyroid gland':'Thyroid gland','trachea':'Trachea','trachea lumen':'Trachea','larynx':'Larynx','right kidney':'Right kidney','left kidney':'Left kidney','right renal medulla':'Right kidney','left renal medulla':'Left kidney','right renal vein':'Right renal vein','left renal vein':'Left renal vein','right jugular vein':'Right internal jugular vein','left jugular vein':'Left internal jugular vein','right subclavian vein':'Right subclavian vein','left subclavian vein':'Left subclavian vein'}
    LK={'Caecum':['Cecum','Caecum'],'Ascending colon':['Ascending colon'],'Right colic flexure':['Right colic flexure','Hepatic flexure of colon'],'Transverse colon':['Transverse colon'],'Left colic flexure':['Left colic flexure','Splenic flexure of colon'],'Descending colon':['Descending colon'],'Sigmoid colon':['Sigmoid colon'],'Seminal glands':['Right seminal gland','Left seminal gland','Right seminal vesicle','Left seminal vesicle'],'Testes':['Right testis','Left testis'],'Corpora cavernosa of penis':['Corpus cavernosum of penis','Right corpus cavernosum of penis','Left corpus cavernosum of penis'],'Corpus spongiosum of penis':['Corpus spongiosum of penis'],'Pelvic diaphragm':['Right levator ani','Left levator ani','Levator ani'],'Superior mesenteric vein':['Superior mesenteric vein'],'Brachiocephalic veins':['Right brachiocephalic vein','Left brachiocephalic vein'],'Larynx':['Thyroid cartilage','Cricoid cartilage'],'Diaphragm':['Diaphragm']}
    mus={'rectus abdominis':'RAB','external oblique':'EOB','internal oblique':'IOB','transversus abdominis':'TAB'}; own=set(); solid={'Liver','Spleen','Pancreas','Duodenum','Gallbladder','Urinary bladder','Prostate','Seminal glands','Testes','Diaphragm','Pelvic diaphragm','Right kidney','Left kidney','Small intestine','Caecum','Ascending colon','Right colic flexure','Transverse colon','Left colic flexure','Descending colon','Sigmoid colon','Rectum','Abdominal aorta','Inferior vena cava','Portal and splenic veins'}
    for i,n in SN.items():
        q=n.split(' ',1)
        if n in X: T[i]=lab(X[n],LK.get(X[n],[X[n]]),'organ')
        elif n.startswith(('body of st','fundus of','greater curv','lesser curv','cardia','stomach')): T[i]=lab('Stomach',['Stomach'],'organ')
        elif q[0] in('right','left') and len(q)>1 and q[1] in mus: T[i]=code(mus[q[1]],q[0].capitalize())
        elif 'costal cartilage' in n: T[i]=lab(q[0].capitalize()+' costal cartilages',[f'{q[0].capitalize()} {o} costal cartilage' for o in 'first second third fourth fifth sixth seventh eighth ninth tenth'.split()],'bone')
        elif n.startswith('intervertebral disc'): T[i]=lab('Intervertebral discs',[],'organ')
        elif n=='ischiocavernosus': T[i]=60000
    ID=[i for i,n in SN.items() if n in('right psoas','left psoas')]; give=[ix[n] for n in('Liver','Stomach','Colon','Small intestine','Pancreas','Duodenum','Spleen','Gallbladder','Urinary bladder','Prostate','Rectum','Right kidney','Left kidney','Abdominal aorta','Inferior vena cava','Portal and splenic veins','Azygos vein','Superior vena cava','Arch of aorta','Ascending aorta','Descending thoracic aorta','Thyroid gland','Trachea') if n in ix]
    keep=np.array(give,np.uint16)
K=kind(); deep=[i for n,i in ix.items() if 'deep back muscles' in n]; isc=side(*M['ISC']) if b=='m' else None; ql=side(*M['QLU']); wall=set(); ps=[ix[n] for n in('Right psoas major','Left psoas major') if n in ix]
autoid=np.unique(auto)[1:]; Z=range(NZ); one=os.environ.get('Z'); Z=[int(q)-1001 for q in one.split(',')] if one else Z; out=V if not one else {}
AR=[(int(d['z0'])-1001,int(d['z0'])-1001+len(d['L']),k) for k,_ in A for d in [np.load(f'/home/claude/arm/{k}.npz')]]
def despeck(l,ids,n=14):
    for v in np.unique(l[np.isin(l,ids)]):
        m=(l==v).astype(np.uint8); c,cc,s,_=cv2.connectedComponentsWithStats(m)
        for j in range(1,c):
            if s[j,4]<n: l[cc==j]=0
    return l
armonly={}
for k,S in A:
    d=np.load(f'/home/claude/arm/{k}.npz'); n=[str(x) for x in d['n']]; armonly[k]=(d,np.array([0]+[code(c,S) for c in n[1:]],np.uint16))
cord=ix['Spinal cord']; cauda=lab('Cauda equina',['Cauda equina'],'organ'); HND=[('keys_mhr','Right'),('keys_mhl','Left')] if b=='m' else [('keys_fhr','Right'),('keys_fhl','Left')]
hand=np.zeros(V.shape,np.uint16); _a=arm; arm=hand
for k_,S_ in HND: put(k_,S_)
hand=arm; arm=_a; pq=[side(*M['PQ'])[S] for S in S2]
EDMK={('m','Right'):{1670:[(35,163),(44,166),(49,170),(46,177),(38,172)],1700:[(57,143),(66,141),(72,143),(74,148),(66,156),(57,150)],1725:[(71,124),(80,122),(85,128),(80,134),(71,133)],1745:[(96,113),(103,112),(109,118),(105,125),(99,121)]},('m','Left'):{1670:[(520,168),(530,166),(536,172),(530,178),(522,176)],1700:[(512,148),(520,146),(528,150),(526,156),(515,154)],1725:[(503,131),(511,131),(513,138),(508,143),(502,137)]},('f','Right'):{1590:[(23,170),(31,170),(33,177),(28,178),(23,176)],1615:[(28,160),(37,161),(40,167),(35,171),(29,168)],1635:[(35,143),(42,144),(46,149),(42,153),(35,151)],1655:[(42,139),(48,139),(51,144),(46,148),(42,145)]},('f','Left'):{1590:[(509,152),(516,151),(518,157),(511,159)],1615:[(498,136),(505,137),(505,141),(500,142),(497,140)],1635:[(487,128),(493,128),(494,133),(489,135)]}}
def poly(P,z):               # a small outline blended between its key photographs
    q=sorted(P)
    if z<q[0] or z>q[-1]: return None
    a=max(x for x in q if x<=z); c=min(x for x in q if x>=z); t=0 if a==c else (z-a)/(c-a); f=lambda k: (lambda m: cv2.distanceTransform(m,2,5)-cv2.distanceTransform(1-m,2,5))(cv2.fillPoly(np.zeros((GH*2,GW*2),np.uint8),[np.int32(np.round(np.array(P[k],float)*2))],1))
    if a==c: D=f(a)
    else:                    # moved onto each other first, so that a drifting outline keeps its size
        A,C=np.mean(P[a],0),np.mean(P[c],0); X=A*(1-t)+C*t; sh=lambda D_,d: cv2.warpAffine(D_,np.float32([[1,0,d[0]*2],[0,1,d[1]*2]]),(GW*2,GH*2),borderValue=-99); D=sh(f(a),X-A)*(1-t)+sh(f(c),X-C)*t
    return cv2.resize((D>0).astype(np.uint8),(GW,GH),interpolation=cv2.INTER_AREA)>0
ell=lambda c,r: [(c[0]+r[0]*np.cos(t),c[1]+r[1]*np.sin(t)) for t in np.linspace(0,6.283,20,endpoint=False)]
OV={'Left':{1785:ell((316.5,140),(3.8,2.2)),1788:ell((314.5,140.3),(5,3.3)),1791:ell((314,139.3),(5.2,4.2)),1794:ell((313.5,139.2),(5,4.6)),1800:ell((310,138.3),(5.3,4)),1803:ell((306,138.5),(4.8,3.2)),1806:ell((305,138.3),(3,2.5))},'Right':{1797:ell((217.3,155.5),(2.3,2.5)),1800:ell((219,155.2),(3.2,3.8)),1803:ell((219.3,154.6),(4,4.3)),1806:ell((219.6,154.4),(4.2,3.7)),1809:ell((220,154),(4.6,3.2)),1812:ell((221.3,153.2),(5,2.9)),1816:ell((222.5,151.5),(5,2.4))}} if b=='f' else {}
ovl={S:lab(f'{S} ovary',[f'{S} ovary'],'organ') for S in OV}
edc={S:(side(*M['ED'])[S],side(*M['ECU'])[S],side(*M['EDM'])[S],side(*M['ED1'])[S]) for S in S2}
K=kind(); ORG={i for n,i in ix.items() if n in('Liver','Stomach','Pancreas','Small intestine','Duodenum','Colon','Spleen','Left kidney','Right kidney','Gallbladder','Rectum','Uterus','Urinary bladder','Vagina','Abdominal aorta','Inferior vena cava','Descending thoracic aorta','Esophagus','Trachea','Superior vena cava','Arch of aorta','Ascending aorta','Pulmonary trunk')}
for i in Z:
    z=i+1001; o=V[i].copy(); 
    if b=='m' and 1256<=z<=2029:
        s=np.asarray(SL[z-1256]); t=np.where(s<20000,T[np.minimum(s,19999)],0).astype(np.uint16)
        # the outlines are smoothed a little; speckles inside an organ are closed
        g=np.zeros_like(t); best=np.full(t.shape,.5,np.float32)
        for v in np.unique(t)[1:]:
            m=(t==v)
            if v==60000: continue
            q=cv2.GaussianBlur(cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((3,3),np.uint8)).astype(np.float32),(0,0),.9) if m.sum()>60 else m.astype(np.float32); w=q>=best; g[w]=v; best[w]=q[w]
        y,x=np.nonzero(s==7513)
        if len(x): cx=290; g[y[x<cx],x[x<cx]]=isc['Right']; g[y[x>=cx],x[x>=cx]]=isc['Left']
        g=despeck(g,np.unique(g)[1:],10)
        if z<=2027: o[np.isin(o,keep)]=0
        bone=K[o]==2; low=np.isin(g,[ix.get('Intervertebral discs',0)]); w=(g>0)&~bone&(~low|(o==0)); o[w]=g[w]
        # what the hand-made outline calls psoas but lies outside the psoas of the muscle models is quadratus lumborum
        if 1580<=z<=1755:
            for S,k in (('Right',10518),('Left',10514)):
                m=((s==k)&(o==0)).astype(np.uint8); m[cv2.dilate(np.isin(o,ps).astype(np.uint8),np.ones((3,3)))>0]=0; m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); n,c,st,ce=cv2.connectedComponentsWithStats(m)
                for j in range(1,n):
                    if st[j,4]>60 and ce[j][1]>215: o[c==j]=ql[S]
    if b=='f':                # the automatic organ outlines are drawn to the borders seen in the photograph
        ids=[int(v) for v in np.unique(o)[1:] if v in ORG]
        if ids: o=rf.refine(z,o,ids,band=3).astype(np.uint16)
    if b=='m' and z>=1630: o[o==cord]=cauda
    if b=='f' and z<1684 and z>1650: o[o==ix['Left scaphoid']]=0
    h=arm[i]; ko=K[np.minimum(o,len(K)-1)]; free=(h>0)&((o==0)|((ko==1)&~np.isin(o,deep))); 
    a=auto[i]; have=set(np.unique(o))|set(np.unique(h)); u=np.where((o==0)&~free,a,0).astype(np.uint16)
    if b=='m': u[np.isin(u,[v for c in('EOB','IOB','RAB') for v in side(*M[c]).values()])]=0
    if u.any():
        fl=cv2.resize(prop.flesh(prop.crop(z,(0,0),(GW,GH))).astype(np.uint8),(GW,GH),interpolation=cv2.INTER_AREA)>0; fl=cv2.morphologyEx(fl.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8))>0
        if b=='f': fl&=cv2.resize(cv2.GaussianBlur(prop.crop(z,(0,0),(GW,GH))[...,1],(0,0),2.5),(GW,GH),interpolation=cv2.INTER_AREA)<(62 if z<1400 else 80)
        elif z<1262: fl&=cv2.resize(cv2.GaussianBlur(prop.crop(z,(0,0),(GW,GH))[...,1],(0,0),2.),(GW,GH),interpolation=cv2.INTER_AREA)<88
        l=o.copy(); l[free]=h[free]; k=(l==0)&(u>0); l[k]=u[k]; ids=[int(v) for v in np.unique(u)[1:] if v not in np.unique(h)]; l=rf.refine(z,l,ids,band=3,muscle=ids); 
        # a name given by hand at this level is not doubled by the automatic one, except where both touch
        dup=[int(v) for v in np.unique(u)[1:] if v in np.unique(h)]
        if dup: q=np.isin(l,dup)&~free; l[q&(cv2.dilate(free.astype(np.uint8),np.ones((7,7)))==0)]=0
        # only flesh keeps the name of a muscle; from there the name spreads over at most 7 mm of flesh that has no name yet
        af=np.unique(u)[1:]; af=af[K[af]==1]; w=np.isin(l,af)&~free; l[w&~fl]=0; w&=fl; l=despeck(l,[int(v) for v in af],25)
        for _ in range(7 if z>1235 else 3):
            e=np.where(np.isin(l,af),l,0).astype(np.uint16); e=cv2.dilate(e,cv2.getStructuringElement(cv2.MORPH_CROSS if _%3 else cv2.MORPH_RECT,(3,3))); k=(l==0)&(e>0)&fl; 
            if not k.any(): break
            l[k]=e[k]
        for v in af: q=cv2.GaussianBlur((l==v).astype(np.float32),(0,0),1.6); l[(l==v)&~free&(q<.45)]=0; l[(q>.5)&(l==0)]=v
        o=l
    else: o[free]=h[free]
    for z0,z1,k in AR:
        if z0<=i<z1: d,TT=armonly[k]; q=TT[grid(d,z)]; o[q>0]=q[q>0]
    h=hand[i]
    if h.any(): q=(h>0)&((o==0)|(np.isin(h,pq)&(K[np.minimum(o,len(K)-1)]==1))); o[q]=h[q]
    for S in S2:             # the small extensor of the little finger, where its own sheath can be seen
        P=EDMK[(b,S)]
        if min(P)<=z<=max(P): e,cu,dm,d1=edc[S]; q=poly(P,z)&((o==e)|(o==cu)); o[o==e]=d1; o[q]=dm
    for S in OV:
        q=poly({k:v for k,v in OV[S].items()},z)
        if q is not None: o[q]=ovl[S]
    o[np.asarray(BM[i])==0]=0; o=despeck(o,[v for v in np.unique(o)[1:] if K[v]==1 and v>=len(json.load(open(W+'labels_ui90.json')))] if one else [v for v in np.unique(o)[1:] if K[v]==1]); out[i]=o
if one:
    r=[]
    N=[l and l['n'].replace('Right ','').replace('Left ','') for l in new]
    for i in Z:
        z=i+1001; a=prop.crop(z,(0,0),(GW,GH)); l=cv2.resize(out[i],(a.shape[1],a.shape[0]),interpolation=0); e=prop.show(a,l,N,None,1.0); ys=np.nonzero(BM[i].any(1))[0]; y0=max(0,2*ys.min()-6); e=e[y0:y0+560]; cv2.putText(e,str(z),(8,24),0,.8,(0,255,255),2); r.append(cv2.copyMakeBorder(e,0,560-e.shape[0],0,0,0))
    cv2.imwrite('/tmp/b.jpg',np.vstack(r),[1,84])
else:
    np.save(W+'g_lab.npy',V); [l.update(n=l['n'].replace(' (erector spinae and transversospinales)','')) for l in new if l]; json.dump(new,open(W+'labels.json','w')); print(len(new)-1)
