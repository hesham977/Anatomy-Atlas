# everything in the display frame: X to the midline, Y up, Z forwards (mm), origin at the stapes
import numpy as np,numba as nb,runpy
from scipy import ndimage as N
from scipy.spatial import cKDTree
th=np.deg2rad(25); c,s=np.cos(th),np.sin(th); O=np.array([-17.3069,-7.3702,-.1107])
def D(p): p=np.asarray(p,float); x,y,z=p[...,0]-22,p[...,1]-21.5,p[...,2]-33; return np.stack([z*c-x*s,-y,x*c+z*s],-1)
def Dinv(q): X,Y,Z=q[...,0],q[...,1],q[...,2]; return np.stack([22+Z*c-X*s,21.5-Y,33+Z*s+X*c],-1)
if __name__=='__main__':
    g=runpy.run_path('orient.py'); C=g['C']; z0=g['z0']; L=np.load('lab.npy')
    loops={}; 
    for q in C:
        P=(np.array(q)+z0)[:,::-1]*.125+O
        if len(q)>120: loops[{132:'lat',163:'sup',155:'post'}[len(q)]]=P
    sv=L==2; vi=np.argwhere(sv); pv=vi[:,::-1]*.125+O; edt=N.distance_transform_edt(N.binary_closing(sv)|sv)*.125
    al=np.vstack(list(loops.values())); tag=np.concatenate([[i]*len(p) for i,p in enumerate(loops.values())]); idx=np.rint((al-O)/.125).astype(int); r=edt[idx[:,2],idx[:,1],idx[:,0]]
    for i,k in enumerate(loops): print(k,'radius',np.round(r[tag==i][::8],2))
    T=[cKDTree(p) for p in loops.values()]; d=np.stack([t.query(pv)[0] for t in T],1); near=d.argmin(1); kt=cKDTree(al); dd,ii=kt.query(pv)
    np.savez('loops.npz',**loops); print('display centres',{k:D(p).mean(0).round(1).tolist() for k,p in loops.items()})
    # wide places of the loops belong to the vestibule
    core=N.binary_dilation(edt>.95,iterations=6)&sv; core=N.binary_opening(core,iterations=4); print('core vox',core.sum()); cc=np.argwhere(core)[:,::-1]*.125+O; print('core centre',D(cc).mean(0).round(1),D(cc).min(0).round(1),D(cc).max(0).round(1))
    out=np.zeros(len(vi),np.uint8); two=(d[:,list(loops).index('sup')]<.45)&(d[:,list(loops).index('post')]<.45); inc=core[tuple(vi.T)]
    names=list(loops); out[:]=20; can=(dd<1.0)&~inc; out[can]=np.array([{'lat':16,'sup':14,'post':15}[n] for n in names])[near[can]]; out[can&two]=17
    E=L.copy(); E[tuple(vi.T)]=out; np.save('lab2.npy',E); q=D(pv)
    for k in (14,15,16,17,20): print(k,(out==k).sum(),q[out==k].min(0).round(1),q[out==k].max(0).round(1),q[out==k].mean(0).round(1))
