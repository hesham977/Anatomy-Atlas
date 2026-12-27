from show import *
class Bd:
    def __init__(s,d): s.d='/home/claude/fine/'+d; s.X=json.load(open(s.d+'/idx.json')); s.N={}; [s.N.setdefault(x['n'],x) for x in s.X]; s.I={x['id']:x for x in s.X}
    def m(s,x): x=s.I.get(x) or s.N[x] if isinstance(x,str) else x; return np.fromfile(f"{s.d}/{x['i']}.v",'<f4').reshape(-1,3).astype(float),np.fromfile(f"{s.d}/{x['i']}.f",'<u4').reshape(-1,3).astype(int)
    def P(s,rx,c,sy=None,ex=None): return [(*s.m(x),c) for x in s.X if re.search(rx,x['n'],re.I) and (not sy or re.search(sy,x['s'])) and not (ex and re.search(ex,x['n'],re.I))]
B=Bd('dm')
def lab(im,d,ctr,rad,pts,W=560):
    d,r,u=fbasis(d); s=W/2/rad
    for t,p in pts: x=(p-ctr)@r*s+W/2; y=-((p-ctr)@u)*s+W/2; cv2.circle(im,(int(x),int(y)),3,(0,255,255),-1); cv2.putText(im,t,(int(x)+5,int(y)+4),0,.36,(255,255,255),1,cv2.LINE_AA)
    return im
def ax(im,d,ctr,rad,W=560):                          # ruler in atlas millimetres
    d,r,u=fbasis(d); s=W/2/rad; st=10 if rad>35 else 5
    for k in np.arange(-rad,rad,st)//st*st+0:
        for w,h in((r,0),(u,1)):
            pass
    a=int(np.argmax(np.abs(r))); b=int(np.argmax(np.abs(u)))
    for v in np.arange(np.floor((ctr[a]-rad)/st)*st,ctr[a]+rad,st):
        x=int((v-ctr[a])*r[a]*s+W/2)
        if 0<=x<W: cv2.line(im,(x,0),(x,6),(0,255,255),1); cv2.putText(im,f'{"xyz"[a]}{v:.0f}',(x,16),0,.3,(0,255,255),1)
    for v in np.arange(np.floor((ctr[b]-rad)/st)*st,ctr[b]+rad,st):
        y=int(-(v-ctr[b])*u[b]*s+W/2)
        if 0<=y<W: cv2.line(im,(0,y),(6,y),(0,255,255),1); cv2.putText(im,f'{"xyz"[b]}{v:.0f}',(8,y+3),0,.3,(0,255,255),1)
    return im
def grid(out,L,n): 
    while len(L)%n: L.append(L[0]*0)
    cv2.imwrite(out,np.vstack([np.hstack(L[i:i+n]) for i in range(0,len(L),n)]))
