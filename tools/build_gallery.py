import numpy as np,re,html,glob,json,os,collections
from PIL import Image
O='/home/claude/Anatomy-Atlas/data-gal/'; os.makedirs(O+'img',exist_ok=True)
tag=collections.defaultdict(set)
for f in glob.glob('tag/*.html'):
    s=open(f,errors='ignore').read(); m=re.match(r'tag/bassettsView_html_r_(.*?)(?:_page_\d+|_t_\w+.*)?\.html',f)
    u=re.search(r'r=([\w+]+?)--([\w+]+)',html.unescape(re.search(r'login\.html\?url=([^"]*)',s)[1].replace('%3D','=').replace('%2B','+')) )
    r,q=u[1].replace('+',' '),u[2].replace('+',' ')
    for b in re.findall(r'bassettView\.html\?bn=([\w-]+)',s): tag[b].add((r,q))
SY=[('muscle','Muscles And'),('bone','Bones|Vertebral Column|Cervical Vertebrae|Rib Cage'),('vessel','Vasculature|Heart|Pericard'),('nerve','Peripheral Nerv|Neuraln|Central Nerv'),('brain','Brain|Cerebell|encephalon|Lobe|Medulla|Midbrain|Pons|Ventric|Mening')]
from terms import T as TERMS, TYPO
FIX=json.load(open('fixes.json'))
# On the source site the photos 73-7 to 74-6 sit one page before their own text (the true photo 73-7 is missing there, 74-7 has text but no photo): each photo takes the text that matches its drawing
ROT={'42-6':180}
TXT={'73-7':'74-1','74-1':'74-2','74-2':'74-3','74-3':'74-4','74-4':'74-5','74-5':'74-6','74-6':'74-7'}

def rom(s): # ROMAN numerals mis-scanned in the source: (11)->(II), (lll)->(III), (Xl)->(XI), (Vl)->(VI)
    s=re.sub(r'(nerve[^()]{0,12})\(11\)',r'\1(II)',s); return re.sub(r'\(([IVXl]{1,4})\)',lambda m:'('+m[1].replace('l','I')+')' if 'l' in m[1] else m[0],s)
def v1(s): return re.sub(r'(?i)(ophthalmic (nerve|division)[^()]{0,10})\(VI\)',r'\1(V1)',s)  # V1 scanned as VI in the source
def ty(s): return re.sub(r'[A-Za-z]+',lambda w:(lambda r:(r.capitalize() if w[0][0].isupper() and r[0].islower() else r) if r else w[0])(TYPO.get(w[0].lower())),s)
TOPIC=[('muscle',r'\bmuscles?\b|\bm\.|tendon|aponeurosis',r'muscle'),
 ('bone',r'\bbone\b|vertebra|\brib\b|process\b|foramen|tubercle|tuberosity|condyle|\bfossa\b|sacrum|sternum|clavicle|scapula|humerus|radius\b|\bulna\b|femur|tibia\b|fibula\b|patella|calcaneus|talus|mandible|maxilla\b|suture|phalanx|metacarpal bone|metatarsal bone',r'\bbones?\b|skull|vertebra|skeleton|osteology|ossicle|\bjoint'),
 ('vessel',r'arter(y|ies)|\bveins?\b|\ba\.|\bv\.|aorta|vena cava|venous sinus|\bsinus\b.*(sagittal|transverse|sigmoid|cavernous|straight)|(sagittal|transverse|sigmoid|cavernous|straight) sinus',r'arter|\bvein|vessel|vascul|\bheart\b'),
 ('nerve',r'\bnerves?\b|\bn\.|ganglion|plexus|\bramus\b|\brami\b|sympathetic trunk',r'\bnerve|plexus'),
 ('brain',r'gyrus|sulcus|cerebell|\bpons\b|medulla oblongata|thalam|ventricle|hemisphere|corpus callosum|collicul|peduncle|fornix|hippocamp|caudate|putamen|pallidus|capsule\b.*(internal|external)|(internal|external) capsule|\blobe\b|vermis|pyramid|oliv|chiasm|pineal|insula|operculum|cuneus|uncus',r'brain|cerebr|cerebell|\bpons|medulla|mesenceph|dienceph|telenceph|brain ?stem|ventricle')]
def rl(s): return re.sub(r'\b(?=[IVXl]*l)(?=[IVXl]{2,5}\b)[IVXl]+\b',lambda w:w[0].replace('l','I'),s)   # Il, lV, Xl, llI -> II, IV, XI, III
# Latin "medius" (middle) and "medialis" (medial) were mixed up when the source legends were translated
MED=[(r'\bmedial( temporal gyr| frontal gyr| cerebral arter| cranial foss| nasal concha| lobe\b| lobar bronch| laryngeal gland)','middle'),(r'\bmiddle( (?:ante)?brachial cutaneous| palpebral| cord\b)','medial'),(r'\bmedial( aperture fourth)','median')]
def med(s):
    for rx,w in MED: s=re.sub(rx,lambda z:(w.capitalize() if z[0][0].isupper() else w)+z[1],s,flags=re.I)
    c=lambda w:(lambda z:w.capitalize() if z[0][0].isupper() else w)
    for rx,w in ((r'\bmedial(?= supraclavicular)','middle'),(r'\bmiddle(?= (?:hyothyroid|cricothyroid) lig)','median'),(r'\bcutaneus\b','cutaneous'),(r'\bof of\b','of'),
                 (r'\blateral femoral cutaneous nerve','lateral cutaneous nerve of the thigh'),(r'\bminor(?= occipital nerve)','lesser'),(r'\bclavicula\b','clavicle'),(r'\bbronchiomediastinal','bronchomediastinal'),(r'\bpenis artery','artery of penis'),(r'\bjoint capsule (?:of coccyx|coxae)','capsule of hip joint'),(r'\bmiddle(?= sacral)','median'),(r'\bmajor(?= occipital nerve)','greater'),(r'\blateral rectus capitis muscle','rectus capitis lateralis muscle'),(r'\banterior rectus capitis(?= muscle)','rectus capitis anterior'),(r'\btransversa colli','transverse colli'),(r'\belevator muscle of rib','levator costarum muscle'),(r'(?<=[a-z])\((?=[a-z]{3})',' ('),(r' +\)',')'),(r'\bmetatarsal plantar arteries\b','plantar metatarsal arteries'),(r'\bcalcaneocuboid plantar ligament\b','plantar calcaneocuboid ligament'),(r'(?<=digital nerves) and (?=(?:medial|lateral) plantar nerve)',' from '),(r'\bfascia of dorsalis pedis\b','dorsal fascia of foot'),(r'\bcommon peroneal branch\b','communicating branch of common peroneal nerve'),(r'\blateral cutaneous sural nerve\b','lateral sural cutaneous nerve'),(r'\barticular capsule genus','capsule of knee joint'),(r'\bcollateral ligament of tibia','tibial collateral ligament'),(r'\bcollateral ligament of fibula','fibular collateral ligament'),(r'\banterior head of fibula ligament','anterior ligament of head of fibula'),(r'\bposterior head of fibula ligament','posterior ligament of head of fibula'),(r'\bpopliteal arcuate ligament','arcuate popliteal ligament'),(r'\brete articulare genus','articular network of knee'),(r'\bpatellar femoral surface','patellar surface of femur'),(r'\bpopliteal femoral surface','popliteal surface of femur'),(r'\bcutaneous branches of anterior femoral nerve','anterior cutaneous branches of femoral nerve'),(r'\bcutaneous branch of anterior femoral nerve','anterior cutaneous branch of femoral nerve'),(r'\bhiatus adductorius','adductor hiatus'),(r'\bmargo falciformis hiatus sapheni','falciform margin of saphenous opening'),(r'\bmargo falciformis','falciform margin'),(r'\btensor fascia lata muscle','tensor fasciae latae muscle'),(r'\bmedial circumflex femoral artery','medial femoral circumflex artery'),(r'\blymph duct(?! draining)','lymphatic vessel'),(r'\bmedial genicular artery','middle genicular artery'),(r'\bcondyle femoris','condyle of femur'),(r'\bsacral bone','sacrum'),(r'\bcoccyx bone','coccyx'),(r'\bsacrospinal ligament','sacrospinous ligament'),(r'^trochanter tertius','third trochanter'),(r'^arcus plantaris','plantar arch'),(r'^ramus calcaneus branch of the','calcaneal branch of'),(r'\blateral tubercle process of calcaneus(?: bone)?','lateral process of tuberosity of calcaneus'),(r'\bsurface of medial malleolar trochlea of talus','medial malleolar surface of trochlea of talus'),(r'\blateral process of talus bone','lateral process of talus'),(r'\bmiddle cluneal','medial cluneal'),(r'\bvesicular arteries','vesical arteries'),(r'\btuber ischiadicum','ischial tuberosity'),(r'\btendinous arch pelvic fascia','tendinous arch of pelvic fascia'),(r'\bvesicular artery','vesical artery'),(r'\bsupravesicular fossa','supravesical fossa'),(r'\bchorionic viii','chorionic villi'),(r'\bobturator externus iii','obturator externus muscle'),(r'\blayer tunicae vaginalis','layer of tunica vaginalis'),(r'\bposterior margin testis','posterior margin of testis'),(r'\bhead of penis','corona of glans penis'),(r'^anal bend$','anal verge'),(r'^superior branches rectal artery','branches of superior rectal artery'),(r'^plicae transversales of rectum','transverse folds of rectum'),(r'^posterior branch cervical nerve','posterior branch of cervical nerve'),(r'^posterior branches intercostal artery','posterior branches of intercostal artery'),(r'\bposterior neck fold','posterior column of rugae of vagina'),(r'\bposterior labium uterine opening','posterior lip of external os of uterus'),(r'\banterior labium uterine opening','anterior lip of external os of uterus'),(r'\bcervix of (?=(?:urinary )?bladder)','neck of '),(r'\bligamentum transversum of acetabulum','transverse ligament of acetabulum'),(r'\bcutoff\b','cut off'),(r'\bnerve to levator ani','nerve to levator ani'),(r'^plexus vesical nerve','vesical nerve plexus'),(r'\bpelvis plexus','pelvic plexus'),(r'\bvesicular branches','vesical branches'),(r'\brectouterinus muscle','rectouterine muscle'),(r'^articular surface (?:of )?sacrum$','auricular surface of sacrum'),(r'\bpiriform muscle','piriformis muscle'),(r'\bmajor vestibular gland','greater vestibular gland'),(r'\bposterior perineal branches femoral cutaneous nerve','perineal branches of posterior femoral cutaneous nerve'),(r'^transverse perineal muscle profundus','deep transverse perineal muscle'),(r'\bcrus clitoridis','crus of clitoris'),(r'^bulbus vestibuli','bulb of vestibule'),(r'^muscle gastrocnemius','gastrocnemius muscle'),(r'\bhiatus sacral canal','sacral hiatus'),(r'\binferior part of duodenum','horizontal part of duodenum'),(r'^vena cava(?= \(in background)','inferior vena cava'),(r'^fundus gallbladder','fundus of gallbladder'),(r'spleenalic','splenic'),(r'\bmajor curvature of stomach','greater curvature of stomach'),(r'\bminor curv(?:e|ature) of stomach','lesser curvature of stomach'),(r'\bmesotransverse colon','transverse mesocolon'),(r'\bmesosigmoid colon','sigmoid mesocolon'),(r'\bantrum pyloricum','pyloric antrum'),(r'^rami left gastric artery','branches of left gastric artery'),(r'\broot of mesenteries','root of mesentery'),(r'^mesenteries\b','mesentery'),(r'\bsternal xiphoid process','xiphoid process of sternum'),(r'\bappendix vermiformis','vermiform appendix'),(r'\bopening appendicis vermiformis','opening of vermiform appendix'),(r'\bileocaecal','ileocecal'),(r'\btenia coli','taenia coli'),(r'\bright epiploic artery','right gastroepiploic artery'),(r'\blateral umbilical (?=ligament)','medial umbilical '),(r'\bepididymidis','epididymis'),(r'\bprocess vertebrae(?= (?:C|Th|L)\.)','process of vertebra'),(r'\bfascia infraspinata','infraspinatus fascia'),(r'(?<=[IVX])- (?=[IVX])','-'),(r'\bbronchus of upper right lobe','bronchus of right upper lobe'),(r'\bbronchus of middle right lobe','bronchus of right middle lobe'),(r'\bligamentum capitis costae radiatum','radiate ligament of head of rib'),(r'\bposterior apical(?= segmental bronch)','apicoposterior'),(r'\bvena cava inferior','inferior vena cava'),(r'\bcollateral carp(?:al|i) (?=ulnar lig)','ulnar collateral carpal '),(r'\bcollateral carp(?:al|i) (?=radial lig)','radial collateral carpal '),(r'(?<=collateral carpal )(?:ulnar|radial) (?=lig)',''),(r'\bdorsal fascial(?= of)','dorsal fascia'),(r'\bdorsal rete venosum','dorsal venous rete'),(r'\bdorsal hand branch of ulnar','dorsal branch of ulnar'),(r'\bjunctural tendon','intertendinous connection (junctura tendinum)'),(r'\bcarpal extensor muscle of ulna','extensor carpi ulnaris muscle'),(r'\bcarpal flexor muscle of ulna','flexor carpi ulnaris muscle'),(r'\bdistal radial[ -]ulnar','distal radioulnar'),(r'\bdorsal radial-carpal','dorsal radiocarpal'),(r'\bpalmar radial carpal(?= lig)','palmar radiocarpal'),(r'\bpalmar ulnar carpal(?= lig)','palmar ulnocarpal'),(r'\blower painter','lower pointer'),(r"'(?=\()",''),(r' ,',','),(r'\binterosseus','interosseous'),(r'\banterior(?= (?:interosseous (?:muscles?|fascia)|accessory ligament))','palmar'),(r'(?<=[a-z])\.m\.$',' muscle'),(r'\btendon (?:of )?digital sheath','digital synovial sheath'),(r'\bsheath of common (?:tendon of flexor muscles|flexor tendon)','common synovial sheath of flexor muscles'),(r'\bvolar(?= carpal)','palmar'),(r'\bflexoris pollicis','flexor pollicis'),(r'\bmetacarpophalangeal pollicis joint capsule','capsule of metacarpophalangeal joint of thumb'),(r'\bcarpometacarpal pollicis joint capsule','capsule of carpometacarpal joint of thumb'),(r'\binferior ulnar(?= collateral)','inferior ulnar'),(r'\bsuperior ulnar(?= collateral)','superior ulnar'),(r'\bposterior superior serratus','serratus posterior superior'),(r'\bposterior inferior serratus','serratus posterior inferior'),(r'\bbursa subscapularis','subscapular bursa'),(r'\blateral brachial cutaneous axillary nerve','lateral brachial cutaneous nerve (of axillary nerve)'),(r'\btres minor','teres minor'),(r'\bjoint capsule of humerus','capsule of shoulder joint'),(r'\bjoint of humerus','shoulder joint'),(r'\blevator muscle of scapula','levator scapulae muscle'),(r'\bsubscapular(?= muscle)','subscapularis'),(r'\bmedial angle of scapula','superior (medial) angle of scapula'),(r'\bmedial angle \(superior angle\)','superior (medial) angle'),(r'\bbranch of branch posterior(?= thoracic)','branch of posterior branch'),(r'\bmuscle trapezius','trapezius muscle'),(r'\brete acromiale','acromial rete'),(r'\bsubclavian nerve','nerve to subclavius'),(r'\banterior(?= (?:proper digital arter|common digital arter|metacarpal (?:arter|lig)|carpal (?:lig|branch|rete)|radiocarpal lig|radial (?:carpal lig|index arter)|ulnar carpal lig|intercarpal lig|interossei\b|interosseous fascia))','palmar'),(r'(?<=superficial )anterior(?= branch radial)','palmar'),(r'(?<=deep )anterior(?= (?:branch ulnar|venous arch|arch\b))','palmar'),(r'\bnutritive(?= (?:foram|arter|canal))','nutrient'),(r'\bmargin of axilla','axillary (lateral) margin')): s=re.sub(rx,c(w),s,flags=re.I)
    s=re.sub(r'\b([Pp])almar (proper|common)(?= digital arter)',lambda z:(z[2].capitalize() if z[1]=='P' else z[2])+' palmar',s)
    s=re.sub(r'\b(of|and|to) (External|Internal|Superior|Inferior|Anterior|Posterior)\b(?= [a-z])',lambda z:z[1]+' '+z[2].lower(),s)
    s=re.sub(r'\b(of|to|by|through|into) (Levator|Gluteus|Ischiocavernosus|Obturator|Iliotibial|Iliolumbar|Quadratus|Rectus|Greater|Lesser|Pectineus|Vastus|Lumbrical|Interventricular|Intertrochanteric|Articular)\b',lambda z:z[1]+' '+z[2].lower(),s)
    s=re.sub(r'\b(branch|branches) (?=(?:posterior|anterior|internal|external|superior|inferior|medial|lateral|deep|superficial|perineal|femoral|ulnar|radial|iliohypogastric|iliolumbar|infraorbital|lumbar)(?: [a-z]+){0,3} (?:artery|nerve|vein)s?\b)',r'\1 of ',s)
    s=s.replace('(Levator ani','(levator ani').replace('(Obturator ','(obturator ').replace('(Semimembranosus','(semimembranosus').replace('(Lateral arcuate','(lateral arcuate').replace(', •',' •').replace('(In background)','(in background)').replace(' In situ',' in situ')
    s=re.sub(r'\b(of|on) Promontory\b',r'\1 promontory',s)
    s=re.sub(r'(?<![.:;]) Of ',' of ',s).replace('ransverse Mesocolon','ransverse mesocolon')
    s=re.sub(r'((?:Upper|Lower|Middle|Left|Right) pointers?: )([a-z])',lambda z:z[1]+z[2].upper(),s); s=re.sub(r'\bAponeurosis External\b','Aponeurosis external',s)
    s=s[:1].upper()+s[1:]
    return re.sub(r'([Ee]thmoidal (?:air )?cells?) \(medial\)',r'\1 (middle)',s)
# Latin "colli" (of the neck) was translated as "superficial" in the source legends (fascia colli, vasa transversa colli, n. cutaneus colli, r. colli n. facialis)
def neck(s):
    c=lambda w:(lambda z:(w.capitalize() if z[0][0].isupper() else w)+(z[1] if z.lastindex else ''))
    s=re.sub(r'\bmiddle layer of superficial fascia',c('middle layer of cervical fascia'),s,flags=re.I)
    s=re.sub(r'\bsuperficial fascia( \((?:external|middle|deep lamina))',c('cervical fascia'),s,flags=re.I)
    s=re.sub(r'((?:Sternocleidomastoid|Trapezius) muscle \((?:covered by )?)superficial fascia',r'\1cervical fascia',s)
    s=re.sub(r'\bsuperficial transverse( (?:artery|vein|nerve))',c('transverse cervical'),s,flags=re.I)
    s=re.sub(r'\bsuperficial cutaneous nerve',c('transverse cervical nerve'),s,flags=re.I)
    s=re.sub(r'\bsuperficial branch facial nerve',c('cervical branch of facial nerve'),s,flags=re.I)
    return re.sub(r'\bmiddle( cutaneous branch of dorsal)',c('medial'),s,flags=re.I)
def cl(x): return neck(med(rl(v1(rom(ty(x.replace('u]na','ulna') if False else html.unescape(re.sub(r'\s+',' ',re.sub('<[^>]+>','',x))).strip().replace('u]na','ulna').replace('Fornix (ems)','Fornix (crus)').replace('bâckground','background').replace('éthmoid','ethmoid').replace('hàmulus','hamulus').replace('ha\u0300mulus','hamulus').replace('corne al','corneal').replace('branch .thoracic','branch thoracic').replace('superficial petrous nerve','superficial petrosal nerve').replace('interpedicular cistern','interpeduncular cistern').replace('Iongus','longus').replace('Iabii','labii').replace('Iymphatici','lymphatici').replace('fern oris','femoris').replace('Popli teal','Popliteal').replace('ganglii','ganglii').replace('muscle: •','muscle •').replace('M|ller','Müller').replace('orbicularis. oculi','orbicularis oculi').replace('digastric. muscle','digastric muscle').replace('Vagus. nerve','Vagus nerve').replace('ulnaris. muscle','ulnaris muscle').replace('dissected. area','dissected area').replace('Right. superior','Right superior').replace('pulmonary. artery','pulmonary artery').replace('plantae. muscle','plantae muscle').replace('Intercostal. nerve','Intercostal nerve').replace('Th. vertebra VI','vertebra Th. VI').replace('Piriformis aperture','Piriform aperture').replace('Piriform aperature','Piriform aperture').replace('Alas processes','Alar processes').replace('remaining teet are','remaining teeth are').replace('Crista gall &','Crista galli &').replace('Sphenoid.process','sphenoidal process of').replace('Tectal part of column','Covered part (pars tecta) of column').replace('tectal part of column','covered part (pars tecta) of column')))))))
CYAN=('186-4','186-5','186-6','187-2','187-3','187-4','187-6','188-4','190-2','191-5','185-1','185-2','186-7','187-1','188-3','191-1','191-3')   # brightest areas lost the red channel in the scan and show as cyan
def uncyan(i):   # red comes back from the green channel there, colour tone from the bright tissue around; green (the detail) is kept
    import numpy as np
    from scipy import ndimage as nd
    a=np.asarray(i.convert('RGB')).astype(float); r,g,b=a[...,0],a[...,1],a[...,2]
    core=(g>150)&(g-r>60); weak=(g>115)&(g-r>12)&(b-r>-20)
    area=nd.binary_dilation(core,iterations=2)|(weak&nd.binary_dilation(core,iterations=14)); area=nd.binary_dilation(area)&(g>95)
    g2=np.where(area&(nd.median_filter(g,5)-g>25),nd.median_filter(g,5),g)
    ok=(~area)&(g>130); w=nd.gaussian_filter(ok.astype(float),6)+1e-6
    for c in (0,2):
        d=nd.gaussian_filter(np.where(ok,a[...,c]-g,0),6)/w; d=np.where(w>1e-3,d,12 if c==0 else -14)
        a[...,c]=np.where(area,np.clip(g2+d,0,255),a[...,c])
    a[...,1]=np.where(area,g2,g)
    return Image.fromarray(a.astype('uint8'))
CYAN2=('190-3','190-6','191-1','191-2','191-3')   # pale mottled areas: colour is smoothed there, brightness is kept
def uncyan2(i):
    import numpy as np
    from scipy import ndimage as nd
    a=np.asarray(i.convert('RGB')).astype(float); r,g,b=a[...,0],a[...,1],a[...,2]
    area=nd.binary_dilation((g>110)&(g-r>8)&(b-r>-6),iterations=3); ok=(~area)&(g>90)&(r-g<70); w=nd.gaussian_filter(ok.astype(float),7)+1e-6; m=nd.gaussian_filter(area.astype(float),1.2)
    for c in (0,2):
        d=nd.gaussian_filter(np.where(ok,a[...,c]-g,0),7)/w; d=np.where(w>1e-3,d,12 if c==0 else -14); a[...,c]=a[...,c]*(1-m)+np.clip(g+d,0,255)*m
    return Image.fromarray(a.clip(0,255).astype('uint8'))
def crop(i):                       # drop the scan line and the empty black border, keep a small margin
    i=i.crop((0,0,i.width,i.height-2)); a=np.asarray(i).max(2)>38; r=np.flatnonzero(a.mean(1)>.02); c=np.flatnonzero(a.mean(0)>.02)
    if len(r)<120 or len(c)<120: return i
    p=8; return i.crop((max(0,c[0]-p),max(0,r[0]-p),min(i.width,c[-1]+p),min(i.height,r[-1]+p)))
I=[]; key=lambda b:[(0,int(x),'') if x.isdigit() else (1,0,x) for x in re.findall(r'\d+|[A-Z]',b)]
for f in glob.glob('raw/*.html'):
    b=os.path.basename(f)[:-5]; L,D=f'raw/{b}.L.jpg',f'raw/{b}.D.jpg'
    if not(os.path.exists(L) and os.path.exists(D)): continue
    s=open(f if b not in TXT else os.path.join(os.path.dirname(f),TXT[b]+'.html'),errors='ignore').read(); s=s[s.index('id="legend"'):]
    g=lambda c:(re.search(rf'class="{c}">(.*?)</div>',s,re.S) or ['',''])[1]
    ol=re.search(r'<ol>(.*?)</ol>',s,re.S); la=[re.sub(r'\s*((?:Upper|Lower|Middle|Left|Right|Uppermost|Lowermost) pointers?:)',r' • \1',cl(x)).strip(' •') for x in re.findall(r'<li>(.*?)</li>',ol[1],re.S)] if ol else []
    try:
        i=Image.open(L).convert('RGB'); d=Image.open(D).convert('L')
    except Exception as e: print('bad',b,e); continue
    if b in CYAN: i=uncyan(i)
    if b in CYAN2: i=uncyan2(i)
    if b in ROT: i=i.rotate(ROT[b])   # photo stored upside down relative to its own drawing at the source
    if not os.path.exists(O+f'img/{b}.webp'): crop(i).save(O+f'img/{b}.webp',quality=86,method=6)
    if not os.path.exists(O+f'img/{b}k.webp'):
        m=d.point(lambda v:255 if v<200 else 0).getbbox() or (0,0,*d.size); p=8; d.crop((max(0,m[0]-p),max(0,m[1]-p),min(d.width,m[2]+p),min(d.height,m[3]+p))).save(O+f'img/{b}k.webp',quality=70,method=6)
    px=re.search(r'L254573/medium/(\w\w)\.',open(f,errors='ignore').read()); FB={'HD':'Head','UD':'Upper Extremity','LD':'Lower Extremity','TD':'Thorax','AD':'Abdomen','BD':'Back'}
    T=tag.get(b,set()) or ({(FB[px[1]],'')} if px and px[1] in FB else set()); R=sorted({r for r,q in T}); Q=[k for k,rx in SY if any(re.search(rx,q) for r,q in T)]
    # the source page sometimes glues two list items ("5. X 6. Y"): split them, or every later number points to the wrong name
    q=0
    while q<len(la):
        mm=re.search(r'(?<![\w.])%d\s?\.\s+(?=[A-Z])'%(q+2),la[q])
        if mm and mm.start()>3: la[q:q+1]=[la[q][:mm.start()].strip(' •'),la[q][mm.end():].strip()]
        q+=1
    if 'only' in FIX.get(b,{}): la=[la[q-1] for q in FIX[b]['only']]   # two lists merged at the source: keep the items of this drawing
    if 'head' in FIX.get(b,{}):                                       # headings (HUMERUS, A, B ...) that the source counts as numbered items
        hd=FIX[b]['head']; out=[]; pre=''
        for q,vv in enumerate(la,1):
            if q in hd: pre=(vv.split(' (')[0]+': ') if FIX[b].get('pre') else ''
            else: out.append(pre+vv[:1].lower()+vv[1:] if pre and not vv.startswith(('Upper p','Lower p')) else pre+vv)
        la=out
    for kk,vv in FIX.get(b,{}).items():
        if kk[0]=='+': la.insert(int(kk[1:])-1,vv)      # a number that the drawing has and the source list skips
        elif kk.isdigit(): la[int(kk)-1]=vv
    lat=bool(la) and 'restored' in la[-1].lower() and 'latin' in la[-1].lower()
    if lat: la=la[:-1]
    fx=lambda x:x.replace('froma ','from a ')
    tt=fx(cl(g('legend-title'))).replace('suprarenal, glands','suprarenal glands').replace('pelvis diaphragm','pelvic diaphragm').replace('nerves ana glands','nerves and muscles').replace('nerves and glands','nerves and muscles').replace('abdominal nerves and muscles','abdominal vessels, nerves and muscles'); allt=' | '.join([tt,fx(cl(g('legend-sub-title'))),cl(g('legend-description'))]+la)
    notes=[]
    for tm in TERMS:
        rx,new=tm[0],tm[1]
        if len(tm)>2 and not any(tm[2] in r for r in R): continue
        mm=re.search(rx,allt,re.I)
        if mm and mm[0].lower() not in [n[0].lower() for n in notes]: notes.append([mm[0],new])
    # topics from the photo's own title and labels (Stanford's index is used only when the text gives nothing)
    Q2=[]
    for k,rx,rt in TOPIC:
        n=sum(1 for x in la if re.search(rx,x,re.I))
        if n>=3 or (n>=2 and n>=0.2*max(1,len(la))) or re.search(rt,tt,re.I): Q2.append(k)
    if re.search(r'\bfemale (?:perineum|pelvis|external genitalia)|cavity of female',tt,re.I): R=sorted(set(R)|{'Female Pelvis','Pelvis'})
    elif re.search(r'\bmale (?:perineum|pelvis|external genitalia)',tt,re.I): R=sorted(set(R)|{'Male Pelvis','Pelvis'})
    st=FIX.get(b,{}).get('u') or fx(cl(g('legend-sub-title')))   # the subtitle names nerves or blood vessels: the photo belongs to that topic too
    for k,rx in (('vessel',r'arter(?:y|ies)\b|\bveins?\b|(?<!lymph nodes and )\bvessels?\b|blood supply'),('nerve',r'\bnerves?\b')):
        if k not in Q2 and re.search(rx,st,re.I): Q2.append(k)
    if Q2 or la: Q=Q2
    if 'Head' not in R and 'brain' in Q: Q=[k for k in Q if k!='brain']
    I.append(dict(b=b,r=R,s=Q,n=notes,k=1 if lat else 0,g=sorted({q for r,q in T}),t=tt,u=FIX.get(b,{}).get('u') or fx(cl(g('legend-sub-title'))),d=cl(g('legend-description')).replace(*FIX.get(b,{}).get('d',['\0',''])),l=la))
# "branch X nerve/artery" -> "branch of X nerve/artery" in the labels (the genitive was lost in the source legends)
_ST='of to from and in on with for or accompanying entering joining supplying running passing be crossing during is at by over connecting are arching communicating visible visibly previously penetrates close no perforans colli frontal which lying cut near within followed following note uniting forming artery nerve vein origin that descends passes between into including continues as'.split()
_BR=re.compile(r"\b([Bb]ranch(?:es)?) (?!(?:%s)\b)((?:[A-Za-z]+ ){1,4}?(?:nerves?|arter(?:y|ies)|aorta|plexus|veins?|bronchi|lobe|fissure)\b)"%'|'.join(_ST))
_SP={'Branch posterior left pulmonary artery':'Posterior branch of left pulmonary artery','lower lobe right pulmonary':'lower lobe of right pulmonary','orbital part inferior frontal gyri':'orbital part of inferior frontal gyrus','superior belly omohyoid':'superior belly of omohyoid','Branch colli facial nerve':'Cervical branch of facial nerve','Branch cutaneous colli nerve':'Branch of transverse cervical nerve','Branch frontal superficial temporal':'Frontal branch of superficial temporal','Branch supratrochlear nerve right':'Branch of right supratrochlear nerve','anglion cervical nerve':'anglion of cervical nerve','anglion thoracic nerve':'anglion of thoracic nerve'}
_BN=re.compile(r"\b(body|ramus|pecten|part|process(?:es)?|surface|spine|tubercle|crest|wing|arch|tuberosity|foramen|fossa|line) (?=(?:pubic bone|sacrum|ilium|ischium|axis|atlas|sphenoid|temporal bone|occipital bone|palatine bone|zygomatic bone|frontal bone|ethmoid|maxilla|mandible|incus|malleus|vertebra|clavicle|hyoid bone|nasalis muscle)\b)",re.I)
def ofs(s):
    s=re.sub(r'\b([Dd]ecussation|[Rr]ostrum) (?=(?:brachium conjunctivum|corpus callosum))',r'\1 of ',s)
    s=re.sub(r'(?<=[a-z)])\.$','',s); s=re.sub(r'\b([Hh])ypothalamic nucleus\b',lambda z:('S' if z[1]=='H' else 's')+'ubthalamic nucleus',s)   # Latin "nucleus hypothalamicus" = subthalamic nucleus (body of Luys)
    s=re.sub(r'\bRadiation (?:of )?corpus callosum','Radiations of corpus callosum',s); s=re.sub(r'\b(column|lamina|body|crus) (?=(?:fornix|corpus callosum)\b)',r'\1 of ',s); s=re.sub(r'\b([Nn]ucleus) (?=(?!of )(?:[a-z]+ )?(?:hypoglossal|facial|abducens|trochlear|oculomotor|vagus|trigeminal|vestibular|cochlear|glossopharyngeal) nerve)',r'\1 of ',s)
    s=re.sub(r'\bpart (?=(?:corona radiata|internal capsule|radiations|lateral ventricle|cingulate sulcus|quadrangular lobule|auditory tube|pharynx|pectoralis major|diaphragm|esophagus|medial surface|roots of facial|(?:right|left) pulmonary artery)\b)','part of ',s)
    s=re.sub(r'\b([Rr]adiations|[Gg]enu|[Tt]runk) (?=corpus callosum\b)',r'\1 of ',s); s=re.sub(r'\blobe (?=(?:right|left) pulmonary artery)','lobe of ',s)
    s=re.sub(r'\bsurface (?=(?:(?:frontal|lower|upper) lobe|costal tubercle|(?:thoracic|lumbar) vertebrae? [IVX]+)\b)','surface of ',s); s=re.sub(r'\b([Aa])rticular surface superior (cervical|thoracic) vertebrae? ',lambda z:('Superior' if z[1]=='A' else 'superior')+' articular surface of '+z[2]+' vertebra ',s)
    s=s.replace('crus lumbar part','crus of lumbar part').replace('surface of thoracic vertebrae II','surface of thoracic vertebra II')
    s=re.sub(r'\bBulbus (?:of )?posterior horn','Bulb of posterior horn',s); s=re.sub(r'\(see text(?: above)?\)|\(described above\)','(see description)',s)
    s=re.sub(r'\b(plexus|aperture|[Tt]aenia|recess|horn) (?=(?:lateral|third|fourth) ventricle)',r'\1 of ',s); s=re.sub(r'\b([Rr]oots?) (?=(?:hypoglossal|glossopharyngeal|abducens) nerve)',r'\1 of ',s); s=re.sub(r'\bplate (?=(?:palatine|ethmoid) bone)','plate of ',s)
    s=re.sub(r'\b(Mastoid|Condyloid) emissary(?! v)',r'\1 emissary vein',s)
    s=re.sub(r'(?<=[a-z,(] )(Middle|Superficial|Vestibulocochlear|Limbic|Fornix|Lamina|Culmen|Fascia|Suture|Basilar|Sphenozygomatic|Nasolacrimal|Frontal|Tensor|Orbital|Alveolar|Lacrimal|Superior|Inferior|Petrosquamous|Lesser|Incus|Levator|Laterally)\b',lambda z:z[1].lower(),s)
    s=re.sub(r'\b(cervical|thoracic|lumbar|sacral) part spinal cord',r'\1 part of spinal cord',s,flags=re.I).replace('nterspinales cervices','nterspinales cervicis')
    s=_BN.sub(lambda z:z[1]+' of ',s)
    s=re.sub(r'\b(roots?|filaments?|ganglion) (?=(?:thoracic|cervical|lumbar|sacral|coccygeal) nerves?\b)',r'\1 of ',s,flags=re.I); s=re.sub(r'\b(joint|ligament|capsule) (?=head of (?:rib|fibula|femur)\b)',r'\1 of ',s,flags=re.I); s=s.replace('superficial crest rib visible','crest of neck of rib visible').replace('Superficial crest rib','Crest of neck of rib')
    for x,y in _SP.items(): s=s.replace(x,y)
    return _BR.sub(lambda z:z[0] if re.search(r'\b(of|and|with|to|which|pointer|for|from|between|into|as)\b',z[2]) else z[1]+' of '+z[2][0].lower()+z[2][1:],s)
for x in I: x['l']=[ofs(l) for l in x['l']]; x['d']=x['d'].replace('attachement','attachment'); x['u']=x['u'].rstrip(' .')
for x in I:   # the title was cut at the hyphen of "one-year-old"
    if x['t']=='Arteries of vertebral column of one': x['t']='Arteries of vertebral column of one-year-old infant'; x['u']=x['u'].replace('Year-old infant - ','')

for x in I: x['d']=re.sub(r'\s*(?:The c|C)lose-up views[^.]* are to be found as follows$','',x['d'])   # the list that followed is not in the source
from merge import merge; merge(I)   # photographs that the source shows twice
for x in I:   # term notes: same wording as the final labels ("of" may have been added); a note whose term is no longer on the page is dropped
    w=re.sub(r'\s+',' ',' '.join([x['t'],x['u'],x['d'],*x['l']])); N=[]
    for q in x['n']:
        m=re.search(r'(?: of)? '.join(re.escape(z) for z in q[0].split()).replace("'",".?"),w,re.I)
        if m: N.append([m[0],q[1]])
    x['n']=N
I.sort(key=lambda x:key(x['b'])); json.dump(I,open(O+'index.json','w'),ensure_ascii=False,separators=(',',':'))
print(collections.Counter(s for x in I for s in x['s']),sum(1 for x in I if x['n']),'with notes',sum(1 for x in I if not x['s']),'no topic');print(len(I),'untagged',sum(not x['r'] for x in I),'nolabels',sum(not x['l'] for x in I),'labels',sum(len(x['l']) for x in I),collections.Counter(r for x in I for r in x['r']))
