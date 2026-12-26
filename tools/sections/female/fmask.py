import numpy as np
from grow import res
def inter(s):
    ks=sorted(s); R={k:res(np.asarray(s[k],float)) for k in ks}; o={}
    for n in range(ks[0],ks[-1]+1):
        a=max(k for k in ks if k<=n); b=min(k for k in ks if k>=n); f=0 if a==b else (n-a)/(b-a); o[n]=R[a]*(1-f)+R[b]*f
    return o
