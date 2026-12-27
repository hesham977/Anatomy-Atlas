# names of landmarks, regions and new parts put together from lex.txt and lex2.txt; irregular names are written out in names2.txt
import re,json,sys
sys.path.insert(0,'/home/claude/tr'); import comp as K
G=['zh','ja','ko','it','fr','es','pt','vi','hi']; A={};N={}; HI=K.HF
old=['ar','zh','ja','ko','it','fr','es','pt','tr','vi','hi']
for l in open('/home/claude/tr/lex.txt',encoding='utf8'):
    q=l.rstrip('\n').split('|'); d=dict(zip(old,q[2:]))
    if q[1]=='a': A[q[0]]=d
    elif q[1][0] in 'nN':
        d['pl']=q[1][0]=='N'; d['f']={g:bool(K.g_(g,d)) for g in('it','fr','es','pt','hi')}; N[q[0]]=d
for l in open('/home/claude/tr/lex2.txt',encoding='utf8'):
    if l[0]=='#' or not l.strip(): continue
    q=l.rstrip('\n').split('|'); assert len(q)==11,l; d=dict(zip(G,q[2:]))
    if q[1]=='a': A[q[0]]=d
    else: d['f']={g:d[g].endswith('*') for g in('it','fr','es','pt','hi')}; [d.__setitem__(g,d[g].rstrip('*')) for g in G]; d['pl']=q[1]=='N'; N[q[0]]=d
INV=re.compile(r"^(du|de|del|do|da|dell'|cu) ")
def adj(g,w,f,p):
    if INV.match(w) or w in('hypoglosse','coracoïde','trapézoïde'): return w
    if ' ' in w: return ' '.join(adj(g,x,f,p) for x in w.split())
    if g=='fr' and w=='grand': return 'grand'+'e'*f+'s'*p
    if g=='es' and w in('estiloides','xifoides'): return w
    return K.adj(g,w,int(f),int(p))
def np(ws):
    for i in range(len(ws)):
        n=N.get(' '.join(ws[i:])); 
        if n: break
    else: return None
    rest=ws[:i]; a=[]
    while rest:
        for j in range(len(rest),0,-1):
            x=A.get(' '.join(rest[:j]))
            if x: a.append(x); rest=rest[j:]; break
        else: return None
    r={}
    for g in G:
        if g in('it','fr','es','pt'): r[g]=' '.join([n[g]]+[adj(g,x[g],n['f'][g],n['pl']) for x in reversed(a)])
        elif g=='vi': r[g]=' '.join([n[g]]+[x[g] for x in reversed(a)])
        elif g in('zh','ja','ko'): r[g]=''.join(x[g] for x in a)+n[g]
        else: r[g]=' '.join([x[g] for x in a]+[n[g]])
    r['_f']=n['f'];r['_p']=n['pl']; return r
def link(x,y,kind='of'):
    f=y['_f'];p=y['_p']; r={'_f':x['_f'],'_p':x['_p']}
    for g in G:
        b=y[g]; X=x[g]
        if g=='zh': r[g]=b+X
        elif g=='ja': r[g]=b+('の' if kind=='of' else '')+X
        elif g=='ko': r[g]=b+' '+X
        elif g=='vi': r[g]=X+(' ' if kind=='of' else ' với ' if 'khớp' in X else ' cho ')+b
        elif g=='hi': r[g]=b+(' हेतु ' if kind!='of' else ' की ' if x['_f']['hi'] else ' के ' if x['_p'] else ' का ')+X
        else:
            F=f[g]; v=b[0].lower() in 'aeiouáéíóúàèêœh' and not b.startswith('hueso'); a=b.split()[0]
            if g=='it': c=("dell'" if v else 'della ' if F else 'dello ' if re.match('s[ptcf]|z',b) else 'del ') if kind=='of' else 'per ' + ("l'" if v else 'la ' if F else 'lo ' if re.match('s[ptcf]|z',b) else 'il ')
            elif g=='fr': c=("de l'" if v else 'de la ' if F else 'du ') if kind=='of' else 'pour '+("l'" if v else 'la ' if F else 'le ')
            elif g=='es': c=('de la ' if F else 'del ') if kind=='of' else 'para '+('la ' if F else 'el ')
            else: c=('da ' if F else 'do ') if kind=='of' else 'para '+('a ' if F else 'o ')
            r[g]=X+' '+c+b
    return r
BONE={k:k+' bone' for k in 'capitate cuboid hamate lunate navicular pisiform scaphoid trapezium trapezoid'.split()}; BONE.update({'triquetrum':'triquetral bone','medial cuneiform':'medial cuneiform bone','lateral cuneiform':'lateral cuneiform bone','intermediate cuneiform':'intermediate cuneiform bone','dens':'dens axis','neck':'neck region'})
def comp(n):
    l=n.lower()
    if l.startswith(('facet for','region of')) or ' for ' in l:
        a,b=l.split(' for ',1); x,y=np(a.split()),np(BONE.get(b,b).split()); return link(x,y,'for') if x and y else None
    for k in N:
        if ' of ' in k: l=l.replace(k,k.replace(' of ','~'))
    p=l.split(' of '); q=[np((BONE.get(t,t) if i and 'region' in p[0] else t).replace('~',' of ').split()) for i,t in enumerate(p)]
    if not all(q): return None
    r=q[-1]
    for x in reversed(q[:-1]): r=link(x,r)
    return r
if __name__=='__main__':
    L=json.load(open('/home/claude/tr/names804.json')); O={l.split('|')[0] for l in open('/home/claude/tr/names2.txt',encoding='utf8')} if len(sys.argv)<2 else set(); no=[]; ok=0
    for n in L:
        r=None if n in O else comp(n)
        if r: ok+=1; print(n,'|',' | '.join(r[g] for g in G))
        elif n not in O: no.append(n)
    print(ok,'NO',len(no),no)
