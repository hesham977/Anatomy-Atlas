import bpy,numpy as np,pickle,re
bpy.ops.wm.open_mainfile(filepath='/home/claude/za/z/Z-Anatomy/Startup.blend'); c=[k for k in bpy.data.collections if k.name.startswith('1: Skeletal')][0]; out={}
for o in [q for q in c.objects if q.type=='MESH' and len(q.data.polygons)>50]:
    me=o.data; M=np.array(o.matrix_world); v=np.array([p.co[:] for p in me.vertices])@M[:3,:3].T+M[:3,3]; me.calc_loop_triangles(); f=np.array([t.vertices[:] for t in me.loop_triangles]).reshape(-1,3); out[o.name]=(v,f)
pickle.dump(out,open('/home/claude/att/zb.pkl','wb')); print(len(out))
