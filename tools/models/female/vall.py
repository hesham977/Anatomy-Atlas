from gpk import *
f='female_reproductive_organs-x_section (1).glb';g='female_reproductive_organs-_whole.glb'
al=lambda m:np.ones(len(m.faces),bool)
MX,MW=raw(f),raw(g);P=[]
for n,m in load(f): P.append((('sec' if n.endswith('4') else 'ova'),m.visual.material.name)+sub(m,al(m)))
for n,m in load(g):
    if n.endswith('4'): P.append(('who',m.visual.material.name)+sub(m,al(m)))
T={**tex(MX,'vs-',{'ova':'Ovary2','sec':'Uterus_XSection'}),**tex(MW,'vs-',{'who':'Uterus_Whole'})}
V=[(0,5),(180,5),(-90,5),(90,5),(40,10),(-40,10),(0,60)]
print(model(f,P,T,V,[['sec','ova'],['who']],'vsec'))
f='female_reproductive_and_urinary_systems.glb';M=raw(f);P=[]
R={3:'ute',35:'urt',34:'kid',33:'adr',32:'adr',31:'ova',30:'lig',29:'tub',28:'tub',20:'sac',21:'sac',19:'hip',18:'hip',17:'coc',16:'bla'};R.update({i:'ver' for i in range(4,16)});R.update({i:'dis' for i in range(23,28)})
for n,m in load(f):
    i=R.get(int(n.split('_')[1]))
    if not i: continue
    s=al(m)
    if n=='Object_25': y=m.triangles_center[:,1]<37;P.append(('sym',m.visual.material.name)+sub(m,y));s=~y
    P.append((i,m.visual.material.name)+sub(m,s))
T=tex(M,'fu-',{'ver':'BONE_NEW_larger_2','bla':'Bladder','coc':'Bone__Female_Coccyx','hip':'Bone__Female_Pelvis','sac':'Bone__Female_Sacrum','dis':'Cartilage','tub':'Fallopian_Tube_Whole','lig':'Ovarian_Ligament','ova':'Ovary2','ute':'Uterus_Whole','adr':'adrenal_gland_NEW_2','kid':'kidney_new','urt':'ureter'},sb=768)
B=['hip','sym','sac','coc','ver','dis'];print(model(f,P,T,V,[B,[a for a in dict.fromkeys(p[0] for p in P) if a not in B]],'furin'))
