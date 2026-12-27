"""names of the joints, sutures, sulci, foramina and bone points added in ui106. Full table: ar la de tr fr es pt it zh ja ko hi vi; the rarer bone points: ar and la (la also serves de and tr)"""
import json,re,sys
exec(open('/home/claude/tr/names3.py').read().split("KD={ #")[0].split("new={l:{} for l in LG}")[0]); src=open('/home/claude/tr/names3.py').read(); i=src.index("DG={ # the digit"); j=src.index("KD={ #"); exec(src[i:j]); i=src.index("ORD={"); exec(src[i:src.index("\nBUR=")])
new={l:{} for l in LG}
def add(n,s):
    q=s.split('|'); assert len(q)==13,(len(q),n)
    for g,w in zip(LG,q): w=re.sub(r'\s+',' ',w).strip(); new[g][n]=w[0].upper()+w[1:]
OR=['','First','Second','Third','Fourth','Fifth','Sixth','Seventh','Eighth','Ninth','Tenth','Eleventh','Twelfth']
lao=['','prima','secunda','tertia','quarta','quinta','sexta','septima','octava','nona','decima','undecima','duodecima']; arо=['','الأول','الثاني','الثالث','الرابع','الخامس','السادس','السابع','الثامن','التاسع','العاشر','الحادي عشر','الثاني عشر']
lag=['','primae','secundae','tertiae','quartae','quintae','sextae','septimae','octavae','nonae','decimae','undecimae','duodecimae']
COL=[f'C{i}' for i in range(1,8)]+[f'T{i}' for i in range(1,13)]+[f'L{i}' for i in range(1,6)]
for a,b in zip(COL,COL[1:]):
    k=f'{a}–{b}'; add('Zygapophysial (facet) joint '+k,f'المفصل الوجيهي {k}|Articulatio zygapophysialis {k}|Facettengelenk {k}|{k} faset eklemi|Articulation zygapophysaire {k}|Articulación cigapofisaria {k}|Articulação zigapofisária {k}|Articolazione zigapofisaria {k}|{k}关节突关节|{k}椎間関節|{k} 돌기사이관절|{k} फ़ैसेट जोड़|Khớp mỏm khớp {k}')
    add('Intervertebral foramen '+k,f'الثقبة بين الفقرتين {k}|Foramen intervertebrale {k}|Foramen intervertebrale {k}|{k} foramen intervertebrale|Foramen intervertébral {k}|Agujero intervertebral {k}|Forame intervertebral {k}|Forame intervertebrale {k}|{k}椎间孔|{k}椎間孔|{k} 척추사이구멍|{k} अंतराकशेरुक रंध्र|Lỗ gian đốt sống {k}')
for i in range(1,13):
    o=OR[i].lower(); add(f'Joint of head of {o} rib (costovertebral)',f'مفصل رأس الضلع {arо[i]}|Articulatio capitis costae {lag[i]}|{i}. Rippenkopfgelenk|{i}. kaburga başı eklemi|Articulation de la tête de la {i}e côte|Articulación de la cabeza de la {i}.ª costilla|Articulação da cabeça da {i}ª costela|Articolazione della testa della {i}ª costa|第{i}肋头关节|第{i}肋骨頭関節|{i}번 갈비뼈머리관절|पसली {i} के शीर्ष का जोड़|Khớp chỏm sườn {i}')
    if i<11: add(f'{OR[i]} costotransverse joint',f'المفصل الضلعي المستعرض {arо[i]}|Articulatio costotransversaria {lao[i]}|{i}. Rippenhöckergelenk|{i}. kostotransvers eklem|{i}e articulation costo-transversaire|{i}.ª articulación costotransversa|{i}ª articulação costotransversária|{i}ª articolazione costotrasversaria|第{i}肋横突关节|第{i}肋横突関節|{i}번 갈비가로돌기관절|{i}वाँ कॉस्टोट्रांसवर्स जोड़|Khớp sườn ngang {i}')
    if 1<i<8: add(f'{OR[i]} sternocostal joint',f'المفصل القصي الضلعي {arо[i]}|Articulatio sternocostalis {lao[i]}|{i}. Sternokostalgelenk|{i}. sternokostal eklem|{i}e articulation sterno-costale|{i}.ª articulación esternocostal|{i}ª articulação esternocostal|{i}ª articolazione sternocostale|第{i}胸肋关节|第{i}胸肋関節|{i}번 복장갈비관절|{i}वाँ उरो-पर्शुका जोड़|Khớp ức sườn {i}')
add('First sternocostal joint (synchondrosis)','الارتفاق القصي الضلعي الأول|Synchondrosis costae primae|Synchondrosis der 1. Rippe|1. kaburga sinkondrozu|Synchondrose de la 1re côte|Sincondrosis de la 1.ª costilla|Sincondrose da 1ª costela|Sincondrosi della 1ª costa|第1胸肋软骨结合|第1胸肋軟骨結合|첫째갈비 유리연골결합|प्रथम पसली का सिंकोंड्रोसिस|Khớp sụn sườn 1')
for d,w in DG.items():
    WW=[w[g] for g in LG]; hand='toe' not in d
    def f(s): return '|'.join(x.replace('@',y) for x,y in zip(s.split('|'),WW))
    if hand: mp='المفصل السنعي السلامي: @|Articulatio metacarpophalangea @|Grundgelenk @|@: metakarpofalangeal eklem|Articulation métacarpo-phalangienne @|Articulación metacarpofalángica @|Articulação metacarpofalângica @|Articolazione metacarpofalangea @|@掌指关节|@の中手指節関節|@ 손허리손가락관절|@ का MCP जोड़|Khớp bàn ngón @'
    else: mp='المفصل المشطي السلامي: @|Articulatio metatarsophalangea @|Grundgelenk @|@: metatarsofalangeal eklem|Articulation métatarso-phalangienne @|Articulación metatarsofalángica @|Articulação metatarsofalângica @|Articolazione metatarsofalangea @|@跖趾关节|@の中足趾節関節|@ 발허리발가락관절|@ का MTP जोड़|Khớp bàn ngón @'
    add(('Metacarpo' if hand else 'Metatarso')+'phalangeal joint of '+d,f(mp))
    if d in('thumb','big toe'): add('Interphalangeal joint of '+d,f('المفصل بين السلاميات: @|Articulatio interphalangea @|Interphalangealgelenk @|@: interfalangeal eklem|Articulation interphalangienne @|Articulación interfalángica @|Articulação interfalângica @|Articolazione interfalangea @|@指间关节|@の指節間関節|@ 가락뼈사이관절|@ का IP जोड़|Khớp gian đốt @').replace('趾指间','趾趾间'))
    else:
        for k,x in (('Proximal','الداني|proximalis|Mittelgelenk|proksimal|proximale|proximal|proximal|prossimale|近侧|近位|몸쪽|निकट|gần'),('Distal','القاصي|distalis|Endgelenk|distal|distale|distal|distal|distale|远侧|遠位|먼쪽|दूरस्थ|xa')):
            x=x.split('|'); s='المفصل بين السلاميات #: @|Articulatio interphalangea # @|# @|@: # interfalangeal eklem|Articulation interphalangienne # @|Articulación interfalángica # @|Articulação interfalângica # @|Articolazione interfalangea # @|@#指间关节|@の#指節間関節|@ #가락뼈사이관절|@ का # IP जोड़|Khớp gian đốt # @'
            add(f'{k} interphalangeal joint of {d}','|'.join(z.replace('#',y) for z,y in zip(f(s).split('|'),x)).replace('指间关节','趾间关节' if not hand else '指间关节'))
for i in range(1,6):
    if i>1: add(f'{OR[i]} carpometacarpal joint',f'المفصل الرسغي السنعي {arо[i]}|Articulatio carpometacarpalis {lao[i]}|{i}. Karpometakarpalgelenk|{i}. karpometakarpal eklem|{i}e articulation carpo-métacarpienne|{i}.ª articulación carpometacarpiana|{i}ª articulação carpometacarpal|{i}ª articolazione carpometacarpale|第{i}腕掌关节|第{i}手根中手関節|{i}번 손목손허리관절|{i}वाँ CMC जोड़|Khớp cổ bàn tay {i}')
    add(f'{OR[i]} tarsometatarsal joint',f'المفصل الرصغي المشطي {arо[i]}|Articulatio tarsometatarsalis {lao[i]}|{i}. Tarsometatarsalgelenk|{i}. tarsometatarsal eklem|{i}e articulation tarso-métatarsienne|{i}.ª articulación tarsometatarsiana|{i}ª articulação tarsometatarsal|{i}ª articolazione tarsometatarsale|第{i}跗跖关节|第{i}足根中足関節|{i}번 발목발허리관절|{i}वाँ TMT जोड़|Khớp cổ bàn chân {i}')
for r in ('II and III','III and IV','IV and V'):
    x=r.replace(' and ','–'); add(f'Intermetacarpal joint between bones {r}',f'المفصل بين الأسناع {x}|Articulatio intermetacarpalis {x}|Intermetakarpalgelenk {x}|{x} intermetakarpal eklem|Articulation intermétacarpienne {x}|Articulación intermetacarpiana {x}|Articulação intermetacarpal {x}|Articolazione intermetacarpale {x}|{x}掌骨间关节|{x}中手間関節|{x} 손허리뼈사이관절|{x} अंतरमेटाकार्पल जोड़|Khớp gian đốt bàn tay {x}')
full='''Glenohumeral (shoulder) joint|مفصل الكتف (الحقاني العضدي)|Articulatio humeri|Schultergelenk|Omuz eklemi|Articulation gléno-humérale (épaule)|Articulación glenohumeral (hombro)|Articulação glenoumeral (ombro)|Articolazione gleno-omerale (spalla)|肩关节|肩関節（肩甲上腕関節）|어깨관절|कंधे का जोड़|Khớp vai (ổ chảo – cánh tay)
Acromioclavicular joint|المفصل الأخرمي الترقوي|Articulatio acromioclavicularis|Akromioklavikulargelenk|Akromioklaviküler eklem|Articulation acromio-claviculaire|Articulación acromioclavicular|Articulação acromioclavicular|Articolazione acromioclavicolare|肩锁关节|肩鎖関節|봉우리빗장관절|एक्रोमियोक्लेविकुलर जोड़|Khớp cùng đòn
Sternoclavicular joint|المفصل القصي الترقوي|Articulatio sternoclavicularis|Sternoklavikulargelenk|Sternoklaviküler eklem|Articulation sterno-claviculaire|Articulación esternoclavicular|Articulação esternoclavicular|Articolazione sternoclavicolare|胸锁关节|胸鎖関節|복장빗장관절|स्टर्नोक्लेविकुलर जोड़|Khớp ức đòn
Humero-ulnar joint|المفصل العضدي الزندي|Articulatio humeroulnaris|Humeroulnargelenk|Humeroulnar eklem|Articulation huméro-ulnaire|Articulación humerocubital|Articulação umeroulnar|Articolazione omero-ulnare|肱尺关节|腕尺関節|위팔자관절|ह्यूमरोअल्नर जोड़|Khớp cánh tay – trụ
Humeroradial joint|المفصل العضدي الكعبري|Articulatio humeroradialis|Humeroradialgelenk|Humeroradial eklem|Articulation huméro-radiale|Articulación humerorradial|Articulação umerorradial|Articolazione omero-radiale|肱桡关节|腕橈関節|위팔노관절|ह्यूमरोरेडियल जोड़|Khớp cánh tay – quay
Proximal radio-ulnar joint|المفصل الكعبري الزندي الداني|Articulatio radioulnaris proximalis|Proximales Radioulnargelenk|Proksimal radioulnar eklem|Articulation radio-ulnaire proximale|Articulación radiocubital proximal|Articulação radioulnar proximal|Articolazione radio-ulnare prossimale|桡尺近侧关节|近位橈尺関節|몸쪽노자관절|निकट रेडियोअल्नर जोड़|Khớp quay trụ gần
Distal radio-ulnar joint|المفصل الكعبري الزندي القاصي|Articulatio radioulnaris distalis|Distales Radioulnargelenk|Distal radioulnar eklem|Articulation radio-ulnaire distale|Articulación radiocubital distal|Articulação radioulnar distal|Articolazione radio-ulnare distale|桡尺远侧关节|遠位橈尺関節|먼쪽노자관절|दूरस्थ रेडियोअल्नर जोड़|Khớp quay trụ xa
Radiocarpal (wrist) joint|المفصل الكعبري الرسغي (الرسغ)|Articulatio radiocarpalis|Proximales Handgelenk|Radiokarpal (el bileği) eklemi|Articulation radio-carpienne (poignet)|Articulación radiocarpiana (muñeca)|Articulação radiocarpal (punho)|Articolazione radiocarpica (polso)|桡腕关节|橈骨手根関節|손목관절|कलाई का जोड़|Khớp quay cổ tay
Midcarpal joint|المفصل بين صفي الرسغ|Articulatio mediocarpalis|Mediokarpalgelenk|Midkarpal eklem|Articulation médio-carpienne|Articulación mediocarpiana|Articulação mediocarpal|Articolazione mediocarpica|腕中关节|手根中央関節|손목뼈중간관절|मध्यकार्पल जोड़|Khớp giữa cổ tay
Pisotriquetral joint (joint of pisiform)|المفصل الحمصي المثلثي|Articulatio ossis pisiformis|Pisotriquetralgelenk|Pisotrikuetral eklem|Articulation pisi-triquétrale|Articulación del pisiforme|Articulação do pisiforme|Articolazione del pisiforme|豌豆骨关节|豆状骨関節|콩알뼈관절|पिसिफॉर्म का जोड़|Khớp xương đậu
Carpometacarpal joint of thumb|المفصل الرسغي السنعي للإبهام|Articulatio carpometacarpalis pollicis|Daumensattelgelenk|Başparmak karpometakarpal eklemi|Articulation trapézo-métacarpienne|Articulación carpometacarpiana del pulgar|Articulação carpometacarpal do polegar|Articolazione carpometacarpale del pollice|拇指腕掌关节|母指の手根中手関節|엄지손목손허리관절|अँगूठे का CMC जोड़|Khớp cổ bàn ngón cái
Sacro-iliac joint|المفصل العجزي الحرقفي|Articulatio sacroiliaca|Iliosakralgelenk|Sakroiliak eklem|Articulation sacro-iliaque|Articulación sacroilíaca|Articulação sacroilíaca|Articolazione sacroiliaca|骶髂关节|仙腸関節|엉치엉덩관절|सैक्रोइलियक जोड़|Khớp cùng chậu
Hip joint|مفصل الورك|Articulatio coxae|Hüftgelenk|Kalça eklemi|Articulation coxo-fémorale (hanche)|Articulación coxofemoral (cadera)|Articulação do quadril|Articolazione dell'anca|髋关节|股関節|엉덩관절|कूल्हे का जोड़|Khớp hông
Patellofemoral joint|المفصل الرضفي الفخذي|Articulatio femoropatellaris|Femoropatellargelenk|Patellofemoral eklem|Articulation fémoro-patellaire|Articulación femororrotuliana|Articulação femoropatelar|Articolazione femoro-rotulea|髌股关节|膝蓋大腿関節|무릎넙다리관절|पटेलोफेमोरल जोड़|Khớp đùi – bánh chè
Medial tibiofemoral joint|المفصل الفخذي الظنبوبي الإنسي|Articulatio femorotibialis medialis|Mediales Femorotibialgelenk|Medial tibiofemoral eklem|Articulation fémoro-tibiale médiale|Articulación femorotibial medial|Articulação femorotibial medial|Articolazione femoro-tibiale mediale|胫股内侧关节|内側大腿脛骨関節|안쪽정강넙다리관절|मध्यवर्ती टिबियोफेमोरल जोड़|Khớp đùi chày trong
Lateral tibiofemoral joint|المفصل الفخذي الظنبوبي الوحشي|Articulatio femorotibialis lateralis|Laterales Femorotibialgelenk|Lateral tibiofemoral eklem|Articulation fémoro-tibiale latérale|Articulación femorotibial lateral|Articulação femorotibial lateral|Articolazione femoro-tibiale laterale|胫股外侧关节|外側大腿脛骨関節|가쪽정강넙다리관절|पार्श्व टिबियोफेमोरल जोड़|Khớp đùi chày ngoài
Superior tibiofibular joint|المفصل الظنبوبي الشظوي العلوي|Articulatio tibiofibularis superior|Oberes Tibiofibulargelenk|Üst tibiofibular eklem|Articulation tibio-fibulaire supérieure|Articulación tibioperonea superior|Articulação tibiofibular superior|Articolazione tibio-fibulare superiore|胫腓近侧关节|上脛腓関節|위정강종아리관절|ऊर्ध्व टिबियोफिबुलर जोड़|Khớp chày mác trên
Inferior tibiofibular joint (tibiofibular syndesmosis)|الارتفاق الظنبوبي الشظوي السفلي|Syndesmosis tibiofibularis|Tibiofibulare Syndesmose|Tibiofibular sindesmoz|Syndesmose tibio-fibulaire|Sindesmosis tibioperonea|Sindesmose tibiofibular|Sindesmosi tibio-fibulare|胫腓远侧连结|脛腓靱帯結合|아래정강종아리인대결합|टिबियोफिबुलर सिंडेस्मोसिस|Khớp chày mác dưới
Talocrural (ankle) joint|مفصل الكاحل|Articulatio talocruralis|Oberes Sprunggelenk|Ayak bileği eklemi|Articulation talo-crurale (cheville)|Articulación talocrural (tobillo)|Articulação talocrural (tornozelo)|Articolazione talocrurale (caviglia)|距小腿关节（踝关节）|距腿関節|발목관절|टखने का जोड़|Khớp cổ chân
Subtalar (talocalcaneal) joint|المفصل تحت الكاحل|Articulatio subtalaris|Unteres Sprunggelenk (subtalar)|Subtalar eklem|Articulation subtalaire|Articulación subastragalina|Articulação subtalar|Articolazione sottoastragalica|距下关节|距骨下関節|목말밑관절|सबटेलर जोड़|Khớp dưới sên
Talonavicular joint (part of talocalcaneonavicular joint)|المفصل الكاحلي الزورقي|Articulatio talonavicularis (pars articulationis talocalcaneonavicularis)|Talonavikulargelenk|Talonaviküler eklem|Articulation talo-naviculaire|Articulación astragaloescafoidea|Articulação talonavicular|Articolazione astragalo-scafoidea|距舟关节|距舟関節|목말발배관절|टेलोनेविकुलर जोड़|Khớp sên – ghe
Calcaneocuboid joint|المفصل العقبي النردي|Articulatio calcaneocuboidea|Kalkaneokuboidgelenk|Kalkaneokuboid eklem|Articulation calcanéo-cuboïdienne|Articulación calcaneocuboidea|Articulação calcaneocubóidea|Articolazione calcaneo-cuboidea|跟骰关节|踵立方関節|발꿈치입방관절|कैल्केनियोक्यूबॉइड जोड़|Khớp gót – hộp
Cuneonavicular joint|المفصل الإسفيني الزورقي|Articulatio cuneonavicularis|Kuneonavikulargelenk|Kuneonaviküler eklem|Articulation cunéo-naviculaire|Articulación cuneonavicular|Articulação cuneonavicular|Articolazione cuneo-scafoidea|楔舟关节|楔舟関節|쐐기발배관절|क्यूनियोनेविकुलर जोड़|Khớp chêm – ghe
Medial intercuneiform joint|المفصل بين الإسفينيين الإنسي|Articulatio intercuneiformis medialis|Mediales Intercuneiformgelenk|Medial interkuneiform eklem|Articulation intercunéiforme médiale|Articulación intercuneiforme medial|Articulação intercuneiforme medial|Articolazione intercuneiforme mediale|内侧楔间关节|内側楔間関節|안쪽쐐기뼈사이관절|मध्यवर्ती इंटरक्यूनिफॉर्म जोड़|Khớp gian chêm trong
Lateral intercuneiform joint|المفصل بين الإسفينيين الوحشي|Articulatio intercuneiformis lateralis|Laterales Intercuneiformgelenk|Lateral interkuneiform eklem|Articulation intercunéiforme latérale|Articulación intercuneiforme lateral|Articulação intercuneiforme lateral|Articolazione intercuneiforme laterale|外侧楔间关节|外側楔間関節|가쪽쐐기뼈사이관절|पार्श्व इंटरक्यूनिफॉर्म जोड़|Khớp gian chêm ngoài
Cuneocuboid joint|المفصل الإسفيني النردي|Articulatio cuneocuboidea|Kuneokuboidgelenk|Kuneokuboid eklem|Articulation cunéo-cuboïdienne|Articulación cuneocuboidea|Articulação cuneocubóidea|Articolazione cuneo-cuboidea|楔骰关节|楔立方関節|쐐기입방관절|क्यूनियोक्यूबॉइड जोड़|Khớp chêm – hộp
Temporomandibular joint|المفصل الصدغي الفكي|Articulatio temporomandibularis|Kiefergelenk|Temporomandibular eklem|Articulation temporo-mandibulaire|Articulación temporomandibular|Articulação temporomandibular|Articolazione temporo-mandibolare|颞下颌关节|顎関節|턱관절|टेम्पोरोमैंडिबुलर जोड़|Khớp thái dương hàm
Atlanto-occipital joint|المفصل الفهقي القذالي|Articulatio atlantooccipitalis|Atlantookzipitalgelenk|Atlantooksipital eklem|Articulation atlanto-occipitale|Articulación atlantooccipital|Articulação atlanto-occipital|Articolazione atlanto-occipitale|寰枕关节|環椎後頭関節|고리뒤통수관절|एटलांटो-ऑक्सिपिटल जोड़|Khớp đội chẩm
Median atlanto-axial joint|المفصل الفهقي المحوري الناصف|Articulatio atlantoaxialis mediana|Mittleres Atlantoaxialgelenk|Median atlantoaksiyal eklem|Articulation atlanto-axoïdienne médiane|Articulación atlantoaxoidea media|Articulação atlantoaxial mediana|Articolazione atlanto-assiale mediana|寰枢正中关节|正中環軸関節|정중고리중쇠관절|मध्य एटलांटो-एक्सियल जोड़|Khớp đội trục giữa
Lateral atlanto-axial joint|المفصل الفهقي المحوري الوحشي|Articulatio atlantoaxialis lateralis|Seitliches Atlantoaxialgelenk|Lateral atlantoaksiyal eklem|Articulation atlanto-axoïdienne latérale|Articulación atlantoaxoidea lateral|Articulação atlantoaxial lateral|Articolazione atlanto-assiale laterale|寰枢外侧关节|外側環軸関節|가쪽고리중쇠관절|पार्श्व एटलांटो-एक्सियल जोड़|Khớp đội trục bên
Manubriosternal joint|المفصل بين قبضة القص وجسمه|Symphysis manubriosternalis|Manubriosternalgelenk|Manubriosternal eklem|Articulation manubrio-sternale|Articulación manubrioesternal|Articulação manubriesternal|Articolazione manubrio-sternale|胸骨柄体结合|胸骨柄結合|복장뼈자루결합|मैनुब्रियोस्टर्नल जोड़|Khớp cán ức – thân ức
Xiphisternal joint|المفصل الرهابي القصي|Symphysis xiphosternalis|Xiphosternalgelenk|Ksifisternal eklem|Articulation xipho-sternale|Articulación xifoesternal|Articulação xifoesternal|Articolazione xifo-sternale|胸骨剑突结合|胸骨剣結合|칼돌기결합|ज़िफ़िस्टर्नल जोड़|Khớp mũi kiếm – thân ức
Lumbosacral joint (zygapophysial joint L5–S1)|المفصل القطني العجزي (الوجيهي L5–S1)|Articulatio lumbosacralis|Lumbosakralgelenk (Facettengelenk L5–S1)|Lumbosakral eklem (L5–S1)|Articulation lombo-sacrée (L5–S1)|Articulación lumbosacra (L5–S1)|Articulação lombossacral (L5–S1)|Articolazione lombosacrale (L5–S1)|腰骶关节（L5–S1）|腰仙関節（L5–S1）|허리엉치관절 (L5–S1)|लम्बोसैक्रल जोड़ (L5–S1)|Khớp thắt lưng cùng (L5–S1)
Coronal suture|الدرز الإكليلي|Sutura coronalis|Kranznaht|Sutura coronalis|Suture coronale|Sutura coronal|Sutura coronal|Sutura coronale|冠状缝|冠状縫合|관상봉합|कोरोनल सीवन|Khớp vành
Sagittal suture|الدرز السهمي|Sutura sagittalis|Pfeilnaht|Sutura sagittalis|Suture sagittale|Sutura sagital|Sutura sagital|Sutura sagittale|矢状缝|矢状縫合|시상봉합|सैजिटल सीवन|Khớp dọc
Lambdoid suture|الدرز اللامي|Sutura lambdoidea|Lambdanaht|Sutura lambdoidea|Suture lambdoïde|Sutura lambdoidea|Sutura lambdoide|Sutura lambdoidea|人字缝|ラムダ縫合|시옷봉합|लैम्ब्डॉइड सीवन|Khớp lambda
Squamous suture|الدرز الصدفي|Sutura squamosa|Schuppennaht|Sutura squamosa|Suture squameuse|Sutura escamosa|Sutura escamosa|Sutura squamosa|鳞缝|鱗状縫合|비늘봉합|स्क्वैमस सीवन|Khớp trai
Occipitomastoid suture|الدرز القذالي الخشائي|Sutura occipitomastoidea|Sutura occipitomastoidea|Sutura occipitomastoidea|Suture occipito-mastoïdienne|Sutura occipitomastoidea|Sutura occipitomastóidea|Sutura occipitomastoidea|枕乳缝|後頭乳突縫合|뒤통수꼭지봉합|ऑक्सिपिटोमैस्टॉइड सीवन|Khớp chẩm – chũm
Parietomastoid suture|الدرز الجداري الخشائي|Sutura parietomastoidea|Sutura parietomastoidea|Sutura parietomastoidea|Suture pariéto-mastoïdienne|Sutura parietomastoidea|Sutura parietomastóidea|Sutura parietomastoidea|顶乳缝|頭頂乳突縫合|마루꼭지봉합|पैराइटोमैस्टॉइड सीवन|Khớp đỉnh – chũm
Sphenofrontal suture|الدرز الوتدي الجبهي|Sutura sphenofrontalis|Sutura sphenofrontalis|Sutura sphenofrontalis|Suture sphéno-frontale|Sutura esfenofrontal|Sutura esfenofrontal|Sutura sfenofrontale|蝶额缝|蝶前頭縫合|나비이마봉합|स्फीनोफ्रंटल सीवन|Khớp bướm – trán
Sphenoparietal suture (pterion)|الدرز الوتدي الجداري (البتيريون)|Sutura sphenoparietalis|Sutura sphenoparietalis (Pterion)|Sutura sphenoparietalis (pterion)|Suture sphéno-pariétale (ptérion)|Sutura esfenoparietal (pterion)|Sutura esfenoparietal (ptério)|Sutura sfenoparietale (pterion)|蝶顶缝（翼点）|蝶頭頂縫合（プテリオン）|나비마루봉합|स्फीनोपैराइटल सीवन (टेरियन)|Khớp bướm – đỉnh (pterion)
Sphenosquamous suture|الدرز الوتدي الصدفي|Sutura sphenosquamosa|Sutura sphenosquamosa|Sutura sphenosquamosa|Suture sphéno-squameuse|Sutura esfenoescamosa|Sutura esfenoescamosa|Sutura sfenosquamosa|蝶鳞缝|蝶鱗縫合|나비비늘봉합|स्फीनोस्क्वैमस सीवन|Khớp bướm – trai
Sphenozygomatic suture|الدرز الوتدي الوجني|Sutura sphenozygomatica|Sutura sphenozygomatica|Sutura sphenozygomatica|Suture sphéno-zygomatique|Sutura esfenocigomática|Sutura esfenozigomática|Sutura sfenozigomatica|蝶颧缝|蝶頬骨縫合|나비광대봉합|स्फीनोज़ाइगोमैटिक सीवन|Khớp bướm – gò má
Frontozygomatic suture|الدرز الجبهي الوجني|Sutura frontozygomatica|Sutura frontozygomatica|Sutura frontozygomatica|Suture fronto-zygomatique|Sutura frontocigomática|Sutura frontozigomática|Sutura frontozigomatica|额颧缝|前頭頬骨縫合|이마광대봉합|फ्रंटोज़ाइगोमैटिक सीवन|Khớp trán – gò má
Temporozygomatic suture|الدرز الصدغي الوجني|Sutura temporozygomatica|Sutura temporozygomatica|Sutura temporozygomatica|Suture temporo-zygomatique|Sutura temporocigomática|Sutura temporozigomática|Sutura temporozigomatica|颞颧缝|側頭頬骨縫合|관자광대봉합|टेम्पोरोज़ाइगोमैटिक सीवन|Khớp thái dương – gò má
Zygomaticomaxillary suture|الدرز الوجني الفكي|Sutura zygomaticomaxillaris|Sutura zygomaticomaxillaris|Sutura zygomaticomaxillaris|Suture zygomatico-maxillaire|Sutura cigomaticomaxilar|Sutura zigomaticomaxilar|Sutura zigomaticomascellare|颧上颌缝|頬骨上顎縫合|광대위턱봉합|ज़ाइगोमैटिकोमैक्सिलरी सीवन|Khớp gò má – hàm trên
Frontomaxillary suture|الدرز الجبهي الفكي|Sutura frontomaxillaris|Sutura frontomaxillaris|Sutura frontomaxillaris|Suture fronto-maxillaire|Sutura frontomaxilar|Sutura frontomaxilar|Sutura frontomascellare|额上颌缝|前頭上顎縫合|이마위턱봉합|फ्रंटोमैक्सिलरी सीवन|Khớp trán – hàm trên
Frontonasal suture|الدرز الجبهي الأنفي|Sutura frontonasalis|Sutura frontonasalis|Sutura frontonasalis|Suture fronto-nasale|Sutura frontonasal|Sutura frontonasal|Sutura frontonasale|额鼻缝|前頭鼻骨縫合|이마코봉합|फ्रंटोनेज़ल सीवन|Khớp trán – mũi
Internasal suture|الدرز بين الأنفيين|Sutura internasalis|Sutura internasalis|Sutura internasalis|Suture internasale|Sutura internasal|Sutura internasal|Sutura internasale|鼻骨间缝|鼻骨間縫合|코뼈사이봉합|इंटरनेज़ल सीवन|Khớp gian mũi
Nasomaxillary suture|الدرز الأنفي الفكي|Sutura nasomaxillaris|Sutura nasomaxillaris|Sutura nasomaxillaris|Suture naso-maxillaire|Sutura nasomaxilar|Sutura nasomaxilar|Sutura nasomascellare|鼻上颌缝|鼻骨上顎縫合|코위턱봉합|नेज़ोमैक्सिलरी सीवन|Khớp mũi – hàm trên
Intermaxillary suture|الدرز بين الفكين|Sutura intermaxillaris|Sutura intermaxillaris|Sutura intermaxillaris|Suture intermaxillaire|Sutura intermaxilar|Sutura intermaxilar|Sutura intermascellare|上颌间缝|上顎間縫合|위턱뼈사이봉합|इंटरमैक्सिलरी सीवन|Khớp gian hàm trên
Median palatine suture|الدرز الحنكي الناصف|Sutura palatina mediana|Sutura palatina mediana|Sutura palatina mediana|Suture palatine médiane|Sutura palatina media|Sutura palatina mediana|Sutura palatina mediana|腭正中缝|正中口蓋縫合|정중입천장봉합|मध्य तालव्य सीवन|Khớp khẩu cái giữa
Transverse palatine suture|الدرز الحنكي المستعرض|Sutura palatina transversa|Sutura palatina transversa|Sutura palatina transversa|Suture palatine transverse|Sutura palatina transversa|Sutura palatina transversa|Sutura palatina trasversa|腭横缝|横口蓋縫合|가로입천장봉합|अनुप्रस्थ तालव्य सीवन|Khớp khẩu cái ngang
Lacrimomaxillary suture|الدرز الدمعي الفكي|Sutura lacrimomaxillaris|Sutura lacrimomaxillaris|Sutura lacrimomaxillaris|Suture lacrymo-maxillaire|Sutura lacrimomaxilar|Sutura lacrimomaxilar|Sutura lacrimomascellare|泪上颌缝|涙骨上顎縫合|눈물위턱봉합|लैक्रिमोमैक्सिलरी सीवन|Khớp lệ – hàm trên
Frontolacrimal suture|الدرز الجبهي الدمعي|Sutura frontolacrimalis|Sutura frontolacrimalis|Sutura frontolacrimalis|Suture fronto-lacrymale|Sutura frontolagrimal|Sutura frontolacrimal|Sutura frontolacrimale|额泪缝|前頭涙骨縫合|이마눈물봉합|फ्रंटोलैक्रिमल सीवन|Khớp trán – lệ
Frontoethmoidal suture|الدرز الجبهي الغربالي|Sutura frontoethmoidalis|Sutura frontoethmoidalis|Sutura frontoethmoidalis|Suture fronto-ethmoïdale|Sutura frontoetmoidal|Sutura frontoetmoidal|Sutura frontoetmoidale|额筛缝|前頭篩骨縫合|이마벌집봉합|फ्रंटोएथमॉइडल सीवन|Khớp trán – sàng
Ethmoidolacrimal suture|الدرز الغربالي الدمعي|Sutura ethmoidolacrimalis|Sutura ethmoidolacrimalis|Sutura ethmoidolacrimalis|Suture ethmoïdo-lacrymale|Sutura etmoidolagrimal|Sutura etmoidolacrimal|Sutura etmoidolacrimale|筛泪缝|篩骨涙骨縫合|벌집눈물봉합|एथमॉइडोलैक्रिमल सीवन|Khớp sàng – lệ
Spheno-occipital synchondrosis (fused in the adult)|الارتفاق الوتدي القذالي (ملتحم عند البالغ)|Synchondrosis sphenooccipitalis (in adulto ossificata)|Synchondrosis sphenooccipitalis (beim Erwachsenen verknöchert)|Synchondrosis sphenooccipitalis (erişkinde kaynamış)|Synchondrose sphéno-occipitale (soudée chez l'adulte)|Sincondrosis esfenooccipital (fusionada en el adulto)|Sincondrose esfeno-occipital (fundida no adulto)|Sincondrosi sfeno-occipitale (fusa nell'adulto)|蝶枕软骨结合（成人已骨化）|蝶後頭軟骨結合（成人では骨化）|나비뒤통수연골결합 (성인에서 융합)|स्फीनो-ऑक्सिपिटल सिंकोंड्रोसिस (वयस्क में जुड़ा)|Khớp sụn bướm chẩm (đã cốt hóa ở người lớn)
Petro-occipital fissure|الشق الصخري القذالي|Fissura petrooccipitalis|Fissura petrooccipitalis|Fissura petrooccipitalis|Fissure pétro-occipitale|Fisura petrooccipital|Fissura petro-occipital|Fessura petro-occipitale|岩枕裂|錐体後頭裂|바위뒤통수틈새|पेट्रो-ऑक्सिपिटल विदर|Khe đá – chẩm
Sphenovomerine suture|الدرز الوتدي الميكعي|Sutura sphenovomeriana|Sutura sphenovomeriana|Sutura sphenovomeriana|Suture sphéno-vomérienne|Sutura esfenovomeriana|Sutura esfenovomeriana|Sutura sfenovomerale|蝶犁缝|蝶鋤骨縫合|나비보습봉합|स्फीनोवोमेरियन सीवन|Khớp bướm – lá mía
Central sulcus (of Rolando)|التلم المركزي (رولاندو)|Sulcus centralis|Sulcus centralis (Rolandi)|Sulcus centralis (Rolando)|Sillon central (de Rolando)|Surco central (de Rolando)|Sulco central (de Rolando)|Solco centrale (di Rolando)|中央沟|中心溝|중심고랑|केंद्रीय परिखा (रोलैंडो)|Rãnh trung tâm (Rolando)
Precentral sulcus|التلم أمام المركزي|Sulcus precentralis|Sulcus precentralis|Sulcus precentralis|Sillon précentral|Surco precentral|Sulco pré-central|Solco precentrale|中央前沟|中心前溝|중심앞고랑|पूर्व-केंद्रीय परिखा|Rãnh trước trung tâm
Postcentral sulcus|التلم خلف المركزي|Sulcus postcentralis|Sulcus postcentralis|Sulcus postcentralis|Sillon postcentral|Surco poscentral|Sulco pós-central|Solco postcentrale|中央后沟|中心後溝|중심뒤고랑|पश्च-केंद्रीय परिखा|Rãnh sau trung tâm
Superior frontal sulcus|التلم الجبهي العلوي|Sulcus frontalis superior|Sulcus frontalis superior|Sulcus frontalis superior|Sillon frontal supérieur|Surco frontal superior|Sulco frontal superior|Solco frontale superiore|额上沟|上前頭溝|위이마고랑|ऊर्ध्व ललाट परिखा|Rãnh trán trên
Inferior frontal sulcus|التلم الجبهي السفلي|Sulcus frontalis inferior|Sulcus frontalis inferior|Sulcus frontalis inferior|Sillon frontal inférieur|Surco frontal inferior|Sulco frontal inferior|Solco frontale inferiore|额下沟|下前頭溝|아래이마고랑|अधो ललाट परिखा|Rãnh trán dưới
Lateral sulcus (of Sylvius), posterior ramus|التلم الوحشي (سيلفيوس)، الفرع الخلفي|Sulcus lateralis, ramus posterior|Sulcus lateralis (Sylvii), Ramus posterior|Sulcus lateralis (Sylvius), ramus posterior|Sillon latéral (de Sylvius), branche postérieure|Surco lateral (de Silvio), ramo posterior|Sulco lateral (de Sylvius), ramo posterior|Solco laterale (di Silvio), ramo posteriore|外侧沟后支|外側溝（シルビウス溝）後枝|가쪽고랑 뒤가지|पार्श्व परिखा (सिल्वियस), पश्च शाखा|Rãnh bên (Sylvius), nhánh sau
Anterior ascending ramus of lateral sulcus|الفرع الأمامي الصاعد للتلم الوحشي|Sulcus lateralis, ramus ascendens|Sulcus lateralis, Ramus ascendens|Sulcus lateralis, ramus ascendens|Branche ascendante du sillon latéral|Ramo ascendente del surco lateral|Ramo ascendente do sulco lateral|Ramo ascendente del solco laterale|外侧沟升支|外側溝上行枝|가쪽고랑 오름가지|पार्श्व परिखा की आरोही शाखा|Nhánh lên rãnh bên
Anterior horizontal ramus of lateral sulcus|الفرع الأمامي الأفقي للتلم الوحشي|Sulcus lateralis, ramus anterior|Sulcus lateralis, Ramus anterior|Sulcus lateralis, ramus anterior|Branche horizontale antérieure du sillon latéral|Ramo horizontal anterior del surco lateral|Ramo horizontal anterior do sulco lateral|Ramo orizzontale anteriore del solco laterale|外侧沟前水平支|外側溝前枝|가쪽고랑 앞가지|पार्श्व परिखा की अग्र क्षैतिज शाखा|Nhánh ngang trước rãnh bên
Superior temporal sulcus|التلم الصدغي العلوي|Sulcus temporalis superior|Sulcus temporalis superior|Sulcus temporalis superior|Sillon temporal supérieur|Surco temporal superior|Sulco temporal superior|Solco temporale superiore|颞上沟|上側頭溝|위관자고랑|ऊर्ध्व शंखक परिखा|Rãnh thái dương trên
Inferior temporal sulcus|التلم الصدغي السفلي|Sulcus temporalis inferior|Sulcus temporalis inferior|Sulcus temporalis inferior|Sillon temporal inférieur|Surco temporal inferior|Sulco temporal inferior|Solco temporale inferiore|颞下沟|下側頭溝|아래관자고랑|अधो शंखक परिखा|Rãnh thái dương dưới
Occipitotemporal sulcus|التلم القذالي الصدغي|Sulcus occipitotemporalis|Sulcus occipitotemporalis|Sulcus occipitotemporalis|Sillon occipito-temporal|Surco occipitotemporal|Sulco occipitotemporal|Solco occipitotemporale|枕颞沟|後頭側頭溝|뒤통수관자고랑|ऑक्सिपिटोटेम्पोरल परिखा|Rãnh chẩm – thái dương
Collateral sulcus|التلم الجانبي|Sulcus collateralis|Sulcus collateralis|Sulcus collateralis|Sillon collatéral|Surco colateral|Sulco colateral|Solco collaterale|侧副沟|側副溝|곁고랑|संपार्श्विक परिखा|Rãnh bên phụ
Rhinal sulcus|التلم الشمي (الأنفي)|Sulcus rhinalis|Sulcus rhinalis|Sulcus rhinalis|Sillon rhinal|Surco rinal|Sulco rinal|Solco rinale|嗅脑沟|嗅脳溝|후각뇌고랑|राइनल परिखा|Rãnh khứu
Intraparietal sulcus|التلم داخل الجداري|Sulcus intraparietalis|Sulcus intraparietalis|Sulcus intraparietalis|Sillon intrapariétal|Surco intraparietal|Sulco intraparietal|Solco intraparietale|顶内沟|頭頂間溝|마루엽속고랑|अंतःपार्श्विक परिखा|Rãnh trong đỉnh
Primary intermediate sulcus (of Jensen)|التلم المتوسط الأول (جنسن)|Sulcus intermedius primus|Sulcus intermedius primus (Jensen)|Sulcus intermedius primus (Jensen)|Sillon intermédiaire primaire (de Jensen)|Surco intermedio primario (de Jensen)|Sulco intermediário primário (de Jensen)|Solco intermedio primario (di Jensen)|第一中间沟（Jensen）|第一中間溝（イェンセン）|일차중간고랑 (Jensen)|प्राथमिक मध्यवर्ती परिखा (जेन्सन)|Rãnh trung gian thứ nhất (Jensen)
Anterior occipital sulcus|التلم القذالي الأمامي|Sulcus occipitalis anterior|Sulcus occipitalis anterior|Sulcus occipitalis anterior|Sillon occipital antérieur|Surco occipital anterior|Sulco occipital anterior|Solco occipitale anteriore|枕前沟|前後頭溝|앞뒤통수고랑|अग्र ऑक्सिपिटल परिखा|Rãnh chẩm trước
Parieto-occipital sulcus|التلم الجداري القذالي|Sulcus parietooccipitalis|Sulcus parietooccipitalis|Sulcus parietooccipitalis|Sillon pariéto-occipital|Surco parietooccipital|Sulco parieto-occipital|Solco parieto-occipitale|顶枕沟|頭頂後頭溝|마루뒤통수고랑|पैराइटो-ऑक्सिपिटल परिखा|Rãnh đỉnh – chẩm
Calcarine sulcus|التلم المهمازي|Sulcus calcarinus|Sulcus calcarinus|Sulcus calcarinus|Sillon calcarin|Surco calcarino|Sulco calcarino|Solco calcarino|距状沟|鳥距溝|새발톱고랑|कैल्केराइन परिखा|Rãnh cựa
Cingulate sulcus|التلم الحزامي|Sulcus cinguli|Sulcus cinguli|Sulcus cinguli|Sillon cingulaire|Surco del cíngulo|Sulco do cíngulo|Solco del cingolo|扣带沟|帯状溝|띠고랑|सिंगुलेट परिखा|Rãnh đai
Subparietal sulcus|التلم تحت الجداري|Sulcus subparietalis|Sulcus subparietalis|Sulcus subparietalis|Sillon subpariétal|Surco subparietal|Sulco subparietal|Solco sottoparietale|顶下沟|頭頂下溝|마루밑고랑|अधःपार्श्विक परिखा|Rãnh dưới đỉnh
Paracentral sulcus|التلم جنيب المركزي|Sulcus paracentralis|Sulcus paracentralis|Sulcus paracentralis|Sillon paracentral|Surco paracentral|Sulco paracentral|Solco paracentrale|旁中央沟|中心傍溝|중심곁고랑|पैरासेंट्रल परिखा|Rãnh cạnh trung tâm
Olfactory sulcus|التلم الشمي|Sulcus olfactorius|Sulcus olfactorius|Sulcus olfactorius|Sillon olfactif|Surco olfatorio|Sulco olfatório|Solco olfattorio|嗅沟|嗅溝|후각고랑|घ्राण परिखा|Rãnh khứu giác
Orbital sulci|الأتلام الحجاجية|Sulci orbitales|Sulci orbitales|Sulci orbitales|Sillons orbitaires|Surcos orbitarios|Sulcos orbitais|Solchi orbitali|眶沟|眼窩溝|눈확고랑|कक्षीय परिखाएँ|Các rãnh ổ mắt
Longitudinal cerebral fissure|الشق المخي الطولاني|Fissura longitudinalis cerebri|Fissura longitudinalis cerebri|Fissura longitudinalis cerebri|Fissure longitudinale du cerveau|Cisura longitudinal del cerebro|Fissura longitudinal do cérebro|Fessura longitudinale del cervello|大脑纵裂|大脳縦裂|대뇌세로틈새|अनुदैर्ध्य प्रमस्तिष्क विदर|Khe dọc đại não
Central sulcus of insula|التلم المركزي للجزيرة|Sulcus centralis insulae|Sulcus centralis insulae|Sulcus centralis insulae|Sillon central de l'insula|Surco central de la ínsula|Sulco central da ínsula|Solco centrale dell'insula|岛中央沟|島中心溝|섬중심고랑|इन्सुला की केंद्रीय परिखा|Rãnh trung tâm thùy đảo
Circular sulcus of insula|التلم الدائري للجزيرة|Sulcus circularis insulae|Sulcus circularis insulae|Sulcus circularis insulae|Sillon circulaire de l'insula|Surco circular de la ínsula|Sulco circular da ínsula|Solco circolare dell'insula|岛环状沟|島輪状溝|섬둘레고랑|इन्सुला की वृत्ताकार परिखा|Rãnh vòng thùy đảo
Primary fissure of cerebellum|الشق الأولي للمخيخ|Fissura prima cerebelli|Fissura prima cerebelli|Fissura prima cerebelli|Fissure primaire du cervelet|Fisura primaria del cerebelo|Fissura primária do cerebelo|Fessura primaria del cervelletto|小脑原裂|小脳第一裂|소뇌첫째틈새|अनुमस्तिष्क का प्राथमिक विदर|Khe thứ nhất tiểu não
Posterior superior fissure of cerebellum|الشق الخلفي العلوي للمخيخ|Fissura posterior superior cerebelli|Fissura posterior superior cerebelli|Fissura posterior superior cerebelli|Fissure postéro-supérieure du cervelet|Fisura posterosuperior del cerebelo|Fissura posterossuperior do cerebelo|Fessura posterosuperiore del cervelletto|小脑后上裂|小脳後上裂|소뇌위뒤틈새|अनुमस्तिष्क का पश्च-ऊर्ध्व विदर|Khe sau trên tiểu não
Horizontal fissure of cerebellum|الشق الأفقي للمخيخ|Fissura horizontalis cerebelli|Fissura horizontalis cerebelli|Fissura horizontalis cerebelli|Fissure horizontale du cervelet|Fisura horizontal del cerebelo|Fissura horizontal do cerebelo|Fessura orizzontale del cervelletto|小脑水平裂|小脳水平裂|소뇌수평틈새|अनुमस्तिष्क का क्षैतिज विदर|Khe ngang tiểu não
Prebiventral (prepyramidal) fissure of cerebellum|الشق أمام ذي البطنين (أمام الهرمي) للمخيخ|Fissura prebiventralis cerebelli|Fissura prebiventralis cerebelli|Fissura prebiventralis cerebelli|Fissure prébiventrale du cervelet|Fisura prebiventral del cerebelo|Fissura pré-biventral do cerebelo|Fessura prebiventrale del cervelletto|小脑二腹前裂|小脳二腹前裂|소뇌두힘살앞틈새|अनुमस्तिष्क का प्रीबाइवेंट्रल विदर|Khe trước hai bụng tiểu não'''
for l in full.split('\n'): n,s=l.split('|',1); add(n,s)
two='''Posterosuperior prominence of calcaneal tuberosity|البروز الخلفي العلوي لأحدوبة العقب|Prominentia posterosuperior tuberis calcanei
Crucial angle (of Gissane)|الزاوية الحرجة (غيسان)|Angulus cruciatus calcanei (Gissane)
Medial shoulder of trochlea of talus|الكتف الإنسي لبكرة الكاحل|Margo medialis trochleae tali
Lateral shoulder of trochlea of talus|الكتف الوحشي لبكرة الكاحل|Margo lateralis trochleae tali
Calcaneal process of cuboid bone|الناتئ العقبي للعظم النردي|Processus calcaneus ossis cuboidei
Anterior colliculus of medial malleolus|الأكيمة الأمامية للكعب الإنسي|Colliculus anterior malleoli medialis
Intercollicular groove of medial malleolus|التلم بين الأكيمتين للكعب الإنسي|Sulcus intercollicularis malleoli medialis
Posterior colliculus of medial malleolus|الأكيمة الخلفية للكعب الإنسي|Colliculus posterior malleoli medialis
Groove for semimembranosus|تلم العضلة نصف الغشائية|Sulcus musculi semimembranosi
Area for deep infrapatellar bursa|باحة الجراب تحت الرضفة العميق|Area bursae infrapatellaris profundae
Anterior tubercle of distal tibia (of Tillaux-Chaput)|الحديبة الأمامية للظنبوب القاصي (تيو-شابو)|Tuberculum anterius tibiae distalis (Tillaux-Chaput)
Site of distal epiphysial line of femur|موضع الخط المشاشي القاصي لعظم الفخذ|Locus lineae epiphysialis distalis femoris
Site of proximal epiphysial line of tibia|موضع الخط المشاشي الداني للظنبوب|Locus lineae epiphysialis proximalis tibiae
Site of distal epiphysial line of tibia|موضع الخط المشاشي القاصي للظنبوب|Locus lineae epiphysialis distalis tibiae
Site of proximal epiphysial line of fibula|موضع الخط المشاشي الداني للشظية|Locus lineae epiphysialis proximalis fibulae
Site of distal epiphysial line of fibula|موضع الخط المشاشي القاصي للشظية|Locus lineae epiphysialis distalis fibulae
Site of distal epiphysial line of radius|موضع الخط المشاشي القاصي للكعبرة|Locus lineae epiphysialis distalis radii
Site of distal epiphysial line of ulna|موضع الخط المشاشي القاصي للزند|Locus lineae epiphysialis distalis ulnae
Site of epiphysial line of head of femur|موضع الخط المشاشي لرأس الفخذ|Locus lineae epiphysialis capitis femoris
Head–neck junction of femur|ملتقى رأس الفخذ وعنقه|Junctio capitis et colli femoris
Spiral line of femur|الخط الحلزوني لعظم الفخذ|Linea spiralis femoris
Lateral condylopatellar sulcus|التلم اللقمي الرضفي الوحشي|Sulcus condylopatellaris lateralis
Anteroinferior rim of glenoid cavity|الحافة الأمامية السفلية للجوف الحقاني|Margo anteroinferior cavitatis glenoidalis
Nutrient foramen of clavicle|الثقبة المغذية للترقوة|Foramen nutricium claviculae
Posterior surface of clavicle|السطح الخلفي للترقوة|Facies posterior claviculae
Acetabular roof (weight-bearing dome)|سقف الحق (القبة الحاملة للوزن)|Tectum acetabuli
Anterior wall of acetabulum|الجدار الأمامي للحق|Paries anterior acetabuli
Posterior wall of acetabulum|الجدار الخلفي للحق|Paries posterior acetabuli
Site of ischiopubic synchondrosis (fused in the adult)|موضع الارتفاق الإسكي العاني (ملتحم عند البالغ)|Locus synchondrosis ischiopubicae (in adulto ossificata)
Site of accessory sacro-iliac facet (inconstant)|موضع الوجيه العجزي الحرقفي الإضافي (غير ثابت)|Locus facei sacroiliacae accessoriae (inconstans)
Site of accessory sacro-iliac facet of sacrum (inconstant)|موضع الوجيه العجزي الحرقفي الإضافي للعجز (غير ثابت)|Locus facei sacroiliacae accessoriae ossis sacri (inconstans)
Lateral border of patella|الحافة الوحشية للرضفة|Margo lateralis patellae
Medial border of patella|الحافة الإنسية للرضفة|Margo medialis patellae
Non-articular part of posterior surface of patella|الجزء غير المفصلي من السطح الخلفي للرضفة|Pars non articularis faciei posterioris patellae
Site of supracondylar process (inconstant)|موضع الناتئ فوق اللقمة (غير ثابت)|Locus processus supracondylaris (inconstans)
Fovea of ulna|نقيرة الزند|Fovea ulnae
Distal articular surface of head of ulna|السطح المفصلي القاصي لرأس الزند|Facies articularis distalis capitis ulnae
Anterior tubercle of lateral malleolus|الحديبة الأمامية للكعب الوحشي|Tuberculum anterius malleoli lateralis
Nutrient foramina of scaphoid (along the dorsal ridge)|الثقب المغذية للعظم الزورقي (على العرف الظهري)|Foramina nutricia ossis scaphoidei
Inferior surface of petrous part|السطح السفلي للجزء الصخري|Facies inferior partis petrosae
Hiatus for greater petrosal nerve|فرجة العصب الصخري الكبير|Hiatus canalis nervi petrosi majoris
Cerebral surface of squamous part|السطح المخي للجزء الصدفي|Facies cerebralis partis squamosae
Palatine surface of horizontal plate|السطح الحنكي للصفيحة الأفقية|Facies palatina laminae horizontalis
Lesser palatine foramina|الثقب الحنكية الصغيرة|Foramina palatina minora
Infra-orbital margin of zygomatic bone|الحافة تحت الحجاجية للعظم الوجني|Margo infraorbitalis ossis zygomatici
Medial border of nasal bone|الحافة الإنسية للعظم الأنفي|Margo medialis ossis nasalis
Lacrimal notch|الثلمة الدمعية|Incisura lacrimalis
Nasal surface of maxilla|السطح الأنفي للفك العلوي|Facies nasalis maxillae
Alveolar foramina|الثقب السنخية|Foramina alveolaria
Interalveolar septa of maxilla|الحواجز بين الأسناخ للفك العلوي|Septa interalveolaria maxillae
Interradicular septa of maxilla|الحواجز بين الجذور للفك العلوي|Septa interradicularia maxillae
Palmar horn of lunate|القرن الراحي للعظم الهلالي|Cornu palmare ossis lunati
Dorsal horn of lunate|القرن الظهري للعظم الهلالي|Cornu dorsale ossis lunati
Dorsal ridge of triquetrum|العرف الظهري للعظم المثلثي|Crista dorsalis ossis triquetri
Groove for facial artery|تلم الشريان الوجهي|Sulcus arteriae facialis
Superior border of vomer|الحافة العلوية للميكعة|Margo superior vomeris
Anterior border of vomer|الحافة الأمامية للميكعة|Margo anterior vomeris
Inferior border of vomer|الحافة السفلية للميكعة|Margo inferior vomeris
Groove for nasopalatine nerve (vomerine groove)|تلم العصب الأنفي الحنكي (تلم الميكعة)|Sulcus vomeris
Site of sphenoidal emissary foramen (of Vesalius, inconstant)|موضع الثقبة الوتدية المرسلة (فيزاليوس، غير ثابتة)|Locus foraminis venosi (Vesalii, inconstans)
Groove for abducens nerve|تلم العصب المبعد|Sulcus nervi abducentis
Sphenoidal part of clivus|الجزء الوتدي من المنحدر|Pars sphenoidalis clivi
Body of first sacral vertebra|جسم الفقرة العجزية الأولى|Corpus vertebrae sacralis primae
Laminae of first sacral vertebra|صفيحتا الفقرة العجزية الأولى|Laminae vertebrae sacralis primae
Granular foveolae|النقيرات الحبيبية|Foveolae granulares
Crista of head of first metatarsal bone (between the sesamoid grooves)|عرف رأس المشط الأول (بين تلمي السمسميتين)|Crista capitis ossis metatarsi primi
Metaphysial–diaphysial junction of fifth metatarsal bone|ملتقى الكردوس والجدل للمشط الخامس|Junctio metaphysodiaphysialis ossis metatarsi quinti
Neck of fifth metacarpal bone|عنق السنع الخامس|Collum ossis metacarpi quinti
Attachment of Lisfranc ligament (medial cuneiform)|مرتكز رباط ليسفرانك (الإسفيني الإنسي)|Insertio ligamenti Lisfranc (os cuneiforme mediale)
Attachment of Lisfranc ligament (second metatarsal)|مرتكز رباط ليسفرانك (المشط الثاني)|Insertio ligamenti Lisfranc (os metatarsi secundum)
Palmar beak of base of first metacarpal bone|المنقار الراحي لقاعدة السنع الأول|Rostrum palmare basis ossis metacarpi primi
Tubercle of base of fifth metacarpal bone|حديبة قاعدة السنع الخامس|Tuberculum basis ossis metacarpi quinti
Site of canal for vertebral artery (arcuate foramen, inconstant)|موضع قناة الشريان الفقري (الثقبة القوسية، غير ثابتة)|Locus canalis arteriae vertebralis (foramen arcuatum, inconstans)
Dorsal tubercle of base of middle phalanx (central slip)|الحديبة الظهرية لقاعدة السلامى الوسطى (الشريط المركزي)|Tuberculum dorsale basis phalangis mediae
Palmar lip of base of middle phalanx|الشفة الراحية لقاعدة السلامى الوسطى|Labium palmare basis phalangis mediae
Dorsal lip of base of distal phalanx (terminal tendon)|الشفة الظهرية لقاعدة السلامى القاصية (الوتر الانتهائي)|Labium dorsale basis phalangis distalis
Palmar tubercle of base of distal phalanx (profundus)|الحديبة الراحية لقاعدة السلامى القاصية (القابضة العميقة)|Tuberculum palmare basis phalangis distalis'''
for l in two.split('\n'):
    n,a,b=l.split('|'); new['ar'][n]=a
    for g in('la','de','tr'): new[g][n]=b
if __name__=='__main__':
    M={x['t'] for s in('male','female') for x in json.load(open(W+f'data-les/marks-{s}.json'))}
    import subprocess; O0={x['t'] for s in('male','female') for x in json.loads(subprocess.check_output(['git','-C',W,'show',f'origin/main:data-les/marks-{s}.json']))}
    print('no name:',[n for n in M-O0 if n not in new['ar']]); print('unused:',[n for n in new['ar'] if n not in M])
    for g in LG:
        assert not [v for v in new[g].values() if '#' in v or '@' in v],g
        T[g].update({k:v for k,v in new[g].items() if k in M}); json.dump(T[g],open(W+f'data/txt/{g}.json','w'),ensure_ascii=False,separators=(',',':'))
    print({g:len(new[g]) for g in LG})
    for n in ('Distal interphalangeal joint of ring finger','Metatarsophalangeal joint of big toe'): print([new[g][n] for g in LG])
