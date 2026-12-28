# CT and MRI: picture questions for the set "radiology" and OSPE stations for the systems that had few (rq/render.py draws the pictures)
RJ=json.load(open('/home/claude/rq/rad.json')); SCN=json.load(open('/home/claude/r/vra/data/scenes.json')); RR=random.Random(110)
LOBE={'Superior':'Upper','Inferior':'Lower','Middle':'Middle'}
def sn(a):
    if re.search(r'^(Left|Right) (atrium|ventricle|main bronchus|superior lobar|inferior lobar)',a): return a
    if re.search(r'lobe of (the )?(left|right) lung',a): z=re.match(r'(\w+) lobe of (?:the )?(\w+) lung',a); return f'{LOBE.get(z[1],z[1])} lobe of the {z[2]} lung'
    a=re.sub(r'^(Left|Right) ','',a); a=re.sub(r' \((adrenal|intrinsic|left atrial|jejunum|right|left).*','',a) if 'segment' not in a.lower() else 'Liver segment'
    a={'suprarenal':'Suprarenal gland','deep':'Deep back muscles','auricle':'Left auricle','Hepatic portal vein and splenic vein':'Hepatic portal vein','Hepatic portal vein and its branches':'Hepatic portal vein','Trachea and main bronchi':'Trachea','Esophagus':'Oesophagus','Spinal cord':'Spinal cord'}.get(a,a); return a[0].upper()+a[1:]
FACT={sn(x['name']):x['fact'] for x in RJ}; PL=dict(ax='an axial',cor='a coronal',sag='a sagittal'); RSN=0; RSQ=0
SKIP=re.compile(r'Heart and|Myocardium|lobar bronch|Cyst|Skull|cortex$|white matter|costal|\brib\b|Deep back|Liver segment|vertebra|Brain$|Vertebrae|Cauda|Spinal cord$|Small intestine|ventral dien|Articular',re.I)
SAME=[{'Aorta','Heart'},{'Pancreas','Splenic vein'},{'Trachea','Left main bronchus','Bronchus intermedius'},{'Iliopsoas','Psoas major'},{'Hepatic portal vein','Splenic vein'},{'Lateral ventricle','Inferior horn of lateral ventricle'}]
for x in RJ:
    me=sn(x['name']); o=[]
    for v in x['vis']:
        s=sn(v)
        if s==me or s in o or SKIP.search(v) or any({s,me}<=z for z in SAME) or me.lower() in s.lower() or s.lower() in me.lower(): continue
        o.append(s)
    kn=[s for s in o if s in FACT and FACT[s]!=x['fact']]; ot=[s for s in o if s not in FACT]
    mod='MRI' if x['m'].startswith('mr') else 'CT'; img={'m':x['m'],'k':x['k']}; nm=x['name']; side=x['side']
    pool=kn[:6]; RR.shuffle(pool); d=pool[:3]
    # when the slice shows too few named parts: a part of the same region from another picture
    if len(d)<3: d+=ot[:3-len(d)]
    if len(d)<3: more=[sn(y['name']) for y in RJ if y['reg']==x['reg'] and sn(y['name']) not in d+[me] and not any({sn(y['name']),me}<=z for z in SAME)]; RR.shuffle(more); d+=list(dict.fromkeys(more))[:3-len(d)]
    assert len(d)==3,(nm,d)
    sc=next((f'{i+1}.{j+1}' for i,q in enumerate(SCN) for j,v in enumerate(q['st']) if v['s']==x['m']),None)
    view=f"This is {PL[x['p']]} {mod} image"
    why=lambda s:'Not the outlined structure.'+(' '+FACT[s] if s in FACT else '')
    ex=f"{nm}. {x['fact']}"
    if x['reg'] in('cardio','resp','digestive','urogenital'):
        fd=[s for s in dict.fromkeys(d+[sn(y['name']) for y in RJ if y['reg']==x['reg']]) if s in FACT and s!=me and not any({s,me}<=z for z in SAME)][:3]
        if len(fd)<3: continue
        ST.append(dict(img=img,reg=x['reg'],rad=sc,name=f'{nm} ({mod})',q=[dict(stem=f'{view}. Name the outlined structure.',**pack([(nm,'Correct. '+x['fact'])]+[(s,why(s)) for s in d])),dict(stem='Which statement about this structure is correct?',**pack([(x['fact'],'Correct.')]+[(FACT[s],'This describes another structure: '+lc(s)+'.') for s in fd]))],note=ex)); RSN+=1
    else:
        add('radiology','image',f'{view}. Which structure is outlined in orange?',[(nm,ex)]+[(s,why(s)) for s in d],ex,img=img,rad=sc); RSQ+=1
print('CT/MRI questions',RSQ,'stations',RSN)
