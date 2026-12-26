from reg import *
from concurrent.futures import ProcessPoolExecutor
off=lambda i: int(round(np.interp(i,[0,250,350,1877],[-5,-5,-7,-7])))
def one(i):
    k=min(max(i+off(i),0),1872); m=pm(i)
    c=cm(k); sh=shift(small(m,.66),small(c,.9375)); return i,sh,np.packbits(m)
if __name__=='__main__':
    R=[]
    with ProcessPoolExecutor(2) as ex: R=list(ex.map(one,range(1878),chunksize=16))
    np.save('sh.npy',np.array([[r[1][0],r[1][1],r[1][2]] for r in R])); np.save('pmask.npy',np.stack([r[2] for r in R]))
    s=np.load('sh.npy'); 
    for a in range(0,1878,75): print(a+1001,np.round(np.median(s[a:a+75],0),2),np.round(s[a:a+75].std(0),1))
