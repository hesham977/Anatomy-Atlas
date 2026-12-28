import json,gzip,numpy as np,cv2,re,os,sys
R='/home/claude/r/vra/data-rad/'; W='/home/claude/w/Anatomy-Atlas/data-qbank/img/'; C={}
def load(s):
    if s not in C:
        j=json.load(open(R+s+'.json')); d=j['dim']; a,b=[np.frombuffer(gzip.open(f'{R}{s}.{k}.bin.gz').read(),np.uint8).reshape(d[2],d[1],d[0]) for k in('img','lab')]; C.clear(); C[s]=(j,a,b)
    return C[s]
def pl(v,p,k): return v[k] if p=='ax' else v[:,k,:] if p=='cor' else v[:,:,k]
WIN=dict(soft=(40,400),lung=(-600,1500),bone=(450,1800))
FIXK={'Trachea':.12,'Oesophagus':.38}
out=[]; n=0; T=[]
for l in open('spec.txt'):
    if l[0]=='#' or not l.strip(): continue
    h,rx,nm,fact=l.rstrip('\n').split('|'); s,p,w,reg=h.split(); j,a,b=load(s); L={x['id']:x['n'] for x in j['labels']}; ids=[i for i,x in L.items() if re.search(rx,x)]
    if not ids: print('NO',s,rx,[x for x in L.values() if re.search(rx.strip('^$')[-8:],x)][:4]); continue
    m=np.isin(b,ids[:1]); ax=dict(ax=0,cor=1,sag=2)[p]; c=m.sum(tuple(i for i in range(3) if i!=ax)); 
    # best slice: large area of the target and many other labels
    cand=np.argsort(-c)[:max(1,int((c>0).sum()*.35))]; k=max(cand,key=lambda q:c[q]/c.max()+.03*len(np.unique(pl(b,p,q)[::2,::2])))
    if nm in FIXK: zz=np.where(c>0)[0]; k=int(zz[int(len(zz)*FIXK[nm])])
    im,lb=pl(a,p,k),pl(b,p,k); sp=j['sp']; px,py=(sp[0],sp[1]) if p=='ax' else (sp[0],sp[2]) if p=='cor' else (sp[1],sp[2])
    bd=im>(np.searchsorted(j['lut'],-300) if j.get('lut') else 25); kk=max(3,int(5/px)); bd=cv2.morphologyEx(bd.astype(np.uint8),cv2.MORPH_OPEN,np.ones((kk,kk),np.uint8)); nc,cl,st,_=cv2.connectedComponentsWithStats(bd); q0=1+int(np.argmax(st[1:,4])); x0,y0,bw,bh=st[q0][:4]; tt=np.argwhere(lb==ids[0]); y1,x1=y0+bh,x0+bw
    if bh*py>bw*px*1.25 or bh*py>420:
        H_=max(330/py,(np.ptp(tt[:,0])+60/py)); cy=tt[:,0].mean(); y0=int(max(y0,cy-H_/2)); y1=int(min(y1,y0+H_)); y0=int(max(0,min(y0,y1-H_)))
    m_=int(6/px); y0,y1,x0,x1=max(0,min(y0-m_,tt[:,0].min()-m_)),min(im.shape[0],max(y1+m_,tt[:,0].max()+m_)),max(0,min(x0-m_,tt[:,1].min()-m_)),min(im.shape[1],max(x1+m_,tt[:,1].max()+m_)); im,lb=im[y0:y1,x0:x1],lb[y0:y1,x0:x1]
    if j.get('lut'):
        hu=np.array(j['lut'],float)[im]; lo=WIN[w][0]-WIN[w][1]/2; g=np.clip((hu-lo)/WIN[w][1]*255,0,255).astype(np.uint8)
    else: g=im
    f=560/max(im.shape[1]*px,im.shape[0]*py); f=f if f*px>1 else 1/px; sz=(int(im.shape[1]*px*f),int(im.shape[0]*py*f)); G=cv2.resize(g,sz,interpolation=cv2.INTER_CUBIC); t=cv2.resize((lb==ids[0]).astype(np.uint8)*255,sz,interpolation=cv2.INTER_LINEAR); t=cv2.GaussianBlur(t,(0,0),2)
    I=cv2.cvtColor(G,cv2.COLOR_GRAY2BGR); cs,_=cv2.findContours((t>110).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); cv2.drawContours(I,cs,-1,(0,0,0),4,cv2.LINE_AA); cv2.drawContours(I,cs,-1,(0,150,255),2,cv2.LINE_AA)
    # small target: an arrow from the side helps
    ar=sum(cv2.contourArea(x) for x in cs)
    if ar<900 and cs:
        x,y,ww,hh=cv2.boundingRect(max(cs,key=cv2.contourArea)); cx,cy=x+ww//2,y+hh//2; dx=1 if cx<sz[0]/2 else -1; q=(int(cx-dx*(ww/2+6)),int(cy)); r_=(q[0]-dx*46,q[1]-26); cv2.arrowedLine(I,r_,q,(0,0,0),6,cv2.LINE_AA,tipLength=.3); cv2.arrowedLine(I,r_,q,(0,150,255),3,cv2.LINE_AA,tipLength=.3)
    o={'ax':'RL','cor':'RL','sag':'AP'}[p]; F=.6
    for ch,xx in ((o[0],8),(o[1],sz[0]-22)): cv2.putText(I,ch,(xx,sz[1]//2),0,F,(0,0,0),4,cv2.LINE_AA); cv2.putText(I,ch,(xx,sz[1]//2),0,F,(240,240,240),1,cv2.LINE_AA)
    ps=(lb.shape[0]*lb.shape[1]); vis=sorted([(int((lb==i).sum()),L[i]) for i in np.unique(lb) if i and i not in ids and (lb==i).sum()*px*py>18],reverse=True)
    key=f"{p}-{re.sub('[^a-z0-9]+','-',nm.lower()).strip('-')[:28]}"; cv2.imwrite(f'{W}{s}-{key}.webp',I,[cv2.IMWRITE_WEBP_QUALITY,80])
    out.append(dict(m=s,k=key,p=p,w=w,reg=reg,name=nm,fact=fact,vis=[v for _,v in vis],side=L[ids[0]],slice=int(k))); 
    t2=np.zeros((330,330,3),np.uint8); q=330/max(I.shape[:2]); z=cv2.resize(I,None,fx=q,fy=q,interpolation=cv2.INTER_AREA); t2[:z.shape[0],:z.shape[1]]=z; cv2.putText(t2,f'{len(out)-1} {nm[:28]}',(4,322),0,.5,(0,255,255),1,cv2.LINE_AA); T.append(t2)
json.dump(out,open('rad.json','w'),ensure_ascii=False,indent=0); print(len(out))
for s in range(0,len(T),24):
    P=T[s:s+24]+[np.zeros((330,330,3),np.uint8)]*(24-len(T[s:s+24])); cv2.imwrite(f'/tmp/rq{s//24}.jpg',np.vstack([np.hstack(P[i*6:i*6+6]) for i in range(4)]))
