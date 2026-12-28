#!/usr/bin/env python3
"""Broken-link test. Every file the pages ask for must exist; every link to another place in the atlas must open something; web addresses are asked once.
usage: python3 tools/checks/links.py [--web]"""
import re,json,glob,os,sys
bad=[]; n=0
def need(f,why):
    global n; n+=1
    f=f.split('?')[0].split('#')[0]
    if not os.path.exists(f) and not os.path.exists(f+'.0'): bad.append((why,f))      # large files are stored in pieces .0 .1 ...
T={f:open(f,encoding='utf8').read() for f in glob.glob('*.js')+['index.html','style.css','protect.css']}
for f,s in T.items():
    for m in re.findall(r"(?:from|import)\s*\(?\s*'(\./[^']+)'",s): need(m[2:],f)
    if f.endswith('.html'):
        for m in re.findall(r'(?:src|href)="([^"#][^"]*)"',s):
            if not re.match(r'(https?:|data:|mailto:)',m): need(m if m!='./' else 'index.html',f)
    if f.endswith('.css'):
        for m in re.findall(r'url\(["\']?([^)"\']+)',s):
            if not m.startswith(('data:','#')): need(m,f)
G=json.load(open('data-gal/index.json')); B={x['b'] for x in G}
for r in json.load(open('data-les/go.json'))['rows']:                                   # links in the card of a structure (tools/golinks.py)
    if r[1]:
        n+=1
        if r[2] not in B: bad.append(('data-les/go.json','photo '+r[2]))
for x in G:
    need(f"data-gal/img/{x.get('p') or x['b']}.webp",'gallery')
    if not x.get('w'): need(f"data-gal/img/{x.get('q') or x['b']}k.webp",'gallery key')
MODELS=set(re.findall(r'^  (\w+): \{ key:',T['models-b.js']+T['models-c.js']+T['models3d.js'],re.M))
def img(i,w):
    if 'm' in i: need(f"data-qbank/img/{i['m']}-{i['k']}.webp",w)
    elif i['b'] not in B: bad.append((w,'photo '+i['b']))
for x in json.load(open('data-qbank/index.json'))['sets']:
    f=f"data-qbank/{x['id']}.json"; need(f,'question sets'); Q=json.load(open(f))['questions']
    if len(Q)!=x['n']: bad.append((f,'number of questions'))
    for q in Q:
        if q.get('img'): img(q['img'],q['id'])
        if q.get('model') and MODELS and q['model'] not in MODELS and not os.path.exists(f"data-les/model-{q['model']}.bin.gz"): bad.append((q['id'],'model '+q['model']))
for s in json.load(open('data-qbank/ospe.json'))['stations']:
    img(s['img'],s['id'] if 'id' in s else s['name'])
    if s.get('model'): need(f"data-les/model-{s['model']}.bin.gz",'station')
for d in ('data','data-female'):
    M=json.load(open(f'{d}/manifest.json')); names={p['n'] for p in M['parts']}
    for s in {p['s'] for p in M['parts']}: need(f'{d}/{s}.bin.gz',d)
for x in json.load(open('data-les/index.json')):
    need(f"data-les/{x['id']}.json",'lectures')
    for l in json.load(open(f"data-les/{x['id']}.json"))['lectures']:
        for t in l['topics']:
            for p in t.get('px') or []:
                if p.get('f'): need(p['f'],t['t'])
print(n,'files asked for,',len(bad),'broken'); [print('  ',b) for b in bad[:40]]
W=set()
for f in list(T)+['README.md','ATTRIBUTION.md']:
    if os.path.exists(f): W|=set(u.rstrip('.,;') for u in re.findall(r'https?://[^\s"\'`<>)\]|\\]+',open(f,encoding='utf8').read()))
print(len(W),'web addresses in the program and its papers')
if '--web' in sys.argv:
    import urllib.request
    for u in sorted(W):
        if re.search(r'\$|w3\.org|schema\.org|googleapis|gstatic',u): continue
        try: r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0 (link test of the Anatomy Atlas)'}),timeout=25).status
        except Exception as e: r=getattr(e,'code',None) or type(e).__name__+' '+str(e)[:60]
        if r!=200: print('  ',r,u)
sys.exit(bool(bad))
