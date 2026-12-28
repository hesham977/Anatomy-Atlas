import json,re,hashlib,cv2,numpy as np
O={hashlib.md5(o['t'].encode()).hexdigest()[:12]:o for o in json.load(open('cand.json'))}
N=json.load(open('names.json')); R=[r[0] for r in json.load(open('rep.json'))]
F=re.compile(r'\b(MUSCULO|NERVIO|ARTERIA|HUESO|VENA|LIGAMENTO|TENDON DEL|APOFISIS|CO |TINH MACH|THAN KINH|DONG MACH|NERF|MUSCLE DU|OS |MIEMBRO|LOBULO|HUMERO|CUBITO|FASCICULO|BULBO|PUENTE|NERWUS)\b')
keep=[];drop=[]
for h in R:
    s=' '.join(N[h][0]).upper()
    (drop if len(F.findall(s))>=1 or len(re.findall(r'\b(DE|DEL|LA|EL|Y)\b',s))>2 else keep).append(h)
print(len(keep),len(drop))
V=[]
for h in keep:
    i=cv2.resize(cv2.imread(f'raw/{h}.jpg'),(320,240),interpolation=cv2.INTER_AREA); hsv=cv2.cvtColor(i,cv2.COLOR_BGR2HSV); m=((hsv[...,1]>150)&(hsv[...,2]>150))|((hsv[...,2]>245)&(hsv[...,1]<20)); m=cv2.dilate(m.astype(np.uint8),np.ones((5,5))); j=cv2.medianBlur(i,9); j=cv2.inpaint(j,m,3,cv2.INPAINT_TELEA) if m.mean()<.5 else j
    g=cv2.resize(cv2.cvtColor(j,cv2.COLOR_BGR2GRAY),(32,24),interpolation=cv2.INTER_AREA).astype(np.float32); g=(g-g.mean())/(g.std()+1e-3); V.append(g.ravel()/np.sqrt(768))
from scipy.cluster.hierarchy import linkage,leaves_list
L=linkage(np.stack(V),'average',metric='correlation',optimal_ordering=True); order=[keep[k] for k in leaves_list(L)]
json.dump(order,open('order.json','w'))
W,H=6,5
for s in range(0,len(order),W*H):
    P=[]
    for k,h in enumerate(order[s:s+W*H]):
        i=cv2.resize(cv2.imread(f'raw/{h}.jpg'),(326,245),interpolation=cv2.INTER_AREA); cv2.rectangle(i,(0,0),(44,20),(0,0,0),-1); cv2.putText(i,str(s+k),(3,15),0,.5,(255,255,255),1); P.append(i)
    while len(P)<W*H: P.append(np.zeros((245,326,3),np.uint8))
    cv2.imwrite(f'/tmp/sh{s//(W*H):02d}.jpg',np.vstack([np.hstack(P[r*W:r*W+W]) for r in range(H)]),[1,80])
print((len(order)+W*H-1)//(W*H),'sheets')
