import json,os,sys
from grid import *
from ph import rd
from PIL import Image
O='/home/claude/w/Anatomy-Atlas/data-sec/f'; os.makedirs(O,exist_ok=True)
A=np.load('g_ph.npy',mmap_mode='r'); T=np.load('g_ct.npy',mmap_mode='r'); M=np.load('g_m.npy',mmap_mode='r'); BAD=json.load(open('bad.json')); OW,OH=1115,646
def full(i):
    im=rd(1001+i)[::-1]; im=cv2.GaussianBlur(im,(3,3),.6); m=U(i); im=np.ascontiguousarray(im); mm=cv2.resize(m,(2048,1216),interpolation=cv2.INTER_LINEAR)
    im,_=clean_photo(im,mm); al=cv2.GaussianBlur(cv2.resize(m.astype(np.float32),(2048,1216),interpolation=cv2.INTER_LINEAR),(0,0),2); im=im*np.clip(al*1.6-.45,0,1)[...,None]
    im=cv2.warpAffine(im.astype(np.float32),np.float32([[1.5,0,240],[0,1.5,216]]),(OW,OH),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP); return np.clip(im*1.12,0,255).astype(np.uint8)
def save(a,d,k,q,bgr=True): os.makedirs(f'{O}/{d}',exist_ok=True); Image.fromarray(a[...,::-1] if bgr else a).save(f'{O}/{d}/{k}.webp',quality=q,method=4)
AX=[n for n in range(1006,2726,2) if n not in BAD]; COR=list(range(8,312,3)); SAG=list(range(10,546,3))
def ax(n): i=n-1001; save(full(i),'a',n,72); t=np.array(T[i]); save(t*(t>1),'at',n,60,False)
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(2) as ex: list(ex.map(ax,AX,chunksize=8))
    good=[n for n in range(1001,2731) if n not in BAD]; P2=np.array(A)
    for n in BAD: a=max(g for g in good if g<n); b=min(g for g in good if g>n); f=(n-a)/(b-a); P2[n-1001]=(P2[a-1001]*(1-f)+P2[b-1001]*f).astype(np.uint8)
    for y in COR: save(np.clip(P2[:,y].astype(np.float32)*1.12,0,255).astype(np.uint8),'c',y,74); save(np.array(T[:,y]),'ct',y,62,False)
    for x in SAG: save(np.clip(P2[:,:,x].astype(np.float32)*1.12,0,255).astype(np.uint8),'s',x,74); save(np.array(T[:,:,x]),'st',x,62,False)
    B=[]
    for q in AX:
        m=np.asarray(M[q-1001]); ys=np.where(m.sum(1)>2)[0]; xs=np.where(m.sum(0)>2)[0]; B.append([xs[0],ys[0],xs[-1]+1,ys[-1]+1] if len(ys) and len(xs) else [200,100,360,240])
    B=np.array(B,float); w=41; lo=nd.uniform_filter1d(nd.minimum_filter1d(B[:,:2],w,axis=0),w,axis=0,mode='nearest'); hi=nd.uniform_filter1d(nd.maximum_filter1d(B[:,2:],w,axis=0),w,axis=0,mode='nearest'); box=np.round(np.hstack([lo-4,hi+4])*OW/GW).astype(int).tolist()
    reg=[('head',1090),('neck',1240),('thorax',1345),('heart',1430),('abdomen',1530),('kidneys',1620),('pelvis',1846),('thighs',2060),('knees',2240),('legs',2420),('feet',2640)]
    json.dump({'level':400,'planes':{'a':{'n':AX,'w':OW,'h':OH,'lw':GW,'lh':GH,'from':1001,'to':2730,'box':box},'c':{'n':COR,'w':GW,'h':1730,'lw':GW,'lh':1730,'from':0,'to':GH},'s':{'n':SAG,'w':GH,'h':1730,'lw':GH,'lh':1730,'from':0,'to':GW}},'regions':reg,'labels':[None]},open(f'{O}/index.json','w'),separators=(',',':'))
