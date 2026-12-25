"""Corrections of the Latin, French, Spanish and Portuguese structure names in data/names.json
(checked name by name against Terminologia Anatomica 2nd ed. and its French, Spanish and Portuguese equivalents)."""
import json, re
F='data/names.json'; N=json.load(open(F))
# base name (without left / right) : Latin | French | Spanish | Portuguese ; '=' keeps the present name
T='''abductor digiti minimi of foot:=|Abducteur du petit orteil|Abductor del dedo pequeño del pie|Abdutor do dedo mínimo do pé
abductor digiti minimi of hand:=|Abducteur du petit doigt|=|=
abductor pollicis brevis:Abductor pollicis brevis|=|=|=
abductor pollicis longus:Abductor pollicis longus|=|=|=
adductor brevis:=|=|=|Adutor curto
adductor longus:=|=|=|Adutor longo
adductor magnus:=|=|=|Adutor magno
anterior choroidal artery:Arteria choroidea anterior|=|=|Artéria corióidea anterior
anterior circumflex humeral artery:Arteria circumflexa humeri anterior|Artère circonflexe antérieure de l'humérus|=|Artéria circunflexa anterior do úmero
anterior circumflex humeral vein:Vena circumflexa humeri anterior|=|=|Veia circunflexa anterior do úmero
posterior circumflex humeral artery:Arteria circumflexa humeri posterior|=|=|Artéria circunflexa posterior do úmero
anterior inferior cerebellar artery:Arteria inferior anterior cerebelli|=|=|Artéria cerebelar inferior anterior
posterior inferior cerebellar artery:Arteria inferior posterior cerebelli|=|=|=
superior cerebellar artery:Arteria superior cerebelli|=|=|=
anterior inferior pancreaticoduodenal artery:=|Artère pancréaticoduodénale inférieure antérieure|Arteria pancreaticoduodenal inferior anterior|Artéria pancreaticoduodenal inferior anterior
posterior inferior pancreaticoduodenal artery:=|Artère pancréaticoduodénale inférieure postérieure|Arteria pancreaticoduodenal inferior posterior|Artéria pancreaticoduodenal inferior posterior
posterior superior pancreaticoduodenal artery:=|Artère pancréaticoduodénale supérieure postérieure|=|Artéria pancreaticoduodenal superior posterior
inferior pancreaticoduodenal artery:Arteria pancreaticoduodenalis inferior|=|=|=
aortic valve:=|=|=|Valva da aorta
arytenoid cartilage:=|=|Cartílago aritenoides|Cartilagem aritenoide
azygos vein:Vena azygos|=|=|=
bare area of liver:=|Aire nue du foie|=|=
bed nucleus of stria terminalis:Nucleus striae terminalis|Noyau de la strie terminale|Núcleo de la estría terminal|Núcleo da estria terminal
body of lateral ventricle:Pars centralis ventriculi lateralis|Corps du ventricule latéral|=|=
carina of trachea:Carina tracheae|Carène trachéale|=|=
check ligament of lateral rectus:=|Expansion du muscle droit latéral|=|=
choroid:Choroidea|=|=|Corioide
circumflex scapular artery:Arteria circumflexa scapulae|=|=|Artéria circunflexa da escápula
circumflex scapular vein:=|=|=|Veia circunflexa da escápula
claustrum:=|=|Claustro|Claustro
clavicular part of deltoid:=|=|=|Parte clavicular do músculo deltoide
acromial part of deltoid:=|=|=|Parte acromial do músculo deltoide
colic impression of liver:=|Empreinte colique du foie|=|Impressão cólica do fígado
renal impression of liver:=|Empreinte rénale du foie|=|=
duodenal impression of liver:=|=|=|Impressão duodenal do fígado
common carotid artery:Arteria carotis communis|=|=|=
internal carotid artery:Arteria carotis interna|=|=|=
common iliac vein:=|=|Vena ilíaca común|=
external iliac vein:=|=|Vena ilíaca externa|=
external iliac artery:=|=|Arteria ilíaca externa|Artéria ilíaca externa
internal iliac vein:=|=|Vena ilíaca interna|=
common plantar digital arteries:=|Artères digitales plantaires communes|=|Artérias digitais plantares comuns
conus elasticus:=|=|=|Cone elástico
corneoscleral junction:Limbus corneae|Limbe de la cornée|Limbo de la córnea|=
corniculate cartilage:=|Cartilage corniculé|=|=
corona ciliaris:=|=|=|Coroa ciliar
cuboid bone:=|=|=|Osso cuboide
cuneiform cartilage:=|Cartilage cunéiforme|=|=
medial cuneiform bone:=|Os cunéiforme médial|=|=
intermediate cuneiform bone:=|Os cunéiforme intermédiaire|=|=
lateral cuneiform bone:=|Os cunéiforme latéral|=|=
cuneus:=|=|Cúneo|Cúneo
precuneus:=|=|Precúneo|Pré-cúneo
cystic duct:=|=|=|Ducto cístico
pancreatic duct:=|Conduit pancréatique|=|Ducto pancreático
prostatic ducts ():=|=|=|Ductos prostáticos
deep femoral artery:=|=|=|Artéria femoral profunda
descending branch of lateral circumflex femoral artery:Ramus descendens arteriae circumflexae femoris lateralis|Branche descendante de l'artère circonflexe latérale de la cuisse|Rama descendente de la arteria circunfleja femoral lateral|Ramo descendente da artéria circunflexa femoral lateral
lateral circumflex femoral artery:Arteria circumflexa femoris lateralis|Artère circonflexe latérale de la cuisse|=|Artéria circunflexa femoral lateral
descending genicular artery:Arteria descendens genus|=|=|Artéria descendente do joelho
inferior lateral genicular artery:Arteria inferior lateralis genus|Artère inférieure latérale du genou|=|Artéria inferior lateral do joelho
inferior medial genicular artery:Arteria inferior medialis genus|Artère inférieure médiale du genou|=|Artéria inferior medial do joelho
superior lateral genicular artery:=|=|=|Artéria superior lateral do joelho
superior medial genicular artery:=|=|=|Artéria superior medial do joelho
deltoid branch of thoraco-acromial artery:=|=|=|Ramo deltoideo da artéria toracoacromial
acromial branch of thoraco-acromial artery:=|=|=|Ramo acromial da artéria toracoacromial
depressor septi nasi:=|=|=|Músculo abaixador do septo nasal
descending and sigmoid colon:=|=|=|Cólon descendente e sigmoide
sigmoid colon:=|=|=|Cólon sigmoide
dorsal carpal branch of radial artery:Ramus carpalis dorsalis arteriae radialis|=|=|Ramo carpal dorsal da artéria radial
dorsal carpal branch of ulnar artery:Ramus carpalis dorsalis arteriae ulnaris|=|=|Ramo carpal dorsal da artéria ulnar
dorsal metacarpal arteries:Arteriae metacarpales dorsales|=|=|Artérias metacarpais dorsais
dorsal scapular artery:=|=|=|Artéria dorsal da escápula
dorsalis pedis artery:=|=|=|Artéria dorsal do pé
ductus deferens:=|Conduit déférent|=|Ducto deferente
eighth rib:Costa octava|=|=|=
eleventh rib:Costa undecima|=|=|=
fourth rib:Costa quarta|=|=|=
ninth rib:Costa nona|=|=|=
seventh rib:Costa septima|=|=|=
sixth rib:Costa sexta|=|=|=
tenth rib:Costa decima|=|=|=
third rib:Costa tertia|Troisième côte|=|=
twelfth rib:Costa duodecima|=|=|=
ethmoid bone:Os ethmoidale|=|=|Osso etmoide
extensor carpi radialis brevis:Extensor carpi radialis brevis|=|=|Extensor radial curto do carpo
extensor carpi radialis longus:Extensor carpi radialis longus|=|=|Extensor radial longo do carpo
extensor carpi ulnaris:Extensor carpi ulnaris|=|=|Extensor ulnar do carpo
extensor digiti minimi:=|=|=|Extensor do dedo mínimo
extensor digitorum:=|=|=|Extensor dos dedos
extensor digitorum brevis:=|=|=|Músculo extensor curto dos dedos (do pé)
extensor digitorum longus:Extensor digitorum longus|=|Extensor largo de los dedos (del pie)|Extensor longo dos dedos (do pé)
extensor hallucis brevis:Extensor hallucis brevis|=|=|Extensor curto do hálux
extensor hallucis longus:Extensor hallucis longus|=|=|Extensor longo do hálux
extensor indicis:=|=|=|Extensor do indicador
extensor pollicis brevis:Extensor pollicis brevis|=|=|Extensor curto do polegar
extensor pollicis longus:Extensor pollicis longus|=|=|Extensor longo do polegar
external anal sphincter:Sphincter ani externus|Sphincter externe de l'anus|Esfínter externo del ano|Esfíncter externo do ânus
external ear:=|=|=|Orelha externa
femur:=|=|Fémur|=
fibularis tertius:=|=|=|Músculo fibular terceiro
fifth rib:Costa quinta|=|=|=
fibularis brevis:=|=|=|Músculo fibular curto
flexor carpi radialis:Flexor carpi radialis|=|=|Flexor radial do carpo
flexor digitorum brevis:Flexor digitorum brevis|=|Flexor corto de los dedos (del pie)|Flexor curto dos dedos (do pé)
flexor digitorum longus:=|=|Músculo flexor largo de los dedos (del pie)|Flexor longo dos dedos (do pé)
flexor digitorum profundus:Flexor digitorum profundus|=|=|=
flexor digitorum superficialis:Flexor digitorum superficialis|=|=|=
flexor hallucis longus:Flexor hallucis longus|=|=|Flexor longo do hálux
flexor pollicis brevis:Flexor pollicis brevis|=|=|=
flexor pollicis longus:Flexor pollicis longus|=|=|Flexor longo do polegar
flexor retinaculum of wrist:Retinaculum musculorum flexorum manus|=|=|=
first metacarpal bone:Os primum metacarpi|Premier os métacarpien|Primer hueso metacarpiano|Primeiro osso metacarpal
second metacarpal bone:=|Deuxième os métacarpien|=|Segundo osso metacarpal
third metacarpal bone:=|Troisième os métacarpien|=|Terceiro osso metacarpal
fourth metacarpal bone:=|Quatrième os métacarpien|=|Quarto osso metacarpal
fifth metacarpal bone:=|Cinquième os métacarpien|=|Quinto osso metacarpal
first metatarsal bone:=|=|=|Primeiro osso metatarsal
second metatarsal bone:=|Deuxième os métatarsien|=|Segundo osso metatarsal
third metatarsal bone:=|Troisième os métatarsien|=|Terceiro osso metatarsal
fourth metatarsal bone:Os quartum metatarsi|Quatrième os métatarsien|=|Quarto osso metatarsal
fifth metatarsal bone:=|Cinquième os métatarsien|=|Quinto osso metatarsal
fovea centralis:=|Fovéa centrale|Fóvea central|Fóvea central
frontal pole:=|=|=|Polo frontal
occipital pole:=|=|=|Polo occipital
temporal pole:=|=|=|Polo temporal
geniohyoid:=|=|=|Músculo gênio-hióideo
glans penis:=|=|=|Glande do pênis
globus pallidus:=|=|=|Globo pálido
gracilis:=|=|=|Músculo grácil
great cardiac vein:Vena cardiaca magna|=|=|Veia cardíaca magna
middle cardiac vein:Vena cardiaca media|=|=|=
small cardiac vein:Vena cardiaca parva|=|=|Veia cardíaca parva
great saphenous vein:=|Grande veine saphène|Vena safena mayor|=
small saphenous vein:=|Petite veine saphène|Vena safena menor|=
habenula:=|=|=|Habênula
hamate:=|Os hamatum|Hueso ganchoso|=
capitate:=|Os capitatum|Hueso grande|=
lunate:=|Os lunatum|Hueso semilunar|=
scaphoid:=|Os scaphoïde|=|=
sphenoid bone:Os sphenoidale|=|Hueso esfenoides|Osso esfenoide
trapezoid:=|Os trapézoïde|=|Osso trapezoide
talus:Talus|=|Astrágalo|Tálus
head of pancreas:=|=|=|Cabeça do pâncreas
hilum of kidney:=|=|=|Hilo renal
hilum of lung:=|=|Hilio del pulmón|Hilo do pulmão
hilum of spleen:=|=|Hilio del bazo|Hilo do baço
humeral head of flexor carpi ulnaris:Caput humerale musculi flexoris carpi ulnaris|=|=|Cabeça umeral do flexor ulnar do carpo
ulnar head of flexor carpi ulnaris:Caput ulnare musculi flexoris carpi ulnaris|=|=|=
hyoid bone:=|=|=|Osso hioide
ileocolic artery:=|=|Arteria ileocólica|Artéria ileocólica
ileum:=|=|=|Íleo
inferior rectus:Musculus rectus inferior bulbi oculi|=|=|=
superior rectus:Musculus rectus superior bulbi oculi|=|=|=
medial rectus:Musculus rectus medialis bulbi oculi|=|=|=
inferior thyroid artery:Arteria thyroidea inferior|=|=|Artéria tireóidea inferior
infraspinatus muscle:=|=|=|Músculo infraespinal
supraspinatus:=|=|=|Músculo supraespinal
insula:=|Insula|=|Ínsula
intermediate tendon:=|=|=|Tendão intermédio
internal capsule:=|=|Cápsula interna|=
internal pudendal vein:Vena pudenda interna|=|=|=
interventricular septum:=|=|Tabique interventricular|=
lamina terminalis:=|=|Lámina terminal|Lâmina terminal
lateral crico-arytenoid:Musculus cricoarytenoideus lateralis|=|=|Músculo cricoaritenóideo lateral
posterior crico-arytenoid:=|=|Músculo cricoaritenoideo posterior|Músculo cricoaritenóideo posterior
lateral geniculate body:=|=|=|Corpo geniculado lateral
lateral head of flexor hallucis brevis:Caput laterale musculi flexoris hallucis brevis|=|=|=
medial head of flexor hallucis brevis:Caput mediale musculi flexoris hallucis brevis|=|=|=
lateral thyrohyoid ligament:Ligamentum thyrohyoideum laterale|=|=|=
median thyrohyoid ligament:Ligamentum thyrohyoideum medianum|=|=|=
median cricothyroid ligament:Ligamentum cricothyroideum medianum|=|=|=
lateral tarsal artery:Arteria tarsalis lateralis|=|=|Artéria tarsal lateral
latissimus dorsi:=|=|=|Músculo latíssimo do dorso
lens:=|=|Cristalino|=
levator palpebrae superioris:=|=|=|Levantador da pálpebra superior
limen insulae:=|=|Limen de la ínsula|Limiar da ínsula
linea alba:=|=|Línea alba|Linha alba
longissimus capitis:=|=|=|Músculo longuíssimo da cabeça
main bronchus:=|=|Bronquio principal|=
major alar cartilage:=|=|=|Cartilagem alar maior
marginal artery:Arteria marginalis coli|Artère marginale du côlon|=|Artéria marginal do colo
maxilla:=|Maxillaire|Maxilar|Maxila
medial head of triceps brachii:Caput mediale musculi tricipitis brachii|=|=|=
medulla oblongata:=|Moelle allongée|Bulbo raquídeo (médula oblongada)|Bulbo (medula oblonga)
mesosalpinx:=|Mésosalpinx|Mesosálpinx|Mesossalpinge
mesovarium:=|=|=|Mesovário
middle colic vein:=|=|Vena cólica media|=
multifidus cervicis:=|=|=|=
musculophrenic artery:Arteria musculophrenica|=|=|=
musculus uvulae:=|Muscle de la luette (uvule)|=|Músculo da úvula
nucleus accumbens:=|=|=|Núcleo accumbens
oblique arytenoid:=|Muscle aryténoïdien oblique|=|=
oblique part of cricothyroid:Pars obliqua musculi cricothyroidei|=|=|=
straight part of cricothyroid:Pars recta musculi cricothyroidei|=|=|=
occipital lobe:=|=|=|=
olfactory bulb:=|=|=|Bulbo olfatório
palatine tonsil:=|=|Amígdala (tonsila) palatina|Tonsila palatina
patella:=|=|Rótula|=
patellar surface of femur:Facies patellaris femoris|Surface patellaire du fémur|Cara rotuliana del fémur|Face patelar do fêmur
patellar ligament:=|=|Ligamento rotuliano|Ligamento da patela
pericallosal artery:=|Artère péricalleuse|Arteria pericallosa|=
pituitary gland:Glandula pituitaria|Glande pituitaire (hypophyse)|Hipófisis|Hipófise
plantar digital veins:=|=|=|Veias digitais plantares
pons:=|=|Puente|Ponte
porta hepatis:=|=|Porta hepatis|Porta do fígado
postcentral gyrus (primary somatosensory cortex):Gyrus postcentralis (cortex somatosensorius primarius)|=|=|=
precentral gyrus:Gyrus precentralis|=|=|Giro pré-central
precentral gyrus (primary motor cortex):Gyrus precentralis (cortex motorius primarius)|=|=|Giro pré-central (córtex motor primário)
precommunicating part of posterior cerebral artery:Pars precommunicalis arteriae cerebri posterioris|=|=|=
posterior cruciate ligament:Ligamentum cruciatum posterius|=|=|=
psoas major:=|=|=|Psoas maior
renal pelvis:=|Bassinet (pelvis rénal)|=|=
rhomboid major:=|=|=|Músculo romboide maior
rhomboid minor:=|=|=|Músculo romboide menor
gluteus minimus:=|=|Músculo glúteo menor|=
gluteus maximus:=|=|Músculo glúteo mayor|=
short head of biceps brachii:=|=|Cabeza corta del músculo bíceps braquial|=
serratus posterior inferior:=|=|=|Músculo serrátil posterior inferior
serratus posterior superior:=|=|=|Músculo serrátil posterior superior
semispinalis capitis:=|=|=|Músculo semiespinal da cabeça
semispinalis thoracis:=|=|=|Músculo semiespinal do tórax
spinalis cervicis:=|=|=|Músculo espinal do pescoço
spinalis thoracis:=|=|Músculo espinoso del tórax|Músculo espinal do tórax
spleen:Splen|=|=|=
splenic artery:=|=|=|Artéria esplênica
stria terminalis:=|=|Estría terminal|Estria terminal
subclavian vein:=|Veine subclavière|=|Veia subclávia
substantia nigra:=|=|=|Substância negra
superficial head of flexor pollicis brevis:Caput superficiale musculi flexoris pollicis brevis|=|=|=
superior mesenteric artery:Arteria mesenterica superior|=|=|=
superior ophthalmic vein:=|=|Vena oftálmica superior|Veia oftálmica superior
superior ulnar collateral artery:=|Artère collatérale ulnaire supérieure|=|Artéria colateral ulnar superior
supinator:=|=|=|Supinador
sternothyroid:Musculus sternothyroideus|=|=|=
testis:=|=|=|Testículo
tentorium cerebelli:=|=|=|Tentório do cerebelo
tentorium cerebelli (half):=|=|=|Tentório do cerebelo
thalamus:=|=|=|Tálamo
thyro-arytenoid:Musculus thyroarytenoideus|=|=|Músculo tireoaritenóideo
thyro-epiglottic ligament:Ligamentum thyroepiglotticum|=|=|=
thyrocervical trunk:Truncus thyrocervicalis|=|=|=
thyrohyoid:Musculus thyrohyoideus|=|=|Músculo tireo-hióideo
thyrohyoid membrane:Membrana thyrohyoidea|=|=|Membrana tireo-hióidea
thyroid cartilage:Cartilago thyroidea|=|Cartílago tiroides|Cartilagem tireóidea
trachea:=|=|=|Traqueia
transverse cervical artery:Arteria transversa cervicis|Artère transverse du cou|Arteria cervical transversa|=
transverse mesocolon:=|=|=|Mesocolo transverso
tuber cinereum:=|=|=|Túber cinéreo
umbilical vein:=|Veine ombilicale|=|=
umbilical artery (1):=|=|=|=
zona incerta:=|=|=|=
second posterior intercostal artery:Arteria intercostalis posterior secunda|=|=|=
capsule of lymph node:=|Capsule d'un nœud lymphatique|=|=
medulla of lymph node:=|Médulla d'un nœud lymphatique|=|=
extensor retinaculum of wrist:=|=|=|=
middle hepatic vein:Vena hepatica intermedia|Veine hépatique intermédiaire|Vena hepática intermedia|Veia hepática intermédia
hepatic vein:Vena hepatica dextra|Veine hépatique droite|Vena hepática derecha|Veia hepática direita
superior lingular vein:Vena lingularis superior|Veine lingulaire supérieure|Vena lingular superior|Veia lingular superior
inferior lingular vein:Vena lingularis inferior|Veine lingulaire inférieure|Vena lingular inferior|Veia lingular inferior'''
ADD={'cervical plexus (loops of C1–C4)':('Plexus cervicalis','Plexus cervical','Plexo cervical','Plexo cervical'),'lesser occipital nerve':('Nervus occipitalis minor','Nerf petit occipital','Nervio occipital menor','Nervo occipital menor'),
'great auricular nerve':('Nervus auricularis magnus','Nerf grand auriculaire','Nervio auricular mayor','Nervo auricular magno'),'transverse cervical nerve':('Nervus transversus colli','Nerf transverse du cou','Nervio transverso del cuello','Nervo cervical transverso'),
'supraclavicular nerves':('Nervi supraclaviculares','Nerfs supraclaviculaires','Nervios supraclaviculares','Nervos supraclaviculares'),'ansa cervicalis':('Ansa cervicalis','Anse cervicale','Asa cervical','Alça cervical')}
R={}
for l in T.split('\n'):
    b,v=l.split(':',1); R[b]=v.split('|'); assert len(R[b])==4,l
base=lambda k:re.sub(r'\s*\((a|b|c)\)$','',re.sub(r'\s+',' ',re.sub(r'\b(left|right)\b ?','',k,flags=re.I)).strip().lower())
used=set(); n=0; AB=[(r'^aa\. ','Arteriae '),(r'^vv\. ','Venae '),(r'^mm\. ','Musculi '),(r'^rr\. ','Rami '),(r'^a\. ','Arteria '),(r'^v\. ','Vena '),(r'^m\. ','Musculus '),(r'^r\. ','Ramus ')]
for k,v in N.items():
    b=base(k); w=list(v)
    if b in R and not(b=='hepatic vein' and 'left' in k.lower()):
        used.add(b); w[:4]=[x if y=='=' else y for x,y in zip(w[:4],R[b])]
    if b=='hepatic vein' and 'left' in k.lower(): w[:4]=['Vena hepatica sinistra','Veine hépatique gauche','Vena hepática izquierda','Veia hepática esquerda']
    if b=='hepatic vein' and len(w)>4: w[4]=''
    if w[0]:
        for p,q in AB: w[0]=re.sub(p,q,w[0])
        w[0]=w[0][0].upper()+w[0][1:]
    if w!=v: n+=1; N[k]=w
M=json.load(open('data/manifest.json'))['parts']+json.load(open('data-female/manifest.json'))['parts']
for p in M:
    b=re.sub(r'\s+',' ',re.sub(r'\b(left|right)\b ?','',p['n'],flags=re.I)).strip().lower()
    for q,v in ADD.items():
        if b==q.lower() and p['n'] not in N: N[p['n']]=list(v)+['r' if 'right' in p['n'].lower() else 'l']; n+=1
json.dump(N,open(F,'w'),ensure_ascii=False,separators=(',',':')); print('changed',n,'unused rules',sorted(set(R)-used))
