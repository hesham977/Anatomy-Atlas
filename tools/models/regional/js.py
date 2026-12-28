"""writes models-c.js and the names of the models from the spec files"""
import json,re,sys; sys.path.insert(0,'/home/claude/mdl'); from build import read
W='/home/claude/w/Anatomy-Atlas/'
# order: en fr es pt de ar zh ja ko hi it tr vi
T='''shoulder|Shoulder joint|Articulation de l’épaule|Articulación del hombro|Articulação do ombro|Schultergelenk|مفصل الكتف|肩关节|肩関節|어깨관절|कंधे का जोड़|Articolazione della spalla|Omuz eklemi|Khớp vai
elbow|Elbow joint|Articulation du coude|Articulación del codo|Articulação do cotovelo|Ellenbogengelenk|مفصل المرفق|肘关节|肘関節|팔꿉관절|कोहनी का जोड़|Articolazione del gomito|Dirsek eklemi|Khớp khuỷu
wrist|Wrist and carpal tunnel|Poignet et canal carpien|Muñeca y túnel carpiano|Punho e túnel do carpo|Handgelenk und Karpaltunnel|الرسغ والنفق الرسغي|腕与腕管|手根と手根管|손목과 손목굴|कलाई और कार्पल टनल|Polso e tunnel carpale|El bileği ve karpal tünel|Cổ tay và ống cổ tay
hip|Hip joint|Articulation de la hanche|Articulación de la cadera|Articulação do quadril|Hüftgelenk|مفصل الورك|髋关节|股関節|엉덩관절|कूल्हे का जोड़|Articolazione dell’anca|Kalça eklemi|Khớp hông
knee|Knee joint|Articulation du genou|Articulación de la rodilla|Articulação do joelho|Kniegelenk|مفصل الركبة|膝关节|膝関節|무릎관절|घुटने का जोड़|Articolazione del ginocchio|Diz eklemi|Khớp gối
ankle|Ankle and foot joints|Cheville et articulations du pied|Tobillo y articulaciones del pie|Tornozelo e articulações do pé|Sprung- und Fußgelenke|مفصل الكاحل ومفاصل القدم|踝关节与足关节|足関節と足の関節|발목과 발의 관절|टखना और पैर के जोड़|Caviglia e articolazioni del piede|Ayak bileği ve ayak eklemleri|Khớp cổ chân và bàn chân
tmj|Temporomandibular joint|Articulation temporo-mandibulaire|Articulación temporomandibular|Articulação temporomandibular|Kiefergelenk|المفصل الصدغي الفكي|颞下颌关节|顎関節|턱관절|टेम्पोरोमैंडिबुलर जोड़|Articolazione temporomandibolare|Çene eklemi|Khớp thái dương hàm
brplex|Brachial plexus|Plexus brachial|Plexo braquial|Plexo braquial|Plexus brachialis|الضفيرة العضدية|臂丛|腕神経叢|팔신경얼기|ब्रेकियल प्लेक्सस|Plesso brachiale|Brakiyal pleksus|Đám rối cánh tay
lsplex|Lumbosacral plexus|Plexus lombo-sacré|Plexo lumbosacro|Plexo lombossacral|Plexus lumbosacralis|الضفيرة القطنية العجزية|腰骶丛|腰仙骨神経叢|허리엉치신경얼기|लम्बोसैक्रल प्लेक्सस|Plesso lombosacrale|Lumbosakral pleksus|Đám rối thắt lưng cùng
heart|Heart valves and coronary arteries|Valves du cœur et artères coronaires|Válvulas cardíacas y arterias coronarias|Valvas cardíacas e artérias coronárias|Herzklappen und Koronararterien|صمامات القلب والشرايين التاجية|心瓣膜与冠状动脉|心臓弁と冠状動脈|심장판막과 관상동맥|हृदय कपाट और कोरोनरी धमनियाँ|Valvole cardiache e arterie coronarie|Kalp kapakları ve koroner arterler|Van tim và động mạch vành
larynx|Larynx|Larynx|Laringe|Laringe|Kehlkopf|الحنجرة|喉|喉頭|후두|स्वरयंत्र|Laringe|Larinks|Thanh quản
brtree|Bronchial tree|Arbre bronchique|Árbol bronquial|Árvore brônquica|Bronchialbaum|الشجرة القصبية|支气管树|気管支樹|기관지나무|ब्रोंकियल वृक्ष|Albero bronchiale|Bronş ağacı|Cây phế quản
livseg|Liver segments and vessels|Segments et vaisseaux du foie|Segmentos y vasos del hígado|Segmentos e vasos do fígado|Lebersegmente und Gefäße|قطع الكبد وأوعيته|肝段与血管|肝区域と血管|간구역과 혈관|यकृत खंड और वाहिकाएँ|Segmenti e vasi del fegato|Karaciğer segmentleri ve damarları|Phân thùy gan và mạch máu
pancr|Pancreas, duodenum and spleen|Pancréas, duodénum et rate|Páncreas, duodeno y bazo|Pâncreas, duodeno e baço|Pankreas, Duodenum und Milz|البنكرياس والاثنا عشر والطحال|胰、十二指肠与脾|膵臓・十二指腸・脾臓|이자, 샘창자, 지라|अग्न्याशय, ग्रहणी और प्लीहा|Pancreas, duodeno e milza|Pankreas, duodenum ve dalak|Tụy, tá tràng và lách
willis|Arterial circle of the brain|Cercle artériel du cerveau|Círculo arterial cerebral|Círculo arterial do cérebro|Circulus arteriosus cerebri|الدائرة الشريانية للدماغ|大脑动脉环|大脳動脈輪|대뇌동맥고리|मस्तिष्क का धमनी वृत्त|Circolo arterioso del cervello|Beyin arter halkası|Vòng động mạch não
basal|Ventricles and basal nuclei|Ventricules et noyaux de la base|Ventrículos y núcleos basales|Ventrículos e núcleos da base|Ventrikel und Basalkerne|بطينات الدماغ والنوى القاعدية|脑室与基底核|脳室と大脳基底核|뇌실과 바닥핵|निलय और बेसल नाभिक|Ventricoli e nuclei della base|Ventriküller ve bazal çekirdekler|Não thất và nhân nền
orbit|Orbit|Orbite|Órbita|Órbita|Augenhöhle|الحجاج|眼眶|眼窩|눈확|नेत्रकोटर|Orbita|Orbita|Ổ mắt
testis|Testis and spermatic cord|Testicule et cordon spermatique|Testículo y cordón espermático|Testículo e funículo espermático|Hoden und Samenstrang|الخصية والحبل المنوي|睾丸与精索|精巣と精索|고환과 정삭|वृषण और शुक्र रज्जु|Testicolo e funicolo spermatico|Testis ve funikulus spermatikus|Tinh hoàn và thừng tinh
femorg|Female internal genital organs|Organes génitaux internes féminins|Órganos genitales internos femeninos|Órgãos genitais internos femininos|Innere weibliche Geschlechtsorgane|الأعضاء التناسلية الداخلية للأنثى|女性内生殖器|女性の内生殖器|여성 속생식기관|स्त्री के आंतरिक जननांग|Organi genitali interni femminili|Kadın iç genital organları|Cơ quan sinh dục trong của nữ
pharynx|Pharynx and soft palate|Pharynx et voile du palais|Faringe y paladar blando|Faringe e palato mole|Rachen und weicher Gaumen|البلعوم والحنك الرخو|咽与软腭|咽頭と軟口蓋|인두와 물렁입천장|ग्रसनी और मृदु तालु|Faringe e palato molle|Farinks ve yumuşak damak|Hầu và khẩu cái mềm
cnbase|Cranial nerves at the base of the skull|Nerfs crâniens à la base du crâne|Nervios craneales en la base del cráneo|Nervos cranianos na base do crânio|Hirnnerven an der Schädelbasis|الأعصاب القحفية عند قاعدة الجمجمة|颅底的脑神经|頭蓋底の脳神経|머리뼈바닥의 뇌신경|खोपड़ी के आधार पर कपाल तंत्रिकाएँ|Nervi cranici alla base del cranio|Kafa tabanında kraniyal sinirler|Dây thần kinh sọ ở nền sọ'''
M=read(); K=json.load(open('/tmp/kept-all.json')); VK={'front':('v_front',0,4),'back':('v_back',180,4),'side':('v_side',-90,4),'side2':('v_side2',90,4),'med':('v_side2',85,4),'above':('v_top',0,60),'below':('v_below',0,-50)}
q=lambda s:json.dumps(s,ensure_ascii=False)
o=['// 3D Anatomy Atlas - (c) Prof. Hesham N. Mustafa - program code: AGPL-3.0','/* Enlarged regional models: joints, plexuses and organs, cut out of the two bodies of the atlas (BodyParts3D, Z-Anatomy, HRA and shapes of this atlas; see ATTRIBUTION). Written by tools/models/regional/js.py. */',"const CR = 'Cut out of the 3D bodies of this atlas and enlarged: BodyParts3D (DBCLS), Z-Anatomy, Human Reference Atlas and shapes drawn for this atlas, with their licences in ATTRIBUTION. Texts: this atlas.';",'export const MC = {']
for m in M:
    v=[]; seen=set()
    for x in m['views'].split(','):
        n,*a=x.split(':'); k,az,el=VK[n]; az=float(a[0]) if a else az; el=float(a[1]) if len(a)>1 else el
        if k=='v_side' and az>0: k='v_side2'
        if k in seen: k='v_angle'
        seen.add(k); v.append(f"{k}: [{az:g}, {el:g}, 56, 0, 0, 0]")
    P=[]; off=[]
    for p in m['parts']:
        if p['k'] not in K[m['id']]: print('drop',m['id'],p['k']); continue
        e=['r: .45']; oo=re.search(r'o(\d\d)$',p['o'])
        if oo: e.append('o: .'+oo[1])
        if p['o']=='off': off.append(p['k'])
        P.append(f"    {p['k']}: [{q(p['n'])}, '{p['col']}', {q(p['t'])}, {{ {', '.join(e)} }}]")
    st=f" start: {json.dumps(off)}," if off else ''
    o.append(f"  {m['id']}: {{ key: 'm_{m['id']}', note: {q(m['note'])}, credit: CR,{st} views: {{ {', '.join(v)} }}, parts: {{\n"+',\n'.join(P)+' } },')
o.append('};'); open(W+'models-c.js','w').write('\n'.join(o)+'\n')
f=W+'i18n-c.js'; s=open(f).read(); a='const A = {\n'; new=''
for l in T.split('\n'):
    k,*r=l.split('|'); assert len(r)==13,(k,len(r))
    if f'  m_{k}:' not in s: new+=f"  m_{k}: '{'|'.join(r)}',\n"
if 'v_side2:' not in s: new+="  v_side2: 'Other side|Autre côté|Otro lado|Outro lado|Andere Seite|الجهة الأخرى|另一侧|反対側|반대쪽|दूसरी ओर|Altro lato|Diğer taraf|Bên kia',\n"
s=s.replace(a,a+new,1); open(f,'w').write(s)
f=W+'models3d.js'; s=open(f).read()
if 'models-c.js' not in s:
    s=s.replace("import { MB } from './models-b.js?v=ui108';","import { MB } from './models-b.js?v=ui108';\nimport { MC } from './models-c.js?v=ui108';").replace("Object.assign(M, MB);","Object.assign(M, MC, MB);"); s=s.replace("const VER = 'e7'","const VER = 'e8'"); open(f,'w').write(s)
print(len(M),sum(len(m['parts']) for m in M))
