import numpy as np,trimesh,json,glob,cv2,os,sys
def ras(files,shape,z0,sc=2):   # own frame: volume[z-z0, y, x] at 1/sc mm
    nz,h,w=shape; O=np.zeros((nz,h*sc,w*sc),np.uint8); names=[None]
    for f in files:
        m=trimesh.load(f); k=len(names); names.append(os.path.basename(f).replace('_smooth.stl','')); b=m.bounds; zs=np.arange(int(np.ceil(b[0,2])),int(b[1,2])+1)
        S=m.section_multiplane([0,0,0],[0,0,1],zs.astype(float)+1e-4)
        for zz,s in zip(zs,S):
            if s is None: continue
            T=s.metadata.get('to_3D',np.eye(4)); P=[]
            for d in s.discrete: q=np.c_[d,np.zeros(len(d)),np.ones(len(d))]@T.T; P.append(np.round(q[:,:2]*sc*16).astype(np.int32))
            t=np.zeros((h*sc,w*sc),np.uint8); cv2.fillPoly(t,P,1,shift=4); O[zz-z0][t>0]=k
        print(names[-1],flush=True)
    return O,names
if __name__=='__main__':
    F=sorted(glob.glob('m/**/*.stl',recursive=True)); F=[f for f in F if not('Cartilage' in f)]; F.sort(key=lambda f:('Muscle' in f, 'Bone' in f))
    F=[f for f in F if 'Muscle' in f]+[f for f in F if 'Ligament' in f or 'Bone' in f]
    O,n=ras(F,(1300,380,680),120,1); np.save('ras.npy',O); json.dump(n,open('ras.json','w')); print(O.shape)
