# distinct photographs: labels are ignored (saturated bright pixels), images compared at 32x24 after masking
import cv2,numpy as np,json,hashlib,os
O=json.load(open('cand.json')); F=[]
for o in O:
    h=hashlib.md5(o['t'].encode()).hexdigest()[:12]
    if os.path.exists(f'raw/{h}.jpg'): F.append((h,o))
V=[]
for h,o in F:
    i=cv2.imread(f'raw/{h}.jpg')
    if i is None: V.append(None); continue
    i=cv2.resize(i,(320,240),interpolation=cv2.INTER_AREA); hsv=cv2.cvtColor(i,cv2.COLOR_BGR2HSV); m=((hsv[...,1]>150)&(hsv[...,2]>150))|((hsv[...,2]>245)&(hsv[...,1]<20)); m=cv2.dilate(m.astype(np.uint8),np.ones((5,5)))
    j=cv2.medianBlur(i,9); j=cv2.inpaint(j,m,3,cv2.INPAINT_TELEA) if m.mean()<.5 else j
    g=cv2.resize(cv2.cvtColor(j,cv2.COLOR_BGR2GRAY),(32,24),interpolation=cv2.INTER_AREA).astype(np.float32); g=(g-g.mean())/(g.std()+1e-3); V.append(g.ravel()/np.sqrt(768))
ok=[k for k,v in enumerate(V) if v is not None]; A=np.stack([V[k] for k in ok]); S=A@A.T
used=set(); G=[]
for a in range(len(ok)):
    if a in used: continue
    g=[b for b in np.where(S[a]>.93)[0] if b not in used]; used|=set(g); G.append([F[ok[b]] for b in g])
print(len(F),'photos',len(G),'distinct'); json.dump([[(h,o['t']) for h,o in g] for g in G],open('groups.json','w'))
