# old term (regex, case-insensitive) -> current term (Terminologia Anatomica 2nd ed. English names, as used in Gray's / Moore)
T=[(r'innominate (artery|a\.)','brachiocephalic trunk'),(r'innominate veins?','brachiocephalic vein'),(r'innominate bone','hip bone'),(r'internal mammary','internal thoracic'),
(r'external maxillary (artery|a\.)','facial artery'),(r'internal maxillary (artery|a\.)','maxillary artery'),(r'anterior facial vein','facial vein'),(r'posterior facial vein','retromandibular vein'),
(r'hypogastric (artery|a\.|vein|v\.)','internal iliac artery / vein'),(r'peroneal|peroneus','fibular / fibularis'),(r'lateral popliteal nerve','common fibular nerve'),(r'medial popliteal nerve','tibial nerve'),
(r'anterior tibial nerve','deep fibular nerve'),(r'musculocutaneous nerve of (the )?leg','superficial fibular nerve'),(r'(acoustic|auditory|statoacoustic) nerve','vestibulocochlear nerve'),
(r'semilunar ganglion|gasserian ganglion','trigeminal ganglion'),(r'sphenopalatine ganglion','pterygopalatine ganglion'),(r'astragalus','talus'),(r'os calcis','calcaneus'),(r'\\bmalar\\b','zygomatic'),
(r'\bvolar','palmar'),(r'greater multangular','trapezium'),(r'lesser multangular','trapezoid'),(r'fallopian tube','uterine tube'),(r'vas deferens','ductus deferens'),(r'bicuspid valve','mitral valve'),
(r'sacrospinalis','erector spinae'),(r"poupart'?s ligament",'inguinal ligament'),(r'ansa hypoglossi','ansa cervicalis'),(r'inferior dental','inferior alveolar'),(r'(internal|external) spermatic (artery|a\.)','testicular artery (internal) / cremasteric artery (external)'),
(r'ductus choledochus|common bile duct','bile duct'),(r'eustachian tube','pharyngotympanic (auditory) tube'),(r'sylvian fissure|fissure of sylvius|lateral (cerebral )?fissure','lateral sulcus'),(r'fissure of rolando|central fissure','central sulcus'),
(r'island of reil','insula'),(r'foramen of monro','interventricular foramen'),(r'aqueduct of sylvius','cerebral aqueduct'),(r'restiform body','inferior cerebellar peduncle'),(r'brachium conjunctivum','superior cerebellar peduncle'),
(r'brachium pontis','middle cerebellar peduncle'),(r'lenticular nucleus','lentiform nucleus'),(r'flexor digitorum sublimis','flexor digitorum superficialis'),(r'extensor digitorum communis','extensor digitorum'),
(r'extensor digiti quinti( proprius)?','extensor digiti minimi'),(r'extensor indicis proprius','extensor indicis'),(r'(abductor|flexor|opponens) digiti quinti','… digiti minimi'),(r'quadratus labii superioris','levator labii superioris'),(r'quadratus labii inferioris','depressor labii inferioris'),
(r'\btriangularis\b','depressor anguli oris'),(r'\bcaninus\b','levator anguli oris'),(r'external pterygoid','lateral pterygoid'),(r'internal pterygoid','medial pterygoid'),(r'sternomastoid','sternocleidomastoid'),
(r'scalenus anticus','scalenus anterior'),(r'scalenus posticus','scalenus posterior'),(r'(long|greater|internal) saphenous','great saphenous'),(r'(short|lesser|external) saphenous','small saphenous'),
(r'transverse scapular','suprascapular'),(r'(inferior|middle|superior) hemorrhoidal','(inferior / middle / superior) rectal'),(r"stens[eo]n'?s duct|duct of stens[eo]n",'parotid duct'),(r"wharton'?s duct",'submandibular duct'),(r'submaxillary','submandibular'),
(r'cisterna magna','posterior cerebellomedullary cistern'),(r'vein of galen','great cerebral vein'),(r'circle of willis','cerebral arterial circle'),(r'torcular( herophili)?','confluence of sinuses'),(r'lateral sinus','transverse sinus'),
(r'hypophysis','pituitary gland'),(r'thyreoid','thyroid'),(r'external auditory meatus','external acoustic meatus'),(r'internal auditory meatus','internal acoustic meatus'),(r'transversalis fascia','transversalis fascia (unchanged)'),
(r'obturator membrane','obturator membrane (unchanged)'),(r'ligamentum teres hepatis','round ligament of liver'),(r'lesser sac','omental bursa'),(r'foramen of winslow|epiploic foramen','omental foramen'),(r'ampulla of vater','hepatopancreatic ampulla'),
(r'duct of wirsung','pancreatic duct'),(r'duct of santorini','accessory pancreatic duct'),(r"bartholin'?s gland",'greater vestibular gland'),(r"cowper'?s gland",'bulbo-urethral gland'),(r'pouch of douglas|cul-de-sac','recto-uterine pouch'),
(r"scarpa'?s fascia",'membranous layer of superficial fascia'),(r"colles'? fascia",'superficial perineal fascia'),(r"hunter'?s canal",'adductor canal'),(r"scarpa'?s triangle",'femoral triangle'),(r'tensor fasciae? latae?','tensor fasciae latae (unchanged)'),
(r'anterior crural nerve','femoral nerve'),(r'circumflex nerve','axillary nerve'),(r'musculospiral nerve','radial nerve'),(r'(dorsal|posterior) interosseous nerve','posterior interosseous nerve (unchanged)'),(r'internal cutaneous nerve','medial cutaneous nerve'),
(r'external cutaneous nerve','lateral cutaneous nerve'),(r'spinal accessory nerve','accessory nerve'),(r'pneumogastric','vagus nerve'),(r'semilunar cartilage','meniscus'),(r'crucial ligament','cruciate ligament'),(r'ligamentum patellae','patellar ligament'),
(r'bulbus oculi','eyeball'),(r'mitral cells','mitral cells (unchanged)'),(r'corpora quadrigemina','superior and inferior colliculi (tectal plate)'),(r'optic thalamus','thalamus'),(r'gyrus fornicatus','cingulate gyrus'),(r'uncinate gyrus','uncus'),
(r'hippocampal gyrus','parahippocampal gyrus'),(r'anterior central gyrus','precentral gyrus'),(r'posterior central gyrus','postcentral gyrus'),(r'ascending frontal (gyrus|convolution)','precentral gyrus'),(r'ascending parietal (gyrus|convolution)','postcentral gyrus'),
(r'tuber cinereum','tuber cinereum (unchanged)'),(r'pituitary body','pituitary gland'),(r'pineal body','pineal gland'),(r'vermiform process','appendix'),(r'iliac colon|pelvic colon','sigmoid colon'),
(r'hepatic flexure','right colic flexure'),(r'splenic flexure','left colic flexure'),(r'lienal','splenic'),(r'\blien\b','spleen'),(r'ventriculus','stomach'),(r'gastrolienal','gastrosplenic'),(r'phrenicocolic','phrenicocolic (unchanged)'),
(r'thyroid axis','thyrocervical trunk'),(r'anonyma','brachiocephalic'),(r'profunda femoris','deep artery of thigh (profunda femoris)')]
T+=[(r'foramen of magendie','median aperture of fourth ventricle'),(r'foram(en|ina) of luschka','lateral aperture of fourth ventricle'),(r"meckel'?s cave",'trigeminal cave'),(r"buck'?s fascia",'deep fascia of penis'),
(r"tenon'?s capsule",'fascial sheath of eyeball'),(r"alcock'?s canal",'pudendal canal'),(r'canal of schlemm','scleral venous sinus'),(r'bundle of his','atrioventricular bundle'),(r"glisson'?s capsule",'fibrous capsule of liver'),
(r'great anastomotic vein|vein of trolard','superior anastomotic vein'),(r'vein of labb[eé]','inferior anastomotic vein'),(r'internal auditory artery','labyrinthine artery'),(r'(anterior|transverse) carpal ligament','flexor retinaculum'),
(r'ligament of wrisberg','posterior meniscofemoral ligament'),(r'ligament of mackenrodt|of mackenrodt','cardinal (transverse cervical) ligament'),(r"horner'?s muscle",'lacrimal part of orbicularis oculi'),(r'anterior metacarpal artery','palmar metacarpal artery'),
(r'artery of drummond|of drummond','marginal artery of colon'),(r'foramen of vesalius','sphenoidal emissary foramen'),(r'recurrent artery of heubner|artery of heubner','distal medial striate artery'),(r'medial cerebral artery','middle cerebral artery (as written in the source: medial)')]
T=[t for t in T if '(unchanged)' not in t[1]]

# ---- second pass (23 Dec): terms found by matching every legend against the reference books ----
T+=[(r'descending branch (of )?(the )?hypoglossal nerve|descendens hypoglossi','superior root of ansa cervicalis'),(r'descendens cervicalis','inferior root of ansa cervicalis'),
(r'dorsal interosseous artery','posterior interosseous artery'),(r'(superior|inferior) semilunar lob(e|ule)','superior / inferior semilunar lobule (crus I / crus II of ansiform lobule)'),
(r'horizontal cerebellar sulcus','horizontal fissure of cerebellum'),(r'(superior|inferior) oblique capitis','obliquus capitis superior / inferior'),
(r'(major|minor) posterior rectus capitis','rectus capitis posterior major / minor'),(r'angular head of (the )?(levator|quadratus) labii superioris','levator labii superioris alaeque nasi'),
(r'infraorbital head of (the )?(levator|quadratus) labii superioris','levator labii superioris'),(r'zygomatic head of (the )?(levator|quadratus) labii superioris','zygomaticus minor'),
(r'metacarpotrapezial joint','carpometacarpal joint of thumb'),(r'dorsal sacroiliac ligament','posterior sacroiliac ligament'),(r'ventral sacroiliac ligament','anterior sacroiliac ligament'),
(r'pubic arcuate ligament|arcuate pubic ligament','inferior pubic ligament'),(r'cupula pleurae|cupula of (the )?pleura','cervical pleura (dome of pleura)'),
(r'anterior lateral thoracic nerve|lateral anterior thoracic nerve','lateral pectoral nerve'),(r'anterior medial thoracic nerve|medial anterior thoracic nerve','medial pectoral nerve'),
(r'cubital joint','elbow joint'),(r'mesosigmoid( colon)?','sigmoid mesocolon'),(r'collateral ligament of (the )?fibula','fibular (lateral) collateral ligament'),(r'collateral ligament of (the )?tibia','tibial (medial) collateral ligament'),
(r'dorsal medial cutaneous nerve','medial dorsal cutaneous nerve'),(r'dorsal intermediate cutaneous nerve','intermediate dorsal cutaneous nerve'),(r'dorsal lateral cutaneous nerve','lateral dorsal cutaneous nerve'),
(r'lumbodorsal fascia','thoracolumbar fascia'),(r'lambdoidal','lambdoid'),(r'vertebral (margin|border) of (the )?scapula','medial border of scapula'),(r'axillary (margin|border) of (the )?scapula','lateral border of scapula'),
(r'antebrachial interosseous membrane','interosseous membrane of forearm'),(r'superior fascia of (the )?urogenital diaphragm','(older concept) fascia on the upper side of the deep perineal muscles; the "urogenital diaphragm" is now described as the deep perineal pouch'),
(r'inferior fascia of (the )?urogenital diaphragm','perineal membrane'),(r'urogenital diaphragm','deep perineal pouch and perineal membrane (older concept: urogenital diaphragm)'),
(r'petrosal part of (the )?temporal bone','petrous part of temporal bone'),(r'(major|greater) superficial petrosal nerve','greater petrosal nerve'),(r'(minor|lesser) superficial petrosal nerve','lesser petrosal nerve'),
(r'jugular ganglion of (the )?vagus( nerve)?','superior ganglion of vagus nerve'),(r'nodose ganglion','inferior ganglion of vagus nerve'),(r'petrosal ganglion','inferior ganglion of glossopharyngeal nerve'),
(r'nutritive foramen','nutrient foramen'),(r'mammary bod(y|ies)','mammillary body','Head'),(r'mammary body','body of breast (glandular tissue of the mammary gland)','Thorax'),(r'interparietal sulcus','intraparietal sulcus'),(r'median eminence (of )?(the )?rhomboid fossa','medial eminence of rhomboid fossa'),
(r'area acustica','vestibular area'),(r'capitulum of (the )?(malleus|stapes)','head of malleus / stapes'),(r'capitulum of (the )?(fibula|radius|ulna|mandible)','head of fibula / radius / ulna / mandible'),
(r'(superior|inferior) vertebral incisure','superior / inferior vertebral notch'),(r'(medial|lateral) ocular angle','medial / lateral angle of eye (canthus)'),
(r'nasal part (of )?(the )?pharynx','nasopharynx'),(r'oral part (of )?(the )?pharynx','oropharynx'),(r'laryngeal part (of )?(the )?pharynx','laryngopharynx'),(r'hamulus of (the )?hamate( bone)?','hook of hamate'),
(r'transverse colli artery|transversa colli','transverse cervical artery'),(r'wing of gr[ae]y matter|ala cinerea','vagal trigone'),(r'superior tarsalis','superior tarsal muscle'),
(r'anterior palatine nerve','greater palatine nerve'),(r'(middle|posterior) palatine nerves?','lesser palatine nerves'),(r'supraspinatus fossa','supraspinous fossa'),(r'infraspinatus fossa','infraspinous fossa'),
(r'crus (of )?(the )?atrioventricular bundle','right / left bundle branch'),(r'major curvature of (the )?stomach','greater curvature of stomach'),(r'minor curvature of (the )?stomach','lesser curvature of stomach'),
(r'medial lumbocostal arch','medial arcuate ligament'),(r'lateral lumbocostal arch','lateral arcuate ligament'),(r'major vestibular gland','greater vestibular gland'),
(r'popliteal arcuate ligament','arcuate popliteal ligament'),(r'major portion of (the )?trigeminal nerve|portio major','sensory root of trigeminal nerve'),(r'minor portion of (the )?trigeminal nerve|portio minor','motor root of trigeminal nerve'),
(r'medial aperture (of )?(the )?fourth ventricle','median aperture of fourth ventricle'),(r'descending root of (the )?trigeminal nerve','spinal tract of trigeminal nerve'),(r'condyloid canal','condylar canal'),
(r'cutaneus colli nerve|cutaneous colli nerve','transverse cervical nerve'),(r'semilunar notch','trochlear notch (of ulna)','Upper'),(r'semilunar notch','mandibular notch','Head'),(r'fatty capsule','perirenal fat capsule (perinephric fat)'),
(r'frontal part (of )?(the )?internal capsule','anterior limb of internal capsule'),(r'occipital part (of )?(the )?internal capsule','posterior limb of internal capsule'),
(r'anterior interosseous muscles?','palmar interosseous muscle','Upper'),(r'anterior common digital arter(y|ies)','common palmar digital artery'),(r'dorsal hand branch of (the )?ulnar nerve','dorsal branch of ulnar nerve'),
(r'superficial anterior branch (of )?(the )?radial artery','superficial palmar branch of radial artery'),(r'deep anterior branch (of )?(the )?ulnar artery','deep palmar branch of ulnar artery'),
(r'anterior carpal branch','palmar carpal branch'),(r'dorsal recurrent ulnar artery','posterior ulnar recurrent artery'),(r'medullary substance','white matter (medullary substance)'),
(r'pyramidal apex|apex of (the )?pyramid of (the )?temporal','apex of petrous part of temporal bone','Head'),(r'great auricular','great auricular (unchanged)')]
T=[t for t in T if '(unchanged)' not in t[1]]
T+=[(r'(external|internal) plate of (the )?(occipital|frontal|parietal) bone','outer / inner table of the skull bone'),(r'parieto ?-?occipital fissure','parieto-occipital sulcus'),(r'calcarine fissure','calcarine sulcus'),
(r'sulcus circularis','circular sulcus of insula'),(r'retroflex fasciculus','fasciculus retroflexus (habenulo-interpeduncular tract)'),(r'intersutural bone','sutural bone'),(r'substantia adamantina','enamel'),
(r'lymph glands?','lymph nodes'),(r'base of (the )?peduncle|basis pedunculi','cerebral crus (crus cerebri)','Head'),(r'fascia colli','cervical fascia'),(r'hyothyroid','thyrohyoid'),(r'epiglottal cartilage','epiglottic cartilage'),
(r'anterior proper digital arter(y|ies)','proper palmar digital artery'),(r'middle anti?brachial cutaneous nerve','medial antebrachial cutaneous nerve (medial cutaneous nerve of forearm)'),
(r'middle brachial cutaneous nerve','medial brachial cutaneous nerve (medial cutaneous nerve of arm)'),(r'dorsal interosseous nerve','posterior interosseous nerve'),(r'junctural tendons?|juncturae tendinum','intertendinous connections'),
(r'collateral carpal ulnar ligament','ulnar collateral ligament of wrist joint'),(r'collateral carpal radial ligament','radial collateral ligament of wrist joint'),(r'vallum of (the )?nail','nail fold'),
(r'ligamentum capitis costae radiatum','radiate ligament of head of rib'),(r'articular capsule genus','knee joint capsule'),(r'trochanter tertius','third trochanter (gluteal tuberosity)'),
(r'hiatus (of )?(the )?facial canal','hiatus for greater petrosal nerve'),(r'jugular incisure','jugular notch'),(r'superior thyroid incisure','superior thyroid notch'),(r'tela chorioidea','tela choroidea'),(r'\bhilus\b','hilum'),
(r'chorioid','choroid'),(r'lumbrical muscle','lumbrical (unchanged)'),(r'posterior palatine nerve','lesser palatine nerve'),(r'cartilaginous acoustic meatus','cartilaginous part of external acoustic meatus'),
(r'malleolar sulcus','malleolar groove'),(r'bulb of (the )?urethra','bulb of penis'),(r'vestibular bulb','bulb of vestibule'),(r'vermiform appendix','appendix'),(r'ligamentum arteriosum','ligamentum arteriosum (unchanged)'),
(r'auditory tube','pharyngotympanic (auditory) tube'),(r'bulbocavernosus','bulbospongiosus'),(r'pubocapsular ligament','pubofemoral ligament'),(r'iliopectineal eminence','iliopubic eminence'),(r'iliopectineal line','pecten pubis / arcuate line'),
(r'tuber ischii|tuberosity of (the )?ischium','ischial tuberosity'),(r'obturator crest','obturator crest (unchanged)'),(r'promontory of sacrum','sacral promontory'),(r'anterior primary (ramus|division)','anterior ramus'),(r'posterior primary (ramus|division)','posterior ramus')]
T=[t for t in T if '(unchanged)' not in t[1]]
T+=[(r'epistrophe(us|i|al)','axis (second cervical vertebra)'),(r'atlantoepistroph\w+','atlanto-axial'),(r'glossopalatin\w+','palatoglossus / palatoglossal'),(r'pharyngopalatin\w+','palatopharyngeus / palatopharyngeal'),
(r'(?:induseum|indusium)(?! griseum)','indusium griseum'),(r'\bcorium\b','dermis'),(r'phrenicolienal','phrenicosplenic'),(r'lumboinguinal nerve','femoral branch of genitofemoral nerve'),(r'roentgenogram','radiograph'),
(r'psalterium','hippocampal commissure (commissure of fornix)'),(r'stratum germinativum','basal layer (stratum basale)'),(r'substantia eburnea','dentine'),(r'sphenomaxillary fossa','pterygopalatine fossa'),
(r'body of luys|luysi','subthalamic nucleus'),(r'monticulus','culmen and declive of cerebellar vermis'),(r'umbilicovesical fascia','umbilical prevesical fascia'),(r'nucleus ruber','red nucleus'),(r'tegmen ventriculi quarti','roof of fourth ventricle')]
# clear spelling / scanning errors in the source text, corrected word by word (list from a vocabulary check against 34 reference books)
TYPO={'ievator':'levator','lessor':'lesser','processs':'process','supeficial':'superficial','papila':'papilla','lattisimus':'latissimus','haitus':'hiatus','ioop':'loop','cerebellomedulary':'cerebellomedullary','medullaiy':'medullary',
'verterbral':'vertebral','tapteum':'tapetum','iamina':'lamina','thalarnus':'thalamus','tubercie':'tubercle','formix':'fornix','conjuctivum':'conjunctivum','dissectd':'dissected','arteiy':'artery','cerebeilar':'cerebellar',
'hippcampal':'hippocampal','oblongota':'oblongata','brachiurn':'brachium','cerebeliar':'cerebellar','betwen':'between','pryamid':'pyramid','selia':'sella','seila':'sella','etlunoidal':'ethmoidal','eliptical':'elliptical',
'substentia':'substantia','anterosposterior':'anteroposterior','sterniocleidomastoid':'sternocleidomastoid','cerebal':'cerebral','lirnbus':'limbus','betweeen':'between','iacrimal':'lacrimal','nasolacrirnal':'nasolacrimal',
'cunjunctiva':'conjunctiva','withing':'within','hyloid':'hyaloid','cornchal':'conchal','brancjes':'branches','rnasseteric':'masseteric','digrastic':'digastric','genoglossus':'genioglossus','prevertibral':'prevertebral',
'lymphathic':'lymphatic','vertebraes':'vertebrae','atias':'atlas','iaterally':'laterally','cartilate':'cartilage','periochondrium':'perichondrium','seceral':'several','carpel':'carpal','ulriar':'ulnar','iumbrical':'lumbrical',
'basiic':'basilic','antibrachal':'antebrachial','antibrachial':'antebrachial','viens':'veins','thoracie':'thoracic','inguinual':'inguinal','ingnuinal':'inguinal','esophagal':'esophageal','eleveated':'elevated','reces':'recess',
'jujenum':'jejunum','cardioesophagal':'cardioesophageal','interolobular':'interlobular','contiguoous':'contiguous','cellac':'celiac','peristalticc':'peristaltic','venacava':'vena cava','masculature':'musculature',
'utereric':'ureteric','hyogastric':'hypogastric','acetabulurn':'acetabulum','althrough':'although','vascual':'vascular','achilis':'Achilles','gastrcnemius':'gastrocnemius','muscie':'muscle','intemediate':'intermediate',
'foamina':'foramina','vertibral':'vertebral','serratys':'serratus','mulitfidus':'multifidus','tubercule':'tubercle','chylli':'chyli','supercilli':'supercilii','bulh':'bulb','lowerpointer':'lower pointer','cavit':'cavity'}

TYPO.update({'u]na':'ulna'})
T+=[(r'occipitalis major nerve','greater occipital nerve'),(r'occipitalis minor nerve','lesser occipital nerve'),(r'occipitalis vein','occipital vein'),(r'occipitalis artery','occipital artery')]
TYPO.update({'venus':'venous'})
T+=[(r'\bclava\b','gracile tubercle'),(r'spinal medulla','spinal cord'),(r'sinus circularis','intercavernous sinuses'),(r'brachium (of )?(the )?inferior quadrigemin\w+','brachium of inferior colliculus'),
(r'brachium (of )?(the )?superior quadrigemin\w+','brachium of superior colliculus'),(r'cerebral auditory aqueduct','cerebral aqueduct'),(r'massa intermedia','interthalamic adhesion'),(r'mesencephalon','midbrain')]
TYPO.update({'hom':'horn'})
T+=[(r'fissura collateralis|collateral fissure','collateral sulcus'),(r'longitudinal fissure \(cerebral\)','longitudinal cerebral fissure'),(r'amygdaloid nucleus','amygdaloid body (amygdala)')]
T+=[(r'dentate fascia|fascia dentata','dentate gyrus'),(r'parolfactory area','subcallosal area (paraolfactory area)')]
T+=[(r'medial frontal gyrus','middle frontal gyrus (the source writes "medial" for the Latin medius = middle)','Head'),(r'medial temporal gyrus','middle temporal gyrus (the source writes "medial" for the Latin medius = middle)','Head')]
T+=[(r'(superior|inferior) quadrigeminal brachium','brachium of superior / inferior colliculus'),(r'taenia thalami','taenia thalami (attachment line of the roof of the third ventricle; still used)')]
T+=[(r'hypothalamic nucleus','subthalamic nucleus (old name: nucleus hypothalamicus, body of Luys; it is not part of the hypothalamus)','Head'),(r'corpus luysi','subthalamic nucleus')]
TYPO.update({'callosurn':'callosum','chorioideum':'choroideum'})
T+=[(r'area parolfactoria','subcallosal area (paraolfactory area)'),(r'substantia perforata anterior','anterior perforated substance')]
T+=[(r'anterior medullary velum','superior medullary velum'),(r'posterior medullary velum','inferior medullary velum'),(r'quadrigeminal plate','tectal plate (lamina tecti)')]
TYPO.update({'oft':'off'})
T+=[(r'nucleus hypothalamicus','subthalamic nucleus (old name; not part of the hypothalamus)')]
T+=[(r'centrum medianum','centromedian nucleus of thalamus'),(r'gyrus cinguli','cingulate gyrus')]
T+=[(r'corpus fornicis','body of fornix'),(r'supracallosal gyrus','indusium griseum (supracallosal gyrus)')]
T+=[(r'molecular stratum','molecular layer'),(r'posterior rhinal fissure','rhinal sulcus')]
T+=[(r'pyramis (?:of )?\[?\(?medullae? oblongata(?:e|ta)?\]?\)?','pyramid of medulla oblongata','Head')]
TYPO.update({'occulomotor':'oculomotor'})
TYPO.update({'ambiguous':'ambiguus'})
T+=[(r'posterior cerebellar incis(?:ure|ura)','posterior cerebellar notch','Head'),(r'calamus scriptorius','calamus scriptorius (inferior, pen-shaped end of the rhomboid fossa; still used)','Head'),(r'genu \(internal\)|genu internal','internal genu of facial nerve','Head'),(r'quadrangular lobe(?!\w)','quadrangular lobule','Head'),(r'descending root \(mesencephalic\)','mesencephalic tract of trigeminal nerve','Head'),(r'median eminence(?! (?:of )?(?:the )?rhomboid)','medial eminence of rhomboid fossa','Head')]
TYPO.update({'brach':'branch'})
T+=[(r'semioval centrum','centrum semiovale','Head'),(r'root arch|root of arch','pedicle of vertebral arch')]
T+=[(r'(?:anterior|posterior|inferior|ant\.) pyramidal surface','surface of the petrous part of the temporal bone','Head'),(r'(?:superior|posterior) pyramidal angle','border of the petrous part of the temporal bone','Head'),(r'mastoid incis(?:ure|ura)','mastoid notch','Head'),(r'frontal tuber(?!\w)','frontal tuber (frontal eminence)','Head'),(r'parietal tuber(?!\w)','parietal tuber (parietal eminence)','Head'),(r'ethmoidal incis(?:ure|ura)','ethmoidal notch of frontal bone','Head'),(r'supraorbital incis(?:ure|ura)','supraorbital notch','Head'),(r'surface malaris','lateral surface of zygomatic bone','Head')]
TYPO.update({'beem':'been','chorioid':'choroid','cochlearform':'cochleariform','ebumea':'eburnea','hiac':'iliac','ilias':'iliac','iymphatici':'lymphatici','lemons':'femoris','ofmyocardium':'of myocardium','petrodinoid':'petroclinoid','plateofpterygoid':'plate of pterygoid','thoracus':'thoracis','thoratrast':'thorotrast','tnmk':'trunk','cartilagenous':'cartilaginous','metatarsophalanx':'metatarsophalangeal','discret':'discrete','induseum':'indusium','epiglottal':'epiglottic','nerved':'nerve','retinary':'retinal'})
T+=[(r'mandibular incis(?:ure|ura)','mandibular notch','Head'),(r'(?:sublingual|submandibular) fovea','fossa (sublingual / submandibular fossa of the mandible)','Head'),(r'nasal incis(?:ure|ura)','nasal notch of maxilla','Head'),(r'lacrimal incis(?:ure|ura)','lacrimal notch of maxilla','Head'),(r'sphenopalatine incis(?:ure|ura)','sphenopalatine notch','Head'),(r'mental spines?','mental spines (genial tubercles)','Head'),(r'serotin(?:us|i)','third molar (wisdom tooth)','Head')]
TYPO.update({'saggital':'sagittal'})
T+=[(r'occipital major nerve','greater occipital nerve'),(r'head of levator labii superioris|angular head|infraorbital head','today three separate muscles: angular head = levator labii superioris alaeque nasi, infraorbital head = levator labii superioris, zygomatic head = zygomaticus minor','Head')]
T+=[(r'\b(?:superior |inferior )?lacrimal ducts?\b','lacrimal canaliculus (superior / inferior)','Head'),(r'\bpalpebra\b','eyelid','Head'),(r'supercilium','eyebrow','Head')]
TYPO.update({'diary':'ciliary','musclar':'muscular','bums':'burns','lacrirnal':'lacrimal','tranverse':'transverse','posteror':'posterior','comu':'cornu','musculocutaneus':'musculocutaneous','lacrimalis':'lacrimal','opthalmic':'ophthalmic'})
T+=[(r'cervical fascia,? \(?external layer\)?|external layer\)? of (?:deep )?cervical fascia','investing (superficial) layer of deep cervical fascia'),(r'cervical fascia \(middle layer\)?|middle layer of cervical fascia','pretracheal layer of deep cervical fascia (muscular part, around the infrahyoid muscles)'),(r'transverse colli vein','transverse cervical vein'),(r'caninus muscle','levator anguli oris muscle')]
TYPO.update({'ther':'the','ofl':'off'})
T+=[(r'(?<!lateral )(?<!medial )anterior thoracic nerves?','lateral and medial pectoral nerves')]
