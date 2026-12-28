"""question bank of ui109: hand-written questions (q1-q4), clinical cases (c1, c2), questions on muscles from data-les/muscles.json, picture questions and OSPE stations from the dissection photographs and the regional models"""
import json,re,random,os,sys
from collections import Counter
W='/home/claude/w/Anatomy-Atlas/'; Q='/home/claude/q/'; R=random.Random(109)
IX=json.load(open(W+'data-qbank/index.json')); import subprocess
git=lambda f:json.loads(subprocess.check_output(['git','-C',W,'show','origin/main:'+f]))
BASE={s['id']:git('data-qbank/'+s['file']) for s in git('data-qbank/index.json')['sets']}
PRE=dict(upper_limb='UL',lower_limb='LL',thorax='TH',abdomen='AB',pelvis='PE',back='BK',head='HD',neck='NK',neuro='NR',radiology='RD',cardio='CV',resp='RS',digestive='DG',urogenital='UG',joints='JT')
DROP=['makes swallowing difficult. Why','lie in the costal groove, from','cannot find the appendix','What is the suboccipital triangle','Light in the left eye makes neither','Between which two heads of a muscle does','What are the contents of the carotid sheath','Which vein lies beside the posterior interventricular','lies highest at the hilum of the right lung','Which part of the colon has a mesentery in most','is the first carpometacarpal joint?','according to Hilton','The tail of the inflamed organ','Pressure there stops her breathing in']
TY={'c':'clinical','a':'advanced','r':'recall'}; NEW={k:[] for k in BASE}; dropped=0
def add(s,ty,stem,opts,ex,**k):
    """opts: [(text, why)], the first one is right"""
    o=opts[:]; right=o[0]; R.shuffle(o); NEW[s].append(dict(type=ty,stem=stem,options=[a for a,_ in o],answer=o.index(right),explanation=ex,why=[b for _,b in o],links=k.pop('links',[]),**k))
for i in(1,2,3,4):
    for l in open(Q+f'q{i}.txt'):
        l=l.strip()
        if l[0]=='#': s=l[1:]; continue
        p=l.split('|')
        if any(d in p[1] for d in DROP): dropped+=1; continue
        o=[tuple(x.split('~',1)) for x in p[2:]]; add(s,TY[p[0]],p[1],o,o[0][1])
hand=sum(map(len,NEW.values())); print('hand',hand,'dropped',dropped)
# muscles
M=json.load(open(W+'data-les/muscles.json'))
G=dict(upper_limb='pectoralis minor|subclavius|levator scapulae|teres major|coracobrachialis|anconeus|flexor carpi radialis|flexor carpi ulnaris|pronator quadratus|extensor carpi radialis longus|extensor indicis|abductor pollicis longus|opponens pollicis|adductor pollicis|subscapularis|latissimus dorsi',
 lower_limb='iliacus|tensor fasciae latae|gracilis|obturator externus|piriformis|quadratus femoris|semitendinosus|plantaris|tibialis anterior|fibularis longus|fibularis brevis|flexor hallucis longus|abductor hallucis|adductor hallucis|sartorius|gluteus medius|popliteus',
 head='temporalis|masseter|lateral pterygoid|buccinator|orbicularis oris|superior oblique|lateral rectus|genioglossus|levator veli palatini|tensor veli palatini|inferior oblique',
 neck='posterior belly of digastric|stylohyoid|mylohyoid|geniohyoid|sternothyroid|scalenus anterior|longus colli|cricothyroid|lateral crico-arytenoid|stylopharyngeus|platysma|sternocleidomastoid',
 thorax='serratus posterior superior|serratus posterior inferior|external intercostal|transversus thoracis|pectoralis major|serratus anterior|diaphragm',
 abdomen='external oblique|pyramidalis|quadratus lumborum|psoas major|transversus abdominis|diaphragm|rectus abdominis',
 back='rhomboid major|trapezius|obliquus capitis inferior|splenius capitis|latissimus dorsi|levator scapulae|semispinalis capitis',
 pelvis='coccygeus|obturator internus|piriformis|external anal sphincter')
short=lambda x,n=95:len(x)<=n and x.count('.')<=0
nb=lambda x:re.sub(r'\s*\(.*?\)|;.*|,.*','',x).strip().lower().replace('anterior division of ','').replace('posterior division of ','').replace('deep branch of ','').replace('posterior interosseous nerve','radial nerve').replace('recurrent branch of ','').replace('superficial branch of ','').replace('anterior interosseous nerve','median nerve')
VT=['Facial','V3','C1','C2','C3','C4','C6','Accessory','Trochlear','Oculomotor','Abducens','Hypoglossal','Vagus']
def nice(n):
    n=re.sub(r'^Facial \((.*)\)$',lambda m:'Facial nerve ('+(m[1] if 'VII' in m[1] else m[1]+' branches' if 'branches' not in m[1] else m[1])+')',n); n=n.replace('Facial nerve (VII)','Facial nerve (CN VII)'); n=re.sub(r'^V3 \((.*)\)$',lambda m:'Mandibular nerve ('+(m[1]+' branch' if 'nerve' not in m[1] else m[1])+')',n)
    n=re.sub(r'^(Oculomotor|Trochlear|Abducens|Hypoglossal|Accessory) \((\w+)\)',r'\1 nerve (CN \2)',n); return 'Facial nerve' if n=='Facial' else n
cap=lambda s:s[0].upper()+s[1:]
used=set(); PLAN=[]
for s,l in G.items():
    ms=[m for m in l.split('|') if m in M]
    for j,m in enumerate(ms):
        PLAN.append((s,m,ms,j))
GEN=set('nerve nerves branch branches from with ramus rami anterior posterior deep superficial lateral medial superior inferior upper lower division trunk spinal lumbar cervical thoracic part both supply cranial through also sometimes first second motor fibres root roots mainly often laryngeal middle small half head usually proprioception sensation'.split())
ALIAS=[('plantar','tibial'),('posterior interosseous','radial'),('anterior interosseous','median'),('laryngeal','vagus'),('pharyngeal','vagus'),('anal','pudendal')]
def nt(a):   # names of the large nerves behind an answer, so that a branch and its parent nerve never stand together
    a=a.lower().replace('cn x)','vagus)')
    for x,y in ALIAS:
        if re.search(r'\b'+x,a): a+=' '+y
    if 'sciatic' in a: a+=' tibial'+' fibular'*('tibial part' not in a)
    return {w for w in re.findall(r'[a-z]{4,}',a) if w not in GEN and w!='interosseous'}
SEG=re.compile(r'\brami\b|\bramus\b|intercostal|subcostal|suboccipital|^C\d|^S\d|^T\d',re.I)
def clash(v,val):   # a wrong nerve must not be partly right: shared nerve, or two answers that are only numbers of roots
    return bool(nt(v)&nt(val)) or re.match(r'^[CTLS]\d',v) is not None or bool(SEG.search(v) and SEG.search(val)) or ('S4' in v and 'S4' in val)
R.shuffle(PLAN); mus=0; NM=465-hand-150
cnt={}
for s,m,ms,j in PLAN:
    if mus>=NM: break
    if m in('orbicularis oris','external anal sphincter'): continue
    f=[2,1,0][cnt.get(s,0)%3]; val=M[m][f]
    if (m,f) in used or not short(val): f=2; val=M[m][2]
    if (m,f) in used or not short(val,120) or (f==2 and (m.lower() in val.lower() or re.match(r'^[CTLS]\d',val))): continue
    pool=[x for x in M if x!=m and x in sum((q.split('|') for q in ([G[s]] if len(ms)>8 else [G[s],G['back'],G['thorax'],G['abdomen']])),[])]; R.shuffle(pool); o=[]; seen={nb(val) if f==2 else val.lower()}
    for x in pool:
        v=M[x][f]; k=nb(v) if f==2 else v.lower()
        if f==2 and clash(v,val): continue
        if not short(v,110) or any(k in z or z in k for z in seen): continue
        GW=set('surface border upper lower outer inner front lateral medial anterior posterior superior inferior process bodies cartilage cartilages spine tuberosity'.split())
        if f!=2 and ((set(re.findall(r'[a-z]{5,}',k))&set(re.findall(r'[a-z]{5,}',val.lower())))-GW or len(set(re.findall(r'[a-z]{5,}',k))&set(re.findall(r'[a-z]{5,}',val.lower())))>=2): continue
        seen.add(k); o.append((x,v))
        if len(o)==3: break
    if len(o)<3: continue
    T=nice if f==2 else (lambda q:q)
    nm='the '+m if not m.startswith(('scalenus',)) else m
    stem=[f'From where does {nm} arise?',f'Where is {nm} inserted?',f'Which nerve supplies {nm}?'][f]
    why=['This is the origin of {}.','This is the insertion of {}.','It supplies {}.'][f]
    act=M[m][3]; ex=f"{cap(m)}: {['origin','insertion','nerve'][f]} - {T(val)}. Action: {act[0].lower()+act[1:]}."
    add(s,'recall',stem,[(T(val),f'Action of {m}: {act[0].lower()+act[1:]}.')]+[(T(v),why.format(x)) for x,v in o],ex,links=[cap(m)]); used.add((m,f)); cnt[s]=cnt.get(s,0)+1; mus+=1
print('muscle',mus,'of',NM)
exec(open(Q+'pics.py').read()) if os.path.exists(Q+'pics.py') else None
tot={}
for s,b in BASE.items():
    qs=b['questions'][:]; OLD2=('DG06','RS09'); n=max(int(re.sub(r'\D','',q['id'])) for q in qs); qs=[q for q in qs if q['id'] not in OLD2]
    for q in NEW[s]: n+=1; qs.append({'id':f"{PRE[s]}{n:02d}",**q})
    b['questions']=qs; tot[s]=len(qs)
    json.dump(b,open(W+f'data-qbank/{s}.json','w'),ensure_ascii=False,separators=(',',':'))
IX['sets']=[{**x,'n':tot[x['id']]} for x in IX['sets']]; json.dump(IX,open(W+'data-qbank/index.json','w'),separators=(',',':')); 
from collections import Counter
print(tot,sum(tot.values()),Counter(q['type'] for v in NEW.values() for q in v))
# cases
C=git('data-qbank/cases.json'); L=C['cases']; k=len(L); cur=None; new=[]
for f in('c1.txt','c2.txt'):
    for l in open(Q+f):
        p=l.strip().split('|')
        if p[0][0]=='@': k+=1; cur=dict(id=f'C{k:02d}',region=p[0][1:],title=p[1],scenario=p[2],questions=[],key=p[3]); new.append(cur)
        else:
            o=p[1:5]; a=o[0]; o=o[:]; R.shuffle(o); cur['questions'].append(dict(stem=p[0],options=o,answer=o.index(a),explanation=p[5],links=[],id=cur['id']+'abcdef'[len(cur['questions'])]))
order=[]; 
for c in L:
    if c['region'] not in order: order.append(c['region'])
C['cases']=sorted(L+new,key=lambda c:order.index(c['region'])); json.dump(C,open(W+'data-qbank/cases.json','w'),ensure_ascii=False,separators=(',',':')); print('cases',len(C['cases']),sum(len(c['questions']) for c in C['cases']))
