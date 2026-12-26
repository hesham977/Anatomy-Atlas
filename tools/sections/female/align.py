import numpy as np,scipy.ndimage as nd
r=np.load('/home/claude/vf/off2.npy'); i,q,o,dy,dx=r[:,0],r[:,1],r[:,2],r[:,3],r[:,4]
BL=[1001,1245,1496,1945,1990,2211,2262,2333,2731]
OFF=np.zeros(1730)
for a,b in zip(BL,BL[1:]):
    s=(i>=a-1001)&(i<b-1001)&(q>.3)&(np.abs(dx-105)<12); x,y=i[s],o[s]
    m=np.median(y); s2=np.abs(y-m)<=3.5; x,y=x[s2],y[s2]; p=np.polyfit(x,y,1) if len(x)>12 else [0,np.median(y)]; OFF[a-1001:b-1001]=np.polyval(p,np.arange(a-1001,b-1001)); print(a,b,len(x),round(OFF[a-1001],1),round(OFF[b-1002],1))
g=(q>.3)&(np.abs(dx-105)<12)&(np.abs(dy)<25); I=np.arange(1730)
f=lambda v: nd.gaussian_filter1d(np.interp(I,i[g],nd.median_filter(v[g],7,mode='nearest')),10,mode='nearest')
sm=np.stack([f(dy),f(dx)],1); np.savez('/home/claude/vf/al.npz',off=np.round(OFF).astype(int),sm=sm); print(sm[::150].round(1).tolist())
