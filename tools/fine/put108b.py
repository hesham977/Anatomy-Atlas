Rv=lambda sx:('FJ' if sx=='m' else 'H_FJ')
fq=lambda j,q:(j,q)
add('Aortic hiatus of diaphragm','FJ3131',(3,1174,-5),(0,-.2,1),0,nn=(0,-.1,1),s='',c0=-.4)
add('Nutrient foramen',"FJ3352",(0,0,0)) if 0 else None
# grooves of the extensor tendons on the back of radius and ulna, from the thumb side: compartment 2, 3, 4 and 6
for t,x,b in(('Groove for extensor carpi radialis longus tendon',-274,'FJ3349'),('Groove for extensor carpi radialis brevis tendon',-268.5,'FJ3349'),('Groove for extensor pollicis longus tendon',-262,'FJ3349'),('Groove for tendons of extensor digitorum and extensor indicis',-254,'FJ3349'),('Groove for tendon of extensor carpi ulnaris',-238.5,'FJ3391')):
    add(t,b,(x,894,0),(0,0,-1),.3,wt=(1,1,.02),c0=.25)
r,u=V('FJ3349'),V('FJ3391'); a=r[np.abs(r[:,1]-904)<3]; b=u[np.abs(u[:,1]-904)<3]; a=a[np.argmax(a[:,0])]; b=b[np.argmin(b[:,0])]; print('druj',a,b)
add('Sacciform recess of distal radioulnar joint','FJ3349',(a+b)/2,(1,0,0),np.linalg.norm(a-b)/2,nn=(1,0,.2),c0=.2)
# head and neck
add('Joint between lesser and greater horns of hyoid bone','FJ2772',(-14.5,1509,20),(-.3,.4,.8))
add('Ethmoidal fissure','FJ3199',(-3.6,1600,54.5),(0,1,0),wt=(1,.15,1),s='')
for sx,ic in(('m','FJ1682'),('f','H_FJ1682')):
    v=BB[sx].m(ic)[0]; w=[BB[sx].m(i)[0] for i in(('FJ1692','FJ1654') if sx=='m' else ('NV_a_m1_L','NV_a_a1_L'))]; d=cKDTree(w[0]).query(v)[0]+cKDTree(w[1]).query(v)[0]; put(sx,'Bifurcation of internal carotid artery',v[np.argmin(d)],ic,'r',(-.2,-.6,.8))
for sx,a,b in(('m','FJ1826','FJ1826L'),('f','Allen_superior_colliculus_L','Allen_superior_colliculus_R')):
    if b not in BB[sx].I: b=next(x['id'] for x in BB[sx].X if x['n']=='Left superior colliculus' and 'HB' not in x['id'])
    A_,B_=BB[sx].m(a)[0],BB[sx].m(b)[0]; d,j=cKDTree(B_).query(A_); k=d<np.quantile(d,.03); p=((A_[k]+B_[j[k]])/2).mean(0); print('sc',sx,p,d.min()); put(sx,'Commissure of superior colliculi',p,a,'',(0,.4,-1))
p,v,i,lo,_=jn.meet('m','Ethmoid bone','Right maxilla','L',tol=2); q,v2,i2,lo2,_=jn.meet('f','Ethmoid bone','Right maxilla','L',tol=2); print('em',p,lo,q,lo2); put('m','Ethmoidomaxillary suture',p,i,'r',v); put('f','Ethmoidomaxillary suture',q,i2,'r',v2)
add('Lateral margin of foramen magnum','FJ3309',(-16.5,1561,-42),(1,-.5,0),nn=(.6,-.8,0),s='r')
add('First tracheal ring','FJ2541',(0,1463.5,12),(0,0,1),s='',fq=('VH_F_tracheal_cartilage',(-9.5,1397,-20)))
add('Cricopharyngeal ligament','FJ2440',(0,1477,-9),(0,0,-1),1,s='')
# brain
ho='HB_lateral_orbital_gyrus_L'
add('Orbital part of inferior frontal gyrus',ho,(-60,1642,30),(-1,0,0),wt=(.05,1,1))
add('Subcentral gyrus','HB_postcentral_gyrus_L',(-60,1647,-9),(-1,0,0),wt=(.05,1,1))
add('Anterior subcentral sulcus','HB_precentral_gyrus_L',(-60,1646,1),(-1,0,0),wt=(.05,1,1))
add('Posterior subcentral sulcus','HB_postcentral_gyrus_L',(-60,1646,-17),(-1,0,0),wt=(.05,1,1))
add('Lunate sulcus (inconstant)','HB_superior_occipital_gyrus_L',(-40,1626,-88),(-1,0,-.5),wt=(.05,1,1))
# trunk
add('Node of ligamentum arteriosum','ZF_Ligamentum_arteriosum',(29,1373,-2),(0,0,1),3,s='')
for sx in 'mf':
    v=BB[sx].m(Rv(sx)+'3416')[0]; k=v[v[:,1]>v[:,1].max()-14]; p=k[np.argmax(k[:,1]*1+k[:,0]*-.2)]; put(sx,'Node of arch of azygos vein',p+[0,4,0],Rv(sx)+'3416','',(-.5,1,.3))
    v=BB[sx].m('ZL_Parasternal_nodes_R')[0]; p=v[np.argmax(v[:,1])]; put(sx,'Parasternal lymphatic trunk',p+[0,3,-1],'ZL_Parasternal_nodes_R','r',(0,.4,1))
    y0=mk(sx,'Foramen magnum',Rv(sx)+'3309')
    w='FJ3207' if sx=='m' else 'VH_F_intervertebral_disk_of_eighth_thoracic_vertebra'; dd=BB[sx].m(w)[0]; vb='FJ3174' if sx=='m' else 'VH_F_thoracic_vertebra_8'; h=dd[:,1].max()-dd[:,1].min(); q=[dd[:,0].mean(),dd[:,1].mean()+13,dd[:,2].min()+1]; p,n=snap(sx,vb,q,(0,0,-1),(1,.6,1),.5); print('T8',sx,q,p); put(sx,'Foramen for basivertebral vein',p,vb,'',(0,.8,-.6))
    c=BB[sx].m('ZA_Quadratus_lumborum_muscle_R')[0]; y=c[:,1].min()+.72*(c[:,1].max()-c[:,1].min()); s_=c[np.abs(c[:,1]-y)<6]; p,n=snap(sx,'ZA_Quadratus_lumborum_muscle_R',[s_[:,0].max()-6,y,s_[:,2].max()],(0,0,1)); put(sx,'Branch of second lumbar nerve to quadratus lumborum',p+[0,0,1],'ZA_Quadratus_lumborum_muscle_R','r',(0,0,1))
    iv=['FJ3441','FJ3659'] if sx=='m' else ['VH_F_inferior_vena_cava_a','VH_F_inferior_vena_cava_b']; 
    for i in iv: z=BB[sx].m(i)[0]; print('ivc',sx,i,z.min(0).round(),z.max(0).round())
    lv=[x for x in BB[sx].X if re.search('caudate lobe|liver',x['n'],re.I)][:12]; 
    for x in lv: z=BB[sx].m(x)[0]; print('  liv',x['id'],x['n'],z.min(0).round(),z.max(0).round())
add('Attachment of intercornual ligament','FJ3393',(-3.5,896,-90),(0,0,-1),1,wt=(1,1,.05),nn=(0,0,-1),fq=('VH_F_sacrum',(-16,843.5,-60)),s='r')
# limbs
rf='FJ1433'; v=V(rf); vf=VF('VH_F_rectus_femoris_R'); Y=lambda v:v[:,1].min()+.78*(v[:,1].max()-v[:,1].min()); X=lambda v:v[np.abs(v[:,1]-Y(v))<8].mean(0)
add('Anterior aponeurosis of rectus femoris',rf,X(v)+[0,0,12],(0,0,1),fq=('VH_F_rectus_femoris_R',X(vf)+[0,0,12]))
v=V('ZF_Brachial_fascia_R'); vf=VF('ZF_Brachial_fascia_R'); add('Superficial fascia of arm','ZF_Brachial_fascia_R',v.mean(0)+[-50,0,20],(-1,0,.4),2,fq=('ZF_Brachial_fascia_R',vf.mean(0)+[-50,0,20]))
v=V('FJ1587'); add('Superficial fascia of neck','FJ1587',v.mean(0)+[-20,-10,20],(-.6,0,.8),1.5)
v=V('FJ3359'); add('Lateral intermuscular septum of foot','FJ3359',v.mean(0)+[7,-7,0],(.5,-1,0),5)
c,a,v,t,h=shaft('FJ3356',.5); dors=mk('m','Dorsal tubercle of base of middle phalanx (central slip)','FJ3292')-V('FJ3292').mean(0); pal=-uln(c,a,c+dors); print('palm',pal); add('Midpalmar space','FJ3356',c+a*h+pal*7,pal,7)
c,a,v,t,h=shaft('FJ3193',.35 if V('FJ3193')[:,1].min()<V('FJ3322').mean(0)[1] else .65); dors=mk('m','Dorsal tubercle of base of middle phalanx (central slip)','FJ3303')-V('FJ3303').mean(0); pal=-uln(c,a,c+dors); add('Subcutaneous tissue of fingertip pulp','FJ3193',c+a*h+pal*5,pal,5)
for sx in 'mf':
    v=BB[sx].m('ZN_Median_nerve_R')[0]; fr=BB[sx].m('ZF_Flexor_retinaculum_of_wrist_R')[0]; y=fr[:,1].min()+2; k=v[np.abs(v[:,1]-y)<6]; k=k if len(k) else v[v[:,1]<v[:,1].min()+3]; p=k.mean(0); print('med',sx,p,len(k)); put(sx,'Recurrent branch of median nerve',p+[-6,-4,3],'ZN_Median_nerve_R','r',(-.3,0,1))
for sx,i,y in(('m','FJ3659',1167),('f','VH_F_inferior_vena_cava_b',1098)):
    z=BB[sx].m(i)[0]; k=z[np.abs(z[:,1]-y)<4]; p,n=snap(sx,i,[k[:,0].mean(),y,k[:,2].max()],(0,0,1)); put(sx,'Peritoneal reflection onto inferior vena cava',p,i,'',(0,0,1))
# spaces, septa and soft layers belong to the soft part beside them, not to the bone
for t,h in(('Midpalmar space',('FJ1510','H_FJ1510')),('Subcutaneous tissue of fingertip pulp',('ZF_Palmar_aponeurosis_R',)*2),('Lateral intermuscular septum of foot',('ZF_Plantar_aponeurosis_R',)*2),('Sacciform recess of distal radioulnar joint',('ZJ_Palmar_radio_ulnar_ligament_R',)*2)):
    for sx,b in zip('mf',h):
        for x in J[sx]:
            if x['t']==t: x['b']=b; x['j']=1; x['s']='r'
