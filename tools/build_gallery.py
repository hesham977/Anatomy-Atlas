import numpy as np,re,html,glob,json,os,collections
from PIL import Image
O='/home/claude/Anatomy-Atlas/data-gal/'; os.makedirs(O+'img',exist_ok=True)
tag=collections.defaultdict(set)
for f in glob.glob('tag/*.html'):
    s=open(f,errors='ignore').read(); m=re.match(r'tag/bassettsView_html_r_(.*?)(?:_page_\d+|_t_\w+.*)?\.html',f)
    u=re.search(r'r=([\w+]+?)--([\w+]+)',html.unescape(re.search(r'login\.html\?url=([^"]*)',s)[1].replace('%3D','=').replace('%2B','+')) )
    r,q=u[1].replace('+',' '),u[2].replace('+',' ')
    for b in re.findall(r'bassettView\.html\?bn=([\w-]+)',s): tag[b].add((r,q))
SY=[('muscle','Muscles And'),('bone','Bones|Vertebral Column|Cervical Vertebrae|Rib Cage'),('vessel','Vasculature|Heart|Pericard'),('nerve','Peripheral Nerv|Neuraln|Central Nerv'),('brain','Brain|Cerebell|encephalon|Lobe|Medulla|Midbrain|Pons|Ventric|Mening')]
from terms import T as TERMS, TYPO
def ty(s): return re.sub(r'[A-Za-z]+',lambda w:(lambda r:(r.capitalize() if w[0][0].isupper() and r[0].islower() else r) if r else w[0])(TYPO.get(w[0].lower())),s)
TOPIC=[('muscle',r'\bmuscles?\b|\bm\.|tendon|aponeurosis',r'muscle'),
 ('bone',r'\bbone\b|vertebra|\brib\b|process\b|foramen|tubercle|tuberosity|condyle|\bfossa\b|sacrum|sternum|clavicle|scapula|humerus|radius\b|\bulna\b|femur|tibia\b|fibula\b|patella|calcaneus|talus|mandible|maxilla\b|suture|phalanx|metacarpal bone|metatarsal bone',r'\bbones?\b|skull|vertebra|skeleton|osteology|ossicle|\bjoint'),
 ('vessel',r'arter(y|ies)|\bveins?\b|\ba\.|\bv\.|aorta|vena cava|venous sinus|\bsinus\b.*(sagittal|transverse|sigmoid|cavernous|straight)|(sagittal|transverse|sigmoid|cavernous|straight) sinus',r'arter|\bvein|vessel|vascul|\bheart\b'),
 ('nerve',r'\bnerves?\b|\bn\.|ganglion|plexus|\bramus\b|\brami\b|sympathetic trunk',r'\bnerve|plexus'),
 ('brain',r'gyrus|sulcus|cerebell|\bpons\b|medulla oblongata|thalam|ventricle|hemisphere|corpus callosum|collicul|peduncle|fornix|hippocamp|caudate|putamen|pallidus|capsule\b.*(internal|external)|(internal|external) capsule|\blobe\b|vermis|pyramid|oliv|chiasm|pineal|insula|operculum|cuneus|uncus',r'brain|cerebr|cerebell|\bpons|medulla|mesenceph|dienceph|telenceph|brain ?stem|ventricle')]
def cl(x): return ty(x.replace('u]na','ulna') if False else html.unescape(re.sub(r'\s+',' ',re.sub('<[^>]+>','',x))).strip().replace('u]na','ulna'))
def crop(i):                       # drop the scan line and the empty black border, keep a small margin
    i=i.crop((0,0,i.width,i.height-2)); a=np.asarray(i).max(2)>38; r=np.flatnonzero(a.mean(1)>.02); c=np.flatnonzero(a.mean(0)>.02)
    if len(r)<120 or len(c)<120: return i
    p=8; return i.crop((max(0,c[0]-p),max(0,r[0]-p),min(i.width,c[-1]+p),min(i.height,r[-1]+p)))
I=[]; key=lambda b:[(0,int(x),'') if x.isdigit() else (1,0,x) for x in re.findall(r'\d+|[A-Z]',b)]
for f in glob.glob('raw/*.html'):
    b=os.path.basename(f)[:-5]; L,D=f'raw/{b}.L.jpg',f'raw/{b}.D.jpg'
    if not(os.path.exists(L) and os.path.exists(D)): continue
    s=open(f,errors='ignore').read(); s=s[s.index('id="legend"'):]
    g=lambda c:(re.search(rf'class="{c}">(.*?)</div>',s,re.S) or ['',''])[1]
    ol=re.search(r'<ol>(.*?)</ol>',s,re.S); la=[re.sub(r'\s*((?:Upper|Lower|Middle|Left|Right|Uppermost|Lowermost) pointers?:)',r' • \1',cl(x)).strip(' •') for x in re.findall(r'<li>(.*?)</li>',ol[1],re.S)] if ol else []
    try:
        i=Image.open(L).convert('RGB'); d=Image.open(D).convert('L')
    except Exception as e: print('bad',b,e); continue
    if not os.path.exists(O+f'img/{b}.webp'): crop(i).save(O+f'img/{b}.webp',quality=86,method=6)
    if not os.path.exists(O+f'img/{b}k.webp'):
        m=d.point(lambda v:255 if v<200 else 0).getbbox() or (0,0,*d.size); p=8; d.crop((max(0,m[0]-p),max(0,m[1]-p),min(d.width,m[2]+p),min(d.height,m[3]+p))).save(O+f'img/{b}k.webp',quality=70,method=6)
    px=re.search(r'L254573/medium/(\w\w)\.',open(f,errors='ignore').read()); FB={'HD':'Head','UD':'Upper Extremity','LD':'Lower Extremity','TD':'Thorax','AD':'Abdomen','BD':'Back'}
    T=tag.get(b,set()) or ({(FB[px[1]],'')} if px and px[1] in FB else set()); R=sorted({r for r,q in T}); Q=[k for k,rx in SY if any(re.search(rx,q) for r,q in T)]
    lat=bool(la) and 'restored' in la[-1].lower() and 'latin' in la[-1].lower()
    if lat: la=la[:-1]
    fx=lambda x:x.replace('froma ','from a ')
    tt=fx(cl(g('legend-title'))); allt=' | '.join([tt,fx(cl(g('legend-sub-title'))),cl(g('legend-description'))]+la)
    notes=[]
    for tm in TERMS:
        rx,new=tm[0],tm[1]
        if len(tm)>2 and not any(tm[2] in r for r in R): continue
        mm=re.search(rx,allt,re.I)
        if mm: notes.append([mm[0],new])
    # topics from the photo's own title and labels (Stanford's index is used only when the text gives nothing)
    Q2=[]
    for k,rx,rt in TOPIC:
        n=sum(1 for x in la if re.search(rx,x,re.I))
        if n>=3 or (n>=2 and n>=0.2*max(1,len(la))) or re.search(rt,tt,re.I): Q2.append(k)
    if Q2 or la: Q=Q2
    if 'Head' not in R and 'brain' in Q: Q=[k for k in Q if k!='brain']
    I.append(dict(b=b,r=R,s=Q,n=notes,k=1 if lat else 0,g=sorted({q for r,q in T}),t=fx(cl(g('legend-title'))),u=fx(cl(g('legend-sub-title'))),d=cl(g('legend-description')),l=la))
I.sort(key=lambda x:key(x['b'])); json.dump(I,open(O+'index.json','w'),ensure_ascii=False,separators=(',',':'))
print(collections.Counter(s for x in I for s in x['s']),sum(1 for x in I if x['n']),'with notes',sum(1 for x in I if not x['s']),'no topic');print(len(I),'untagged',sum(not x['r'] for x in I),'nolabels',sum(not x['l'] for x in I),'labels',sum(len(x['l']) for x in I),collections.Counter(r for x in I for r in x['r']))
