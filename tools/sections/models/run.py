# open TotalSegmentator models (Apache-2.0) on the CT that was laid on the photographs.  run.py m|f <dataset number> <first photo> <last photo> [step]
import sys,os,glob,time,json; b,ds,z0,z1=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); st=float(sys.argv[5]) if len(sys.argv)>5 else .6
W='/home/claude/vh' if b=='m' else '/home/claude/vf'; os.chdir(W); sys.path.insert(0,W)
import numpy as np,cv2,torch; torch.set_num_threads(2)
import types,importlib.machinery
class F(types.ModuleType):
    __path__=[]; __spec__=None
    def __getattr__(s,n):
        if n.startswith('__'): raise AttributeError(n)
        return type(n,(torch.nn.Module,),{})
class Fi:
    def find_spec(s,n,p=None,t=None): return importlib.machinery.ModuleSpec(n,s,is_package=True) if n.split('.')[0] in('timm','torchvision') else None
    def create_module(s,sp): return F(sp.name)
    def exec_module(s,m): pass
sys.meta_path.insert(0,Fi())
import grid as g
from nnunetv2.inference.predict_from_raw_data import nnUNetPredictor
f=glob.glob(f'/home/claude/ts/Dataset{ds}_*/*')[0]
p=nnUNetPredictor(device=torch.device('cpu'),use_mirroring=False,allow_tqdm=False,perform_everything_on_device=False); p.initialize_from_trained_model_folder(f,('all',) if os.path.exists(f+'/fold_all') else (0,),'checkpoint_final.pth')
net=p.network; net.load_state_dict(p.list_of_parameters[0]); net.eval(); P=p.configuration_manager.patch_size; q=p.plans_manager.foreground_intensity_properties_per_channel['0']; nc=p.label_manager.num_segmentation_heads
S=.75; H,Wd=int(g.GH/S),int(g.GW/S); V=np.zeros((z1-z0+1,H,Wd),np.float32)
for i in range(z0-1001,z1-1000):
    a=g.fromct(np.asarray(g.C[g.ck(i)]).astype(np.float32),i,cv2.INTER_LINEAR,border=-1000); V[i+1001-z0]=cv2.warpAffine(a,np.float32([[S,0,(S-1)/2],[0,S,(S-1)/2]]),(Wd,H),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderValue=-1000)
print(V.shape,V.min(),V.max(),P,nc,flush=True); body=V>-300; ys=np.where(body.any((0,2)))[0]; xs=np.where(body.any((0,1)))[0]; y0,y1,x0,x1=ys[0],ys[-1]+1,xs[0],xs[-1]+1
c=(x0+x1)//2; h=int((210 if int(ds)//100==7 else 215)/S); x0,x1=max(x0,c-h),min(x1,c+h)
X=V[::-1,y0:y1,x0:x1][:,::-1,::-1].copy(); X=(X.clip(q['percentile_00_5'],q['percentile_99_5'])-q['mean'])/q['std']; bd=body[::-1,y0:y1,x0:x1][:,::-1,::-1]
pad=[max(0,P[k]-X.shape[k]) for k in range(3)]; D0=X.shape; X=np.pad(X,[(0,k) for k in pad],constant_values=X.min()); bd=np.pad(bd,[(0,k) for k in pad]); D=X.shape
w=np.ones(P,np.float32)
for ax,n in enumerate(P): w*=np.exp(-.5*((np.arange(n)-(n-1)/2)/(n/8))**2).clip(1e-3).reshape([-1 if j==ax else 1 for j in range(3)]).astype(np.float32)
pos=[[int(round(v)) for v in np.linspace(0,D[k]-P[k],int(np.ceil((D[k]-P[k])/(P[k]*st)))+1)] for k in range(3)]; tot=np.prod([len(k) for k in pos]); O=np.zeros((nc,)+D,np.float16); T=time.time(); k=0
with torch.inference_mode():
    for a in pos[0]:
        for c in pos[1]:
            for d in pos[2]:
                k+=1; s=np.s_[a:a+P[0],c:c+P[1],d:d+P[2]]
                if bd[s].mean()<.05: continue
                r=net(torch.from_numpy(X[s].copy())[None,None]); r=(r[0] if isinstance(r,(list,tuple)) else r)[0]; r=torch.softmax(r,0).numpy(); O[(slice(None),)+s]+=(r*w).astype(np.float16)
                if k%5==1: print(k,tot,round(time.time()-T),flush=True)
L=O.argmax(0).astype(np.uint8)[:D0[0],:D0[1],:D0[2]][::-1,::-1,::-1]; R=np.zeros(V.shape,np.uint8); R[:,y0:y1,x0:x1]=L
G=np.stack([cv2.warpAffine(a,np.float32([[1/S,0,(1/S-1)/2],[0,1/S,(1/S-1)/2]]),(g.GW,g.GH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP) for a in R]); np.savez_compressed(f'/home/claude/ts/{b}{ds}{sys.argv[6] if len(sys.argv)>6 else ''}.npz',L=G,z0=z0); print('done',np.bincount(G.ravel(),minlength=nc),flush=True)
