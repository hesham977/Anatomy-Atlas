import numpy as np,scipy.ndimage as nd
a=np.load('duct.npy').astype(np.uint16).astype(np.int32); a[a>32767]-=65536; a=(a-1024).clip(-1024,3000).astype(np.int16)[::-1]  # top first
np.save('duhu.npy',a)
b=a[:1100].astype(np.float32); V=nd.zoom(b,(1/1.5,0.9375/1.5,0.9375/1.5),order=1,grid_mode=True,mode='nearest'); np.save('ct15.npy',V.astype(np.int16)); print(V.shape)
