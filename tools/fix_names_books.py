"""Name corrections of the 3D models after the review against the reference books (Dec 2026)."""
import json,re
F={'m':'data/manifest.json','f':'data-female/manifest.json'}
M={k:json.load(open(v)) for k,v in F.items()}; P={k:{p['id']:p for p in M[k]['parts']} for k in M}
NM=json.load(open('data/names.json')); log=[]
def sd(p): return 'Left' if p['b'][0]+p['b'][3]>0 else 'Right'
def ren(k,i,n,c=''):
    p=P[k].get(i)
    if not p: assert k=='f',i; return
    if '{S}' in n: n=n.replace('{S}',sd(p))
    n=n.replace('{s}',sd(p).lower())
    if p['n']==n: return
    log.append((k,i,p['n'],n)); p['n']=n; p.pop('a',None)
    if c is not None: p['c']=c
def both(ids,n,c=''):
    for i in ids.split(): ren('m',i,n,c); ren('f','H_'+i,P['m'][i]['n'],c)   # side always read from the male model (female midline is not x=0)
def twin(i):          # same name on the other side: nearest mirrored box
    p=P['m'][i]; b=p['b']; q=[-b[3],b[1],b[2],-b[0],b[4],b[5]]
    r=min((x for x in M['m']['parts'] if x['id']!=i and x['s']==p['s']),key=lambda x:sum(abs(a-c) for a,c in zip(x['b'],q)))
    assert sum(abs(a-c) for a,c in zip(r['b'],q))<.03,(i,r['id'],r['n']); return r['id']
def both2(i,n,c=''): both(i+' '+twin(i),n,c)
R=M['m']['parts']
both('FJ2094 FJ2203','{S} deep femoral artery'); both('FJ2190','Perforating veins','FMA70922')
both('FJ2078 FJ2158','{S} medial circumflex femoral artery')
ren('m','FJ2091','Left lateral circumflex femoral artery','FMA20802'); ren('m','FJ2195','Right lateral circumflex femoral artery','FMA20801')
both('FJ2093 FJ2197','{S} fibular artery'); both('FJ2186 FJ2199','Dorsal metatarsal veins'); both('FJ2095 FJ2204','Perforating arteries of foot')
both('FJ2319 FJ2349','Common palmar digital vein','FMA22923'); both('FJ2322 FJ2352','Intercapitular veins of hand')
both('FJ2320 FJ2323 FJ2350 FJ2353','Palmar digital vein of {s} thumb'); both2('FJ2097','{S} anterior tibial recurrent vein')
both('FJ3522 FJ3523 FJ3524','Left internal iliac vein',next(p['c'] for p in R if p['n']=='Left internal iliac vein')); both('FJ3658','Lumbar vein',next(p['c'] for p in R if p['n']=='Lumbar vein'))
both('FJ1450','External anal sphincter')
both('FJ2823 FJ1858','Hepatovenous segment VII','FMA15745'); ren('m','FJ2409','Hepatovenous segment VI')
both('FJ3211','Intervertebral disc of twelfth thoracic vertebra')
for i in('FJ1543','FJ1543M'): both(i,('Left' if i.endswith('M') else 'Right')+' spinalis cervicis')
both('FJ2539','Right main bronchus',None); both('FJ1825','Right stria terminalis'); both('FJ1843','Tentorium cerebelli (right half)')
both('FJ2939 FJ2940 FJ2941 FJ2942 FJ2943','Left superior segmental vein'); both('FJ3054 FJ3055','Right superior segmental vein',next(p['c'] for p in R if p['n']=='Right superior segmental vein')); both('FJ3056','Right posterior basal segmental vein',next(p['c'] for p in R if p['n']=='Right posterior basal segmental vein'))
for p in R:
    if re.match(r'Left (anterior|medial) basal segmental',p['n']): ren('m',p['id'],re.sub('(anterior|medial) basal','anteromedial basal',p['n']))
    elif p['n']=='Ureteric segment of left renal artery': ren('m',p['id'],'Ureteric branch of left renal artery')
    elif p['n']=='Ureteric segment of right renal artery': ren('m',p['id'],'Ureteric branch of right renal artery')
    elif p['n'].startswith('Oesoph'): ren('m',p['id'],'E'+p['n'][2:],None)
both2('FJ1578','Posterior belly of {s} digastric'); both2('FJ1555','Anterior belly of {s} digastric'); both('FJ1560','Intermediate tendon of left digastric')
both2('FJ2785','Thyro-epiglottic part of {s} thyro-arytenoid'); both('FJ1469 FJ1469M','Deep head of {s} flexor pollicis brevis')
# exact duplicates of another part
DEL={'FJ3530','FJ3615','FJ1846','FJ3082','FJ3094'}
for k in M:
    n=len(M[k]['parts']); M[k]['parts']=[p for p in M[k]['parts'] if p['id'] not in DEL and p['id'][2:] not in DEL]; log.append((k,'removed',n,len(M[k]['parts'])))
ren('m','FJ1883','Left duct of caudate lobe of liver','FMA76903')
# ---- female (HRA)
def fr(rx,n,c=''):
    H=[p for p in M['f']['parts'] if re.fullmatch(rx,p['id'])]; assert H,rx
    for p in H: ren('f',p['id'],n,c)
W=P['f']['VH_F_anterior_wall_of_uterus'],P['f']['VH_F_posterior_wall_of_uterus']
A={'posteroventral_putamen':'paracingulate gyrus','atrium_of_lateral_ventricle':'rostral gyrus','paracingulate_gyrus':'frontomarginal gyrus','rostral_gyrus':'frontal pole','frontomarginal_gyrus':'perirhinal gyrus (rostral part of temporal fusiform gyrus)','frontal_pole':'optic radiation','perirhinal_gyrus_rostral_part_of_FuGt':'atrium of lateral ventricle','optic_radiation':'posteroventral putamen'}
old={p['n']:p.get('c','') for p in M['f']['parts']}
for a,n in A.items():
    H=[p for p in M['f']['parts'] if re.fullmatch('Allen_'+a+'_[LR]',p['id'])]; assert len(H)==2,(a,len(H))
    for p in H: ren('f',p['id'],p['n'].split()[0]+' '+n,old[p['n'].split()[0]+' '+n])
ren('f',W[0]['id'],'Posterior wall of uterus','FMA224878'); ren('f',W[1]['id'],'Anterior wall of uterus','FMA224876')
fr('VH_F_left_anterior_descending_artery','Anterior interventricular (descending) branch of left coronary artery')
fr('VH_F_ventral_pancreatic_duct','Main pancreatic duct'); fr('VH_F_dorsal_pancreatic_duct','Accessory pancreatic duct')
fr('VH_F_abdominal_ostium_of_uterine_tube','Uterine ostia of uterine tubes'); fr('VH_F_meniscus_[LR]','Menisci of {s} knee joint')
fr('VH_F_left_superomedial_segment','Liver segment II (left lateral superior)'); fr('VH_F_left_anterolateral_segment','Liver segment III (left lateral inferior)')
fr('VH_F_left_superomedial_segment1','Liver segment IVa (left medial superior)'); fr('VH_F_left_inferomedial_segment','Liver segment IVb (left medial inferior)')
for a,b in(('anteroinferior','V (right anterior inferior)'),('posteroinferior','VI (right posterior inferior)'),('posterosuperior','VII (right posterior superior)'),('anterosuperior','VIII (right anterior superior)')): fr(f'VH_F_right_{a}_segment','Liver segment '+b)
for p in M['f']['parts']:
    n=p['n']
    if p['id'].startswith('H_'): continue
    if n in('Left dura mater','Right dura mater'): n=f'Dural sheath of {n.split()[0].lower()} optic nerve'
    elif n=='Fundus of urinary bladder (dome)': n='Dome (superior surface) of urinary bladder'
    elif n=='Fundus of urinary bladder (base)': n='Body and base of urinary bladder'
    elif n=='Left posterior descending branch of circumflex branch of left coronary artery': n='Posterior descending branch of circumflex branch of left coronary artery'
    elif n=='Middle hepatic artery branch of left hepatic artery': n='Middle hepatic artery'
    elif n in('Umbilical artery (1)','Umbilical artery (2)'): n=n
    n2=re.sub(r'Bronchopulmonary Segment','bronchopulmonary segment',n).replace(' Basal',' basal').replace('main Bronchus','main bronchus').replace('perichondral','perichondrial').replace('intervertebral disk','intervertebral disc').replace('of the disk','of the disc')
    if n2!=p['n']: ren('f',p['id'],n2,None if n2!=n or n==p['n'] else '')
for k in M:            # system shown in the info panel when the display layer differs
    for p in M[k]['parts']:
        n=p['n']
        if 'papillary muscle' in n and p['s'].startswith('muscular'): p['ds']='cardiac'
        elif n.startswith('Flexor retinaculum of') and 'wrist' in n: p['ds']='connective'
        elif re.search(r'pharyngeal constrictor|(palato|salpingo|stylo)pharyngeus',n) and not p['s'].startswith('muscular'): p['ds']='muscular'
# ---- translations [la, fr, es, pt, side]
T={'deep femoral artery':('Arteria profunda femoris','Artère profonde de la cuisse','Arteria femoral profunda','Artéria femoral profunda'),
'medial circumflex femoral artery':('Arteria circumflexa femoris medialis','Artère circonflexe médiale de la cuisse','Arteria circunfleja femoral medial','Artéria circunflexa femoral medial'),
'fibular artery':('Arteria fibularis','Artère fibulaire','Arteria fibular','Artéria fibular'),
'anterior tibial recurrent vein':('Vena recurrens tibialis anterior','Veine récurrente tibiale antérieure','Vena recurrente tibial anterior','Veia recorrente tibial anterior'),
'spinalis cervicis':('Musculus spinalis cervicis','Muscle épineux du cou','Músculo espinoso del cuello','Músculo espinal do pescoço'),
'Posterior belly of {} digastric':('Venter posterior musculi digastrici','Ventre postérieur du muscle digastrique','Vientre posterior del músculo digástrico','Ventre posterior do músculo digástrico'),
'Anterior belly of {} digastric':('Venter anterior musculi digastrici','Ventre antérieur du muscle digastrique','Vientre anterior del músculo digástrico','Ventre anterior do músculo digástrico'),
'Intermediate tendon of {} digastric':('Tendo intermedius musculi digastrici','Tendon intermédiaire du muscle digastrique','Tendón intermedio del músculo digástrico','Tendão intermédio do músculo digástrico'),
'Thyro-epiglottic part of {} thyro-arytenoid':('Pars thyroepiglottica musculi thyroarytenoidei','Partie thyro-épiglottique du muscle thyro-aryténoïdien','Porción tiroepiglótica del músculo tiroaritenoideo','Parte tireoepiglótica do músculo tireoaritenóideo'),
'Deep head of {} flexor pollicis brevis':('Caput profundum musculi flexoris pollicis brevis','Chef profond du muscle court fléchisseur du pouce','Cabeza profunda del músculo flexor corto del pulgar','Cabeça profunda do músculo flexor curto do polegar')}
for b,t in T.items():
    for S in('Right','Left'): NM[b.format(S.lower()) if '{}' in b else f'{S} {b}']=[*t,S[0].lower()]
NM.update({'Perforating veins':['Venae perforantes','Veines perforantes','Venas perforantes','Veias perfurantes',''],
'Dorsal metatarsal veins':['Venae metatarsales dorsales','Veines métatarsiennes dorsales','Venas metatarsianas dorsales','Veias metatarsais dorsais',''],
'Tentorium cerebelli (right half)':[*NM['Tentorium cerebelli'][:4],''],
'Right stria terminalis':[*NM['Left stria terminalis'][:4],'r'],
'Right main bronchus':[*NM['Left main bronchus'][:4],'r'],
'Main pancreatic duct':['Ductus pancreaticus','Conduit pancréatique','Conducto pancreático','Ducto pancreático',''],
'Accessory pancreatic duct':['Ductus pancreaticus accessorius','Conduit pancréatique accessoire','Conducto pancreático accesorio','Ducto pancreático acessório',''],
'Anterior interventricular (descending) branch of left coronary artery':['Ramus interventricularis anterior','Rameau interventriculaire antérieur','Rama interventricular anterior','Ramo interventricular anterior','']})
for k in list(NM):
    if k.startswith('Oesoph'): NM['E'+k[2:]]=NM[k]
for k,v in F.items():
    if k=='m':
        for sy,o in M[k]['systems'].items():
            if 'count' in o: o['count']-=sum(1 for i in DEL if P['m'][i]['s']==sy)
    json.dump(M[k],open(v,'w'),ensure_ascii=False,separators=(',',':'))
json.dump(NM,open('data/names.json','w'),ensure_ascii=False,separators=(',',':'))
for l in log: print(*l,sep=' | ')
print('renamed',len([l for l in log if l[1]!='removed']))
