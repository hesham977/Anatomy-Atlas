import cv2,numpy as np,json,subprocess,sys,re,os,difflib
from concurrent.futures import ThreadPoolExecutor
W='/home/claude/w/Anatomy-Atlas/'
V=set()
def bare(n): n=re.sub(r'\([^)]*\)','',n); n=re.sub(r'\b(left|right)\b','',n,flags=re.I); return re.sub(r'\s+',' ',n).strip().lower()
for f in('data/manifest.json','data-female/manifest.json'):
    for p in json.load(open(W+f))['parts']:
        if '→' not in p['n'] and len(p['n'])<60: V.add(bare(p['n']))
for x in json.load(open(W+'data-gal/index.json')):
    for l in x['l']:
        b=bare(l)
        if 3<len(b)<45 and re.fullmatch(r"[a-z' -]+",b): V.add(b)
MA=json.load(open(W+'data-les/muscles.json')); V|=set(MA)
for f in('data-les/marks-male.json',):
    for m in json.load(open(W+f)): V.add(bare(m['t']))
V={v for v in V if len(v)>3}; BY={}
for v in list(V): BY[re.sub(r'[^a-z]','',re.sub(r'\b(muscle|bone)s?\b','',v))]=v
K=list(BY)
def mask(i):
    h=cv2.cvtColor(i,cv2.COLOR_BGR2HSV); H,S,Vv=h[...,0],h[...,1],h[...,2]
    yel=(H>20)&(H<36)&(S>110)&(Vv>150); gr=(H>=36)&(H<80)&(S>110)&(Vv>140); wh=(S<30)&(Vv>235)
    return [yel,gr,wh]
def ocr(h):
    c=f'txt/{h}.json'
    if os.path.exists(c): return json.load(open(c))
    i=cv2.imread(f'raw/{h}.jpg'); i=cv2.resize(i,None,fx=2.2*960/i.shape[1],fy=2.2*960/i.shape[1],interpolation=cv2.INTER_CUBIC); out=[]
    ms=mask(i); g=cv2.cvtColor(i,cv2.COLOR_BGR2GRAY)
    for k,m in enumerate(ms):
        if m.sum()<400: continue
        p=f'/tmp/o_{h}_{k}.png'; cv2.imwrite(p,(255-(m*255)).astype(np.uint8))
        r=subprocess.run(['tesseract',p,'-','--psm','11','-l','eng','tsv'],capture_output=True,text=True,env={**os.environ,'OMP_THREAD_LIMIT':'1'}).stdout; os.remove(p)
        for l in r.split('\n')[1:]:
            q=l.split('\t')
            if len(q)==12 and float(q[10])>35 and len(re.sub('[^A-Za-z]','',q[11]))>1: out.append([k,int(q[6]),int(q[7]),int(q[8]),int(q[9]),q[11]])
    json.dump(out,open(c,'w')); return out
def lines(o):   # words of one label stand close together
    L=[]; used=[0]*len(o)
    for a in range(len(o)):
        if used[a]: continue
        g=[a]; used[a]=1; ch=True
        while ch:
            ch=False
            for b in range(len(o)):
                if used[b] or o[b][0]!=o[a][0]: continue
                for c in g:
                    x,y=o[b],o[c]; hh=max(12,min(x[4],y[4]))
                    same=abs(x[2]-y[2])<hh*.6 and min(abs(x[1]-(y[1]+y[3])),abs(y[1]-(x[1]+x[3])))<hh*1.1
                    below=abs((x[2]-y[2]))<hh*2.0 and abs(x[2]-y[2])>hh*.6 and min(x[1]+x[3],y[1]+y[3])-max(x[1],y[1])>0
                    if same or below: g.append(b); used[b]=1; ch=True; break
        g.sort(key=lambda b:(round(o[b][2]/18),o[b][1])); L.append(' '.join(o[b][5] for b in g))
    return L
def name(s):
    k=re.sub(r'[^a-z]','',re.sub(r'\b(muscles?|bones?)\b','',s.lower()))
    if len(k)<4: return None
    if k in BY: return BY[k]
    m=difflib.get_close_matches(k,K,1,.87); return BY[m[0]] if m else None
if __name__=='__main__':
    os.makedirs('txt',exist_ok=True); R=[r[0] for r in json.load(open('rep.json'))]
    with ThreadPoolExecutor(2) as e: O=list(e.map(ocr,R))
    N={}
    for h,o in zip(R,O): L=lines(o); N[h]=[L,sorted({n for n in map(name,L) if n})]
    json.dump(N,open('names.json','w')); print(len(N),sum(len(v[1])>2 for v in N.values()),sum(map(lambda v:len(v[1]),N.values()))); 
    for h in R[:12]: print(N[h])
