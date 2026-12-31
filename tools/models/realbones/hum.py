import sys,json,struct,numpy as np,trimesh
p='/mnt/user-data/uploads/Downloads/human_humerus (1).glb'
f=open(p,'rb');f.read(12);n,_=struct.unpack('<II',f.read(8));print(json.loads(f.read(n))['asset'])
s=trimesh.load(p,process=False);V=[];F=[];o=0
for k in s.graph.nodes_geometry:
    T,g=s.graph[k];m=s.geometry[g].copy();m.apply_transform(T);V.append(m.vertices);F.append(m.faces+o);o+=len(m.vertices);print(k,len(m.faces),m.extents)
m=trimesh.Trimesh(np.vstack(V),np.vstack(F),process=False);m=trimesh.Trimesh(m.vertices,m.faces,process=False);m.merge_vertices(merge_tex=True,merge_norm=True)
import fast_simplification as fs
v,q=fs.simplify(np.array(m.vertices,'f4'),np.array(m.faces,'i4'),target_count=160000);print(len(v),len(q),np.ptp(v,axis=0))
np.savez_compressed('humerus_src.npz',v=v,f=q)
