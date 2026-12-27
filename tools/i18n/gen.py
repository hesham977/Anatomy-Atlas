import json,re,csv,glob,sys
LG=['de','tr','it','fr','es','pt','ar','zh','ja','ko','hi','vi']; ALL=['la']+LG
clean=lambda s: re.sub(r'\s+',' ',s.strip()); LA={}; TA={}
for l in open(sorted(glob.glob('/home/claude/wd/*TA2.csv'))[-1],encoding='utf-8-sig'):
    q=l.strip().strip('"').split(';')
    if len(q)<7 or not q[2].strip(): continue
    d=dict(la=clean(q[2]),fr=clean(q[3]),es=clean(q[4]),pt=clean(q[5]),it=clean(q[6])); LA.setdefault(d['la'].lower(),d); TA.setdefault(clean(q[1]).lower(),d)
RP='/home/claude/w/Anatomy-Atlas/'
NAMES=json.load(open(RP+'data/names.json'))
T={}
for l in open('org.txt',encoding='utf8'):
    q=l.rstrip('\n').split('|'); T[q[0]]=dict(zip(LG,q[1:])); d=TA.get(q[0].lower()) or TA.get(q[0].lower().replace('oe','e'))
    if d: T[q[0]]['la']=d['la']
for l in open('mus.txt',encoding='utf8'):
    q=l.rstrip('\n').split('|'); T[q[0]]=dict(zip(LG[6:],q[1:])); T[q[0]]['mus']=1
    n=next((NAMES[k] for k in('Right '+q[0],'Right '+q[0]+' muscle',q[0]) if k in NAMES),None)
    if n:
        la=n[0]; d=LA.get(la.lower()) or LA.get('musculus '+la.lower()); T[q[0]].update({'la':la if la.lower().startswith('musc') or 'onstrictor' in la else 'Musculus '+la[0].lower()+la[1:]}); 
        if d: T[q[0]]['it']=d['it']
        T[q[0]].update(fr=n[1],es=n[2],pt=n[3])
for l in open('extra.txt',encoding='utf8'):
    q=l.rstrip('\n').split('|'); r=T.setdefault(q[0],{}); 
    for k,v in zip(ALL,q[1:]):
        if v: r[k]=v
for l in open('add.txt',encoding='utf8'):
    a,g,v=l.rstrip('\n').split('|'); T[a][g]=v
for k,r in T.items():
    if r.get('mus'): r['de']=r['tr']=re.sub('^Musculi ','Mm. ',re.sub('^Musculus ','M. ',r['la']))
up=lambda s:s[:1].upper()+s[1:]
SIDE=dict(la=(' (dexter)',' (sinister)'),de=(' (rechts)',' (links)'),tr=(' (sağ)',' (sol)'),it=(' (destra)',' (sinistra)'),fr=(' (droit)',' (gauche)'),es=(' (derecho)',' (izquierdo)'),pt=(' (direito)',' (esquerdo)'),ar=(' (يمين)',' (يسار)'),zh=('（右）','（左）'),ja=('（右）','（左）'),ko=(' (오른쪽)',' (왼쪽)'),hi=(' (दायाँ)',' (बायाँ)'),vi=(' (phải)',' (trái)'))
SIDE['it']=(' (lato destro)',' (lato sinistro)')
def join(lg,a,b):
    if lg=='ko': return a+('과 ' if (ord(a[-1])-0xac00)%28 else '와 ')+b
    w=dict(la=' et ',de=' und ',tr=' ve ',it=' e ',fr=' et ',es=' y ',pt=' e ',ar=' و',zh='和',ja='と',hi=' और ',vi=' và ')[lg]
    if lg in('it','fr','es','pt') : b=b[0].lower()+b[1:]
    if lg in('la','de','tr') and b.startswith('Musc'): b=b[0].lower()+b[1:]
    return a+w+b
ORD='first second third fourth fifth sixth seventh eighth ninth tenth eleventh twelfth'.split(); ROM='I II III IV V VI VII VIII IX X XI XII'.split()
ARO='الأول الثاني الثالث الرابع الخامس السادس السابع الثامن التاسع العاشر|الحادي عشر|الثاني عشر'; ARO=ARO.split('|')[0].split(' ')+ARO.split('|')[1:]
KOO='첫째 둘째 셋째 넷째 다섯째 여섯째 일곱째 여덟째 아홉째 열째 열한째 열두째'.split(); ZHO='一 二 三 四 五 六 七 八 九 十 十一 十二'.split()
ARF=['الأولى','الثانية','الثالثة','الرابعة','الخامسة','السادسة','السابعة','الثامنة','التاسعة','العاشرة','الحادية عشرة','الثانية عشرة']
def rib(i):
    n=i+1; return dict(la=f'Costa {ROM[i]}',de=f'{n}. Rippe',tr=f'{n}. kaburga',it=f'{n}ª costa',fr=('1re' if n==1 else f'{n}e')+' côte',es=f'{n}.ª costilla',pt=f'{n}ª costela',ar='الضلع '+ARO[i],zh=f'第{ZHO[i]}肋',ja=f'第{n}肋骨',ko=f'{KOO[i]}갈비뼈',hi=f'पसली {n}',vi=f'Xương sườn {ROM[i]}')
def meta(i,h):
    n=i+1; return dict(la=f'Os meta{"carpi" if h else "tarsi"} {ROM[i]}',de=f'Os meta{"carpi" if h else "tarsi"} {ROM[i]}',tr=f'{n}. meta{"karp" if h else "tars"} kemiği',it=f'{ROM[i]} osso meta{"carpale" if h else "tarsale"}',fr=('1er' if n==1 else f'{n}e')+(' métacarpien' if h else ' métatarsien'),es=f'{n}.º '+('metacarpiano' if h else 'metatarsiano'),pt=f'{n}º osso meta'+('carpal' if h else 'tarsal'),ar=('العظم السنعي ' if h else 'العظم المشطي ')+ARO[i],zh=f'第{ZHO[i]}'+('掌骨' if h else '跖骨'),ja=f'第{n}'+('中手骨' if h else '中足骨'),ko=KOO[i]+('손허리뼈' if h else '발허리뼈'),hi=('करभास्थि ' if h else 'प्रपदिकास्थि ')+str(n),vi=f'Xương đốt bàn {"tay" if h else "chân"} {ROM[i]}')
FG={'thumb':('pollicis','des Daumens','başparmak','del pollice','du pouce','del pulgar','do polegar','الإبهام','拇指','母指','엄지손가락','अँगूठे','ngón cái'),
'index finger':('indicis','des Zeigefingers','işaret parmağı',"dell'indice","de l'index",'del índice','do indicador','السبابة','示指','示指','집게손가락','तर्जनी','ngón trỏ'),
'middle finger':('digiti medii','des Mittelfingers','orta parmak','del medio','du majeur','del dedo medio','do dedo médio','الإصبع الوسطى','中指','中指','가운뎃손가락','मध्यमा','ngón giữa'),
'ring finger':('digiti anularis','des Ringfingers','yüzük parmağı',"dell'anulare","de l'annulaire",'del dedo anular','do dedo anular','البنصر','环指','環指','반지손가락','अनामिका','ngón nhẫn'),
'little finger':('digiti minimi manus','des Kleinfingers','serçe parmak','del mignolo',"de l'auriculaire",'del meñique','do dedo mínimo','الخنصر','小指','小指','새끼손가락','कनिष्ठा','ngón út'),
'big toe':('hallucis','der Großzehe','ayak başparmağı',"dell'alluce",'du gros orteil','del dedo gordo del pie','do hálux','إبهام القدم','踇趾','足の母趾','엄지발가락','पैर के अँगूठे','ngón chân cái'),
'second toe':('digiti pedis II','der 2. Zehe','2. ayak parmağı','del 2º dito del piede','du 2e orteil','del 2.º dedo del pie','do 2º dedo do pé','الإصبع الثاني للقدم','第二趾','足の第2趾','둘째발가락','पैर की दूसरी उँगली','ngón chân II'),
'third toe':('digiti pedis III','der 3. Zehe','3. ayak parmağı','del 3º dito del piede','du 3e orteil','del 3.º dedo del pie','do 3º dedo do pé','الإصبع الثالث للقدم','第三趾','足の第3趾','셋째발가락','पैर की तीसरी उँगली','ngón chân III'),
'fourth toe':('digiti pedis IV','der 4. Zehe','4. ayak parmağı','del 4º dito del piede','du 4e orteil','del 4.º dedo del pie','do 4º dedo do pé','الإصبع الرابع للقدم','第四趾','足の第4趾','넷째발가락','पैर की चौथी उँगली','ngón chân IV'),
'little toe':('digiti minimi pedis','der Kleinzehe','ayak serçe parmağı','del 5º dito del piede','du petit orteil','del dedo pequeño del pie','do dedo mínimo do pé','الإصبع الصغير للقدم','小趾','足の小趾','새끼발가락','पैर की छोटी उँगली','ngón chân út')}
FG={k:dict(zip(ALL,v)) for k,v in FG.items()}
def phal(f): d=FG[f]; return dict(la='Phalanges '+d['la'],de='Phalangen '+d['de'],tr=d['tr']+' falanksları',it='Falangi '+d['it'],fr='Phalanges '+d['fr'],es='Falanges '+d['es'],pt='Falanges '+d['pt'],ar='سلاميات '+d['ar'],zh=d['zh']+'趾骨' if 0 else (d['zh']+('趾骨' if '趾' in d['zh'] else '指骨')).replace('趾趾','趾').replace('指指','指'),ja=d['ja']+'の'+('趾骨' if '趾' in d['ja'] else '指骨'),ko=d['ko']+'뼈',hi=d['hi']+' की अस्थियाँ',vi='Các đốt '+d['vi'])
VX={'C':('Vertebra cervicalis','Halswirbel','Servikal vertebra','Vertebra cervicale','Vertèbre cervicale','Vértebra cervical','Vértebra cervical','الفقرة الرقبية','颈椎','頸椎','목뼈','ग्रीवा कशेरुका','Đốt sống cổ'),'T':('Vertebra thoracica','Brustwirbel','Torakal vertebra','Vertebra toracica','Vertèbre thoracique','Vértebra torácica','Vértebra torácica','الفقرة الصدرية','胸椎','胸椎','등뼈','वक्षीय कशेरुका','Đốt sống ngực'),'L':('Vertebra lumbalis','Lendenwirbel','Lumbal vertebra','Vertebra lombare','Vertèbre lombaire','Vértebra lumbar','Vértebra lombar','الفقرة القطنية','腰椎','腰椎','허리뼈','कटि कशेरुका','Đốt sống thắt lưng')}
def vert(k,n):
    v=dict(zip(ALL,VX[k])); r={g:f'{x} {k}{n}' for g,x in v.items()}; r['zh']=f'第{ZHO[n-1]}{v["zh"]}（{k}{n}）'; r['ja']=f'第{n}{v["ja"]}（{k}{n}）'; r['ko']=f'{KOO[n-1]}{v["ko"]} ({k}{n})'; r['ar']=f'{v["ar"]} {ARF[n-1]} ({k}{n})'; return r
LU={('Superior','right'):('Lobus superior pulmonis dextri','Oberlappen der rechten Lunge','Sağ akciğerin üst lobu','Lobo superiore del polmone destro','Lobe supérieur du poumon droit','Lóbulo superior del pulmón derecho','Lobo superior do pulmão direito','الفص العلوي للرئة اليمنى','右肺上叶','右肺上葉','오른허파 위엽','दाएँ फेफड़े का ऊपरी खंड','Thùy trên phổi phải'),
('Middle','right'):('Lobus medius pulmonis dextri','Mittellappen der rechten Lunge','Sağ akciğerin orta lobu','Lobo medio del polmone destro','Lobe moyen du poumon droit','Lóbulo medio del pulmón derecho','Lobo médio do pulmão direito','الفص الأوسط للرئة اليمنى','右肺中叶','右肺中葉','오른허파 중간엽','दाएँ फेफड़े का मध्य खंड','Thùy giữa phổi phải'),
('Inferior','right'):('Lobus inferior pulmonis dextri','Unterlappen der rechten Lunge','Sağ akciğerin alt lobu','Lobo inferiore del polmone destro','Lobe inférieur du poumon droit','Lóbulo inferior del pulmón derecho','Lobo inferior do pulmão direito','الفص السفلي للرئة اليمنى','右肺下叶','右肺下葉','오른허파 아래엽','दाएँ फेफड़े का निचला खंड','Thùy dưới phổi phải'),
('Superior','left'):('Lobus superior pulmonis sinistri','Oberlappen der linken Lunge','Sol akciğerin üst lobu','Lobo superiore del polmone sinistro','Lobe supérieur du poumon gauche','Lóbulo superior del pulmón izquierdo','Lobo superior do pulmão esquerdo','الفص العلوي للرئة اليسرى','左肺上叶','左肺上葉','왼허파 위엽','बाएँ फेफड़े का ऊपरी खंड','Thùy trên phổi trái'),
('Inferior','left'):('Lobus inferior pulmonis sinistri','Unterlappen der linken Lunge','Sol akciğerin alt lobu','Lobo inferiore del polmone sinistro','Lobe inférieur du poumon gauche','Lóbulo inferior del pulmón izquierdo','Lobo inferior do pulmão esquerdo','الفص السفلي للرئة اليسرى','左肺下叶','左肺下葉','왼허파 아래엽','बाएँ फेफड़े का निचला खंड','Thùy dưới phổi trái')}
low={k.lower():k for k in T}
ALIAS={'oesophagus':'esophagus','tibial (medial) collateral ligament':'tibial collateral ligament','triceps brachii, lateral head':'lateral head of triceps brachii','triceps brachii, medial head':'medial head of triceps brachii','triceps brachii, long head':'long head of triceps brachii','infraspinatus muscle':'infraspinatus','aortic arch':'arch of aorta','cecum':'caecum','hip':'hip bone','cuboid':'cuboid bone','navicular':'navicular bone','heart':None}
def base(n):
    k=n.lower(); k=ALIAS.get(k,k)
    if not k: return None
    if k in low: return T[low[k]]
    if k.endswith(' muscle') and k[:-7] in low: return T[low[k[:-7]]]
    m=re.match(r'phalanges of (.+)',k)
    if m and m[1] in FG: return phal(m[1])
    m=re.match(r'(\w+) rib$',k)
    if m and m[1] in ORD: return rib(ORD.index(m[1]))
    m=re.match(r'(\w+) meta(carpal|tarsal)( bone)?$',k)
    if m and m[1] in ORD: return meta(ORD.index(m[1]),m[2]=='carpal')
    return None
def tr(n):
    m=re.match(r'.*vertebra \(([CTL])(\d+)\)$',n)
    if m: return vert(m[1],int(m[2]))
    if n.startswith('Sixth lumbar-type'): 
        r=vert('L',6); return {g:x for g,x in r.items()}
    m=re.match(r'(\w+) lobe of (right|left) lung$',n)
    if m and (m[1],m[2]) in LU: return dict(zip(ALL,LU[(m[1],m[2])]))
    s=re.search(r'\b(right|left)\b',n,re.I) if n not in T else None
    k=re.sub(r'\b(right|left)\b ?','',n,count=1,flags=re.I).strip() if s else n
    k=re.sub(r' \(erector.*','',k)
    if k.lower()=='fibularis longus and brevis': k='fibularis longus and fibularis brevis'
    r=base(k)
    if not r and ' and ' in k:
        a,b=(base(x) for x in k.split(' and ',1))
        if a and b: r={g:join(g,up(a[g]),up(b[g])) for g in ALL if g in a and g in b}
    if not r: return None
    i=None if not s else 0 if s[1].lower()=='right' else 1
    return {g:up(r[g])+(SIDE[g][i] if s else '') for g in ALL if g in r}
if __name__=='__main__':
    from fam import fam
    sec=[]
    for f in ('/home/claude/vh/labels.json','/home/claude/vf/labels.json'):
        sec+=[l['n'] for l in json.load(open(f)) if l]
    B=open('/home/claude/arm/build.py').read(); 
    for m in re.findall(r"'[A-Z0-9]+':\('([^']+)',\[",B): sec+=[f'Right {m}',f'Left {m}']
    for m in re.findall(r"'(Caecum|(?:Asc|Tra|Des|Sig)\w+ colon|Right colic flexure|Left colic flexure|Seminal glands|Testes|Corp[^']+ penis|Pelvic diaphragm|Diaphragm|Larynx|Superior mesenteric vein|Brachiocephalic veins|(?:Right|Left) (?:renal|subclavian|internal jugular) vein|Intervertebral discs|Tongue|Pancreas|Cauda equina)'",B): sec.append(m)
    sec+=['Right costal cartilages','Left costal cartilages','Cauda equina','Right scaphoid','Right lunate','Right trapezium']
    sec=list(dict.fromkeys(sec)); bad=[n for n in sec if not tr(n)]; print(len(sec),'section names; untranslated:',bad)
    inc=[(n,[g for g in ALL if not tr(n).get(g)]) for n in sec if tr(n)]; print([x for x in inc if x[1] and x[1]!=['la']]); print('no latin',[n for n,g in inc if g==['la'] and n not in NAMES])
    names=json.load(open('all.json')); src=json.load(open('src.json')); out={g:{} for g in ALL}; COL=dict(la=0,fr=1,es=2,pt=3); cov={}
    for n in dict.fromkeys(sec+names):
        r={**(fam(n) or {}),**(tr(n) or {})}; e=NAMES.get(n)
        for g in ALL:
            if g in COL and e and e[COL[g]]: cov[g]=cov.get(g,0)+1; continue
            v=r.get(g)
            if not v and g=='it' and e:
                d=LA.get(e[0].lower()) or LA.get('musculus '+e[0].lower()); v=d and d['it'] and up(d['it'])+(SIDE[g][0 if e[4]=='r' else 1] if e[4] else '')
            if v: out[g][n]=v; cov[g]=cov.get(g,0)+1
    print(len(names),cov)
    for g in LG:
        L=[l for l in open(g+'.txt',encoding='utf8').read().rstrip('\n').split('\n') if not re.match(r'#\d+$',l)]; assert len(L)==len(src)
        for a,b2 in zip(src,L): out[g][a]=b2
    BAND=dict(de='Streifen um den Rumpf, versorgt vom {n}. Thorakalnerv.',tr='Gövdeyi çevreleyen, {n}. torakal sinirin innerve ettiği bant.',it='Fascia attorno al tronco innervata dal {n}º nervo toracico.',fr='Bande autour du tronc innervée par le {n}e nerf thoracique.',es='Banda alrededor del tronco inervada por el nervio torácico T{n}.',pt='Faixa ao redor do tronco inervada pelo {n}º nervo torácico.',ar='شريط حول الجذع يغذيه العصب الصدري {a}.',zh='环绕躯干、由第{n}胸神经支配的带状区。',ja='体幹を取り巻く、第{n}胸神経支配の帯。',ko='몸통을 두르는 띠로, {k}가슴신경이 분포한다.',hi='धड़ के चारों ओर की पट्टी, जिसमें वक्षीय तंत्रिका T{n} जाती है।',vi='Dải da quanh thân mình do thần kinh ngực {n} chi phối.')
    for i in range(3,13):
        for g in LG: out[g][f'Band around the trunk supplied by the {i}th thoracic nerve.'.replace('3th','3rd')]=BAND[g].format(n=i,a=ARO[i-1],k=KOO[i-1])
    for g,d in json.load(open('md_names.json')).items():      # parts of the enlarged models added in ui94
        for n,v in d.items():
            if v: out[g].setdefault(n,v)
    import os; os.makedirs(RP+'data/txt',exist_ok=True)
    for g in ALL: json.dump(out[g],open(RP+f'data/txt/{g}.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
    0 and os.system('du -b '+RP+'data/txt/*')
    for g in ALL: print(g,[(tr(n) or {}).get(g) for n in ('Right fibularis longus and brevis','Left coracobrachialis and short head of biceps brachii','Phalanges of left big toe','Third cervical vertebra (C3)','Right second rib','Left extensor digitorum and extensor digiti minimi','Right fifth metacarpal bone','Left deep back muscles')])
