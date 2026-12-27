import sys;sys.path.insert(0,'/home/claude/lm')
import lm,pickle; from fem import *
FV=pickle.load(open('/home/claude/att/fem.pkl','rb'))
for n,ids_ in MAP.items():
    V=[];F_=[];o=0
    for i in ids_: v,f=rf(fi[i]); V.append(v);F_.append(f+o);o+=len(v)
    V=np.vstack(V);F_=np.vstack(F_); lm._c['f:'+n]=(V,F_,np.array(trimesh.Trimesh(V,F_,process=False).vertex_normals),None)
g=lambda n,s:('f:'+n,s,None,[(t,p) for t,p,_ in FV.get(n,[])])
if __name__=='__main__': sheet('/tmp/w1.jpg',[g('Axis','L'),g('Fourth cervical vertebra','L'),g('Seventh cervical vertebra (vertebra prominens)','L'),g('Eighth thoracic vertebra','L'),g('Eighth thoracic vertebra','B'),g('Third lumbar vertebra','B'),g('Twelfth thoracic vertebra','L'),g('First thoracic vertebra','L'),g('Body of sternum','L'),g('Right hip bone','L'),g('Right hip bone','M'),g('Right patella','B'),g('Right femur','F'),g('Sacrum and coccyx','F'),g('Cricoid cartilage','B'),g('Right tibia','T')],4)
