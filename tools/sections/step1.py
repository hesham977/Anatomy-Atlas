import numpy as np,cv2,os,time
from ph import rd
cv2.setNumThreads(2)
N=range(1001,2879); M=np.lib.format.open_memmap('ph66.npy','w+',np.uint8,(len(N),608,1024,3)); T=time.time()
from concurrent.futures import ThreadPoolExecutor
def f(i):
    try: M[i]=cv2.resize(rd(1001+i),(1024,608),interpolation=cv2.INTER_AREA)[::-1]; return 1
    except Exception as e: print(1001+i,e); return 0
with ThreadPoolExecutor(3) as ex: r=list(ex.map(f,range(len(N))))
print(sum(r),time.time()-T)
