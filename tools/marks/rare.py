from rep import *
add('Sphenoid bone','Site of middle clinoid process (inconstant)','T',270,263)
P=[p for t,p in old('Frontal bone') if 'rochlear' in t]; print([t for t,p in old('Frontal bone')])
if P: c,u,d=snap('Frontal bone',P[0]+np.array([.8,-1.5,1.5])); NEW.setdefault('Frontal bone',{})['Site of trochlear spine (inconstant)']=(c,u); print(P[0],c,d)
pickle.dump(NEW,open('/home/claude/lm/rare.pkl','wb'))
S=[(t,p) for t,p in old('Sphenoid bone') if re.search('clinoid|sell|hypoph|optic|carotid',t,re.I)]+[('MID',NEW['Sphenoid bone']['Site of middle clinoid process (inconstant)'][0])]
sheet('/tmp/r1.jpg',[('^Sphenoid bone$','T',None,S),('^Frontal bone$','B',None,[('spine',NEW['Frontal bone']['Site of trochlear spine (inconstant)'][0]),('fovea',P[0])])],2)
