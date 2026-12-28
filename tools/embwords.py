"""Writes embwords.js: which chapter of the Embryology Atlas (#structure=) belongs to a structure, with the matching lecture of the Histology Atlas and scene of the Radiology Atlas.
usage: embwords.py <folder of the Embryology Atlas>   (the list of structures is data-embryo/structures.json of that atlas)"""
import json,sys
S=json.load(open(sys.argv[1]+'/data-embryo/structures.json'))['S']
o={s['id']:[s['en'],s['ar'],s['h'][0] if s.get('h') else '',s['h'][1] if s.get('h') else '',s['r'][0] if s.get('r') else '',s['r'][1] if s.get('r') else ''] for s in S}
R=[ # first match wins; the name is in lower case, without the side
('hindbrain',r'nucle(us|i) of (the )?(left |right )?(trigeminal|abducens|facial|vestibulocochlear|glossopharyngeal|vagus|hypoglossal) nerve'),('spinalcord',r'coccygeal (spinal )?nerve'),('genitalia',r'vestibule of (the )?vagina|mons pubis'),
('brain',r'gyrus|sulcus of'),('genitalia',r'greater vestibular|bulb of (the )?vestibule|vestibular bulb'),('hindbrain',r'vestibular nucle|vestibulospinal|falx cerebelli'),
('liver',r'(surface|impression|lobe|hilum) of (the )?liver'),('spleen',r'(surface|hilum) of (the )?spleen'),('colon',r'flexure of (the )?colon|(splenic|hepatic) flexure'),('larynx',r'conus elasticus'),('skin',r'\bhair\b'),
('testis',r'^seminal|(appendix|tunica|process).*(testis|epididymis|vaginalis)'),('prostate',r'prostatic utricle|utricle of prost'),
('ventricles',r'lateral ventricle|third ventricle|fourth ventricle|cerebral aqueduct|choroid plexus|interventricular foramen|ventricular system|septum pellucidum|central canal'),
('hindbrain',r'cerebell|\bpons\b|pontine|medulla oblongata|midbrain|brain ?stem|vermis|(?<!seminal )colliculus|cerebral peduncle|tegmentum|\bolive\b|dentate nucleus|substantia nigra|red nucleus'),
('pituitary',r'pituitar|hypophys|infundibulum of (the )?(neuro|hypo)|diaphragma sellae'),
('eye',r'\beye|eyeball|retina\b|cornea|\biris\b|\blens\b|sclera|vitreous|choroid$|ciliary body|optic (nerve|disc|chiasm|tract)|eyelid|lacrimal|conjunctiva|\borbit(?!o)'),
('middleear',r'tympan|malleus|incus|stapes|stapedius|auditory tube|pharyngotympanic|auricle(?! of (left|right) atrium)|external acoustic|\bhelix\b|tragus|concha of auricle|epitympan|mastoid antrum'),
('ear',r'cochlea|vestibul(e|ar|ocochlear)(?!.*(vagina|mouth|oral))|semicircular|labyrinth|^utricle|^saccule|internal acoustic|endolymph|spiral ganglion'),
('nose',r'\bnas(al|o)|nose|nostril|\bconcha\b|meatus of nose|ethmoid|paranasal|maxillary sinus|frontal sinus|sphenoidal sinus|vomer|choana'),
('palate',r'palat|uvula(?! vesicae)'),('teeth',r'tooth|teeth|molar|incisor|canine|dental|gingiv'),
('salivary',r'parotid|submandibular (gland|duct)|sublingual (gland|duct)|salivary'),
('tongue',r'tongue|lingu(al|ae)(?! (artery|vein|nerve|gyrus))|glossus|circumvallate|vallate|foramen c(a)?ecum of|genioglossus'),
('parathyroid',r'parathyroid'),('thyroid',r'^thyroid gland|lobe of thyroid|isthmus of thyroid|pyramidal lobe|thyroglossal'),
('thymus',r'thym(us|ic)'),('larynx',r'laryn|thyroid cartilage|cricoid|arytenoid|epiglott|vocal|glottis|corniculate|cuneiform cartilage'),
('trachea',r'trachea|bronch|carina'),('lungs',r'\blungs?\b|pulmonary (lobe|segment)|lingula of|alveol(ar|i)(?!.*(artery|nerve|process|vein))|bronchopulm'),
('pleura',r'pleura|pericard'),('diaphragm',r'diaphragm|crus of dia|central tendon'),
('pulmonary',r'pulmonary (trunk|arter|vein)|ligamentum arteriosum|ductus arteriosus'),
('heart',r'\bheart\b|\batri(um|a)\b|auricle of|ventricle|mitral|tricuspid|(aortic|pulmonary|semilunar) valve|papillary muscle|chorda|interatrial|interventricular septum|oval fossa|fossa ovalis|coronary (arter|sinus)|sinu-?atrial|atrioventricular|myocard|endocard|crista terminalis|pectinate'),
('aorta',r'\baort|brachiocephalic trunk|common carotid|subclavian artery'),('veins',r'vena cava|azygos|brachiocephalic vein|common iliac vein|portal vein|cardinal vein'),
('spleen',r'\bspleen|\bsplenic'),('lymph',r'lymph|thoracic duct|cisterna chyli|tonsil'),
('esophagus',r'o?esophag'),('stomach',r'stomach|\bgastric|pylorus|pyloric (canal|antrum|sphincter)|cardia of'),('duodenum',r'duoden'),('anal',r'\brect(um|al)\b|\banal\b|\banus\b|sphincter ani|puborectalis|pectinate line'),
('midgut',r'jejun|\bile(um|al)\b|small intestine|meckel|superior mesenteric artery'),('colon',r'colon|colic|c(a)?ec(um|al)|appendi|large intestine|taenia'),
('bile',r'gall ?bladder|bile|cystic (duct|artery)|hepatic duct|biliary'),('pancreas',r'pancrea'),('liver',r'\bliver\b|hepat|falciform lig|round ligament of liver|caudate lobe|quadrate lobe|porta hepatis'),
('mesentery',r'mesenter(y|ies)|oment|perito|mesocol|lesser sac'),
('suprarenal',r'suprarenal|adrenal'),('ureter',r'ureter'),('kidney',r'kidney|renal|nephr|glomerul'),('bladder',r'urinary bladder|\bbladder\b|urethra|trigone of|urachus|vesic'),
('prostate',r'prostat'),('genitalia',r'penis|clitor|labi(um|a) (maj|min)|scrotum|vulva|corpus (cavern|spong)|greater vestibular|glans'),
('testis',r'testi|epididym|deferens|seminal|spermatic|gubernac'),('ovary',r'ovar'),('uterus',r'uter(us|ine)|broad ligament|fallopian|cervix|round ligament of uterus|fimbria(e)? of (ut|ov)'),('vagina',r'vagina(?!l (process|branch))'),
('breast',r'breast|mammary (gland|areola)|nipple|areola|lactifer'),
('spinalcord',r'spinal cord|(dorsal|ventral) root of|^(left |right )?[ctls]\d+ spinal nerve|segment of cord|conus medullaris|filum|cauda equina|denticulate'),
('ganglia',r'gangli|sympathetic|cranial nerve|\b(oculomotor|trochlear|trigeminal|abducent|facial|vagus|glossopharyngeal|hypoglossal|accessory|olfactory) nerve'),
('brain',r'\bbrain\b|cerebr|gyrus|sulcus of|cortex|thalam|corpus callosum|hippocamp|insula|putamen|caudate|pallid|capsule of brain|internal capsule|fornix|amygdal|\blobe\b|cuneus|operculum'),
('pharynx',r'phary|^hyoid|stylohyoid|styloid process|stylo(hyoid|pharyng|gloss)|digastric'),
('vertebrae',r'vertebra|\batlas\b|\baxis\b|sacrum|coccy|intervertebral|odontoid|dens\b|spinous process'),('ribs',r'\brib\b|\bribs\b|costal cart|sternum|manubrium|xiphoid'),
('skull',r'skull|frontal bone|parietal bone|occipital bone|temporal bone|sphenoid|\bmaxilla\b|mandible|zygomatic bone|fontanel|suture|clivus|petrous|mastoid (process|air|cells)'),
('hip',r'hip joint|hip bone|acetabul|ilium|ischium|pubi[cs]|\bknee joint|glenohumeral|elbow joint|synovial'),
('limbs',r'femur|tibia|fibula|patella|humerus|\bradius\b|\bulna\b|clavicle|scapula|carpal|tarsal|phalan|talus|calcaneus|scaphoid|lunate|triquetr|pisiform|trapezi|capitate|hamate|cuboid|cuneiform bone|navicular'),
('skin',r'\bskin\b|hair|\bnail|sebaceous|sweat|epiderm|dermis')]
assert all(k in o for k,_ in R),[k for k,_ in R if k not in o]
TAIL = r"""];
// a vessel, nerve, muscle or node is only linked where that chapter is about it
const ONLY = { muscles: ['tongue', 'palate', 'pharynx', 'larynx', 'eye', 'diaphragm', 'anal', 'middleear', 'heart'], arteries: ['aorta', 'pulmonary', 'heart'], veins: ['veins', 'pulmonary', 'heart'], nerves: ['ganglia', 'spinalcord', 'brain', 'hindbrain'], lymph: ['lymph', 'spleen', 'thymus'], fascia: ['mesentery', 'pleura'], joints: ['hip', 'vertebrae', 'ribs', 'skull', 'larynx'], variants: [], photo: [], marks: [], micro: [], skin: ['skin', 'breast'] };
export const embOf = (n, g) => {
  if (/neuron:|→/.test(n)) return null; const s = n.toLowerCase(), b = s.replace(/\s*\([^)]*\)/g, '').trim(), q = R.find(([, r]) => r.test(s)), vas = /arter|vein|sinus\b|cistern/.test(b), nv = /nerve$|nerve with /.test(b) && !/nucle/.test(b);   // vessels and nerves of the brain have no place in the chapter on the brain itself
  const k = g === 'lymph' && /\bnodes?\b/.test(s) ? 'lymph' : !q ? null : /^(brain|hindbrain)$/.test(q[0]) && (vas || nv) ? (nv ? 'ganglia' : null) : q[0];
  if (ONLY[g]) return ONLY[g].includes(k) ? k : g === 'muscles' ? 'muscle' : null; return k || (g !== 'brain' || vas ? null : nv ? 'ganglia' : 'brain');
};
"""
open('embwords.js','w').write("// 3D Anatomy Atlas - (c) Prof. Hesham N. Mustafa - program code: AGPL-3.0\n/* Structure -> chapter of the Embryology Atlas, with the lecture of the Histology Atlas and the scene of the Radiology Atlas for the same organ. Written by tools/embwords.py */\nexport const EMB = "+json.dumps(o,ensure_ascii=False,separators=(',',':'))+";\nconst R = ["+',\n'.join(f"['{k}', /{r}/]" for k,r in R)+TAIL)
print(len(R))
