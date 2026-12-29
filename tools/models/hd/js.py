import json,re,sys; from defs import MO
R='/home/claude/w/Anatomy-Atlas/'; J=lambda s: json.dumps(s,ensure_ascii=False)
WET={'endo','canal','ves','vag','vmu','tmu','hoo','lmi','hym','gla','uro','blood','base'}
o=["// 3D Anatomy Atlas - (c) Prof. Hesham N. Mustafa - program code: AGPL-3.0","/* Detailed models of the cerebellum, the brain stem and the female genital organs. Written by tools/models/hd/js.py; shapes: tools/models/hd/. */"]
cr={}; 
for m in MO.values(): cr.setdefault(m['cr'],f'C{len(cr)}')
o+=[f'const {v} = {J(k)};' for k,v in cr.items()]; o.append('export const MH = {')
for k,m in MO.items():
    v=json.load(open(f'/home/claude/hd/out/{k}.json')); g='brain' if k in('cbhd','cbsec','sthd') else 'female'
    o.append(f"  {k}: {{ key: 'm_{k}', g: '{g}', note: {J(m['note'][0])}, credit: {cr[m['cr']]}, start: {J(['ure'] if k=='femhd' and 0 else m.get('start',[]) if k!='vulhd' else [])}, views: {{ "+', '.join(f"{a}: {json.dumps(b)}" for a,b in v.items())+' }, parts: {')
    for p in m['p']:
        x='{ r: .5 }' if p[0] not in WET else '{ r: .42, wet: 1 }'
        if p[0]=='vel' : x='{ r: .5, o: .75 }'
        if p[0] in('rest','base','skin','s_gap','ped'): x='{ r: .55, noq: 1 }' if p[0]!='ped' else '{ r: .6 }'
        if p[0]=='dep': x='{ r: .42, wet: 1, noq: 1 }'
        o.append(f"    {p[0]}: [{J(p[1])}, '{p[2]}', {J(p[3])}, {x}],")
    o.append('  } },')
o.append('};'); open(R+'models-h.js','w').write('\n'.join(o)+'\n')
T={**{'m_'+k:m['t'] for k,m in MO.items()},
 'nm_show':'Show names|Afficher les noms|Mostrar nombres|Mostrar nomes|Namen zeigen|أظهر الأسماء|显示名称|名称を表示|이름 표시|नाम दिखाएँ|Mostra i nomi|Adları göster|Hiện tên','nm_off':'Hide names|Masquer les noms|Ocultar nombres|Ocultar nomes|Namen ausblenden|أخفِ الأسماء|隐藏名称|名称を隠す|이름 숨기기|नाम छिपाएँ|Nascondi i nomi|Adları gizle|Ẩn tên',
 'mg_brain':'Brain in detail|Encéphale en détail|Encéfalo en detalle|Encéfalo em detalhe|Gehirn im Detail|المخ بالتفصيل|脑的细节|脳の詳細|뇌 상세|मस्तिष्क विस्तार से|Encefalo in dettaglio|Beyin ayrıntılı|Não chi tiết','mg_female':'Female genital organs in detail|Organes génitaux féminins en détail|Genitales femeninos en detalle|Genitais femininos em detalhe|Weibliche Geschlechtsorgane im Detail|الجهاز التناسلي للأنثى بالتفصيل|女性生殖器详解|女性生殖器の詳細|여성 생식기관 상세|स्त्री जननांग विस्तार से|Genitali femminili in dettaglio|Kadın genital organları ayrıntılı|Cơ quan sinh dục nữ chi tiết','mg_rest':'All other models|Tous les autres modèles|Los demás modelos|Todos os outros modelos|Alle übrigen Modelle|باقي النماذج|其他模型|その他のモデル|그 밖의 모델|अन्य सभी मॉडल|Tutti gli altri modelli|Diğer modeller|Các mô hình khác'}
s=open(R+'i18n-c.js').read(); s=re.sub(r"  // detailed models\n.*?  // end detailed\n",'',s,flags=re.S); i=s.index("};\nconst L = ["); 
for k,v in T.items(): assert v.count('|')==12,k
s=s[:i]+'  // detailed models\n'+''.join(f"  {k}: {J(v)},\n" for k,v in T.items())+'  // end detailed\n'+s[i:]; open(R+'i18n-c.js','w').write(s)
A=json.load(open(R+'data/txt/ar.json')); n=0
def add(e,a):
    global n
    if e and a and (e not in A): A[e]=a; n+=1
    elif e and a and A[e]!=a: clash.append((e[:60],A[e][:60],a[:60]))
clash=[]
for m in MO.values():
    add(*m['note']); 
    for p in m['p']: add(p[1],p[4]); add(p[3],p[5] if len(p)>5 else '')
from artract import X
for e,a in X.items(): add(e,a)
json.dump(A,open(R+'data/txt/ar.json','w'),ensure_ascii=False,separators=(',',':')); print('added',n); [print(c) for c in clash]
miss=[p[1] for m in MO.values() for p in m['p'] if p[1] not in A]; print('missing',miss)
