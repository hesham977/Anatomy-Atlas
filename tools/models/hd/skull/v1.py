"""One solid skull from the bones of the atlas (BodyParts3D, smooth form), as a density on a fine grid."""
from a1 import *
import scipy.ndimage as nd
H,L,_=dec(P+'attach/skull.bin.gz');c=np.array(H['c']);V=np.vstack([p[1] for p in L if p[0]!='occ'])+c;o=0;F=[]
for p in L:
    if p[0]=='occ': continue
    F.append(p[2]+o);o+=len(p[1])
F=np.vstack(F);m=trimesh.Trimesh(np.round(V,2),F,process=True);cs=[x for x in m.split(only_watertight=False) if len(x.faces)>500];print([(len(x.faces),x.is_watertight,x.bounds.round(0).tolist()) for x in cs])
h=.42;lo=np.array([-80,1538,-124.]);n=np.ceil((np.array([80,1720,96.])-lo)/h).astype(int);print(n);O=np.zeros(n,bool)
for x in cs:
    A=x.area;k=int(A/h/h*26);p,_=trimesh.sample.sample_surface(x,k,seed=1);q=np.floor((p-lo)/h).astype(int);b0=np.maximum(q.min(0)-3,0);b1=q.max(0)+4;S=np.zeros(b1-b0,bool);S[tuple((q-b0).T)]=1;S=nd.binary_closing(S,iterations=1)
    f=nd.binary_fill_holes(S);print(len(x.faces),S.sum(),f.sum());O[tuple(slice(a,b) for a,b in zip(b0,b1))]|=f[tuple(slice(0,min(b1[i],n[i])-b0[i]) for i in range(3))]
np.savez_compressed('vox.npz',O=np.packbits(O),n=n,lo=lo,h=h)
