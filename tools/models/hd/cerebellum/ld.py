import numpy as np
def surf(f):
    b=open(f,'rb'); m=b.read(3); b.readline(); b.readline(); h=np.fromfile(b,'>i4',2); v=np.fromfile(b,'>f4',h[0]*3).reshape(-1,3); t=np.fromfile(b,'>i4',h[1]*3).reshape(-1,3); return v.astype('f4'),t.astype('i4')
