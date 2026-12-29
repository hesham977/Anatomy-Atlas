import json,re,sys; sys.path.insert(0,'/home/claude/fine'); from build import read
from build import build
W='/home/claude/w/Anatomy-Atlas/'; import os
T='''palm|Palm of the hand|Paume de la main|Palma de la mano|Palma da mão|Handfläche|راحة اليد|手掌|手掌|손바닥|हथेली|Palmo della mano|Avuç içi|Gan bàn tay
forant|Forearm: flexor side|Avant-bras : face antérieure|Antebrazo: cara anterior|Antebraço: face anterior|Unterarm: Beugeseite|الساعد: الجهة القابضة|前臂屈侧|前腕屈側|아래팔: 굽힘쪽|अग्रबाहु: आकुंचक ओर|Avambraccio: lato flessorio|Ön kol: fleksör taraf|Cẳng tay: mặt gấp
forpost|Forearm: extensor side|Avant-bras : face postérieure|Antebrazo: cara posterior|Antebraço: face posterior|Unterarm: Streckseite|الساعد: الجهة الباسطة|前臂伸侧|前腕伸側|아래팔: 폄쪽|अग्रबाहु: प्रसारक ओर|Avambraccio: lato estensorio|Ön kol: ekstansör taraf|Cẳng tay: mặt duỗi
armreg|Arm|Bras|Brazo|Braço|Oberarm|العضد|上臂|上腕|위팔|ऊपरी बाहु|Braccio|Kol|Cánh tay
thighpost|Back of the thigh|Face postérieure de la cuisse|Cara posterior del muslo|Face posterior da coxa|Oberschenkelrückseite|خلف الفخذ|大腿后面|大腿後面|넙다리 뒤쪽|जाँघ का पिछला भाग|Faccia posteriore della coscia|Uyluğun arkası|Mặt sau đùi
legant|Leg: front and lateral side|Jambe : faces antérieure et latérale|Pierna: caras anterior y lateral|Perna: faces anterior e lateral|Unterschenkel: Vorder- und Außenseite|الساق: الأمام والوحشي|小腿前外侧|下腿の前面と外側|종아리: 앞쪽과 가쪽|पैर: अगला और पार्श्व भाग|Gamba: lato anteriore e laterale|Bacak: ön ve dış yan|Cẳng chân: mặt trước và ngoài
legpost|Leg: calf|Mollet|Pantorrilla|Panturrilha|Wade|بطن الساق|小腿后面|ふくらはぎ|장딴지|पिंडली|Polpaccio|Baldır|Bắp chân
face|Muscles and nerve of the face|Muscles et nerf de la face|Músculos y nervio de la cara|Músculos e nervo da face|Muskeln und Nerv des Gesichts|عضلات الوجه وعصبه|面肌与面神经|顔の筋と神経|얼굴 근육과 신경|चेहरे की पेशियाँ और तंत्रिका|Muscoli e nervo della faccia|Yüz kasları ve siniri|Cơ và thần kinh mặt
necktri|Neck: triangles, vessels and nerves|Cou : triangles, vaisseaux et nerfs|Cuello: triángulos, vasos y nervios|Pescoço: trígonos, vasos e nervos|Hals: Dreiecke, Gefäße und Nerven|الرقبة: المثلثات والأوعية والأعصاب|颈部：三角、血管与神经|頸部：三角・血管・神経|목: 삼각, 혈관, 신경|गर्दन: त्रिकोण, वाहिकाएँ और तंत्रिकाएँ|Collo: triangoli, vasi e nervi|Boyun: üçgenler, damarlar ve sinirler|Cổ: các tam giác, mạch máu và thần kinh
subocc|Suboccipital triangle|Triangle sous-occipital|Triángulo suboccipital|Trígono suboccipital|Suboccipitaldreieck|المثلث تحت القذالي|枕下三角|後頭下三角|뒤통수밑삼각|सबऑक्सिपिटल त्रिकोण|Triangolo suboccipitale|Suboksipital üçgen|Tam giác dưới chẩm
lumbar|Lumbar spine and its ligaments|Rachis lombaire et ses ligaments|Columna lumbar y sus ligamentos|Coluna lombar e seus ligamentos|Lendenwirbelsäule und ihre Bänder|العمود القطني وأربطته|腰椎及其韧带|腰椎とその靱帯|허리뼈와 인대|कटि रीढ़ और उसके स्नायुबंध|Colonna lombare e i suoi legamenti|Bel omurgası ve bağları|Cột sống thắt lưng và các dây chằng
backm|Deep muscles of the back|Muscles profonds du dos|Músculos profundos de la espalda|Músculos profundos do dorso|Tiefe Rückenmuskeln|عضلات الظهر العميقة|背部深层肌|背部の深層筋|등의 깊은 근육|पीठ की गहरी पेशियाँ|Muscoli profondi del dorso|Derin sırt kasları|Cơ sâu của lưng
scj|Sternoclavicular and acromioclavicular joints|Articulations de la clavicule|Articulaciones de la clavícula|Articulações da clavícula|Schlüsselbeingelenke|مفصلا الترقوة|胸锁关节与肩锁关节|胸鎖関節と肩鎖関節|빗장뼈의 관절|हंसली के जोड़|Articolazioni della clavicola|Klavikula eklemleri|Các khớp xương đòn
pelvlig|Joints and ligaments of the pelvis|Articulations et ligaments du bassin|Articulaciones y ligamentos de la pelvis|Articulações e ligamentos da pelve|Gelenke und Bänder des Beckens|مفاصل الحوض وأربطته|骨盆关节与韧带|骨盤の関節と靱帯|골반의 관절과 인대|श्रोणि के जोड़ और स्नायुबंध|Articolazioni e legamenti del bacino|Pelvis eklemleri ve bağları|Khớp và dây chằng chậu
abdwall|Anterior abdominal wall|Paroi abdominale antérieure|Pared abdominal anterior|Parede abdominal anterior|Vordere Bauchwand|جدار البطن الأمامي|腹前壁|前腹壁|앞배벽|अग्र उदर भित्ति|Parete addominale anteriore|Ön karın duvarı|Thành bụng trước
tongue|Tongue and floor of the mouth|Langue et plancher de la bouche|Lengua y suelo de la boca|Língua e assoalho da boca|Zunge und Mundboden|اللسان وأرضية الفم|舌与口底|舌と口腔底|혀와 입바닥|जीभ और मुख का तल|Lingua e pavimento della bocca|Dil ve ağız tabanı|Lưỡi và sàn miệng
lymph|Lymph nodes and main ducts|Nœuds lymphatiques et grands conduits|Ganglios linfáticos y conductos principales|Linfonodos e ductos principais|Lymphknoten und Hauptgänge|العقد اللمفية والقنوات الرئيسية|淋巴结与主要导管|リンパ節と主な導管|림프절과 주요 관|लसीका ग्रंथियाँ और मुख्य नलिकाएँ|Linfonodi e dotti principali|Lenf düğümleri ve ana kanallar|Hạch bạch huyết và các ống chính
breast|Breast|Sein|Mama|Mama|Brust|الثدي|乳房|乳房|유방|स्तन|Mammella|Meme|Vú
placent|Placenta at term|Placenta à terme|Placenta a término|Placenta a termo|Plazenta am Termin|المشيمة عند تمام الحمل|足月胎盘|満期胎盤|만삭 태반|पूर्णकालिक अपरा|Placenta a termine|Miadında plasenta|Nhau thai đủ tháng
mouth|Mouth and salivary glands|Bouche et glandes salivaires|Boca y glándulas salivales|Boca e glândulas salivares|Mund und Speicheldrüsen|الفم والغدد اللعابية|口腔与唾液腺|口腔と唾液腺|입과 침샘|मुख और लार ग्रंथियाँ|Bocca e ghiandole salivari|Ağız ve tükürük bezleri|Miệng và các tuyến nước bọt'''
new=[l.split('|')[0] for l in T.split('\n')]; M=[m for m in read() if m['id'] in new]
import trimesh,numpy as np,fast_simplification as fs,sdf
def hra(path='/home/claude/mdl/hra.txt',src='/home/claude/hra/'):      # reference organs of the Human Reference Atlas: every node has its own name
    H=[]
    for l in open(path):
        p=l.rstrip('\n').split('|')
        if l[0]=='!': H.append(dict(id=p[0][1:],title=p[1],note=p[2],views=p[3],f=p[4],parts=[],hra=1)); continue
        i=next(k for k,x in enumerate(p) if x.startswith('#')); H[-1]['parts'].append(dict(k=p[0],rx='|'.join(p[1:i]),col=p[i],n=p[i+1],t=p[i+2],o=p[i+3] if len(p)>i+3 else ''))
    for m in H:
        sc=trimesh.load(src+m['f'],force='scene'); N={}
        for n in sc.graph.nodes_geometry: T_,g=sc.graph[n]; z=sc.geometry[g].copy(); z.apply_transform(T_); N[n]=trimesh.Trimesh(z.vertices*1000,z.faces,process=True)
        used=set(); P=[]
        for q in m['parts']:
            L=[n for n in N if re.search(q['rx'],n)]; assert L,(m['id'],q['k']); used|=set(L); P.append((q,trimesh.util.concatenate([N[n] for n in L])))
        print(m['id'],'unused',set(N)-used)
        V=np.vstack([z.vertices for _,z in P]); lo,hi=V.min(0),V.max(0); c=(lo+hi)/2; k=17/np.linalg.norm((hi-lo)/2); W=sum(z.area**.5 for _,z in P); out=[]
        for q,z in P:
            z.merge_vertices(); t=max(1500,int(95000*z.area**.5/W)); n=len(z.faces)
            if n>t: a,b=fs.simplify(z.vertices.astype(np.float32),z.faces.astype(np.int64),1-t/n,agg=5); z=trimesh.Trimesh(a,b,process=True)
            z.vertices=(z.vertices-c)*k; g=z.vertices; out.append((q['k'],z,g[np.argmin(np.linalg.norm(g-g.mean(0),axis=1)-.35*(g[:,2]-g[:,2].mean()))]))
        sdf.pack(m['id'],out,'/home/claude/w/Anatomy-Atlas/data-les'); m['kept']=[q['k'] for q in m['parts']]
    return H
import build as _b; _b.OUT='/home/claude/w/Anatomy-Atlas/data-les'; H=hra(); M+=H; assert len(M)==20==len(new)
for m in M:
    if 'hra' not in m: build(m)
FAR=dict(forant=63,forpost=63,armreg=60,thighpost=61,legant=66,legpost=66,backm=66,lymph=66); VK={'front':('v_front',0,4),'back':('v_back',180,4),'side':('v_side',-90,4),'side2':('v_side2',90,4),'med':('v_side2',85,4),'above':('v_top',0,60),'below':('v_below',0,-50)}
q=lambda s:json.dumps(s,ensure_ascii=False); o=[]
for m in M:
    v=[]; seen=set()
    for x in m['views'].split(','):
        n,*a=x.split(':'); k,az,el=VK[n]; az=float(a[0]) if a else az; el=float(a[1]) if len(a)>1 else el
        if k=='v_side' and az>0: k='v_side2'
        if k in seen or (a and n in('front','back') and 'v_angle' not in seen and (az%180 or abs(el)>30) and v): k='v_angle'
        
        if k in seen: continue
        seen.add(k); v.append(f"{k}: [{az:g}, {el:g}, {FAR.get(m['id'],56)}, 0, 0, 0]")
    P=[]; off=[]
    for p in m['parts']:
        if p['k'] not in m['kept']: print('drop',m['id'],p['k']); continue
        e=['r: .45']; oo=re.search(r'o(\d\d)$',p['o'])
        if oo: e.append('o: .'+oo[1])
        if p['o']=='off': off.append(p['k'])
        P.append(f"    {p['k']}: [{q(p['n'])}, '{p['col']}', {q(p['t'])}, {{ {', '.join(e)} }}]")
    st=f" start: {json.dumps(off)}," if off else ''
    o.append(f"  {m['id']}: {{ key: 'm_{m['id']}', note: {q(m['note'])}, credit: {'CH' if 'hra' in m else 'CR'},{st} views: {{ {', '.join(v)} }}, parts: {{\n"+',\n'.join(P)+' } },')
def put(f,s): os.remove(f) if os.path.exists(f) else 0; open(f,'w').write(s)
s=open('/home/claude/w/before/models-c.js').read(); assert s.endswith('};\n'); a="export const MC = {"; assert s.count(a)==1; s=s.replace(a,"const CH = 'Reference organ of the Human Reference Atlas 3D Reference Object Library (Schlehlein H; HuBMAP and NIH), see ATTRIBUTION, CC BY 4.0; simplified, grouped and recoloured. Texts: this atlas.';\n"+a)
put(W+'models-c.js',s[:-3]+'\n'.join(o)+'\n};\n')
s=open('/home/claude/w/before/i18n-c.js').read(); a='const A = {\n'; assert s.count(a)==1; N=''
for l in T.split('\n'):
    k,*r=l.split('|'); assert len(r)==13,(k,len(r)); assert f'  m_{k}:' not in s; N+="  m_%s: '%s',\n"%(k,'|'.join(r).replace("'","’"))
put(W+'i18n-c.js',s.replace(a,a+N,1)); print(len(M),sum(len(m['parts']) for m in M))
