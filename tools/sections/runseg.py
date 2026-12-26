import sys,numpy as np
from seg import *
V=np.load('ct15.npy'); y0,y1,x0,x1=48,252,18,308
W=V[:,y0:y1,x0:x1]
i=int(sys.argv[1]); nc=[25,27,19,24,27][i]
L=run(W,'onnx/model%s.onnx'%('' if i==0 else f'_{i}'),nc,step=(80,110,130)); O=np.zeros(V.shape,np.uint8); O[:,y0:y1,x0:x1]=L; np.save(f'seg{i}.npy',O); print('done',i,np.bincount(L.ravel(),minlength=nc),flush=True)
