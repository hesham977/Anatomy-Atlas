# Writes radwords.js: which structure is shown in which scene of the Radiology Atlas. usage: radwords.py <folder of that atlas>
import json,glob,sys,re,os
R=sys.argv[1]; S=json.load(open(R+'/data/scenes.json')); O={}
def labels(s):
    for f in glob.glob(f'{R}/data-rad/**/*.json',recursive=True):
        if os.path.basename(f)==s+'.json' or os.path.basename(os.path.dirname(f))==s:
            d=json.load(open(f)); L=d.get('labels') or d.get('structs') or d.get('parts')
            if L: return {str(x.get('id',i)):x['n'] for i,x in enumerate(L)} if isinstance(L,list) else {k:(v['n'] if isinstance(v,dict) else v) for k,v in L.items()}
    return {}
C={}
for i,q in enumerate(S):
    for j,v in enumerate(q['st']):
        L=C.setdefault(v['s'],labels(v['s'])); N=[L[k] for k in v['h'] if k in L]+[p[0] for p in v.get('q') or []]
        for n in N:
            n=re.sub(r'^(Left|Right) | \((left|right)\)$','',n,flags=re.I); O.setdefault(n[0].upper()+n[1:],[]); a=f'{i+1}.{j+1}'
            if not any(x.split('.')[0]==str(i+1) for x in O[n[0].upper()+n[1:]]): O[n[0].upper()+n[1:]].append(a)
print(len(O),sum(map(len,O.values())),{k:len(v) for k,v in C.items()})
o='\n'.join(f"{n}|{','.join(a)}" for n,a in sorted(O.items()))
open('radwords.js','w').write("// 3D Anatomy Atlas - (c) Prof. Hesham N. Mustafa - program code: AGPL-3.0\n/* Structure | scenes of the Radiology Atlas (scene.picture) that show it. Written by tools/radwords.py */\nexport const SCENES = "+json.dumps([q['t'] for q in S],ensure_ascii=False)+";\nexport const RADW = `\n"+o+"\n`.trim().split('\\n').map((l) => { const [n, a] = l.split('|'); return { n, a: a.split(',') }; });\n")
