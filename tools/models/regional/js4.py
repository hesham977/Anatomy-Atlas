import json,re,sys; sys.path.insert(0,'/home/claude/fine'); from build import read
from build import build
W='/home/claude/w/Anatomy-Atlas/'; import os
T='''axilla|Axilla|Aisselle|Axila|Axila|Achselhöhle|الإبط|腋窝|腋窩|겨드랑|कांख|Ascella|Koltuk altı (aksilla)|Hố nách
cubital|Cubital fossa|Fosse cubitale|Fosa del codo|Fossa cubital|Ellenbeuge|الحفرة المرفقية|肘窝|肘窩|팔오금|क्यूबिटल फोसा|Fossa cubitale|Kübital fossa|Hố khuỷu
finger|Finger: tendons and pulleys|Doigt : tendons et poulies|Dedo: tendones y poleas|Dedo: tendões e polias|Finger: Sehnen und Ringbänder|الإصبع: الأوتار والبكرات|手指：肌腱与滑车|指：腱と滑車|손가락: 힘줄과 도르래|उंगली: कण्डरा और पुली|Dito: tendini e pulegge|Parmak: tendonlar ve makaralar|Ngón tay: gân và ròng rọc
femtri|Femoral triangle|Triangle fémoral|Triángulo femoral|Trígono femoral|Schenkeldreieck|المثلث الفخذي|股三角|大腿三角|넙다리삼각|फीमोरल त्रिकोण|Triangolo femorale|Femoral üçgen|Tam giác đùi
poplit|Popliteal fossa|Fosse poplitée|Fosa poplítea|Fossa poplítea|Kniekehle|الحفرة المأبضية|腘窝|膝窩|다리오금|पॉप्लिटियल फोसा|Fossa poplitea|Popliteal fossa|Hố khoeo
gluteal|Gluteal region|Région glutéale|Región glútea|Região glútea|Gesäßregion|المنطقة الألوية|臀区|殿部|볼기부위|ग्लूटियल क्षेत्र|Regione glutea|Gluteal bölge|Vùng mông
sole|Sole of the foot|Plante du pied|Planta del pie|Planta do pé|Fußsohle|أخمص القدم|足底|足底|발바닥|पैर का तलवा|Pianta del piede|Ayak tabanı|Gan bàn chân
inguinal|Inguinal canal|Canal inguinal|Conducto inguinal|Canal inguinal|Leistenkanal|القناة الأربية|腹股沟管|鼠径管|샅굴|वंक्षण नलिका|Canale inguinale|İnguinal kanal|Ống bẹn
mpelvis|Male pelvic organs|Organes pelviens masculins|Órganos pélvicos masculinos|Órgãos pélvicos masculinos|Männliche Beckenorgane|أعضاء الحوض عند الذكر|男性盆腔器官|男性の骨盤内臓|남성 골반장기|पुरुष श्रोणि अंग|Organi pelvici maschili|Erkek pelvis organları|Cơ quan chậu hông nam
pelfloor|Pelvic floor|Plancher pelvien|Suelo pélvico|Assoalho pélvico|Beckenboden|قاع الحوض|盆底|骨盤底|골반바닥|श्रोणि तल|Pavimento pelvico|Pelvik taban|Sàn chậu
coeliac|Stomach, spleen and coeliac trunk|Estomac, rate et tronc cœliaque|Estómago, bazo y tronco celíaco|Estômago, baço e tronco celíaco|Magen, Milz und Truncus coeliacus|المعدة والطحال والجذع البطني|胃、脾与腹腔干|胃・脾臓・腹腔動脈|위, 지라, 복강동맥|आमाशय, प्लीहा और सीलिएक ट्रंक|Stomaco, milza e tronco celiaco|Mide, dalak ve çölyak trunkus|Dạ dày, lách và thân tạng
colon|Large intestine and its arteries|Gros intestin et ses artères|Intestino grueso y sus arterias|Intestino grosso e suas artérias|Dickdarm und seine Arterien|الأمعاء الغليظة وشرايينها|大肠及其动脉|大腸とその動脈|큰창자와 동맥|बड़ी आँत और उसकी धमनियाँ|Intestino crasso e le sue arterie|Kalın bağırsak ve arterleri|Ruột già và các động mạch
biliary|Biliary tree and gallbladder|Voies biliaires et vésicule|Vías biliares y vesícula|Vias biliares e vesícula|Gallenwege und Gallenblase|القنوات الصفراوية والمرارة|胆道与胆囊|胆道と胆嚢|쓸개길과 쓸개|पित्त वृक्ष और पित्ताशय|Vie biliari e colecisti|Safra yolları ve safra kesesi|Đường mật và túi mật
retrop|Kidneys and posterior abdominal wall|Reins et paroi abdominale postérieure|Riñones y pared abdominal posterior|Rins e parede abdominal posterior|Nieren und hintere Bauchwand|الكليتان وجدار البطن الخلفي|肾与腹后壁|腎臓と後腹壁|콩팥과 뒤배벽|गुर्दे और पश्च उदर भित्ति|Reni e parete addominale posteriore|Böbrekler ve arka karın duvarı|Thận và thành bụng sau
diaph|Diaphragm and its openings|Diaphragme et ses orifices|Diafragma y sus orificios|Diafragma e seus orifícios|Zwerchfell und seine Öffnungen|الحجاب الحاجز وفتحاته|膈及其裂孔|横隔膜とその孔|가로막과 구멍|डायाफ्राम और उसके छिद्र|Diaframma e i suoi orifizi|Diyafram ve açıklıkları|Cơ hoành và các lỗ
chestwall|Intercostal space|Espace intercostal|Espacio intercostal|Espaço intercostal|Zwischenrippenraum|المسافة بين الأضلاع|肋间隙|肋間隙|갈비사이공간|अंतरापर्शुक स्थान|Spazio intercostale|Kaburgalar arası aralık|Khoang gian sườn
mediast|Mediastinum|Médiastin|Mediastino|Mediastino|Mediastinum|المنصف|纵隔|縦隔|세로칸|मीडियास्टाइनम|Mediastino|Mediasten|Trung thất
thyroid|Thyroid gland|Glande thyroïde|Glándula tiroides|Glândula tireoide|Schilddrüse|الغدة الدرقية|甲状腺|甲状腺|갑상샘|थायरॉइड ग्रंथि|Ghiandola tiroide|Tiroit bezi|Tuyến giáp
nose|Nasal cavity and paranasal sinuses|Cavité nasale et sinus paranasaux|Cavidad nasal y senos paranasales|Cavidade nasal e seios paranasais|Nasenhöhle und Nasennebenhöhlen|تجويف الأنف والجيوب جنيب الأنفية|鼻腔与鼻旁窦|鼻腔と副鼻腔|코안과 코곁굴|नासा गुहा और परानासा साइनस|Cavità nasale e seni paranasali|Burun boşluğu ve paranazal sinüsler|Ổ mũi và các xoang cạnh mũi
mastic|Muscles of mastication|Muscles masticateurs|Músculos de la masticación|Músculos da mastigação|Kaumuskeln|عضلات المضغ|咀嚼肌|咀嚼筋|씹기근육|चबाने की पेशियाँ|Muscoli masticatori|Çiğneme kasları|Các cơ nhai'''
new=[l.split('|')[0] for l in T.split('\n')]; M=[m for m in read() if m['id'] in new]; assert len(M)==20==len(new)
for m in M: build(m)
VK={'front':('v_front',0,4),'back':('v_back',180,4),'side':('v_side',-90,4),'side2':('v_side2',90,4),'med':('v_side2',85,4),'above':('v_top',0,60),'below':('v_below',0,-50)}
q=lambda s:json.dumps(s,ensure_ascii=False); o=[]
for m in M:
    v=[]; seen=set()
    for x in m['views'].split(','):
        n,*a=x.split(':'); k,az,el=VK[n]; az=float(a[0]) if a else az; el=float(a[1]) if len(a)>1 else el
        if k=='v_side' and az>0: k='v_side2'
        if k in seen or (a and n in('front','back') and 'v_angle' not in seen and (az%180 or abs(el)>30) and v): k='v_angle'
        assert k not in seen,(m['id'],k); seen.add(k); v.append(f"{k}: [{az:g}, {el:g}, 56, 0, 0, 0]")
    P=[]; off=[]
    for p in m['parts']:
        if p['k'] not in m['kept']: print('drop',m['id'],p['k']); continue
        e=['r: .45']; oo=re.search(r'o(\d\d)$',p['o'])
        if oo: e.append('o: .'+oo[1])
        if p['o']=='off': off.append(p['k'])
        P.append(f"    {p['k']}: [{q(p['n'])}, '{p['col']}', {q(p['t'])}, {{ {', '.join(e)} }}]")
    st=f" start: {json.dumps(off)}," if off else ''
    o.append(f"  {m['id']}: {{ key: 'm_{m['id']}', note: {q(m['note'])}, credit: CR,{st} views: {{ {', '.join(v)} }}, parts: {{\n"+',\n'.join(P)+' } },')
def put(f,s): os.remove(f) if os.path.exists(f) else 0; open(f,'w').write(s)
s=open('/home/claude/w/before/models-c.js').read(); assert s.endswith('};\n'); put(W+'models-c.js',s[:-3]+'\n'.join(o)+'\n};\n')
s=open('/home/claude/w/before/i18n-c.js').read(); a='const A = {\n'; assert s.count(a)==1; N=''
for l in T.split('\n'):
    k,*r=l.split('|'); assert len(r)==13,(k,len(r)); assert f'  m_{k}:' not in s; N+="  m_%s: '%s',\n"%(k,'|'.join(r).replace("'","’"))
put(W+'i18n-c.js',s.replace(a,a+N,1)); print(len(M),sum(len(m['parts']) for m in M))
