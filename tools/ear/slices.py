# real slices in the three planes of the body: photographs where the specimen was sliced, plain bone colour (from CT) around them; label volume for the names
import numpy as np,numba as nb,cv2,os,gzip,json,shutil
from build1 import D,Dinv,O
v=np.load('mic.npy'); spec=np.load('spec.npy').astype(np.float32); F=np.load('lab3.npy'); A=np.load('airlab.npy')
lo=np.array([-29.4,-43.6,-47.2]); hi=np.array([26.8,29.2,39.4]); H=.06; ST=.25
import math
c,s=math.cos(math.radians(25)),math.sin(math.radians(25))
@nb.njit(fastmath=True,nogil=True)
def cut(ax,pos,W,Hh,u0,v0,h,V,S,L):
    out=np.zeros((Hh,W,4),np.uint8)
    for j in range(Hh):
        for i in range(W):
            a=u0+i*h; b=v0-j*h
            X,Y,Z=(a,pos,-b) if ax==1 else (a,b,pos) if ax==2 else (pos,b,a)
            x=22+Z*c-X*s; y=21.5-Y; z=33+Z*s+X*c; m=0.
            fx,fy,fz=x/.15,y/.15,z/.15; ix,iy,iz=int(np.floor(fx)),int(np.floor(fy)),int(np.floor(fz))
            if 0<=ix<S.shape[2]-1 and 0<=iy<S.shape[1]-1 and 0<=iz<S.shape[0]-1:
                tx,ty,tz=fx-ix,fy-iy,fz-iz
                for d in range(8):
                    q=((d&1)*tx+(1-(d&1))*(1-tx))*((d>>1&1)*ty+(1-(d>>1&1))*(1-ty))*((d>>2&1)*tz+(1-(d>>2&1))*(1-tz)); m+=q*S[iz+(d>>2&1),iy+(d>>1&1),ix+(d&1)]
            col=(0.,0.,0.); al=0.
            lx,ly,lz=int(round((x+17.3069)/.125)),int(round((y+7.3702)/.125)),int(round((z+.1107)/.125)); bone=0<=lx<641 and 0<=ly<579 and 0<=lz<475 and L[lz,ly,lx]==9
            if bone: col=(214.,199.,164.); al=1.
            if m>.02:
                gx,gy,gz=x/.05,y/.05,z/.15; ix,iy,iz=min(790,max(0,int(np.floor(gx)))),min(790,max(0,int(np.floor(gy)))),min(344,max(0,int(np.floor(gz)))); tx,ty,tz=gx-ix,gy-iy,gz-iz; r=g=e=0.
                for d in range(8):
                    q=((d&1)*tx+(1-(d&1))*(1-tx))*((d>>1&1)*ty+(1-(d>>1&1))*(1-ty))*((d>>2&1)*tz+(1-(d>>2&1))*(1-tz)); p=V[iz+(d>>2&1),iy+(d>>1&1),ix+(d&1)]; r+=q*p[0]; g+=q*p[1]; e+=q*p[2]
                k=min(1.,max(0.,(m-.62)/.3)); 
                if k>0: col=(col[0]*al*(1-k)+r*k,col[1]*al*(1-k)+g*k,col[2]*al*(1-k)+e*k); al=k+al*(1-k); col=(col[0]/al,col[1]/al,col[2]/al)
            out[j,i,0]=min(255,max(0,int(col[2]))); out[j,i,1]=min(255,max(0,int(col[1]))); out[j,i,2]=min(255,max(0,int(col[0]))); out[j,i,3]=int(al*255)
    return out
q=np.argwhere(spec[::4,::4,::4]>0)*.6; b=D(q[:,::-1]); pl,ph=b.min(0),b.max(0); print('photo box',pl.round(1),ph.round(1))
out='/home/claude/w/Anatomy-Atlas/data-sec/ear'; shutil.rmtree(out,ignore_errors=True); os.makedirs(out); M={'v':1,'step':ST,'p':{}}; tot=0; T=[]
for nm,ax,(u0,u1),(v0,v1) in (('ax',1,(lo[0],hi[0]),(-lo[2],-hi[2])),('co',2,(lo[0],hi[0]),(hi[1],lo[1])),('sa',0,(lo[2],hi[2]),(hi[1],lo[1]))):
    a0=math.ceil((pl[ax]+.8)/ST)*ST; n=int((ph[ax]-.8-a0)/ST)+1; W=int((u1-u0)/H); K=int((v0-v1)/H); M['p'][nm]={'a':round(a0,2),'n':n,'u':[u0,u0+W*H],'v':[v0-K*H,v0]}; os.makedirs(f'{out}/{nm}')
    for k in range(n):
        im=cut(ax,a0+k*ST,W,K,u0,v0,H,v,spec,F); f=f'{out}/{nm}/{k:03d}.webp'; cv2.imwrite(f,im,[cv2.IMWRITE_WEBP_QUALITY,86]); tot+=os.path.getsize(f)
        if k in (n//3,n//2): T.append(cv2.resize(im[...,:3],(620,int(620*K/W))))
    print(nm,n,W,K)
print('MB',tot/1e6)
# labels on a .2 mm grid around the photographs
g0=pl; n=np.ceil((ph-pl)/.2).astype(int); G=np.stack(np.meshgrid(*[g0[i]+np.arange(n[i])*.2 for i in range(3)],indexing='ij'),-1); p=Dinv(G); 
i=np.rint((p-O)/.125).astype(int); ok=((i>=0)&(i<np.array([641,579,475]))).all(-1); i[~ok]=0; l=F[i[...,2],i[...,1],i[...,0]]; l[~ok]=0
j=np.clip(np.rint(p/.15).astype(int),0,np.array(A.shape[::-1])-1); a=A[j[...,2],j[...,1],j[...,0]]; inside=((p>=0)&(p<np.array([39.6,39.6,51.9]))).all(-1); l=np.where((l==0)&(a>0)&inside,a+20,l)
names={1:'st',2:'sv',3:'mal',4:'inc',5:'sta',6:'cvn',7:'fac',8:'chor',9:'bone',10:'drum',11:'eac',12:'dura',13:'ica',14:'acan',15:'pcan',16:'lcan',17:'crus',20:'vest',21:'tymp',22:'antr',23:'cells'}; print(np.unique(l,return_counts=True))
open(out+'/labels.bin.gz','wb').write(gzip.compress(l.astype(np.uint8).transpose(2,1,0).tobytes(),9,mtime=0)); M['l']={'o':g0.round(3).tolist(),'n':n.tolist(),'h':.2,'names':names}; json.dump(M,open(out+'/index.json','w'),separators=(',',':')); print(os.path.getsize(out+'/labels.bin.gz'))
h=max(x.shape[0] for x in T); cv2.imwrite('/tmp/x1.jpg',np.vstack([np.hstack([np.pad(x,((0,h-x.shape[0]),(0,0),(0,0))) for x in T[:3]]),np.hstack([np.pad(x,((0,h-x.shape[0]),(0,0),(0,0))) for x in T[3:]])]))
