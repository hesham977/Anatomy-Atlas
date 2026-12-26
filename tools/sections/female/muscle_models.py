import sys; sys.path.insert(0,'/home/claude/du'); from ras import *
F=sorted(glob.glob('m/**/*.stl',recursive=True)); F=[f for f in F if 'Cartilage' not in f]; b=np.array([trimesh.load(f).bounds for f in F]); lo,hi=b[:,0].min(0),b[:,1].max(0); print(lo,hi)
F=[f for f in F if 'Muscle' in f]+[f for f in F if 'Ligament' in f or 'Bone' in f]
z0=int(lo[2])-2; O,n=ras(F,(int(hi[2])-z0+3,int(hi[1])+6,int(hi[0])+6),z0,1); np.save('ras.npy',O); json.dump([z0,n],open('ras.json','w')); print(O.shape,z0)
