"""Body in cubes: block volumes from the Visible Human photographs and the names of the sections (python3 build.py <work folder> m|f <out folder>)."""
import sys,json,gzip,numpy as np
from PIL import Image
W,S,O=sys.argv[1:4]; P=np.load(W+'/g_ph.npy',mmap_mode='r'); L=np.load(W+'/g_lab.npy',mmap_mode='r'); M=np.load(W+'/g_m.npy',mmap_mode='r'); lb=json.load(open(W+'/labels.json'))
sysn=[l['s'] if l else '' for l in lb]; name=[l['n'] if l else '' for l in lb]
import re
def group(n,s):
    if s=='bone' or re.search('cartilage|disc',n,re.I): return 'bones'
    if s in('muscle','muscles') or re.search('muscle|diaphragm',n,re.I): return 'muscles'
    if re.search('arter|vein|aort|cava|trunk$|sinus$|portal',n,re.I): return 'vessels'
    if re.search('brain|cerebr|cerebell|thalam|nucle|putamen|caudate|pallid|hippocamp|amygdal|ventricle$|ventric.*(third|fourth|lateral)|spinal cord|cauda|corpus call|cortex|white matter|brain ?stem',n,re.I) and not re.search('left ventricle$|right ventricle$',n,re.I): return 'nerves'
    return 'organs'
R={'m':{'whole':(0,9999,4),'head':(0,270,2),'thorax':(300,640,2),'abdomen':(560,860,2),'pelvis':(760,1010,2),'knees':(1240,1460,2)},'f':{'whole':(0,9999,4),'head':(0,250,2),'thorax':(260,580,2),'abdomen':(500,790,2),'pelvis':(700,930,2),'knees':(1140,1350,2)}}[S]
# the body was cut into blocks: a few sections in between are missing and take the picture of their neighbour
ar=np.array([int((M[i]>0).sum()) for i in range(len(P))]); med=np.array([np.median(ar[max(0,i-9):i+10]) for i in range(len(ar))]); good=np.where(ar>med*.72)[0]; src=np.array([i if ar[i]>med[i]*.72 or i<8 or i>len(ar)-9 else good[np.abs(good-i).argmin()] for i in range(len(ar))]); print(S,'filled',int((src!=np.arange(len(src))).sum()))
def build(k,z0,z1,b):
    z1=min(z1,len(P)); nz=(z1-z0)//b; ny=P.shape[1]//b; nx=P.shape[2]//b; C=np.zeros((nz,ny,nx,3),np.uint8); A=np.zeros((nz,ny,nx),np.uint16); I=np.zeros((nz,ny,nx),bool)
    for i in range(nz):
        s=slice(z0+i*b,z0+i*b+b); q=src[z0+i*b:z0+i*b+b]; p=np.stack([P[j,:ny*b,:nx*b,::-1] for j in q]).astype(np.float32); m=np.stack([M[j,:ny*b,:nx*b] for j in q])>0; l=np.stack([L[j,:ny*b,:nx*b] for j in q])
        bl=lambda a: a.reshape(b,ny,b,nx,b,*a.shape[3:]).transpose(1,3,0,2,4,*range(5,a.ndim+2)).reshape(ny,nx,b**3,*a.shape[3:])
        mm=bl(m); pp=bl(p); w=mm[...,None]; n=mm.sum(2); I[i]=n>b**3*.45; C[i]=np.clip((pp*w).sum(2)/np.maximum(n,1)[...,None],0,255); ll=bl(l); ll=np.where(mm,ll,0)
        so=np.sort(ll,2); A[i]=np.where((ll==so[:,:,[b**3//2]]).sum(2)*2>=b**3,so[:,:,b**3//2],so[:,:,int(b**3*.6)])      # the commonest name of the block, nearly always its median
    # empty margins off
    q=np.argwhere(I); lo,hi=q.min(0),q.max(0)+1; sl=tuple(slice(a,c) for a,c in zip(lo,hi)); C,A,I=C[sl],A[sl],I[sl]
    f=C[I].astype(np.float32); g=f.mean(1,keepdims=True); f=np.clip((g+(f-g)*1.18)*1.12+6,0,255).astype(np.uint8); im=Image.fromarray(f[None]); pal=im.quantize(200,method=Image.Quantize.MEDIANCUT); idx=np.asarray(pal)[0]; pc=np.array(pal.getpalette()[:600]).reshape(-1,3)
    col=np.zeros(I.shape,np.uint8); col[I]=idx+1; use=[u for u in np.unique(A[I]) if u]; mp=np.zeros(len(lb)+2,np.uint16)
    fat=(C[...,0].astype(int)-C[...,2]>28)&(C[...,1]>C[...,0]*.68)&(C[...,0]>95)
    from scipy.ndimage import distance_transform_edt as edt
    ds=edt(np.pad(I,1))[1:-1,1:-1,1:-1]*b
    for j,u in enumerate(use): mp[u]=j+4
    lab=mp[A]; lab=np.where(lab>0,lab,np.where(ds<=max(b,3.),1,np.where(fat,2,3))); lab[~I]=0          # 1 skin, 2 fat, 3 other tissue
    H=json.dumps({'n':list(I.shape),'mm':b,'z':[int(z0+lo[0]*b)],'pal':pc.tolist(),'lab':[['Skin','skin'],['Fat','skin'],['Other soft tissue','other']]+[[name[u],group(name[u],sysn[u])] for u in use]},separators=(',',':')).encode(); H+=b' '*(-len(H)%4)
    dl=np.diff(lab.astype(np.int32),axis=2,prepend=0).astype(np.int16).view(np.uint16)
    B=len(H).to_bytes(4,'little')+H+col.tobytes()+(dl&255).astype(np.uint8).tobytes()+(dl>>8).astype(np.uint8).tobytes(); z=gzip.compress(B,9,mtime=0); open(f'{O}/{S}-{k}.bin.gz','wb').write(z); print(S,k,I.shape,int(I.sum()),len(use),round(len(z)/1e6,2),'MB',flush=True)
for k,(a,b,c) in R.items(): build(k,a,b,c)
