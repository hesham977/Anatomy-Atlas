"""Study s1621 (child, 3 y): vertebral ends of ribs 8-11 carried the number of the rib above. Relabel (CT + radiographs)."""
import json,gzip,numpy as np
from scipy import ndimage as nd
P='data-rad/'; d=json.load(open(P+'ct_s1621.json')); nx,ny,nz=d['dim']
raw=gzip.open(P+'ct_s1621.lab.bin.gz').read(); old=np.frombuffer(raw,np.uint8).reshape(nz,ny,nx); v=old.copy()
L={e['key']:e for e in d['labels']}; assert 'rib_left_12' not in L
new=dict(L['rib_right_12']); new.update(id=max(e['id'] for e in d['labels'])+1,key='rib_left_12',n='Left twelfth rib'); L['rib_left_12']=new
I={k:e['id'] for k,e in L.items()}; r=lambda s,n:I[f'rib_{s}_{n}']
def comp(s,n,zr,yr,xr,to):
    l,c=nd.label(old==r(s,n),np.ones((3,3,3))); hit=0
    for j in range(1,c+1):
        z,y,x=np.nonzero(l==j)
        if (z.min(),z.max(),y.min(),y.max(),x.min(),x.max())==(*zr,*yr,*xr): v[l==j]=r(s,to); hit+=1
    assert hit==1,(s,n)
comp('left',8,(199,209),(102,109),(177,200),9); comp('left',9,(210,224),(98,111),(175,206),10)
comp('left',10,(221,237),(104,112),(173,200),11); comp('left',11,(234,248),(107,111),(171,193),12)
comp('right',9,(210,218),(103,111),(114,141),10); comp('right',10,(221,222),(109,110),(133,139),11)
z,y,x=np.nonzero(old==r('right',8)); low=((y>=94)&(y<=103)&(z>=201)&(x>100)&~((y<96)&(z<203)))|((y>=104)&(y<106)&(z>=199))|((y>=106)&(z>=197))
v[z[low],y[low],x[low]]=r('right',9)
ch=[f'rib_{s}_{n}' for s in('left','right') for n in(8,9,10,11,12)]
vv=np.prod(d['sp'])/1000
for k in ch:
    z,y,x=np.nonzero(v==I[k]); m=np.array([x.mean(),y.mean(),z.mean()]); q=np.c_[x,y,z]; e=L[k]
    e['c']=q[((q-m)**2).sum(1).argmin()].tolist(); e['b']=[int(t) for t in(x.min(),y.min(),z.min(),x.max(),y.max(),z.max())]; e['ml']=round(float(len(x)*vv),1); print(k,e['c'],e['b'],e['ml'])
i=[e['key'] for e in d['labels']].index('rib_left_2'); d['labels'].insert(i,new)
json.dump(d,open(P+'ct_s1621.json','w'),ensure_ascii=False,separators=(',',':')); open(P+'ct_s1621.lab.bin.gz','wb').write(gzip.compress(v.tobytes(),9,mtime=0))
X=json.load(open(P+'xr_s1621.json')); XL={e['key']:e for e in X['labels']}; ids={I[k]:k for k in ch}
for k in ch:
    if k in XL: assert XL[k]['id']==I[k]; XL[k].update({a:L[k][a] for a in('c','b','ml')})
    else: assert I[k] not in {e['id'] for e in X['labels']}; X['labels'].append(dict(L[k]))
json.dump(X,open(P+'xr_s1621.json','w'),ensure_ascii=False,separators=(',',':'))
for w,ax in(('ap',1),('lat',2)):
    f=P+f'xr_s1621_{w}.lab.bin.gz'; a=np.frombuffer(gzip.open(f).read(),np.uint8).copy(); V=X['views'][w]; A=a.reshape(2,V['h'],V['w']); n=0
    for t in range(2):
        for zz,cc in zip(*np.nonzero(np.isin(A[t],list(ids)))):
            ray=(slice(None),) ; o=old[zz,:,cc] if ax==1 else old[zz,cc,:]; q=v[zz,:,cc] if ax==1 else v[zz,cc,:]
            s=q[o==A[t][zz,cc]]
            if len(s):
                b=np.bincount(s).argmax(); n+=b!=A[t][zz,cc]; A[t][zz,cc]=b
    open(f,'wb').write(gzip.compress(A.tobytes(),9,mtime=0)); print(w,'pixels relabelled',n)
