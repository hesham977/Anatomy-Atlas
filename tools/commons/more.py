"""Photographs of specimens and bones by other authors on Wikimedia Commons -> data-gal (ids o01...). cand.json: file title and licence data read from Commons; raw/<k>.jpg: 960 px copies."""
import json,cv2,os,re,sys
D=sys.argv[1]; c=json.load(open(D+'/cand.json')); U,L='Upper Extremity','Lower Extremity'
F=['Head of femur','Neck of femur','Greater trochanter','Lesser trochanter']; K=['Medial condyle of femur','Lateral condyle of femur','Intercondylar fossa']
R=[ # k, regions, topics, heading, title, names seen in the picture, remark
(203,['Head','Neck'],['bone'],'Skeleton','Skull, cervical vertebrae and shoulder girdle',['Skull','Cervical vertebrae','Clavicle'],''),
(424,['Head'],['bone'],'Skull','Skull, front and left side',['Frontal bone','Orbit','Zygomatic bone','Maxilla','Mandible'],'Preparation showing the roots of the teeth.'),
(510,['Head'],['bone'],'Skull','Skull with a persistent metopic (frontal) suture',['Frontal bone','Metopic suture','Orbit','Nasal aperture','Mandible'],'The two halves of the frontal bone usually join in early childhood.'),
(877,['Head'],['bone'],'Skull','Metopic (frontal) suture of an adult skull',['Metopic suture','Frontal bone','Orbit','Nasal aperture'],''),
(821,['Head'],['bone'],'Skull','Skull seen from the front and below',['Frontal bone','Orbit','Nasal aperture','Maxilla','Mandible'],''),
(935,['Head'],['bone'],'Skull','Skull, front and left side',['Frontal bone','Orbit','Zygomatic arch','Temporal bone','Mandible'],''),
(901,['Head'],['bone'],'Skull','Base of two skulls from below',['Hard palate','Foramen magnum','Occipital condyles','Zygomatic arch'],''),
(1197,['Head'],['bone'],'Skull','Base of the skull from inside: cranial fossae',['Anterior cranial fossa','Middle cranial fossa','Posterior cranial fossa','Foramen magnum','Cribriform plate','Sella turcica'],''),
(1204,['Head'],['bone'],'Skull','Skull taken apart (Beauchêne method), left side',['Frontal bone','Parietal bone','Temporal bone','Occipital bone','Zygomatic bone','Maxilla','Mandible'],'Muséum de Toulouse.'),
(1205,['Head'],['bone'],'Skull','Skull taken apart (Beauchêne method), front and left side',['Frontal bone','Parietal bone','Zygomatic bone','Maxilla','Mandible'],'Otis Historical Archives.'),
(799,['Head'],['bone'],'Skull','Mandible with old dental crowns',['Body of mandible','Mental foramen','Ramus of mandible','Coronoid process','Condylar process'],''),
(258,['Head'],['brain'],'Brain','Cerebral hemispheres from above',['Longitudinal cerebral fissure','Cerebral hemispheres'],''),
(275,['Head'],['brain'],'Brain','Brain from the side',['Cerebral hemisphere','Cerebellum','Brain stem'],''),
(540,['Head'],['brain','vessel'],'Brain','Base of the brain',['Frontal lobe','Temporal lobe','Pons','Basilar artery','Cerebellum','Medulla oblongata'],'Fixed in formalin.'),
(576,['Head'],['brain'],'Brain','Brain in place covered by the arachnoid',['Dura mater','Arachnoid mater','Cerebral hemisphere'],''),
(577,['Head'],['brain'],'Brain','Coronal section of the brain through the brain stem',['Corpus callosum','Lateral ventricle','Third ventricle','Thalamus','Internal capsule','Insula','Hippocampus','Pons'],'The small picture shows the level of the cut.'),
(578,['Head'],['brain'],'Brain','Lateral ventricle opened from the medial side',['Head of caudate nucleus (1)','Body of caudate nucleus (2)','Anterior horn of lateral ventricle (3)','Body of lateral ventricle (4)','Thalamus (5)','Interthalamic adhesion (6)','Hypothalamus and third ventricle (7)','Pulvinar (8)','Taenia choroidea (9)','Lamina affixa (10)','Stria terminalis (11)'],'The numbers in brackets are printed in the picture.'),
(1232,['Head'],['brain'],'Brain','Brain stem seen from the side after part of the temporal lobe is removed',['Midbrain (1)','Pons (2)','Medulla oblongata (3)','Cerebellum (4)','Cerebrum (5)'],'The numbers in brackets are printed in the picture.'),
(580,['Head'],['brain'],'Brain','Median section of the brain',['Corpus callosum','Thalamus','Midbrain','Pons','Medulla oblongata','Cerebellum'],''),
(1229,['Head'],['brain'],'Brain','Median section of the brain, medial surface',['Corpus callosum','Septum pellucidum','Fornix','Thalamus','Pons','Medulla oblongata','Cerebellum','Calcarine sulcus'],''),
(579,['Head'],['brain'],'Brain','Brain in a museum jar, from above',['Cerebral hemispheres','Longitudinal cerebral fissure'],''),
(584,['Head'],['brain'],'Brain','Base of the brain in a museum jar',['Frontal lobe','Temporal lobe','Brain stem','Cerebellum'],''),
(553,['Head'],['brain'],'Head','Coronal section of the whole head',['Cerebral hemispheres','Falx cerebri','Tentorium cerebelli','Cerebellum'],'Prepared by William Macewen about 1900, Hunterian Museum.'),
(28,['Head','Back'],['brain','nerve'],'Brain and spinal cord','Brain and spinal cord taken out in one piece',['Brain','Spinal cord','Spinal nerve roots'],'National Museum of Health and Medicine.'),
(1078,['Back'],['nerve','vessel'],'Spinal cord','Spinal cord in the opened dura, from the front',['Dura mater','Spinal cord','Anterior spinal artery','Spinal nerve roots'],''),
(1082,['Back'],['nerve','bone'],'Spinal cord','Spinal cord in the opened vertebral canal',['Spinal cord','Spinal nerve roots','Cauda equina','Sacrum'],'Anatomical Museum, Basel.'),
(632,['Back','Neck'],['bone'],'Vertebra','Atlas (C1) from above',['Superior articular surface','Foramen transversarium','Anterior arch','Posterior arch','Lateral mass'],''),
(631,['Back','Neck'],['bone'],'Vertebra','Atlas (C1) from below',['Inferior articular surface','Foramen transversarium','Anterior arch','Posterior arch'],''),
(302,['Back','Neck'],['bone'],'Vertebra','Axis (C2) from the front',['Dens axis','Superior articular surface of axis','Vertebral body'],''),
(303,['Back','Neck'],['bone'],'Vertebra','Axis (C2) from above',['Dens axis','Superior articular surface of axis','Vertebral foramen','Spinous process'],''),
(311,['Back','Neck'],['bone'],'Vertebra','Lower cervical vertebra',['Vertebral body','Foramen transversarium','Vertebral foramen','Lamina','Spinous process'],''),
(628,['Back','Thorax'],['bone'],'Vertebra','Thoracic vertebra',['Vertebral body','Pedicle','Transverse process','Vertebral foramen','Spinous process'],''),
(293,['Back'],['bone'],'Vertebra','Lumbar vertebra with bony outgrowths (osteophytes)',['Vertebral body','Transverse process','Superior articular process','Spinous process'],'The rough edge of the body is a change of age, not the normal shape.'),
(18,['Thorax'],['vessel'],'Lungs','Cast of the bronchi and vessels of both lungs',['Right lung','Left lung','Trachea'],'Deutsches Museum, Munich.'),
(119,['Thorax'],['bone'],'Skeleton','Skeleton from the side',['Skull','Vertebral column','Ribs'],''),
(127,['Thorax'],['bone'],'Skeleton','Skeleton from the front',['Skull','Clavicle','Sternum','Ribs','Humerus','Hip bone'],'Museum of Osteology, Oklahoma City.'),
(192,['Thorax'],['bone'],'Skeleton','Bones of the whole skeleton laid out one by one',['Skull','Scapula','Ribs','Vertebrae','Sternum','Hip bone','Femur'],'Buffalo Museum of Science.'),
(1087,['Abdomen'],[],'Stomach','Stomach opened, with the folds of its mucosa',['Esophagus','Gastric folds','Pylorus'],''),
(483,['Abdomen'],[],'Kidneys','Both kidneys with the ureters',['Kidney','Ureter','Renal vessels'],''),
(638,['Pelvis','Back'],['bone'],'Pelvis','Section of the sacrum, coccyx and one hip bone',['Sacrum','Coccyx','Sacro-iliac joint','Ilium','Pubis','Ischium'],'Anatomical Museum, Basel.'),
(2,['Pelvis'],['bone'],'Pelvis','Bony pelvis from the front',['Sacrum','Anterior sacral foramina','Iliac fossa','Obturator foramen','Pubic symphysis'],''),
(6,['Pelvis'],['bone'],'Pelvis','Pubic bones and sacrum, close view',['Symphysial surface','Superior pubic ramus','Obturator foramen','Sacrum'],''),
(7,['Pelvis'],['bone'],'Pelvis','Sacrum and hip bones from behind',['Posterior sacral foramina','Median sacral crest','Sacral hiatus','Ischial tuberosity'],''),
(1129,['Pelvis'],[],'Uterus','Sagittal section of a uterus some time after birth',['Uterus','Cavity of uterus','Vagina'],'Hunterian Museum, London.'),
(1224,['Pelvis'],[],'Uterus','Section of a uterus at the seventh month of pregnancy',['Wall of uterus','Placenta','Fetal membranes'],'Hunterian Museum, London.'),
(1223,['Pelvis'],[],'Uterus','Section of the cervix late in pregnancy',['Cervix of uterus','Cervical canal'],'Hunterian Museum, London.'),
(1111,['Pelvis'],['vessel'],'Placenta','Placenta with membranes and velamentous insertion of the cord',['Placenta','Umbilical cord','Fetal membranes'],'In this variation the vessels run through the membranes before they reach the placenta.'),
(1123,['Pelvis'],['vessel'],'Placenta','Vessels of the placenta: plastinated cast',['Umbilical arteries','Umbilical vein','Chorionic vessels'],''),
(644,[L],['bone'],'Femur','Femur, front',['Head of femur','Greater trochanter','Body of femur'],''),
(640,[L],['bone'],'Femur','Femur, back',['Head of femur','Lesser trochanter','Linea aspera','Condyles of femur'],''),
(642,[L],['bone'],'Femur','Femur, medial side',['Head of femur','Fovea of head of femur','Medial condyle of femur'],''),
(652,[L],['bone'],'Femur','Upper end of the femur, front',['Head of femur','Neck of femur','Greater trochanter'],''),
(645,[L],['bone'],'Femur','Upper end of the femur, back',F+['Intertrochanteric crest'],''),
(648,[L],['bone'],'Femur','Upper end of the femur, back and medial side',F+['Trochanteric fossa','Fovea of head of femur'],''),
(647,[L],['bone'],'Femur','Head of the femur and its fovea',['Head of femur','Fovea of head of femur','Lesser trochanter'],''),
(661,[L],['bone'],'Femur','Lower end of the femur against the light',['Condyles of femur','Intercondylar fossa'],''),
(655,[L],['bone'],'Femur','Lower end of the femur, back',['Condyles of femur','Intercondylar fossa','Popliteal surface'],''),
(662,[L],['bone'],'Femur','Condyles of the femur, back',['Condyles of femur','Intercondylar fossa'],''),
(659,[L],['bone'],'Femur','Condyles of the femur, oblique view',['Condyles of femur','Intercondylar fossa'],''),
(657,[L],['bone'],'Femur','Lower end of the femur, front and side',['Epicondyle','Patellar surface'],''),
(660,[L],['bone'],'Femur','Lower end of the femur from below',['Condyles of femur','Intercondylar fossa','Patellar surface'],''),
(1207,[L,'Pelvis'],['bone'],'Hip bone','Spongy bone of the hip bone, close view',['Trabeculae'],''),
(395,[L],['bone'],'Skeleton','Bones of the right leg and foot',['Tibia','Fibula','Tarsal bones','Metatarsal bones','Phalanges'],'Cambridge University Museum of Zoology.'),
]
if __name__=='__main__':
    SKIP={661}; G=[x for x in json.load(open('data-gal/index.json')) if not x.get('a')]; S=[]
    LU={'CC BY-SA 4.0':'by-sa/4.0','CC BY-SA 3.0':'by-sa/3.0','CC BY 2.0':'by/2.0','CC BY 2.5':'by/2.5','CC BY 4.0':'by/4.0'}; n=0
    for k,r,s,t,u,l,d in R:
        if k in SKIP: continue
        n+=1; o=c[k][1]; a=re.sub(r'\s+',' ',o['art']).strip() or o['user']; lic=o['lic']
        if 'John A Beal' in a: a='John A. Beal, PhD, LSU Health Sciences Center Shreveport'
        if 'Grey Geezer' in a: a='Grey Geezer, edited by MagentaGreen'
        a={'patrick siemer from san franci':'Patrick Siemer'}.get(a[:30],a); a='Otis Historical Archives, National Museum of Health and Medicine' if a.startswith('Otis') else a
        lu=f'https://creativecommons.org/licenses/{LU[lic]}/' if lic in LU else 'https://creativecommons.org/publicdomain/zero/1.0/' if lic=='CC0' else ''
        b=f'o{n:02d}'; cv2.imwrite(f'data-gal/img/{b}.webp',cv2.imread(f'{D}/raw/{k}.jpg'),[cv2.IMWRITE_WEBP_QUALITY,80])
        G.append(dict(b=b,w=c[k][0][5:],a=a,lic='CC0 1.0' if lic=='CC0' else lic,lu=lu,r=r,s=s,n=[],k=0,g=[],t=t,u=u,d=d,l=l)); S.append(dict(b=b,file=c[k][0][5:],author=a,licence=lic,licence_url=lu))
    json.dump(G,open('data-gal/index.json','w'),ensure_ascii=False,separators=(',',':')); json.dump(S,open('tools/commons/sources_more.json','w'),ensure_ascii=False,indent=0); print(n,len(G))
    for x in S: print(x['b'],x['author'],'|',x['licence'])
