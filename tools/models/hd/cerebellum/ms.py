import numpy as np, scipy.ndimage as nd, trimesh, fast_simplification as fs, sys
from skimage.measure import marching_cubes
z=np.load('vol.npz'); a=z['a'].astype(bool); lo=z['lo']; h=float(z['h'])
d=nd.distance_transform_edt(~a)*h; hull=d<2.2; hull=nd.distance_transform_edt(hull)*h>2.2+0  # closing 2.2 mm
hull=nd.binary_fill_holes(hull|a); inn=nd.distance_transform_edt(hull)*h
f=np.where(inn>2.6,True,a); f=nd.gaussian_filter(f.astype('f4'),.75); f=np.pad(f,1)
v,t,_,_=marching_cubes(f,.5); print(len(t)); 
L=trimesh.Trimesh(v*h+lo-h,t[:,::-1],process=False); cc=trimesh.graph.connected_component_labels(L.face_adjacency,len(t)); k=np.bincount(cc).argmax(); L.update_faces(cc==k); L.remove_unreferenced_vertices(); print(len(L.faces))
v,t=fs.simplify(L.vertices.astype('f4'),L.faces.astype('i8'),1-900000/len(L.faces),agg=5); np.savez('ext.npz',v=v,t=t); np.savez_compressed('hull.npz',hull=hull,lo=lo,h=h)
