# picture questions (type image) and OSPE stations
GA=json.load(open(W+'data-gal/index.json')); KY=json.load(open(W+'data-gal/keys.json')); GA=[g for g in GA if not g.get('w') and g['b'] not in('45-1','47-2')]
BADL=re.compile(r'latex|location|position|origin|insertion|fibers|\(|\d|cut|edge|margin of diss|reflect|region|area|probe|pin|portion|line of|surface|and|structures|skin|fat|hair|section|opened|removed|tissue|fascia|unlabel|not |space|layer|remains|branches|stump|\?|;|,|/|remnant|left|right|upper|lower|hand|foot|shoulder$|thigh$|leg$|neck$|eye$|ear$|nose$|lip$',re.I)
RS={'Head':'head','Neck':'neck','Thorax':'thorax','Abdomen':'abdomen','Pelvis':'pelvis','Back':'back','Upper Limb':'upper_limb','Lower Limb':'lower_limb','Brain':'neuro','Upper Extremity':'upper_limb','Lower Extremity':'lower_limb','Central Nervous System':'neuro'}
print('regions',Counter(r for g in GA for r in g['r']) if 'Counter' in globals() else '')
def pos(b,n):
    k=KY.get(b); 
    if not k: return None
    for i in range(2,len(k),5):
        if k[i]==n: return [round(k[i+1]/k[0],4),round(k[i+2]/k[1],4)]
wd=lambda s:set(re.findall(r'[a-z]{4,}',s.lower()))-{'muscle','artery','vein','nerve','ligament','bone','process','with','from','part'}
kind=lambda s:next((k for k in('muscle','artery','vein','nerve','ligament','bone','process','duct','gland','sinus','gyrus','sulcus','nucleus') if k in s.lower()),'')
bare=lambda s:re.sub(r'\s+muscle$','',s.lower())
PH=[]
for g in GA:
    reg=next((RS[r] for r in g['r'] if r in RS),None)
    if not reg: continue
    if reg=='head' and 'brain' in g['s'] and not {'bone','muscle','vessel'}&set(g['s']): reg='neuro'
    L=[(i+1,l.strip()) for i,l in enumerate(g['l'])]; ok=[(n,l) for n,l in L if 5<=len(l)<=38 and not BADL.search(l) and pos(g['b'],n) and sum(1 for _,x in L if x==l)==1]
    if len(ok)<6: continue
    PH.append((reg,g,ok))
print('photos usable',len(PH),Counter(p[0] for p in PH)); R.shuffle(PH)
usedL={}; usedB=set()
def photoq(reg,g,ok):
    c=[(n,l) for n,l in ok if usedL.get(l.lower(),0)<1]; R.shuffle(c); c.sort(key=lambda x:bare(x[1]) not in M)
    for n,l in c:
        d=[(m,x) for m,x in ok if m!=n and not wd(x)&wd(l) and x.lower() not in l.lower() and l.lower() not in x.lower()]; R.shuffle(d); d.sort(key=lambda x:kind(x[1])!=kind(l)); o=[]
        for m,x in d:
            if all(not wd(x)&wd(y) for _,y in o): o.append((m,x))
            if len(o)==3: break
        if len(o)<3: continue
        usedL[l.lower()]=1; u=(g['u'] or g['t']).rstrip('.'); mm=M.get(bare(l)); ex=f"Number {n} marks: {l}. View: {u}."
        if mm: ex+=f" Nerve: {nice(mm[2])}. Action: {mm[3][0].lower()+mm[3][1:]}."
        return dict(n=n,l=l,img={'b':g['b'],'n':n,'p':pos(g['b'],n)},opts=[(cap(l),'')]+[(cap(x),f'This is number {m} in the same picture.') for m,x in o],ex=ex,m=mm,reg=reg,links=[cap(bare(l))] if mm else [])
qp=dict(upper_limb=10,lower_limb=10,thorax=6,abdomen=8,pelvis=6,back=4,head=10,neck=8,neuro=10,digestive=0); OS=[]; pq=0
for reg,g,ok in PH:
    if g['b'] in usedB: continue
    need=qp.get(reg,0)>0
    if not need and sum(1 for o in OS if o['reg']==reg)>=14: continue
    z=photoq(reg,g,ok)
    if not z: continue
    usedB.add(g['b'])
    if need:
        qp[reg]-=1; pq+=1; add(reg,'image',f"Which structure is marked by number {z['n']}?",[(z['opts'][0][0],z['ex'])]+z['opts'][1:],z['ex'],img=z['img'],links=z['links'])
    else: OS.append(z)
print('photo questions',pq,'left',qp,'ospe photos',len(OS),Counter(o['reg'] for o in OS))
# pictures of the regional models
MR=json.load(open(Q+'renders.json')); SP={}
MSET=dict(shoulder='upper_limb',elbow='joints',wrist='upper_limb',hip='joints',knee='joints',ankle='joints',tmj='head',brplex='upper_limb',lsplex='lower_limb',heart='cardio',larynx='neck',brtree='resp',livseg='digestive',pancr='digestive',willis='neuro',basal='neuro',orbit='head',testis='urogenital',femorg='pelvis',pharynx='neck',cnbase='neuro')
MO=[]
for m in MR: MO+= [(m['id'],k) for k in m['ok']]
SPEC={m['id']:m for m in MR}; R.shuffle(MO); need=150-pq; seen=Counter()
def modelq(i,k):
    P=SPEC[i]['parts']; l,tx=P[k]; d=[x for x in SPEC[i]['ok'] if x!=k and not wd(P[x][0])&wd(l)] ; R.shuffle(d); d.sort(key=lambda x:kind(P[x][0])!=kind(l)); d=d[:3]
    if len(d)<3: return None
    return dict(l=l,img={'m':i,'k':k},opts=[(l,'')]+[(P[x][0],'Not the marked structure. '+P[x][1]) for x in d],ex=f"{l}. {tx}",tx=tx,oth=[(P[x][1],P[x][0]) for x in d],reg=MSET[i],mid=i,title=SPEC[i]['title'])
mq=0
MO.sort(key=lambda x:0); byid={}
for i,k in MO: byid.setdefault(i,[]).append(k)
while mq<need:
    p=0
    for i in byid:
        if mq>=need or not byid[i]: continue
        z=modelq(i,byid[i].pop())
        if not z: continue
        add(z['reg'],'image','Which structure is coloured orange in this picture?',[(z['l'],z['ex'])]+z['opts'][1:],z['ex'],img=z['img'],model=i); mq+=1; p=1
    if not p: break
print('model questions',mq,'left for ospe',sum(map(len,byid.values())))
# OSPE: each station has two questions
ST=[]
def lc(a): return a[0].lower()+a[1:] if len(a)>1 and a[1].islower() else a
def wo(n,e): return 'Correct. '+(e[len(n):].lstrip('.: ') or '') if e.lower().startswith(n.lower()) else e
def pack(o):
    r=o[0]; o=o[:]; R.shuffle(o); return dict(options=[a for a,_ in o],answer=o.index(r),why=[b for _,b in o])
for i in byid:
    for k in byid[i]:
        z=modelq(i,k)
        if not z: continue
        ST.append(dict(img=z['img'],reg=z['reg'],model=i,name=z['l'],q=[dict(stem='Name the structure that is coloured orange.',**pack([(z['l'],wo(z['l'],z['ex']))]+z['opts'][1:])),dict(stem='Which statement about this structure is correct?',**pack([(z['tx'],'Correct.')]+[(a,'This describes another structure: '+lc(b)+'.') for a,b in z['oth']]))],note=z['ex']))
near={s:set(l.split('|')) for s,l in G.items()}
for z in OS:
    q=[dict(stem=f"Name the structure marked by number {z['n']}.",**pack([(z['opts'][0][0],z['ex'])]+z['opts'][1:]))]
    if z['m']:
        o=[]; se={nb(z['m'][2])}
        for x in sorted(R.sample(list(M),len(M)),key=lambda x:x not in near.get(z['reg'],())):
            v=M[x][2]
            if clash(v,z['m'][2]): continue
            if nb(v) in se or not short(v,70) or any(nb(v) in s_ or s_ in nb(v) for s_ in se): continue
            se.add(nb(v)); o.append((nice(v),f'It supplies {x}.'))
            if len(o)==3: break
        q.append(dict(stem='Which nerve supplies this muscle?',**pack([(nice(z['m'][2]),'Correct. Action: '+z['m'][3][0].lower()+z['m'][3][1:]+'.')]+o)))
    ST.append(dict(img=z['img'],reg=z['reg'],name=z['opts'][0][0],q=q,note=z['ex']))
exec(open(Q+'radq.py').read())
json.dump({'stations':[{'id':f'S{i+1:03d}',**s} for i,s in enumerate(ST)]},open(W+'data-qbank/ospe.json','w'),ensure_ascii=False,separators=(',',':')); print('stations',len(ST),Counter(s['reg'] for s in ST))
