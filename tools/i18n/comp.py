# names put together word by word (lex.txt): "anterior branch of renal artery" in eleven languages.  German keeps the Latin or English term.
import re
C=['ar','zh','ja','ko','it','fr','es','pt','tr','vi','hi']; A={};N={}
for l in open('/home/claude/tr/lex.txt',encoding='utf8'):
    q=l.rstrip('\n').split('|'); d=dict(zip(C,q[2:]))
    if q[1]=='a': A[q[0]]=d
    elif q[1][0] in 'nN': d['pl']=q[1][0]=='N'; N[q[0]]=d
FR=set('artère artères veine veines branche branches division partie bourse tête queue base fascia bronche articulation articulations capsule capsules arcade face aire membrane citerne valve valvule commissure ampoule empreinte glande paroi couche zone plaque racine corne fosse gaine'.split()) - {'fascia','bronche'}
IT=set('arteria arterie vena vene divisione parte borsa testa coda base fascia articolazione articolazioni capsula capsule cartilagine superficie area membrana cisterna valvola cuspide commessura ampolla impronta ghiandola parete zona piastra radice corda fossa appendice guaina'.split())
ES=set('arteria arterias vena venas rama ramas división parte bolsa cabeza cola base fascia articulación articulaciones cápsula cápsulas cara área membrana cisterna válvula valva comisura ampolla impresión glándula pared capa zona placa raíz asta fosa vaina'.split())
PT=set('artéria artérias veia veias divisão parte bolsa cabeça cauda base fáscia árvore articulação articulações cápsula cápsulas cartilagem face área membrana cisterna valva válvula comissura ampola impressão glândula parede camada zona placa raiz fossa bainha'.split())
HF=set('धमनी धमनियाँ शिरा शिराएँ तंत्रिका तंत्रिकाएँ शाखा शाखाएँ पुटी प्रावरणी जालिका कंडरा संधि संधियाँ वाहिनी वाहिनियाँ उपास्थि झिल्ली संवरणी गंडिका पूलिका कलशिका नाभिका छाप ग्रंथि भित्ति परत पट्टिका रज्जु भुजा'.split())|{'सहायक शिरा','श्वसनी'}
ARF=set('الشرايين الأوردة الأعصاب الفروع الأربطة النوى الشجرة القصبة القنوات القوس المفاصل المحافظ العقد'.split())
g_=lambda g,n: {'it':n['it'].split()[0] in IT,'fr':n['fr'].split()[0] in FR,'es':n['es'].split()[0] in ES,'pt':n['pt'].split()[0] in PT,'ar':n['ar'].split()[0].endswith('ة') or n['ar'].split()[0] in ARF,'hi':n['hi'] in HF}[g]
def adj(g,w,f,p):
    if g=='it':
        if w.endswith('o'): return w[:-1]+({(0,0):'o',(1,0):'a',(0,1):'i',(1,1):'e'}[(f,p)]) if not(p and re.search('[cg]o$',w)) else w[:-1]+('he' if f else ('hi' if w.endswith('go') or w in('sacroiliaco',) else 'i'))
        return w[:-1]+'i' if p else w
    if g=='fr':
        if f:
            if w=='long': w='longue'
            elif re.search('(ien|yen|el)$',w): w+=w[-1]+'e'
            elif w.endswith('eux'): w=w[:-1]+'se'
            elif w.endswith('if'): w=w[:-1]+'ve'
            elif not w.endswith('e') : w+='e'
        elif p and w.endswith('al'): return w[:-1]+'ux'
        return w+'s' if p and not re.search('[sx]$',w) else w
    if g=='es':
        if f and w.endswith('o'): w=w[:-1]+'a'
        return w if not p else 'comunes' if w=='común' else w+('s' if w[-1] in 'aeo' else 'es')
    if g=='pt':
        if f and w.endswith('o'): w=w[:-1]+'a'
        if not p: return w
        return 'comuns' if w=='comum' else w[:-1]+'is' if w.endswith('l') else w+('s' if w[-1] in 'aeo' else 'es')
    if g=='ar':
        if w.startswith(('تحت ','بين ','بجانب ')): return w
        if w=='أوسط' and f: return 'الوسطى'
        r=[]
        for x in w.split():
            r.append(x if x=='عشري' and r else 'ال'+x if x!='اثنا' else 'الاثنا')
            if f and x!='اثنا': r[-1]+='ة'
        return ' '.join(r)
def np(ws,foot):
    if not ws or ws[-1] not in N or any(w not in A for w in ws[:-1]): return None
    n=N[ws[-1]]; a=[A[w] for w in ws[:-1]]; p=n['pl']; r={}
    for g in C:
        f=g_(g,n) if g in('it','fr','es','pt','ar','hi') else 0
        if g in('it','fr','es','pt'): r[g]=' '.join([n[g]]+[adj(g,x[g],int(f),int(p)) for x in reversed(a)])
        elif g=='ar': r[g]=' '.join([n[g]]+[adj(g,x[g],f,0) for x in reversed(a)])
        elif g=='vi': r[g]=' '.join([n[g]]+[x[g] for x in reversed(a)])
        elif g in('zh','ja','ko'): r[g]=''.join(x[g] for x in a)+n[g]
        else: r[g]=' '.join([x[g] for x in a]+[n[g]])
        if g in('zh','ja') and foot: r[g]=r[g].replace('指節間','趾節間').replace('指','趾') if g=='zh' or 'digital' in ws else r[g]
        if g=='ko' and 'digital' in ws: r[g]=r[g].replace('손발가락','발가락' if foot else '손가락')
    r['_n']=n; return r
def of(x,y):
    n=y['_n']; p=n['pl']; r={}
    for g in C:
        b=y[g]; 
        if g=='ar': b=b[2:] if b.startswith('ال') else b; r[g]=x[g]+' '+('ل'+b if b.startswith('ل') else 'لل'+b)
        elif g=='zh': r[g]=b+x[g]
        elif g=='ja': r[g]=b+'の'+x[g]
        elif g=='ko': r[g]=b+' '+x[g]
        elif g=='vi': r[g]=x[g]+' của '+b[0].lower()+b[1:]
        elif g=='tr': r[g]=b+': '+x[g]
        elif g=='hi': m=x['_n']; r[g]=b+(' की ' if g_('hi',m) else ' के ' if m['pl'] else ' का ')+x[g]
        else:
            f=g_(g,n); v=b[0].lower() in 'aeiouáéíóúàèêœ'
            if g=='it': a=('delle ' if f else 'degli ' if v or re.match('s[ptcf]|sf|z',b) else 'dei ') if p else "dell'" if v else 'della ' if f else 'dello ' if re.match('s[ptcf]|z',b) else 'del '
            elif g=='fr': a='des ' if p else "de l'" if v else 'de la ' if f else 'du '
            elif g=='es': a=('de las ' if f else 'de los ') if p else 'de la ' if f and not re.match('á[^ ]',b) else 'del '
            else: a=('das ' if f else 'dos ') if p else 'da ' if f else 'do '
            r[g]=x[g]+' '+a+b
    r['_n']=x['_n']; return r
def colon(x,b):
    r={}
    for g in C:
        if b.get(g): r[g]=b[g]+('：' if g in('zh','ja') else ' : ' if g=='fr' else ': ')+x[g]
    return r
def comp(l,plain):
    if re.search(r'[(:,→\d]|\b(from|to|with|and|in)\b',l): return None
    foot=bool(re.search(r'foot|plantar|toe|metatars|fibular',l)); P=[np(q.split(),foot) for q in l.replace(' the ',' ').split(' of ')]; raw=l.replace(' the ',' ').split(' of ')
    if all(P):
        r=P[-1]
        for x in reversed(P[:-1]): r=of(x,r)
    elif P[0] and len(P)>1:
        k=1
        while k<len(P) and P[k]: k+=1
        x=P[k-1]
        for y in reversed(P[:k-1]): x=of(y,x)
        b=plain(' of '.join(raw[k:])); r=b and colon(x,b)
    else: return None
    return r and {g:v[0].upper()+v[1:] for g,v in r.items() if g in C}
