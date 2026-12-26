import numpy as np,json
import scipy.ndimage as nd
M=np.load('/home/claude/vh/g_m.npy',mmap_mode='r'); F='/home/claude/w/Anatomy-Atlas/data-sec/m/index.json'; J=json.load(open(F)); n=J['planes']['a']['n']; k=1173/581
B=[]
for q in n:
    m=np.asarray(M[q-1001]); ys=np.where(m.sum(1)>2)[0]; xs=np.where(m.sum(0)>2)[0]
    B.append([xs[0],ys[0],xs[-1]+1,ys[-1]+1] if len(ys) and len(xs) else [200,100,380,260])
B=np.array(B,float); w=41
lo=nd.minimum_filter1d(B[:,:2],w,axis=0); hi=nd.maximum_filter1d(B[:,2:],w,axis=0); lo=nd.uniform_filter1d(lo,w,axis=0,mode='nearest'); hi=nd.uniform_filter1d(hi,w,axis=0,mode='nearest')
J['planes']['a']['box']=np.round(np.hstack([lo-4,hi+4])*k).astype(int).tolist(); json.dump(J,open(F,'w'),ensure_ascii=False,separators=(',',':')); print(J['planes']['a']['box'][::90])
