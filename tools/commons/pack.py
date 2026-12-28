import json,re,hashlib,cv2,os,sys
from ocr import name,lines,BY
D='''1 4 12 8 26 27 28 29 51 152 45 48 126 52 30 35 55 56 58 59 49 66 67 68 70 71 72 75 95 104 106 107 109 112 108 118 105 116 127 128 133 176 138 147 155 161 172 187 190 196 207 208
211 220 223 222 234 194 242 245 251 252 255 257 263 274 281 282 283 288 289 290 296 315 318 319 79 325 326 361 344 345 346 349 351 353 359 362 369 370 382
392 393 397 400 404 408 403 412 417 418 476 420 430 433 436 443 445 447 448 432 452 454 466 511 464 469 471 472 473 475 482 483 485 486 487 488 489 519 18 491 23 495 496 498 502 506 510 513 514 523 527 528 534 540 561 562 542 548 550 555'''
drop=set(map(int,D.split())); order=json.load(open('order.json')); O={hashlib.md5(o['t'].encode()).hexdigest()[:12]:o for o in json.load(open('cand.json'))}
N=json.load(open('names.json')); keep=[(k,h) for k,h in enumerate(order) if k not in drop]; print(len(order),len(drop),len(keep))
RX=[('Neck',r'thyroid|larynx|epiglott|hyoid|scalene|sternocleido|carotid sheath|cervical plexus|vagus|omohyoid|tongue|pharyn|trachea|jugular|cricoid|digastric|genioglossus|hypoglossal|sympathetic ganglion'),
('Head',r'skull|cranial|maxilla|mandib|orbit|nasal|temporal|parietal|occipit|sphenoid|zygomat|facial|brain|cerebr|cerebell|pons|ventricle|corpus callosum|(medial|lateral|superior|inferior) rectus|(superior|inferior) oblique|optic|lacrimal|parotid|masseter|suture|fontanel|dura mater|sinus|gyrus|lobe|thalamus|caudate|fornix|ethmoid|trochlear|ophthalmic|otic|lingual nerve|pterygoid|buccinator|cerebral|clinoid|sella|foramen (ovale|rotundum|cecum|magnum)|hemisphere'),
('Upper limb',r'brachi|humer|radi(us|al)|ulna|scapula|clavicle|deltoid|biceps brachii|triceps|axilla|carpal|metacarp|pollicis|digiti minimi|palmar|median nerve|pronator|palmaris|flexor carpi|extensor carpi|extensor digitorum|extensor indicis|cephalic|basilic|thenar|hamate|capitate|pisiform|trapezium|trapezoid|triquetr|lunate|cord (medial|lateral)|lumbrical'),
('Lower limb',r'femor|femur|tibia|fibula|perone|patella|saphenous|gluteus|gemell|piriformis|sciatic|gastrocnem|soleus|popliteal|adductor|gracilis|sartorius|vastus|calcane|talus|navicul|cuboid|cuneiform|metatars|hallucis|plantar|plantaris|acetabul|semimembran|semitendin|quadratus femoris|coxal|iliac spine'),
('Thorax',r'heart|atrium|auricle|pulmonary|aortic valve|coronary|pericard|lung|pleura|sternum|serratus anterior|pectoralis|mitral|ascending aorta|semilunar cusp|brachiocephalic'),
('Abdomen',r'liver|stomach|kidney|renal|pancrea|duoden|jejun|ileum|ileo|cecum|colon|spleen|mesenter|omentum|gallbladder|hepatic|rectus abdominis|abdominal oblique|linea alba|celiac|quadratus lumborum|transversalis|rectus sheath|inguinal ring|psoas'),
('Pelvis',r'uterus|ovary|uterine|bladder|rectum|iliac arter|sacral|sacrum|pelvi|testis|epididym|deferens|seminal|penis|spermatic|perine|obturator (nerve|artery)|pudendal|internal iliac|ischial|pubic'),
('Back',r'vertebra|spinal|trapezius|latissimus|rhomboid|thoracolumbar|lumbar apon|serratus posterior|postero-superior|cervical nerves|atlas|axis|ligamenta dent')]
TOP=[('muscle',r'muscle|gemell'),('vessel',r'arter|vein|aorta|sinus(es)?\b|vena|arch\b|heart|atrium|auricle|valve'),('nerve',r'nerve|plexus|ganglion|cord (medial|lateral|posterior)|trunk$|roots?\b'),('bone',r'bone|vertebra|skull|suture|humerus|radius|ulna|femur|tibia|fibula|scapula|clavicle|sacrum|patella|foramen|process|condyle|tubercle|joint|capsule|ligament|mandible|maxilla|sphenoid|calcane|talus|acetabul|cuboid|iliac fossa|cranial fossa'),('brain',r'brain|cerebell|pons|ventricle|corpus callosum|gyrus|lobe|thalamus|fornix|capsule$|nucleus|medulla ob|hemisphere|dura mater|arachnoid')]
# strict reading: the whole label must be a term of the atlas; a lone word that may be a piece of a longer label is left out
LONE=set('maxilla vomer mandible scapula clavicle humerus radius ulna femur tibia fibula patella talus cuboid sternum sacrum heart liver stomach duodenum jejunum ileum pancreas spleen rectum uterus trachea epiglottis larynx pons cerebellum thalamus putamen claustrum fornix brachialis popliteus soleus iliopsoas aorta testis epididymis esophagus axilla acetabulum pericardium vagina urethra glottis'.split())
FIX={}; PAIRS=set(); BADP=set()
KIND=lambda s:{x for x in('arter','nerv','vein','muscl','bone','ligament','tendon','suture','process','fossa') if x in s.lower()}
def strict(L):
    o=[]
    for s in L:
        k=re.sub(r'[^a-z]','',re.sub(r'\b(muscles?|bones?)\b','',s.lower())); n=name(s)
        if not n: continue
        ks,kn=KIND(s),KIND(n)
        if 'bone' in ks and 'muscl' in kn or 'muscl' in ks and 'bone' in kn: n=re.sub(r'\b(muscle|bone)\b','bone' if 'bone' in ks else 'muscle',n); kn=KIND(n)
        if (ks-{'muscl','bone'})!=(kn-{'muscl','bone'}): continue
        k2=re.sub(r'[^a-z]','',re.sub(r'\b(muscles?|bones?)\b','',n))
        w=len(re.sub(r'\b(muscles?|bones?)\b','',n).split())
        if k==k2 and (w>1 or n in LONE or 'MUSCLE' in s.upper() or 'BONE' in s.upper()): o.append(n)
        elif k!=k2 and w>1 and len(k2)>13 and abs(len(k)-len(k2))<=2 and (k,k2) not in BADP and not ({'medial','lateral','superior','inferior','anterior','posterior','right','left','internal','external'}&set(re.findall('[a-z]+',s.lower()))^({'medial','lateral','superior','inferior','anterior','posterior','right','left','internal','external'}&set(n.split()))): o.append(n); PAIRS.add((s,n))
    return sorted({y[0].upper()+y[1:] for y in (re.sub(r'^muscle (\w+)$',r'\1',x) for x in o)})
json_out=[]
for k,h in keep:
    o=O[h]; L=N[h][0]; l=strict(L); fn=re.sub(r'\.jpe?g$','',o['t'][5:],flags=re.I); good=not re.match(r'Slide|\d|IMG|DSC',fn,re.I)
    txt=' ; '.join(L).lower()+' ; '+(fn.lower()+' ; ')*3*good+' '.join(o['c']).lower()
    sc={r:len(re.findall(x,txt)) for r,x in RX}; r=max(sc,key=sc.get) if max(sc.values()) else ''; r={92:'Head',235:'Lower limb'}.get(k,r)
    tp=[t for t,x in TOP if re.search(x,' ; '.join(L).lower()+' '+fn.lower())]
    json_out.append(dict(i=k,h=h,fn=fn if good else '',f=o['t'][5:],r=r,s=tp,l=l,cat=[c for c in o['c'] if not re.search('Self|Anatomist90|review|Media',c)],sc=sorted(sc.items(),key=lambda x:-x[1])[:3]))
json.dump(json_out,open('pack.json','w'),ensure_ascii=False)
from collections import Counter
print(Counter(x['r'] for x in json_out),sum(len(x['l']) for x in json_out),sum(not x['l'] for x in json_out))
for x in json_out: print(x['i'],x['r'][:6],x['fn'][:40],'|',x['cat'][:2] if not x['fn'] else '','|',', '.join(x['l'])[:150])

print('PAIRS',*sorted(PAIRS),sep='\n')
