import sys,numpy as np
from seg import *
V=np.load('ct15.npy'); y0,y1,x0,x1=70,250,0,324
ZR={0:(170,610),2:(330,500),3:(90,560)}
i=int(sys.argv[1]); a,b=ZR[i]; W=V[a:b,y0:y1,x0:x1]; nc=[25,27,19,24,27][i]
L=run(W,'onnx/model%s.onnx'%('' if i==0 else f'_{i}'),nc,step=(80,110,130)); O=np.zeros(V.shape,np.uint8); O[a:b,y0:y1,x0:x1]=L; np.save(f'seg{i}.npy',O); print('done',i,np.bincount(L.ravel(),minlength=nc),flush=True)
