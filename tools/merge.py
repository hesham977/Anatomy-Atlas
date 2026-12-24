# The same photograph appears twice at the source (in two regions). One entry is kept, shown in both regions.
# keep: (drop, numbers whose label comes from the kept entry, own wording, title field 'u' A/B/text, caption 'd' A/B/text, picture source, drawing source)
import re
S=lambda s:{int(i) for i in s.split()} 
M={}
def m(a,b,A='',C={},u='A',d='A',p=0,k=0): M[a]=(b,S(A),C,u,d,p,k)
m('2-7','58A-4','1 17 22',k=1); m('3-2','58A-5','3 9 12 15 16 17 27 30'); m('3-3','58A-6','6 7 20'); m('5-2','58A-7','1',k=1)
m('32-3','217-2',C={20:'Dural filum terminale'},d='B'); m('32-4','217-3','17',u='B',d='B'); m('32-5','217-4',u='B',d='B')
m('32-6','217-5',d='+ The small nodules located along the spinal roots of the accessory nerves (19) were identified microscopically as fibromata.')
m('32-7','217-6','5'); m('33-3','218-6',u='B',d='B'); m('33-5','219-5','20',d='B'); m('33-6','219-6','16'); m('33-7','219-7','9 16')
m('35-3','210-1','18',u='Radiograph of head and neck; head in left lateral view, cervical vertebrae oblique',d='B',p=1)
m('41-2','206-3'); m('48-1','206-1','12',{3:'Annular epiphysis (epiphyseal ring)',11:'Groove for cervical nerve VI'}); m('48-2','206-2','9'); m('48-3','206-4'); m('48-4','206-5')
m('48-5','206-6','9',{2:'Vertebral arch of axis'},u='B'); m('48-6','206-7','8',{7:'Vertebral arch of axis'},u='B'); m('48-7','207-1','10',{11:'Annular epiphysis (epiphyseal ring)'})
m('76-6','127-1','14',{15:'Parasternal (internal thoracic) lymph nodes',16:'Left vagus nerve (X)',20:'Cervicothoracic (stellate) ganglion'},u='Superior mediastinum and right side of neck: lymphatic ducts, thymus, brachiocephalic trunk and veins, anterior view',d='B',k=1)
m('76-7','127-2','2 5 9 10',{8:'Upper pointer: Transverse cervical artery • Lower pointer: Suprascapular artery'},u='Superior mediastinum: right phrenic nerve, brachiocephalic trunk and branches, anterior view',d='The brachiocephalic veins have been cut off close to the superior vena cava. The right internal jugular vein, the right subclavian vein and the first part of the right axillary vein have been removed.',k=1)
m('78-2','220-1',C={30:'Cervicothoracic (stellate) ganglion'}); m('78-3','220-2',u='Prevertebral muscles: longus colli muscle and anterior arch of atlas, left anterolateral view',d='B',k=1)
m('78-4','220-3',C={7:'Areas of insertion of longus colli muscle on bodies of vertebrae C. III - V',8:'Upper pointer: Position of intervertebral disc uniting vertebrae C. IV - V • Lower pointer: Body of vertebra C. V',23:'Gray ramus communicans'},d='B')
m('78-6','216-1','5 8 12 16',u='B',d='On the left side of the neck the superficial or investing layer of cervical fascia has been preserved together with the nerves, blood vessels and lymph nodes that lie external to it. On the right the trapezius and sternocleidomastoid muscles have been exposed by removing this fascia.')
m('79-1','216-2',d='B'); m('79-2','216-3','4 22',u='B'); m('79-3','216-4',u='B',d='B'); m('79-5','216-5',C={15:'Muscular branch of suboccipital nerve (posterior branch of cervical nerve I)'})
m('79-6','216-6',C={20:'Suboccipital nerve (posterior branch of cervical nerve I, emerging through suboccipital triangle)'},u='Suboccipital muscles and their nerve supply; suboccipital triangle, left posterolateral view')
m('79-7','216-7'); m('80-1','217-1',u='B',d='B'); m('80-3','217-7',d='B'); m('80-4','218-1','21',u='B',d='B')
m('80-5','218-2',C={22:'Capsule of lateral atlantoaxial joint'},u='Atlantooccipital and lateral atlantoaxial joints opened; relations of internal jugular vein and hypoglossal, accessory and vagus nerves',d='B')
m('80-6','218-3',u='B',d='B'); m('80-7','218-4','16',{27:'Anulus fibrosus of intervertebral disc C. IV - V'},u='B',d='B'); m('81-1','218-5',d='B')
m('89-3','115-2','7',{15:'Lateral cutaneous branch of intercostal nerve (VI or VII)'},d='The left pectoralis major (9) has been reflected. Its clavicular (2), sternocostal (3) and abdominal (4) origins have been preserved. A narrow band of the pectoral fascia (8) which invested the deep surface of the muscle has been retained. The pectoralis minor (10) is covered by a layer of the clavipectoral fascia.',p=1)
m('92-6','212-1','6 11 17',u='B',d='The skin has been removed from the entire back. On the left half of the body the cutaneous nerves and vessels have been dissected and the deep fascia has been preserved. On the right the external layer of muscles related to the shoulder girdle has been exposed.')
m('93-1','212-4','5 9',{6:'Branch of transverse cervical artery to trapezius (divided in reflecting trapezius)'},u='Nerve and blood supply to left trapezius muscle; fascia of rhomboid muscles',d='B'); m('93-4','212-5','2 5',u='B',d='B')
m('113-1','207-2'); m('113-2','207-3','3 9'); m('113-3','207-6','5 9 10'); m('113-4','207-7','5 11 12'); m('113-5','208-1','2 3'); m('113-6','208-2','2 4')
m('126A-5','220-4'); m('126A-6','220-5'); m('126A-7','220-6','5',d='B'); m('129-5','220-7'); m('130-7','212-2','2')
m('131-1','212-6','12',u='B',d='B'); m('131-2','212-7','10',u='B',d='B'); m('131-3','213-1','7 8',u='B',d='B'); m('131-5','213-2','11 17',u='B',d='B'); m('131-6','214-4','7 14 16',u='B',d='B')
m('131-7','219-3','24',{20:'Vertebromediastinal suspensory ligament (ligamentous band extending from vertebrae to thoracic aorta)'},d='B')
m('132-1','218-7','11 14'); m('132-2','219-1','5 11',{3:'Joint of head of rib V (rib removed, costal facet of vertebra Th. V exposed)',20:'Articular surface of superior articular process'})
m('135-6','186-2','15'); m('136-5','165-5'); m('138-2','186-3',u='B',d='B')
SN={11:'Subcostal nerve (thoracic nerve XII)'}
m('151-5','221-2','15 16 17 21',SN,d='B'); m('151-6','184-7','4',{21:SN[11]}); m('152-6','207-4','3 4 5'); m('152-7','207-5','2'); m('153-2','208-3','12',d='B'); m('153-3','208-4'); m('153-4','208-5','16')
m('154-3','175-2','10'); m('154-4','208-6','4 5'); m('154-5','209-1'); m('154-6','209-2'); m('154-7','209-4'); m('155-1','210-7','7'); m('155-2','214-7'); m('155-3','215-1'); m('155-4','215-2','26'); m('155-5','215-3'); m('155-7','215-4'); m('156-1','215-6'); m('156-2','215-7')
m('162-7','221-5','11',u='B',d='The specimen has been placed in a supine position and the right hip bone has been removed. The view into the pelvic cavity is directed from below and to the right. The contents of the pelvic cavity have been removed or retracted (the uterus and vagina toward the pubic symphysis) to expose the pelvic surface of the sacrum, the sacral sympathetic trunks and the blood vessels of the sacrum.')
m('173-1','181-3',d='B'); m('173-2','221-6','6 26 28'); m('173-3','221-7','1 21 24 25',d='B'); m('185-2','221-1','1',d='B',p=1)
def norm(s):
    s=re.sub(r'\b([Ss]uperior|[Ii]nferior) (?:oblique|obliquus) capitis\b',lambda z:('O' if z[1][0].isupper() else 'o')+'bliquus capitis '+z[1].lower(),s)
    s=re.sub(r'\b(Lamina|Pedicle) \(arch of vertebra\)',r'\1 of vertebral arch',s); s=re.sub(r'\bLaminal arch of vertebra\b','Lamina of vertebral arch',s).replace('Laminal arch of sacrum','Lamina of sacrum')
    return re.sub(r'\b([Dd]orsal|[Vv]entral) branch(?=(?:es)? of (?:cervical|thoracic|lumbar) nerve)',lambda z:{'D':'Posterior','d':'posterior','V':'Anterior','v':'anterior'}[z[1][0]]+' branch',s)
W=lambda s:sorted(re.sub(r'\W+',' ',re.sub(r'\b(the|of|and|a|an|muscles?|bone)\b','',s.lower())).split())
TXT={'213-3':('shown in the preceding photograph','shown in photograph 131-5'),'184-6':('In the following two views','In views 151-6 and 185-1')}
def merge(I):
    X={x['b']:x for x in I}; D={v[0]:a for a,v in M.items()}
    for a,(b,A,C,u,d,p,k) in M.items():
        x,y=X[a],X[b]; assert len(x['l'])==len(y['l']),a
        x['l']=[norm(C.get(i) or (s if i in A or W(s)==W(t) else t)) for i,(s,t) in enumerate(zip(x['l'],y['l']),1)]
        for f,w in (('u',u),('d',d)):
            if w=='B': x[f]=y[f]
            elif w[0]=='+': x[f]+=w[1:]
            elif w!='A': x[f]=w
        x['d']=x['d'].replace('dis-articulating','disarticulating').replace('attached,has','attached, has').replace('ligaments(','ligaments (').replace('vertebral columns and ribs','vertebral column and ribs') or y['d']
        for f in 'rsg': x[f]=sorted(set(x[f])|set(y[f])) if f!='s' else x[f]+[q for q in y[f] if q not in x[f]]
        have={q[0].lower() for q in x['n']}; x['n']+=[q for q in y['n'] if q[0].lower() not in have]
        x['m']=b
        if p: x['p']=b
        if k: x['q']=b
    I[:]=[x for x in I if x['b'] not in D]
    rx=re.compile(r'(?<![\w-])('+'|'.join(sorted(map(re.escape,D),key=len,reverse=True))+r')(?![\w-])')
    for x in I:
        if x['b'] in TXT: assert TXT[x['b']][0] in x['d'],x['b']; x['d']=x['d'].replace(*TXT[x['b']])
        for f in 'ud': x[f]=rx.sub(lambda z:D[z[1]],x[f])
        x['l']=[rx.sub(lambda z:D[z[1]],l) for l in x['l']]
