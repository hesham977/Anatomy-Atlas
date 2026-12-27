import sys; sys.path.insert(0,'/home/claude/arm'); import importlib; from prop import *
def ids(K): 
    n=['']; 
    for q in K.values():
        for v in q:
            if v not in n: n.append(v)
    return n
if __name__=='__main__':
    k=importlib.import_module(sys.argv[1]); setup(sys.argv[1][5]); N=ids(k.K); I={v:i for i,v in enumerate(N)}; r=[]
    for z in map(int,sys.argv[2:]): a,l=key(z,k.K[z],k.O[z],k.WH,I,[I[b] for b in k.BONE if b in I]); e=show(a,smooth(l),N,k.O[z],2.6); cv2.putText(e,str(z),(6,22),0,.7,(0,255,255),2); r.append(e)
    while len(r)%3: r.append(r[0]*0)
    cv2.imwrite('/tmp/k.jpg',np.vstack([np.hstack(r[i:i+3]) for i in range(0,len(r),3)]),[1,88])
