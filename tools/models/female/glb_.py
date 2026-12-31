import trimesh,numpy as np,sys
G='/mnt/user-data/uploads/Downloads/'
def load(f):
    s=trimesh.load(G+f,process=False);r=[]
    for n in s.graph.nodes_geometry:
        T,g=s.graph[n];m=s.geometry[g].copy();m.apply_transform(T);r.append((n,m))
    return r
if __name__=='__main__':
    for f in('female_reproductive_system.glb','female_reproductive_organs-_whole.glb','female_reproductive_organs-x_section (1).glb','female_reproductive_and_urinary_systems.glb'):
        print('##',f)
        for n,m in load(f):
            mt=getattr(m.visual,'material',None);t=getattr(mt,'baseColorTexture',None);print(' ',n,len(m.faces),np.round(m.bounds,2).tolist(),getattr(mt,'name',None),t.size if t is not None else None,getattr(mt,'baseColorFactor',None),getattr(mt,'alphaMode',None))
