# names of the remaining 3D structures: patterns (fam.txt) and the open name collection Wikidata (CC0, wd.json)
import re,json
import gen0 as G; from wd import find
from comp import comp
LG=G.LG; F={}
for l in open('/home/claude/tr/fam.txt',encoding='utf8'): q=l.rstrip('\n').split('|'); F[q[0]]=dict(zip(LG,q[1:]))
try:
    import opencc; CC=opencc.OpenCC('t2s').convert
except Exception: CC=lambda s:s
NOLAT={'ar':'\u0600-\u06ff','zh':'\u4e00-\u9fff','ja':'\u3040-\u30ff\u4e00-\u9fff','ko':'\uac00-\ud7a3','hi':'\u0900-\u097f'}
ORD=G.ORD; up=G.up
def side(r,s): 
    if s is None: return r
    i=0 if s=='right' else 1; return {g:v+G.SIDE[g][i] for g,v in r.items()}
# a collected name that says the opposite of the English one (front for back, bend for stretch ...) is thrown away
OPP=[('anterior','posterior',dict(zh='前|后',ja='前|後',ko='앞|뒤',ar='أمام|خلف',it='anter|poster',fr='ant[ée]r|post[ée]r',es='anter|poster',pt='anter|poster',de='anter|poster',tr='anter,ön|poster,arka',vi='trước|sau',hi='अग्र|पश्च')),
('superior','inferior',dict(zh='上|下',ja='上|下',ko='위|아래',ar='علو,عليا|سفل',it='super|infer',fr='sup[ée]r|inf[ée]r',es='super|infer',pt='super|infer',de='super|infer',tr='super,üst|infer,alt',vi='trên|dưới',hi='ऊर्ध्व,ऊपर|अधो,निचल')),
('medial','lateral',dict(zh='内|外',ja='内|外',ko='안|가쪽,바깥',ar='إنس|وحش',it='medial|lateral',fr='m[ée]dial|lat[ée]ral',es='medial|lateral',pt='medial|lateral',de='medial|lateral',tr='medial|lateral',vi='trong|ngoài',hi='मध्य|पार्श्व')),
('internal','external',dict(zh='内|外',ja='内|外',ko='속|바깥',ar='باطن,داخل,غائر|ظاهر,خارج',it='intern|estern',fr='intern|extern',es='intern|extern',pt='intern|extern',de='intern|extern',tr='internal,iç|eksternal,dış',vi='trong|ngoài',hi='आंतर|बाह्य')),
('flexor','extensor',dict(zh='屈|伸',ja='屈|伸',ko='굽힘|폄',ar='مثني,قابض|باسط',it='flessor|estensor',fr='fléchiss|extenseur',es='flexor|extensor',pt='flexor|extensor',de='flexor|extensor',tr='fleksör,flexor|ekstansör,extensor',vi='gấp|duỗi',hi='x|y')),
('abductor','adductor',dict(zh='展|收',ja='外転|内転',ko='벌림|모음',ar='مبعد|مقرب',it='abdutt|addutt',fr='abduct|adduct',es='abductor|aductor',pt='abdutor|adutor',de='abductor|adductor',tr='abd|add',vi='dạng|khép',hi='x|y')),
('superficial','deep',dict(zh='浅|深',ja='浅|深',ko='얕|깊',ar='سطح|عميق,غائر',it='superfic|profond',fr='superfic|profond',es='superfic|profund',pt='superfic|profund',de='superfic|profund',tr='yüzeyel,superfic|derin,profund',vi='nông|sâu',hi='सतह|गह'))]
def sane(en,g,v):
    v=v.lower(); w=en.lower().split()
    for a,b,d in OPP:
        x,y=[t.split(',') for t in re.sub(r'\[ée\]','E',d[g]).split('|')]; u=re.sub('[ée]','E',v) if g=='fr' else v; h=lambda q:any(re.sub('[ée]','E',t) in u if g=='fr' else t in u for t in q)
        for me,mine,other in ((a,x,y),(b,y,x)):
            if me in w and (a if me==b else b) not in w and h(other) and not h(mine): return False
    return True
def wiki(n):
    d,s=find(n)
    if not d: return None
    r={}
    for g in LG:
        v=d.get(g)
        if not v or v.lower()==d.get('en','').lower(): continue
        if g in NOLAT and not re.search('['+NOLAT[g]+']',v): continue
        v=re.sub(r'\s*\((anatomi\w*|anatomía|anatomie|Anatomie|解剖学?|解剖學?|المعنى التشريحي|تشريح)\)','',v); v=CC(v) if g=='zh' else v
        if len(v)>70 or not sane(d.get('en',''),g,v) or not sane(n,g,v): continue
        r[g]=up(v.strip())
    return (r,s) if r else None
def plain(n):            # a structure without its side
    r=G.base(n) or (lambda q:q and q[0])(wiki(n)); return r and {g:v for g,v in r.items() if g in LG}
def colon(a,b): return {g:up(a[g])+('：' if g in('zh','ja') else ' : ' if g=='fr' else ': ')+b[g] for g in LG if g in a and g in b}
def fill(k,**kw): return {g:up(v.format(**{x:(y[g] if isinstance(y,dict) else y) for x,y in kw.items()})) for g,v in F[k].items()}
O='|'.join(ORD)
def digit(k,f):
    a,b=F[k],G.FG[f]; r={}
    for g in LG: r[g]={'tr':f'{b["tr"]}: {a["tr"]}','zh':b['zh']+a['zh'],'ja':f'{b["ja"]}の{a["ja"]}','ko':f'{b["ko"]} {a["ko"]}','hi':f'{b["hi"]} की {a["hi"]}','ar':f'{a["ar"]}: {b["ar"]}'}.get(g,f'{a[g]} {b[g]}')
    return {g:up(v) for g,v in r.items()}
def vertebra(s):
    m=re.match(rf'({O}) (cervical|thoracic|lumbar) vertebra',s)
    if m: return G.vert({'c':'C','t':'T','l':'L'}[m[2][0]],ORD.index(m[1])+1)
    m=re.match(r'(cervical|thoracic|lumbar) vertebra [CTL]?(\d+)$',s,re.I)
    if m: return G.vert(m[1][0].upper(),int(m[2]))
    if s=='axis': return G.vert('C',2)
def fam(n):
    m=re.search(r'\((right|left)\)$',n) or re.search(r'\b(right|left)\b',n,re.I); s=m and m[1].lower()
    b=re.sub(r'\s+',' ',re.sub(r'\((right|left)\)|\b(right|left)\b','',n,flags=re.I)).strip(); l=b.lower(); r=None
    half=re.search(r' \( ?half\)$',l)
    if half: l=l[:half.start()]
    if (q:=re.match(r'(.+): (origin|insertion)$',l)):
        a=plain(q[1]) or fam(q[1]); r=a and colon(a,F[q[2]])
    elif (q:=re.match(r'(.+?) (head|belly|part) of (.+)$',l)) and f'{q[1]} {q[2]}' in F:
        a=plain(q[3]); r=a and colon(a,F[f'{q[1]} {q[2]}'])
    elif (q:=re.match(r'(dorsal root ganglion|dorsal root|ventral root) of ([ctls]\d+) spinal nerve( \(cauda equina\))?$',l)): r=fill({'dorsal root ganglion':'@drg','dorsal root':'@droot','ventral root':'@vroot'}[q[1]],c=q[2].upper())
    elif (q:=re.match(r'([ctls]\d+) spinal nerve$',l)): r=fill('@nerve',c=q[1].upper())
    elif (q:=re.match(r'([ctls]\d+) segment of (cervical )?spinal cord( \(conus medullaris\))?$',l)):
        r=fill('@seg',c=q[1].upper()); 
        if q[3]: r={g:f'{v} ({F["@conus"][g]})' for g,v in r.items()}
    elif (q:=re.match(rf'({O}) (cervical|thoracic|lumbar|sacral) spinal cord segment$',l)): r=fill('@seg',c=q[2][0].upper()+str(ORD.index(q[1])+1))
    elif (q:=re.match(r'(nucleus pulposus of )?intervertebral disc of (.+)$',l)):
        v=vertebra(q[2]); r=v and fill('@nucleus' if q[1] else '@disc',v=v)
    elif (q:=re.match(r'(proximal|middle|distal) phalanx of (.+)$',l)) and q[2] in G.FG: r=digit({'p':'@prox','m':'@midd','d':'@dist'}[q[1][0]],q[2])
    elif (q:=re.match(rf'({O}) (costal cartilage|lumbrical of foot|plantar interosseous of foot|common palmar digital artery|posterior intercostal artery)$',l)): r=fill({'costal cartilage':'@ccart','lumbrical of foot':'@lumf','plantar interosseous of foot':'@pint','common palmar digital artery':'@cpda','posterior intercostal artery':'@pia'}[q[2]],n=str(ORD.index(q[1])+1))
    elif (q:=re.match(r'(upper|lower) (.*?) ?permanent (incisor|canine|premolar|molar) tooth$',l)) or (q:=re.match(r'(upper|lower) (central|lateral|first|second|third)?.*(incisor|canine|premolar|molar) tooth$',l)):
        w=q[2] or ''; k={'incisor':'@inc1' if 'central' in w else '@inc2','canine':'@can'}.get(q[3]) or ('@pm' if q[3]=='premolar' else '@mo')+str(1 if 'first' in w else 2 if 'second' in w else 3); r={g:up(f'{F[k][g]} ({F["@"+q[1]][g]})') for g in LG}
    elif vertebra(l): r=vertebra(l)
    elif (q:=re.match(r'(.+) \(((?:cn )?[ivx]+|[a-d]|inf|sup|aica|ba \d+)\)$',l)):      # a number or letter in brackets stays as it is
        a=plain(q[1]) or comp(q[1],plain); r=a and {g:f'{v} ({q[2].upper()})' for g,v in a.items()}
    else:
        a=plain(l) if l!=n.lower() or half else None; r=a
    c=comp(l,plain) if not half else None     # word by word, only where no published name was found
    if not r: 
        w=wiki(n); r0=side(*w) if w else {}; c0=side({g:v for g,v in (c or {}).items()},s) if c else {}
        m0={**c0,**r0}; m0.update({g:c0[g] for g in ('ar','vi','hi','tr') if g in c0}); return m0 or None
    c=c or {}; own=G.base(l); r={**c,**r}
    if not own and not re.search(r': | (head|belly|part) of ',l): r.update({g:c[g] for g in ('ar','vi','hi','tr') if g in c})
    r={g:v for g,v in r.items() if g in LG}
    if half: r={g:f'{v} – {F["@half"][g]}' for g,v in r.items()}
    return side(r,s)
