"""names added in ui107 (third molars, deciduous teeth, costal cartilages 8-10, palpebral and cavernous arteries, internal acoustic meatus) and Arabic texts of the new models"""
import json,re
W='/home/claude/w/Anatomy-Atlas/'; LG='ar la de tr fr es pt it zh ja ko hi vi'.split(); N={l:json.load(open(W+f'data/txt/{l}.json')) for l in LG}; new={l:{} for l in LG}
SD=dict(ar=(' (يمين)',' (يسار)'),de=(' (rechts)',' (links)'),tr=(' (sağ)',' (sol)'),fr=(' (droit)',' (gauche)'),es=(' (derecho)',' (izquierdo)'),pt=(' (direito)',' (esquerdo)'),it=(' (lato destro)',' (lato sinistro)'),zh=('（右）','（左）'),ja=('（右）','（左）'),ko=(' (오른쪽)',' (왼쪽)'),hi=(' (दायाँ)',' (बायाँ)'),vi=(' (phải)',' (trái)'),la=(' (dextra)',' (sinistra)'))
def add(n,s,sided=None):
    q=s.split('|'); q+=['']*(13-len(q)); assert len(q)==13,(len(q),n)
    for g,w in zip(LG,q):
        if not w: 
            if g in('de','tr') and q[1]: w=q[1]
            else: continue
        new[g][n]=w
        for k in (0,1):
            if sided: new[g][sided.replace('@','Right' if k==0 else 'Left').replace('#','right' if k==0 else 'left')]=w+SD[g][k]
TH=dict(ar=('الثانية','الثالثة'),de=('2.','3.'),tr=('2.','3.'),fr=('2e','3e'),es=('2.º','3.er'),pt=('2º','3º'),it=('2º','3º'),zh=('第二','第三'),ja=('第2','第3'),ko=('둘째','셋째'),hi=('दूसरा','तीसरा'),vi=('thứ hai','thứ ba'))
for s in ('Right','Left'):
    for j in ('upper','lower'):
        for l,(a,b) in TH.items():
            v=N[l].get(f'{s} {j} second permanent molar tooth'); assert v and a in v,(l,v); new[l][f'{s} {j} third permanent molar tooth']=v.replace(a,b)
        new['la'][f'{s} {j} third permanent molar tooth']='Dens molaris tertius (serotinus) '+('maxillaris ' if j=='upper' else 'mandibularis ')+('dexter' if s=='Right' else 'sinister')
    for o,n in (('eighth','8'),('ninth','9'),('tenth','10')):
        for l in LG:
            v=N[l].get(f'{s} seventh costal cartilage')
            if v: assert '7' in v; new[l][f'{s} {o} costal cartilage']=v.replace('7',n)
        new['la'][f'{s} {o} costal cartilage']=f"Cartilago costalis {dict(eighth='VIII',ninth='IX',tenth='X')[o]} "+('dextra' if s=='Right' else 'sinistra')
J=dict(upper='العلوي|superior|oberer|üst|supérieur|superior|superior|superiore|上颌|上顎|위|ऊपरी|trên',lower='السفلي|inferior|unterer|alt|inférieur|inferior|inferior|inferiore|下颌|下顎|아래|निचला|dưới')
T=[('central incisor','القاطع المركزي اللبني @|Dens incisivus centralis deciduus @|@ mittlerer Milchschneidezahn|@ santral süt kesici diş|Incisive centrale déciduale @|Incisivo central deciduo @|Incisivo central decíduo @|Incisivo centrale deciduo @|@乳中切牙|@乳中切歯|@젖중심앞니|@ दूध का मध्य कृन्तक|Răng cửa giữa sữa @'),('lateral incisor','القاطع الجانبي اللبني @|Dens incisivus lateralis deciduus @|@ seitlicher Milchschneidezahn|@ lateral süt kesici diş|Incisive latérale déciduale @|Incisivo lateral deciduo @|Incisivo lateral decíduo @|Incisivo laterale deciduo @|@乳侧切牙|@乳側切歯|@젖가쪽앞니|@ दूध का पार्श्व कृन्तक|Răng cửa bên sữa @'),('canine','الناب اللبني @|Dens caninus deciduus @|@ Milcheckzahn|@ süt kanin dişi|Canine déciduale @|Canino deciduo @|Canino decíduo @|Canino deciduo @|@乳尖牙|@乳犬歯|@젖송곳니|@ दूध का रदनक|Răng nanh sữa @'),('first molar','الرحى اللبنية الأولى @|Dens molaris primus deciduus @|@ erster Milchmolar|@ birinci süt azı dişi|Première molaire déciduale @|Primer molar deciduo @|Primeiro molar decíduo @|Primo molare deciduo @|@第一乳磨牙|@第一乳臼歯|@첫째젖어금니|@ दूध का पहला चर्वणक|Răng cối sữa thứ nhất @'),('second molar','الرحى اللبنية الثانية @|Dens molaris secundus deciduus @|@ zweiter Milchmolar|@ ikinci süt azı dişi|Deuxième molaire déciduale @|Segundo molar deciduo @|Segundo molar decíduo @|Secondo molare deciduo @|@第二乳磨牙|@第二乳臼歯|@둘째젖어금니|@ दूध का दूसरा चर्वणक|Răng cối sữa thứ hai @')]
for j in J:
    for n,s in T: s='|'.join((x.replace('@',y))[:1].upper()+x.replace('@',y)[1:] for x,y in zip(s.split('|'),J[j].split('|'))); add(f'{j.capitalize()} deciduous {n}',s.replace('الرحى اللبنية الأولى العلوي','الرحى اللبنية الأولى العلوية').replace('الرحى اللبنية الثانية العلوي','الرحى اللبنية الثانية العلوية').replace('الرحى اللبنية الأولى السفلي','الرحى اللبنية الأولى السفلية').replace('الرحى اللبنية الثانية السفلي','الرحى اللبنية الثانية السفلية'))
add('Upper gum and alveolar process (child)','اللثة العلوية والناتئ السنخي (طفل)'); add('Lower gum and alveolar process (child)','اللثة السفلية والجزء السنخي (طفل)')
add('Superior medial palpebral artery','الشريان الجفني الإنسي العلوي|Arteria palpebralis medialis superior|Obere mediale Lidarterie|Üst medial palpebral arter|Artère palpébrale médiale supérieure|Arteria palpebral medial superior|Artéria palpebral medial superior|Arteria palpebrale mediale superiore|上内侧睑动脉|上内側眼瞼動脈|위안쪽눈꺼풀동맥|ऊपरी अभिमध्य पलक धमनी|Động mạch mi trong trên','@ superior medial palpebral artery')
add('Inferior medial palpebral artery','الشريان الجفني الإنسي السفلي|Arteria palpebralis medialis inferior|Untere mediale Lidarterie|Alt medial palpebral arter|Artère palpébrale médiale inférieure|Arteria palpebral medial inferior|Artéria palpebral medial inferior|Arteria palpebrale mediale inferiore|下内侧睑动脉|下内側眼瞼動脈|아래안쪽눈꺼풀동맥|निचली अभिमध्य पलक धमनी|Động mạch mi trong dưới','@ inferior medial palpebral artery')
add('Superior lateral palpebral artery','الشريان الجفني الوحشي العلوي|Arteria palpebralis lateralis superior|Obere laterale Lidarterie|Üst lateral palpebral arter|Artère palpébrale latérale supérieure|Arteria palpebral lateral superior|Artéria palpebral lateral superior|Arteria palpebrale laterale superiore|上外侧睑动脉|上外側眼瞼動脈|위가쪽눈꺼풀동맥|ऊपरी पार्श्व पलक धमनी|Động mạch mi ngoài trên','@ superior lateral palpebral artery')
add('Inferior lateral palpebral artery','الشريان الجفني الوحشي السفلي|Arteria palpebralis lateralis inferior|Untere laterale Lidarterie|Alt lateral palpebral arter|Artère palpébrale latérale inférieure|Arteria palpebral lateral inferior|Artéria palpebral lateral inferior|Arteria palpebrale laterale inferiore|下外侧睑动脉|下外側眼瞼動脈|아래가쪽눈꺼풀동맥|निचली पार्श्व पलक धमनी|Động mạch mi ngoài dưới','@ inferior lateral palpebral artery')
add('Marginal arterial arcade of upper eyelid (superior palpebral arch)','القوس الشريانية الحافية للجفن العلوي|Arcus palpebralis superior|Oberer Lidrandbogen|Üst göz kapağı marjinal arter arkı|Arcade artérielle marginale de la paupière supérieure|Arcada arterial marginal del párpado superior|Arcada arterial marginal da pálpebra superior|Arcata arteriosa marginale della palpebra superiore|上睑缘动脉弓|上眼瞼の瞼縁動脈弓|위눈꺼풀모서리동맥활|ऊपरी पलक का सीमांत धमनी चाप|Cung động mạch bờ mi trên','Marginal arterial arcade of # upper eyelid (superior palpebral arch)')
add('Peripheral arterial arcade of upper eyelid','القوس الشريانية المحيطية للجفن العلوي|Arcus arteriosus periphericus palpebrae superioris|Oberer peripherer Lidbogen|Üst göz kapağı periferik arter arkı|Arcade artérielle périphérique de la paupière supérieure|Arcada arterial periférica del párpado superior|Arcada arterial periférica da pálpebra superior|Arcata arteriosa periferica della palpebra superiore|上睑周围动脉弓|上眼瞼の周辺動脈弓|위눈꺼풀바깥동맥활|ऊपरी पलक का परिधीय धमनी चाप|Cung động mạch ngoại vi mi trên','Peripheral arterial arcade of # upper eyelid')
add('Marginal arterial arcade of lower eyelid (inferior palpebral arch)','القوس الشريانية الحافية للجفن السفلي|Arcus palpebralis inferior|Unterer Lidrandbogen|Alt göz kapağı marjinal arter arkı|Arcade artérielle marginale de la paupière inférieure|Arcada arterial marginal del párpado inferior|Arcada arterial marginal da pálpebra inferior|Arcata arteriosa marginale della palpebra inferiore|下睑缘动脉弓|下眼瞼の瞼縁動脈弓|아래눈꺼풀모서리동맥활|निचली पलक का सीमांत धमनी चाप|Cung động mạch bờ mi dưới','Marginal arterial arcade of # lower eyelid (inferior palpebral arch)')
for x in '''Meningohypophyseal trunk=الجذع السحائي النخامي|Truncus meningohypophysialis|||Tronc méningo-hypophysaire|Tronco meningohipofisario|Tronco meningo-hipofisário|Tronco meningoipofisario|脑膜垂体干|髄膜下垂体動脈幹|뇌막뇌하수체줄기|मेनिंगो-हाइपोफिसियल ट्रंक|Thân màng não - tuyến yên
Tentorial artery=شريان خيمة المخيخ|Ramus tentorius|||Artère de la tente du cervelet|Arteria tentorial|Artéria tentorial|Arteria tentoriale|小脑幕动脉|小脳テント動脈|천막동맥|टेंटोरियल धमनी|Động mạch lều tiểu não
Dorsal meningeal artery=الشريان السحائي الظهري|Arteria meningea dorsalis|||Artère méningée dorsale|Arteria meníngea dorsal|Artéria meníngea dorsal|Arteria meningea dorsale|脑膜背动脉|背側硬膜動脈|등쪽뇌막동맥|पृष्ठ मेनिंजियल धमनी|Động mạch màng não lưng
Inferior hypophyseal artery=الشريان النخامي السفلي|Arteria hypophysialis inferior|||Artère hypophysaire inférieure|Arteria hipofisaria inferior|Artéria hipofisária inferior|Arteria ipofisaria inferiore|垂体下动脉|下下垂体動脈|아래뇌하수체동맥|अधो पीयूष धमनी|Động mạch tuyến yên dưới
Superior hypophyseal artery=الشريان النخامي العلوي|Arteria hypophysialis superior|||Artère hypophysaire supérieure|Arteria hipofisaria superior|Artéria hipofisária superior|Arteria ipofisaria superiore|垂体上动脉|上下垂体動脈|위뇌하수체동맥|ऊर्ध्व पीयूष धमनी|Động mạch tuyến yên trên
Inferolateral trunk=الجذع السفلي الوحشي|Truncus inferolateralis|||Tronc inféro-latéral|Tronco inferolateral|Tronco inferolateral|Tronco inferolaterale|下外侧干|下外側動脈幹|아래가쪽줄기|अधोपार्श्व ट्रंक|Thân dưới ngoài
Superior branch of the inferolateral trunk=الفرع العلوي للجذع السفلي الوحشي|Ramus superior trunci inferolateralis
Anteromedial branch of the inferolateral trunk=الفرع الأمامي الإنسي للجذع السفلي الوحشي|Ramus anteromedialis trunci inferolateralis
Anterolateral branch of the inferolateral trunk=الفرع الأمامي الوحشي للجذع السفلي الوحشي|Ramus anterolateralis trunci inferolateralis
Posterior branch of the inferolateral trunk=الفرع الخلفي للجذع السفلي الوحشي|Ramus posterior trunci inferolateralis
Inferior capsular artery=الشريان المحفظي السفلي|Arteria capsularis inferior
Ophthalmic artery=الشريان العيني|Arteria ophthalmica|||Artère ophtalmique|Arteria oftálmica|Artéria oftálmica|Arteria oftalmica|眼动脉|眼動脈|눈동맥|नेत्र धमनी|Động mạch mắt
Distal dural ring=الحلقة الجافوية البعيدة|Anulus duralis distalis
Proximal dural ring=الحلقة الجافوية القريبة|Anulus duralis proximalis
Lateral wall of the cavernous sinus=الجدار الوحشي للجيب الكهفي|Paries lateralis sinus cavernosi
Medial wall of the cavernous sinus=الجدار الإنسي للجيب الكهفي|Paries medialis sinus cavernosi
Roof of the cavernous sinus=سقف الجيب الكهفي|Tectum sinus cavernosi
Posterior wall of the cavernous sinus=الجدار الخلفي للجيب الكهفي|Paries posterior sinus cavernosi
Sphenoparietal sinus=الجيب الوتدي الجداري|Sinus sphenoparietalis|||Sinus sphéno-pariétal|Seno esfenoparietal|Seio esfenoparietal|Seno sfenoparietale|蝶顶窦|蝶形頭頂静脈洞|나비마루정맥굴|स्फीनोपैराइटल साइनस|Xoang bướm đỉnh
Anterior petroclinoid fold=الطية الصخرية السريرية الأمامية|Plica petroclinoidea anterior
Posterior petroclinoid fold=الطية الصخرية السريرية الخلفية|Plica petroclinoidea posterior
Petrosphenoidal ligament=الرباط الصخري الوتدي|Ligamentum petrosphenoidale
Bone around the internal acoustic meatus=العظم حول الصماخ السمعي الباطن|Os circa meatum acusticum internum
Facial nerve area of internal acoustic meatus=باحة العصب الوجهي في الصماخ السمعي الباطن|Area nervi facialis meatus acustici interni
Cochlear area of internal acoustic meatus=الباحة القوقعية في الصماخ السمعي الباطن|Area cochlearis meatus acustici interni
Superior vestibular area of internal acoustic meatus=الباحة الدهليزية العلوية في الصماخ السمعي الباطن|Area vestibularis superior meatus acustici interni
Inferior vestibular area of internal acoustic meatus=الباحة الدهليزية السفلية في الصماخ السمعي الباطن|Area vestibularis inferior meatus acustici interni
Foramen singulare=الثقبة المفردة|Foramen singulare
Transverse crest of internal acoustic meatus=العرف المستعرض للصماخ السمعي الباطن|Crista transversa meatus acustici interni
Vertical crest of internal acoustic meatus=العرف العمودي للصماخ السمعي الباطن|Crista verticalis meatus acustici interni
Facial nerve (with the intermediate nerve)=العصب الوجهي (مع العصب المتوسط)|Nervus facialis (cum nervo intermedio)
Cochlear nerve in the meatus=العصب القوقعي داخل الصماخ|Nervus cochlearis
Superior vestibular nerve=العصب الدهليزي العلوي|Nervus vestibularis superior
Inferior vestibular nerve=العصب الدهليزي السفلي|Nervus vestibularis inferior
Posterior ampullary (singular) nerve=العصب الأمبولي الخلفي (المفرد)|Nervus ampullaris posterior
Septum of frontal sinuses=حاجز الجيبين الجبهيين|Septum sinuum frontalium|||Septum des sinus frontaux|Tabique de los senos frontales|Septo dos seios frontais|Setto dei seni frontali|额窦中隔|前頭洞中隔|이마굴중격|ललाट साइनस का पट|Vách xoang trán
Septum of sphenoidal sinuses=حاجز الجيبين الوتديين|Septum sinuum sphenoidalium|||Septum des sinus sphénoïdaux|Tabique de los senos esfenoidales|Septo dos seios esfenoidais|Setto dei seni sfenoidali|蝶窦中隔|蝶形骨洞中隔|나비굴중격|स्फेनॉइड साइनस का पट|Vách xoang bướm
Pre-epiglottic fat=الدهن أمام لسان المزمار|Corpus adiposum preepiglotticum|||Graisse pré-épiglottique|Grasa preepiglótica|Gordura pré-epiglótica|Grasso preepiglottico|会厌前脂肪体|喉頭蓋前脂肪体|후두덮개앞지방|पूर्व-एपिग्लॉटिक वसा|Mỡ trước nắp thanh môn
Cuneiform tubercle of larynx=الحديبة الإسفينية للحنجرة|Tuberculum cuneiforme|||Tubercule cunéiforme|Tubérculo cuneiforme|Tubérculo cuneiforme|Tubercolo cuneiforme|楔状结节|楔状結節|쐐기결절|क्यूनिफॉर्म गुलिका|Củ chêm thanh quản
External opening of cochlear canaliculus=الفتحة الخارجية للقُنَيَّة القوقعية|Apertura externa canaliculi cochleae|||Ouverture externe du canalicule cochléaire|Abertura externa del canalículo coclear|Abertura externa do canalículo coclear|Apertura esterna del canalicolo cocleare|蜗小管外口|蝸牛小管外口|달팽이소관바깥구멍|कॉक्लियर कैनालिकुलस का बाह्य छिद्र|Lỗ ngoài tiểu quản ốc tai
Sphenopalatine suture=الدرز الوتدي الحنكي|Sutura sphenopalatina|||Suture sphéno-palatine|Sutura esfenopalatina|Sutura esfenopalatina|Sutura sfenopalatina|蝶腭缝|蝶口蓋縫合|나비입천장봉합|स्फीनोपैलेटाइन सीवन|Khớp bướm khẩu cái'''.split('\n'): a,b=x.split('=',1); add(a,b)
# words that open in the Histology atlas: Arabic (the terms used there)
H='''Blood–air barrier=الحاجز الدموي الهوائي
Pulmonary surfactant=السرفاكتانت الرئوي
Type I pneumocyte=الخلية الرئوية من النوع الأول
Type II pneumocyte=الخلية الرئوية من النوع الثاني
Lamellar bodies=الأجسام الصفائحية
Alveolar basement membrane=الغشاء القاعدي السنخي
Alveolar interstitium=النسيج الخلالي السنخي
Endothelium of the alveolar capillary=بطانة الشعيرة السنخية
Erythrocytes=الكريات الحمراء
Fibroblasts of the septum=الأرومات الليفية في الحاجز
Elastic fibres of the septum=الألياف المرنة في الحاجز
Alveolar macrophage=البلعم السنخي
Interalveolar pores=الثقوب بين السنخية
Secondary pulmonary lobules=الفصيصات الرئوية الثانوية
Pulmonary acinus=العنيبة الرئوية
Interlobular septa=الحواجز بين الفصيصات
Lobular bronchiole=القصيبة الفصيصية
Septal lymphatics=الأوعية اللمفية في الحواجز
Subpleural lymphatic plexus=الضفيرة اللمفية تحت الجنبة
Peribronchovascular lymphatics=الأوعية اللمفية حول القصبات والأوعية
Peribronchovascular sheath=الغمد حول القصبات والأوعية
Pulmonary nerve fibres=الألياف العصبية الرئوية
Bronchial arterioles=الشرينات القصبية
Hepatic acinus=العنيبة الكبدية
Classic lobule=الفصيص الكبدي التقليدي
Portal lobule=الفصيص البابي
Acinar zone 1, periportal=المنطقة 1 من العنيبة (حول البابية)
Acinar zone 2, midzonal=المنطقة 2 من العنيبة (الوسطى)
Acinar zone 3, centrilobular=المنطقة 3 من العنيبة (حول الوريد المركزي)
Bile ductule=الدُوَيقة الصفراوية
Sublobular vein=الوريد تحت الفصيصي
Lymphatic vessel of portal canal=الوعاء اللمفي للقناة البابية
Nerve fibres of portal canal=الألياف العصبية للقناة البابية
Limiting plate=الصفيحة المحددة
Portal triad=الثالوث البابي
Portal canal=القناة البابية
Hepatic sinusoid=الجيباني الكبدي
Perisinusoidal space=الحيز حول الجيباني (ديس)
Perisinusoidal cell=الخلية حول الجيبانية (إيتو)
Stellate macrophage=البلعم النجمي (كوبفر)
Sinusoidal endothelium=بطانة الجيباني
Sinusoidal surface of hepatocyte=السطح الجيباني للخلية الكبدية
Canalicular surface of hepatocyte=السطح القُنَيِّي للخلية الكبدية
Bile canaliculus=القُنَيَّة الصفراوية
Hepatocyte=الخلية الكبدية
Submucosal arterial network=الشبكة الشريانية تحت المخاطية
Submucosal venous network=الشبكة الوريدية تحت المخاطية
Myenteric plexus=الضفيرة العضلية المعوية
Submucous plexus=الضفيرة تحت المخاطية
Paneth cell=خلية بانيث
Duodenal glands=غدد الاثني عشر (برونر)
Intestinal villus=الزغابة المعوية
Pancreatic islets=جزر البنكرياس
Parietal cell=الخلية الجدارية
Taste bud=البرعم الذوقي
Odontoblast=الأرومة السنية
Ameloblast=أرومة الميناء
Renal corpuscle=الكُرَيَّة الكلوية
Glomerular filtration barrier=حاجز الترشيح الكبيبي
Juxtaglomerular apparatus=الجهاز المجاور للكبيبة
Osteon=العظمون (جهاز هافرس)
Osteocyte=الخلية العظمية
Osteoblast=بانية العظم
Osteoclast=ناقضة العظم
Epiphysial (growth) plate=صفيحة النمو المشاشية
Periosteum=السمحاق
Endosteum=بطانة العظم
Hyaline cartilage=الغضروف الزجاجي
Sarcomere=القسيم العضلي
Neuromuscular junction=الموصل العصبي العضلي
Muscle spindle=المغزل العضلي
Schwann cell=خلية شوان
Myelin sheath=الغمد المياليني
Node of Ranvier=عقدة رانفييه
Purkinje cell=خلية بوركنجي
Seminiferous tubule=النُبَيب المنوي
Sertoli cell=خلية سيرتولي
Leydig cell=خلية لايديغ
Corpus luteum=الجسم الأصفر
Corpus albicans=الجسم الأبيض
Endometrium=بطانة الرحم
Zona glomerulosa=المنطقة الكبيبية
Zona fasciculata=المنطقة الحزمية
Zona reticularis=المنطقة الشبكية
Thyroid follicle=الجريب الدرقي
Epidermis=البشرة
Dermis=الأدمة
Melanocyte=الخلية الميلانينية
Meissner corpuscle=جسيم مايسنر
Pacinian corpuscle=جسيم باتشيني
Hair follicle=جريب الشعرة
Sebaceous gland=الغدة الدهنية
Rods and cones=العصي والمخاريط
Utricular macula=بقعة القُرَيبة
Saccular macula=بقعة الكُيَيس
Crista ampullaris=العرف الأمبولي
Organ of Corti=عضو كورتي
Stria vascularis=السطر الوعائي'''
for x in H.split('\n'): a,b=x.split('='); new['ar'].setdefault(a,b)
new['la'].update({'Hepatic acinus':'Acinus hepatis','Pulmonary acinus':'Acinus pulmonis','Portal triad':'Trias hepatica','Utricular macula':'Macula utriculi','Saccular macula':'Macula sacculi','Osteon':'Osteonum','Periosteum':'Periosteum'})
if __name__=='__main__':
    for l in LG:
        k=0
        for a,b in new[l].items():
            if a not in N[l]: N[l][a]=b; k+=1
        json.dump(N[l],open(W+f'data/txt/{l}.json','w'),ensure_ascii=False,separators=(',',':')); print(l,k,end='; ')
