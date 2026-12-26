import json,gzip,os,sys,colorsys
from grid import *
from ph import rd
from PIL import Image
O='/home/claude/w/Anatomy-Atlas/data-sec/m'; 
A=np.load('g_ph.npy',mmap_mode='r'); T=np.load('g_ct.npy',mmap_mode='r'); V=np.load('g_lab.npy',mmap_mode='r'); M=np.load('g_m.npy',mmap_mode='r'); lb=json.load(open('labels.json'))
OW,OH=1173,725  # .495 mm
def full(i):
    im=rd(1001+i)[::-1]; im=cv2.GaussianBlur(im,(3,3),.6); m=U(i); s=.66/.33
    im=np.ascontiguousarray(im); mm=cv2.resize(m,(2048,1216),interpolation=cv2.INTER_LINEAR)
    im,_=clean_photo(im,mm); al=cv2.GaussianBlur(cv2.resize(m.astype(np.float32),(2048,1216),interpolation=cv2.INTER_LINEAR),(0,0),2); im=im*np.clip(al*1.6-.45,0,1)[...,None]
    MM=np.float32([[1.5,0,140],[0,1.5,124]]); im=cv2.warpAffine(im.astype(np.float32),MM,(OW,OH),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP)
    return np.clip(im*1.12,0,255).astype(np.uint8)
def save(a,d,k,q,bgr=True):
    os.makedirs(f'{O}/{d}',exist_ok=True); Image.fromarray(a[...,::-1] if bgr else a).save(f'{O}/{d}/{k}.webp',quality=q,method=4)
def packs(p,L):
    os.makedirs(f'{O}/{p}l',exist_ok=True)
    for j in range(0,len(L),16):
        with open(f'{O}/{p}l/{j//16}.bin.gz','wb') as f: f.write(gzip.compress(np.stack(L[j:j+16]).tobytes(),9,mtime=0))
AX=[n for n in range(1004,2876,2) if n not in BLANK and n not in(1505,2016,2018,2020)]
COR=list(range(20,350,3)); SAG=list(range(12,572,3))
def ax(n): i=n-1001; save(full(i),'a',n,72); save(np.asarray(T[i])*(np.asarray(T[i])>1),'at',n,60,False)
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(2) as ex: list(ex.map(ax,AX,chunksize=8))
    packs('a',[V[n-1001] for n in AX])
    # reformatted planes: gaps left by the saw are filled from the neighbouring photographs
    bad=sorted((BLANK|{1505,2019,2020,2021})-{1001}); good=[n for n in range(1001,2879) if n not in bad]; src=np.arange(1878); 
    P2=np.array(A); L2=np.array(V)
    for n in bad:
        a=max(g for g in good if g<n); b=min(g for g in good if g>n); f=(n-a)/(b-a); P2[n-1001]=(P2[a-1001]*(1-f)+P2[b-1001]*f).astype(np.uint8); L2[n-1001]=L2[(a if f<.5 else b)-1001]
    for y in COR: save(np.clip(P2[:,y].astype(np.float32)*1.12,0,255).astype(np.uint8),'c',y,74); save(np.array(T[:,y]),'ct',y,62,False)
    packs('c',[L2[:,y] for y in COR])
    for x in SAG: save(np.clip(P2[:,:,x].astype(np.float32)*1.12,0,255).astype(np.uint8),'s',x,74); save(np.array(T[:,:,x]),'st',x,62,False)
    packs('s',[L2[:,:,x] for x in SAG])
    hue=0; out=[None]
    H={'bone':(.13,.35),'organ':(.0,.75),'muscle':(.02,.6)}
    for k,l in enumerate(lb):
        if not l: continue
        hue=(k*.61803)%1; r=colorsys.hls_to_rgb(hue,.66,.8 if l['s']!='bone' else .55); c='#%02x%02x%02x'%tuple(int(v*255) for v in r); rg={}
        for p,arr in (('a',[n-1001 for n in AX]),): 
            h=[j for j,i in enumerate(arr) if (V[i]==k).any()]; 
            if h: rg['a']=[h[0],h[-1]]
        h=[j for j,y in enumerate(COR) if (L2[:,y]==k).any()]; 
        if h: rg['c']=[h[0],h[-1]]
        h=[j for j,x in enumerate(SAG) if (L2[:,:,x]==k).any()]; 
        if h: rg['s']=[h[0],h[-1]]
        out.append({'n':l['n'],'p':l['p'],'c':c,'r':rg})
    reg=[('head',1100),('neck',1240),('thorax',1366),('heart',1450),('abdomen',1550),('kidneys',1610),('pelvis',1880),('thighs',2100),('knees',2330),('legs',2500),('feet',2800)]
    json.dump({'planes':{'a':{'n':AX,'w':OW,'h':OH,'lw':GW,'lh':GH,'from':1001,'to':2878},'c':{'n':COR,'w':GW,'h':1878,'lw':GW,'lh':1878,'from':0,'to':GH},'s':{'n':SAG,'w':GH,'h':1878,'lw':GH,'lh':1878,'from':0,'to':GW}},'regions':reg,'labels':out},open(f'{O}/index.json','w'),ensure_ascii=False,separators=(',',':'))
