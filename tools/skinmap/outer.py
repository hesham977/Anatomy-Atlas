import sys,json,numpy as np,trimesh,scipy.ndimage as nd,scipy.sparse as sp
from scipy.sparse.csgraph import connected_components as CC
def outer(V,I,out):
    m=trimesh.Trimesh(V,I,process=True); h=.003; o=V.min(0)-.06; sh=np.ceil((V.max(0)-o+.06)/h).astype(int); G=np.zeros(sh,bool)
    P,_=trimesh.sample.sample_surface(m,4000000,seed=1); G[tuple(((P-o)/h).astype(int).T)]=1
    r=8; d=nd.distance_transform_edt(~G); D=d<=r; l,n=nd.label(~D); e=l==l[0,0,0]; ext=nd.distance_transform_edt(~e)<=r+.5; print(n,ext.mean())
    c=m.triangles_center; N=m.face_normals; E=lambda q: ext[tuple(((c+N*q-o)/h).astype(int).clip(0,sh-1).T)]
    up=sum(E(q) for q in (.005,.008,.012,.02)); dn=sum(E(-q) for q in (.005,.008,.012)); know=(up>=2)|(dn>=2); f=np.where(up>=2,1.,0.); print('known',know.mean())
    a=m.face_adjacency; ang=m.face_adjacency_angles; n=len(m.faces); w=np.exp(-(ang/.45)**2)+.002
    M=sp.coo_matrix((np.r_[w,w],(np.r_[a[:,0],a[:,1]],np.r_[a[:,1],a[:,0]])),shape=(n,n)).tocsr(); d=np.asarray(M.sum(1)).ravel()+1e-9; x=np.where(know,f,.5)
    for _ in range(1500): x=np.where(know,.03*f+.97*(M@x)/d,(M@x)/d)
    print(np.histogram(x,10,weights=m.area_faces)[0].round(2)); b=trimesh.Trimesh(m.vertices,m.faces[x>.5],process=True); cc=sorted(b.split(only_watertight=False),key=lambda x:-x.area); b=trimesh.util.concatenate([x for x in cc if x.area>.003]); b.export(out); print(round(b.area,3),len(b.faces),b.bounds.round(3).tolist())
if __name__=='__main__':
    D='/home/claude/dm/'; outer(np.fromfile(D+'FJ2810.v',np.float32).reshape(-1,3).astype(float),np.fromfile(D+'FJ2810.i',np.uint32).reshape(-1,3),D+'outer.ply')
