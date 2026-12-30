import json,re,sys; sys.path.insert(0,'/home/claude/cv'); import os; os.chdir('/home/claude/audit/Anatomy-Atlas')
R=lambda p:open(p,newline='',encoding='utf8').read()
def W(p,s): open(p,'w',newline='',encoding='utf8').write(s)
def sub(p,a,b,n=1): s=R(p); assert s.count(a)==n,(p,a[:60],s.count(a)); W(p,s.replace(a,b))
L=['fr','es','pt','de','ar','zh','ja','ko','hi','it','tr','vi']; D={l:json.load(open(f'data/txt/{l}.json')) for l in L}; low={l:{k.lower():v for k,v in D[l].items()} for l in L}
TR={}; rd=lambda f:[l.rstrip('\n').split('|') for l in open(f'/home/claude/cv/tr/{f}.txt',encoding='utf8') if l.strip()]
d,e=rd('d'),rd('e')
for p in d+e: TR[p[0]]=p[1:]
dn=[p[0] for p in d]; en=[p[0] for p in e]; T=lambda n:(dn if n in dn else en)[(dn if n in dn else en).index(n)+1]
def auto(n,l):
    x=n.lower(); c=[f'right {x}',f'right {x} bone',f'{x} of right foot',f'{x} bone of right foot',f'left {x}',f'left {x} bone',f'right {x} muscle']
    if ',' in x: a,b=x.split(', '); c+=[f'{b} of right {a}',f'{b} of {a}']
    for k in c:
        if k in low[l]: return re.sub(r'\s*[（(][^()（）]*[)）]$','',low[l][k])
O=['Origine','Origen','Origem','Ursprung','المنشأ','起点','起始','이는곳','उद्गम','Origine','Origo','Nguyên ủy']; I=['Insertion','Inserción','Inserção','Ansatz','المغرز','止点','停止','닿는곳','निवेश','Inserzione','İnsersiyo','Bám tận']
RB=dict(scaphoid='scaphoïde|escafoides|escafoide|scafoide',pisiform='pisiforme|pisiforme|pisiforme|pisiforme',trapezium='trapèze|trapecio|trapézio|trapezio',trapezoid='trapézoïde|trapezoide|trapezoide|trapezoide',capitate='capitatum|hueso grande|capitato|capitato',hamate='hamatum|hueso ganchoso|hamato|uncinato',calcaneus='calcanéus|calcáneo|calcâneo|calcagno',navicular='naviculaire|navicular|navicular|navicolare',cuboid='cuboïde|cuboides|cuboide|cuboide',**{'medial cuneiform':'cunéiforme médial|cuneiforme medial|cuneiforme medial|cuneiforme mediale','intermediate cuneiform':'cunéiforme intermédiaire|cuneiforme intermedio|cuneiforme intermédio|cuneiforme intermedio','lateral cuneiform':'cunéiforme latéral|cuneiforme lateral|cuneiforme lateral|cuneiforme laterale'})
MC=['métacarpien %','metacarpiano %','metacarpal %','Mittelhandknochen %','السنع %','第%掌骨','第%中手骨','손허리뼈 %','मेटाकार्पल %','metacarpo %','metakarp %','xương đốt bàn tay %']; MT=['métatarsien %','metatarsiano %','metatarsal %','Mittelfußknochen %','المشط %','第%跖骨','第%中足骨','발허리뼈 %','मेटाटार्सल %','metatarso %','metatars %','xương đốt bàn chân %']
def bone(b,l):
    i=L.index(l); m=re.match(r'metacarpals? ([\d–, ]+)$',b); 
    if m: return MC[i].replace('%',m[1])
    m=re.match(r'metatarsals? ([\d–, ]+)$',b)
    if m: return MT[i].replace('%',m[1])
    if l in('fr','es','pt','it'): return RB[b].split('|')[('fr','es','pt','it').index(l)]
    return auto(b,l) or sys.exit(('no bone',b,l))
def mt(kind,bones):
    s=f"{kind}: {', '.join(bones)}."; w=O if kind=='Origin' else I
    TR[s]=[f"{w[i]}{'：' if l in('zh','ja') else ' : ' if l=='fr' else ': '}{('、' if l in('zh','ja') else '، ' if l=='ar' else ', ').join(bone(b,l) for b in bones)}{'。' if l in('zh','ja') else '।' if l=='hi' else '.'}" for i,l in enumerate(L)]; return s
js=R('models-c.js'); blk=lambda a:js[js.index(f'  {a}: {{ key'):].split(' } },\n')[0]; wr,an=blk('wrist'),blk('ankle'); old=lambda b,k:re.search(r'\n    '+k+r': \["([^"]+)", \'[^\']+\', "([^"]+)"',b).groups()
R_,B_='#e0322b','#2f6fe4'; C=json.loads(os.popen("cd /home/claude/cv && PYTHONPATH=/home/claude/cv python3 -c \"import m4,m5,json;print(json.dumps([m4.CW,m4.CF,m5.CC]))\"").read().strip().split("\n")[-1]); CW,CF,CC=C
b=lambda blk_,k,n=None:(n or old(blk_,k)[0],old(blk_,k)[1]); cun=old(an,'cun')[1]
carpm=[(k,CC[k],*b(wr,k,{'tri':'Triquetrum'}.get(k))) for k in('sca','lun','tri','pis','tzm','tzd','cap','ham','mc')]+[
 ('j_rc','#ffffff','Radiocarpal joint surfaces'),('j_mid','#e3f0ff','Midcarpal joint surfaces'),('j_ic','#f6ecd8','Intercarpal joint surfaces'),('j_pt','#ffe4ef','Pisotriquetral joint surfaces'),('j_cm','#e2f8e6','Carpometacarpal joint surfaces')]+[
 ('fcu',B_,'Flexor carpi ulnaris',mt('Insertion',['pisiform'])),('adm',R_,'Abductor digiti minimi of hand',mt('Origin',['pisiform'])),('apb',R_,'Abductor pollicis brevis',mt('Origin',['scaphoid','trapezium'])),('opp',R_,'Opponens pollicis',mt('Origin',['trapezium'])),('fps',R_,'Flexor pollicis brevis, superficial head',mt('Origin',['trapezium'])),('fpd',R_,'Flexor pollicis brevis, deep head',mt('Origin',['trapezoid','capitate'])),('adp',R_,'Adductor pollicis, oblique head',mt('Origin',['capitate','metacarpals 2, 3'])),('fdm',R_,'Flexor digiti minimi brevis of hand',mt('Origin',['hamate'])),('odm',R_,'Opponens digiti minimi of hand',mt('Origin',['hamate'])),('fcr',B_,'Flexor carpi radialis',mt('Insertion',['metacarpals 2, 3'])),('apl',B_,'Abductor pollicis longus',mt('Insertion',['metacarpal 1'])),('ecl',B_,'Extensor carpi radialis longus',mt('Insertion',['metacarpal 2'])),('ecb',B_,'Extensor carpi radialis brevis',mt('Insertion',['metacarpal 3'])),('ecu',B_,'Extensor carpi ulnaris',mt('Insertion',['metacarpal 5']))]
cm='Bind the distal row to the bases of the metacarpals.'
carpl=[(k,CW[k],*b(wr,k,{'tri':'Triquetrum'}.get(k))) for k in('rad','uln','sca','lun','tri','pis','tzm','tzd','cap','ham','mc')]+[('disc',CW['disc'],'Articular disc (triangular fibrocartilage)'),('prc',CW['prc'],'Palmar radiocarpal ligament'),('puc',CW['puc'],'Palmar ulnocarpal ligament'),('sti',CW['sti'],'Radiate carpal ligament'),('pih',CW['pih'],'Pisohamate ligament'),('pim',CW['pim'],'Pisometacarpal ligament'),('pcm',CW['pcm'],'Palmar carpometacarpal ligaments',cm),('fr',CW['fr'],*b(wr,'fr')),('drc',CW['drc'],'Dorsal radiocarpal ligament'),('dic',CW['dic'],'Dorsal intercarpal ligaments'),('dcm',CW['dcm'],'Dorsal carpometacarpal ligaments',cm),('rcl',CW['rcl'],'Radial collateral ligament of the wrist'),('ucl',CW['ucl'],'Ulnar collateral ligament of the wrist'),('int',CW['int'],'Interosseous intercarpal ligaments')]
fb=[('tal',*b(an,'tal')),('cal',*b(an,'cal')),('nav',*b(an,'nav','Navicular')),('cub',*b(an,'cub','Cuboid')),('cm','Medial cuneiform',cun),('ci','Intermediate cuneiform',cun),('cl','Lateral cuneiform',cun),('mt',*b(an,'mt'))]
tarsm=[(k,CC[k],n,t) for k,n,t in fb]+[('j_an','#ffffff','Ankle joint surfaces'),('j_st','#e3f0ff','Subtalar joint surfaces'),('j_tn','#ffe4ef','Talonavicular joint surfaces'),('j_cc','#e2f8e6','Calcaneocuboid joint surfaces'),('j_cn','#f6ecd8','Cuneonavicular joint surfaces'),('j_ic','#efe6ff','Joint surfaces between cuneiforms, cuboid and navicular'),('j_tm','#e6fbfb','Tarsometatarsal joint surfaces')]+[
 ('ts',B_,'Triceps surae (calcaneal tendon)',mt('Insertion',['calcaneus'])),('pla',B_,'Plantaris',mt('Insertion',['calcaneus'])),('abh',R_,'Abductor hallucis',mt('Origin',['calcaneus'])),('fdb',R_,'Flexor digitorum brevis',mt('Origin',['calcaneus'])),('adm',R_,'Abductor digiti minimi of foot',mt('Origin',['calcaneus'])),('qp',R_,'Quadratus plantae',mt('Origin',['calcaneus'])),('edb',R_,'Extensor digitorum brevis',mt('Origin',['calcaneus'])),('ehb',R_,'Extensor hallucis brevis',mt('Origin',['calcaneus'])),('tp',B_,'Tibialis posterior',mt('Insertion',['navicular','medial cuneiform','intermediate cuneiform','lateral cuneiform','cuboid','calcaneus','metatarsals 2–4'])),('fhb',R_,'Flexor hallucis brevis',mt('Origin',['cuboid','lateral cuneiform'])),('ta',B_,'Tibialis anterior',mt('Insertion',['medial cuneiform','metatarsal 1'])),('fl',B_,'Fibularis longus',mt('Insertion',['medial cuneiform','metatarsal 1'])),('fb',B_,'Fibularis brevis',mt('Insertion',['metatarsal 5'])),('ft',B_,'Fibularis tertius',mt('Insertion',['metatarsal 5'])),('ahd',R_,'Adductor hallucis, oblique head',mt('Origin',['metatarsals 2–4']))]
tarsl=[('tib',CF['tib'],*b(an,'tib')),('fib',CF['fib'],*b(an,'fib'))]+[(k,CF[k],n,t) for k,n,t in fb]+[('del',CF['del'],*b(an,'del')),('atf',CF['atf'],*b(an,'atf')),('caf',CF['caf'],*b(an,'cfl')),('ptf',CF['ptf'],*b(an,'ptf')),('tif',CF['tif'],'Anterior and posterior tibiofibular ligaments'),('itc',CF['itc'],*b(an,'int')),('bif',CF['bif'],'Bifurcate ligament'),('tna',CF['tna'],'Talonavicular ligament'),('dta',CF['dta'],'Dorsal tarsal ligaments'),('dtm',CF['dtm'],'Dorsal tarsometatarsal ligaments'),('spr',CF['spr'],*b(an,'spr')),('spl',CF['spl'],'Short plantar ligament'),('lpl',CF['lpl'],*b(an,'lpl')),('pta',CF['pta'],'Plantar tarsal ligaments'),('lis',CF['lis'],'Lisfranc ligament')]
J=lambda x:json.dumps(x,ensure_ascii=False); used=set()
def part(p):
    k,c,n=p[:3]; t=p[3] if len(p)>3 else T(n); used.update((n,t)); return f"    {k}: [{J(n)}, '{c}', {J(t)}, {{ r: .45 }}]"
CM="Bones: BodyParts3D, (c) The Database Center for Life Science, CC BY 4.0. Muscle areas: Z-Anatomy, CC BY-SA 4.0, corrected and completed for this atlas; positions schematic. This model: CC BY-SA 4.0. Checked against Gray's Anatomy (42nd ed.) and Moore."
CL="Bones: BodyParts3D, (c) The Database Center for Life Science, CC BY 4.0. Ligaments: drawn for this atlas on these bones, schematic; checked against Gray's Anatomy (42nd ed.) and Moore."
def model(id,note,cr,start,views,P): used.add(note); return f"  {id}: {{ key: 'm_{id}', note: {J(note)}, credit: {J(cr)}, {'start: '+J(start)+', ' if start else ''}views: {views}, parts: {{\n"+',\n'.join(map(part,P))+' } },\n'
nt=lambda A,s:next(x for x in A if x.startswith(s)); V1="{ v_front: [0, 4, 48, 0, 0, 0], v_back: [180, 4, 48, 0, 0, 0], v_side: [-90, 4, 48, 0, 0, 0], v_angle: [35, 14, 48, 0, 0, 0], v_top: [0, 60, 48, 0, 0, 0] }"; V2="{ v_side: [-90, 12, 48, 0, 0, 0], v_side2: [90, 10, 48, 0, 0, 0], v_sole: [180, -75, 48, 0, 0, 0], v_top: [0, 72, 48, 0, 0, 0], v_back: [180, 6, 48, 0, 0, 0] }"
out=model('carpm',nt(dn,'Right carpal bones moved'),CM,None,V1,carpm)+model('carpl',nt(dn,'Right carpal bones in place'),CL,['fr'],V1,carpl)+model('tarsm',nt(en,'Right tarsal bones moved'),CM,None,V2,tarsm)+model('tarsl',nt(en,'Right tarsal bones in place'),CL,None,V2,tarsl)
if __name__=='__main__':
    sub('models-c.js','  cvj: { key:',out+'  cvj: { key:'); ui=[l.rstrip('\n').split('|',1) for l in open('/home/claude/cv/tr/ui2.txt',encoding='utf8')]; sub('i18n-c.js',"  // end detailed\n",''.join(f"  {k}: {J(v)},\n" for k,v in ui)+"  // end detailed\n")
    fix=json.load(open('tools/i18n/fix.json')); c=0; miss=[]
    for j,l in enumerate(L):
        for s in sorted(used):
            v=TR[s][j] if s in TR else None
            if v is None and s not in D[l]: v=auto(s,l)
            if v: D[l][s]=v; fix[l][s]=v; c+=1
            elif s not in D[l]: miss.append((l,s))
        def dump(p,d):
            s=R(p); q=dict(ensure_ascii=False)
            if s[:200].count('\n'): q['indent']=1
            else: q['separators']=(',',':') if '":"' in s[:300] or '":{"' in s[:60] else (', ',': ')
            W(p,json.dumps(d,**q)+('\n' if s.endswith('\n') else ''))
        dump(f'data/txt/{l}.json',D[l])
    dump('tools/i18n/fix.json',fix); print(c,'texts'); m={}
    for l,s in miss: m.setdefault(s,[]).append(l)
    print(m)
    def lk(f,i,j,*x):
        b=json.load(open(f'data-les/{f}.json')); t=b['lectures'][i-1]['topics'][j-1]; t.setdefault('lk',[]).extend([[a,'model',k] for a,k in x]); dump(f'data-les/{f}.json',b); print(f,i,j,t['t'])
    a=("Muscles and joint surfaces in 3D",'carpm'); b_=("Ligaments and joints in 3D",'carpl'); c_=("Muscles and joint surfaces in 3D",'tarsm'); d_=("Ligaments and joints in 3D",'tarsl')
    lk('ul',7,1,a,b_); lk('ul',7,2,a,b_); lk('ul',9,7,b_,a); lk('ul',9,8,b_,a)
    lk('ll',1,9,c_,d_); lk('ll',8,8,d_); lk('ll',8,9,d_); lk('ll',11,8,d_); lk('ll',11,9,d_); lk('ll',11,10,d_,c_); lk('ll',11,11,d_)
    s=R('index.html'); i=s.index('id="modBtn"'); j=s.index('</button>',i); assert s[i:j].count('85')==1; s=s[:i]+s[i:j].replace('85','89')+s[j:]; assert s.count('app.js?v=ui126')==1; W('index.html',s.replace('app.js?v=ui126','app.js?v=ui127'))
    sub('app.js','models3d.js?v=ui125','models3d.js?v=ui127'); sub('app.js','attach.js?v=ui126','attach.js?v=ui127'); sub('flow.js','models3d.js?v=ui125','models3d.js?v=ui127'); sub('library.js','models3d.js?v=ui125','models3d.js?v=ui127'); sub('models3d.js','models-c.js?v=ui125','models-c.js?v=ui127'); sub('attach.js',"const VER = 'a7'","const VER = 'a8'"); sub('tools/attach/README.md','97 bones','98 bones')
