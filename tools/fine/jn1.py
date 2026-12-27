from jn import *
R='Right '; J=[] # name, host, other, direction
a=lambda n,h,o,d,**k:J.append((n,h,o,d,k))
a('Glenohumeral (shoulder) joint',R+'scapula',R+'humerus','F'); a('Acromioclavicular joint',R+'scapula',R+'clavicle','T'); a('Sternoclavicular joint',R+'clavicle','Manubrium of sternum','F')
a('Humero-ulnar joint',R+'humerus',R+'ulna','F',tol=2.5,box=lambda p:p[:,1]<np.min(p[:,1])+15); a('Humeroradial joint',R+'humerus',R+'radius','F')
for w,y in(('Proximal',1),('Distal',0)): a(w+' radio-ulnar joint',R+'radius',R+'ulna','F' if y else 'B',box=(lambda y:lambda p:(p[:,1]>np.median(p[:,1])) if y else (p[:,1]<np.median(p[:,1])))(y))
a('Radiocarpal (wrist) joint',R+'radius',R+'scaphoid','B'); a('Midcarpal joint',R+'capitate',R+'lunate','B'); a('Pisotriquetral joint (joint of pisiform)',R+'triquetral',R+'pisiform','M')
F5=['thumb','index finger','middle finger','ring finger','little finger']; car=['trapezium','trapezoid','capitate','hamate','hamate']
for i,f in enumerate(F5):
    mc=f'Right {O[i+1].lower()} metacarpal bone'; pp=f'Proximal phalanx of right {f}'; mp=f'Middle phalanx of right {f}'; dp=f'Distal phalanx of right {f}'
    a('Carpometacarpal joint of thumb' if i==0 else f'{O[i+1]} carpometacarpal joint',mc,R+car[i],'B' if i else 'L'); a(f'Metacarpophalangeal joint of {f}',mc,pp,'B')
    if i==0: a('Interphalangeal joint of thumb',pp,dp,'B')
    else: a(f'Proximal interphalangeal joint of {f}',pp,mp,'B'); a(f'Distal interphalangeal joint of {f}',mp,dp,'B')
    if 1<=i<=3: a(f'Intermetacarpal joint between bones {["II and III","III and IV","IV and V"][i-1]}',mc,f'Right {O[i+2].lower()} metacarpal bone','B')
a('Sacro-iliac joint',R+'hip bone','Sacrum and coccyx','FT'); a('Hip joint',R+'hip bone',R+'femur','F'); a('Patellofemoral joint',R+'femur',R+'patella','L')
for w,s in(('Medial',1),('Lateral',-1)): a(w+' tibiofemoral joint',R+'femur',R+'tibia','F',tol=6,box=(lambda s:lambda p:(p[:,1]<np.min(p[:,1])+45)&((p[:,0]-np.median(p[p[:,1]<np.min(p[:,1])+45,0]))*s>9))(s))
a('Superior tibiofibular joint',R+'fibula',R+'tibia','F',box=lambda p:p[:,1]>np.median(p[:,1])); a('Inferior tibiofibular joint (tibiofibular syndesmosis)',R+'tibia',R+'fibula','F',box=lambda p:p[:,1]<np.median(p[:,1]))
a('Talocrural (ankle) joint',R+'tibia',R+'talus','F',tol=2.5,box=lambda p:p[:,1]>np.min(p[:,1])+13); a('Subtalar (talocalcaneal) joint',R+'calcaneus',R+'talus','L',tol=2.5); a('Talonavicular joint (part of talocalcaneonavicular joint)',R+'talus','Navicular bone of right foot','T')
a('Calcaneocuboid joint',R+'calcaneus',R+'cuboid bone','LT'); a('Cuneonavicular joint','Navicular bone of right foot',R+'intermediate cuneiform bone','T'); a('Medial intercuneiform joint',R+'medial cuneiform bone',R+'intermediate cuneiform bone','T'); a('Lateral intercuneiform joint',R+'intermediate cuneiform bone',R+'lateral cuneiform bone','T'); a('Cuneocuboid joint',R+'lateral cuneiform bone',R+'cuboid bone','T')
T5=['big toe','second toe','third toe','fourth toe','little toe']; tar=['medial cuneiform bone','intermediate cuneiform bone','lateral cuneiform bone','cuboid bone','cuboid bone']
for i,f in enumerate(T5):
    mt=f'Right {O[i+1].lower()} metatarsal bone'; pp=f'Proximal phalanx of right {f}'; mp=f'Middle phalanx of right {f}'; dp=f'Distal phalanx of right {f}'
    a(f'{O[i+1]} tarsometatarsal joint',mt,R+tar[i],'T'); a(f'Metatarsophalangeal joint of {f}',mt,pp,'T')
    if i==0: a('Interphalangeal joint of big toe',pp,dp,'T')
    else: a(f'Proximal interphalangeal joint of {f}',pp,mp,'T'); a(f'Distal interphalangeal joint of {f}',mp,dp,'T')
a('Temporomandibular joint',R+'temporal bone','Mandible','L',box=None); a('Atlanto-occipital joint','Atlas','Occipital bone','B',box=lambda p:p[:,0]<-4); a('Median atlanto-axial joint','Atlas','Axis','B',box=lambda p:abs(p[:,0]-np.median(p[:,0]))<4); a('Lateral atlanto-axial joint','Atlas','Axis','F',box=lambda p:p[:,0]<np.median(p[:,0])-8)
a('Manubriosternal joint','Manubrium of sternum','Body of sternum','F')
for i in range(1,13): a(f'Joint of head of {O[i].lower()} rib (costovertebral)',f'Right {O[i].lower()} rib',T(i),'F',box=lambda p:p[:,0]>np.quantile(p[:,0],.88)) 
for i in range(1,11): a(f'{O[i]} costotransverse joint',f'Right {O[i].lower()} rib',T(i),'B')
0 and a('First sternocostal joint',R+'first costal cartilage','Manubrium of sternum','F')
for i in (): a(f'{O[i]} sternocostal joint',f'Right {O[i].lower()} costal cartilage','Body of sternum','F')
a('Lumbosacral joint (zygapophysial joint L5–S1)',Lm(5),'Sacrum and coccyx','B',box=lambda p:(p[:,2]<np.median(p[:,2])-0)&(p[:,0]<np.median(p[:,0])-6))
# sutures
Z=lambda n,h,o,d,**k:a(n,h,o,d,**k)
Z('Coronal suture','Frontal bone',R+'parietal bone','LT'); Z('Sagittal suture',R+'parietal bone','Left parietal bone','T'); Z('Lambdoid suture',R+'parietal bone','Occipital bone','LB'); Z('Squamous suture',R+'temporal bone',R+'parietal bone','L')
Z('Occipitomastoid suture',R+'temporal bone','Occipital bone','LB'); Z('Parietomastoid suture',R+'temporal bone',R+'parietal bone','B'); Z('Sphenofrontal suture','Sphenoid bone','Frontal bone','L',box=lambda p:p[:,0]<0); Z('Sphenoparietal suture (pterion)','Sphenoid bone',R+'parietal bone','L'); Z('Sphenosquamous suture','Sphenoid bone',R+'temporal bone','L')
Z('Sphenozygomatic suture','Sphenoid bone',R+'zygomatic bone','L'); Z('Frontozygomatic suture',R+'zygomatic bone','Frontal bone','L'); Z('Temporozygomatic suture',R+'zygomatic bone',R+'temporal bone','L'); Z('Zygomaticomaxillary suture',R+'zygomatic bone',R+'maxilla','F')
Z('Frontomaxillary suture',R+'maxilla','Frontal bone','F'); Z('Frontonasal suture',R+'nasal bone','Frontal bone','F'); Z('Internasal suture',R+'nasal bone','Left nasal bone','F'); Z('Nasomaxillary suture',R+'nasal bone',R+'maxilla','FL'); Z('Intermaxillary suture',R+'maxilla','Left maxilla','F'); Z('Median palatine suture',R+'palatine bone','Left palatine bone','U'); Z('Transverse palatine suture',R+'palatine bone',R+'maxilla','U'); Z('Lacrimomaxillary suture',R+'lacrimal bone',R+'maxilla','LF'); Z('Frontolacrimal suture',R+'lacrimal bone','Frontal bone','L'); Z('Frontoethmoidal suture','Ethmoid bone','Frontal bone','L',box=lambda p:p[:,0]<-6); Z('Ethmoidolacrimal suture','Ethmoid bone',R+'lacrimal bone','L')
Z('Spheno-occipital synchondrosis (fused in the adult)','Sphenoid bone','Occipital bone','T',box=lambda p:abs(p[:,0])<5); Z('Petro-occipital fissure',R+'temporal bone','Occipital bone','U',tol=4,box=lambda p:abs(p[:,0])<24); Z('Sphenovomerine suture','Vomer','Sphenoid bone','B')
if __name__=='__main__':
    out={}
    for sx in 'mf':
        for n,h,o,d,k in J:
            try: p,v,i,lo,mid=meet(sx,h,o,d,**k)
            except Exception as e: print(sx,n,'ERR',repr(e)[:90]); continue
            out[sx,n]=(p,v,i,lo,h,mid[::max(1,len(mid)//300)]); 
            if lo>3: print(sx,n,'gap %.1f'%lo)
    pickle.dump(out,open('jn1.pkl','wb')); print(len(J),len(out))
