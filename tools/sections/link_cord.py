# 3D links of the spinal cord, the cauda equina, the discs, the pelvic diaphragm and the left colon in both bodies (run last).  python3 link_cord.py <repository>
import sys,json,re
for b,m in (('m','data'),('f','data-female')):
    f=f'{sys.argv[1]}/data-sec/{b}/index.json'; J=json.load(open(f)); S=[p['n'] for p in json.load(open(f'{sys.argv[1]}/{m}/manifest.json'))['parts']]
    for l in J['labels']:
        if l and l['n']=='Spinal cord': l['p']=[n for n in S if re.search(r'^[CTLS]\d+ segment of|spinal cord segment$|segment of cervical spinal cord|^Coccygeal segment',n)]
        if l and l['n']=='Cauda equina': l['p']=[n for n in S if n.endswith('(cauda equina)')]
        if l and l['n']=='Intervertebral discs': l['p']=[n for n in S if n.startswith('Intervertebral disc ')]
        if l and l['n']=='Pelvic diaphragm': l['p']=[n for n in S if re.search(r'^(Left|Right) (pubococcygeus|iliococcygeus|puborectalis|coccygeus)$',n)]
        if l and l['n'] in('Descending colon','Sigmoid colon') and not l['p']: l['p']=[n for n in S if n=='Descending and sigmoid colon']
        if l and l['n'].endswith('hypothenar muscles'): h=l['n'].split()[0].lower(); l['p']=[n for n in S if n in(f'Abductor digiti minimi of {h} hand',f'Flexor digiti minimi brevis of {h} hand',f'Opponens digiti minimi of {h} hand')]
        if l and l['n'].endswith('interossei and lumbricals of hand'): h=l['n'].split()[0].lower(); l['p']=[n for n in S if re.search(rf'(interossei|interosseous|lumbrical|lumbricals) of {h} hand$',n)]
        if l and l['n'].endswith('first dorsal interosseous of hand'): h=l['n'].split()[0].lower(); l['p']=[n for n in S if n in(f'First dorsal interosseous of {h} hand',f'Dorsal interossei of {h} hand')]
        if l and l['n'] in('Spinal cord','Cauda equina'): print(b,l['n'],len(l['p']),l['r'])
    json.dump(J,open(f,'w'),ensure_ascii=False,separators=(',',':')); print(b,len(J['labels'])-1,[l['n'] for l in J['labels'] if l and not l['p']])
