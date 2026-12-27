# names from Wikidata (CC0): matched by FMA number, else by the English label
import json,re
RP='/home/claude/w/Anatomy-Atlas/'; W=json.load(open('/home/claude/wq/wd.json')); LG='de tr it fr es pt ar zh ja ko hi vi'.split()
A={}
for m in('data','data-female'):
    for p in json.load(open(RP+m+'/manifest.json'))['parts']:
        c=str(p.get('c')); A.setdefault(p['n'],None); 
        if c.startswith('FMA'): A[p['n']]=c[3:]
norm=lambda s: re.sub(r'[^a-z0-9 ]','',re.sub(r'\b(muscle|bone|of the|the|of)\b','',s.lower().replace('-',' '))).split()
key=lambda s:' '.join(sorted(norm(s)))
F={};E={}
for q,d in W.items():
    if 'fma' in d: F.setdefault(str(d['fma']),d)
    if 'en' in d and any(g in d for g in LG): 
        k=key(d['en']); 
        if k not in E or len(E[k])<len(d): E[k]=d
SIDE=re.compile(r'\b(right|left)\b ?',re.I)
def find(n):
    s=SIDE.search(n); b=re.sub(r'\s+',' ',SIDE.sub('',n,count=1)).strip() if s else n
    for g in (b,): 
        d=E.get(key(g))
        if d: return d,(s[1].lower() if s else None)
    f=F.get(A.get(n) or '')
    if f and 'en' in f and any(g in f for g in LG):
        fs=SIDE.search(f['en']); return f,(None if fs else (s[1].lower() if s else None))
    return None,None
if __name__=='__main__':
    import collections; C=collections.Counter(); miss=set(); ex=[]
    for n in A:
        d,s=find(n)
        if d:
            C['any']+=1
            for g in LG: C[g]+= g in d
            if len(ex)<40 and hash(n)%30==0: ex.append((n,d.get('en'),s,d.get('de'),d.get('ar'),d.get('zh'),d.get('tr')))
        else: miss.add(re.sub(r'\s+',' ',SIDE.sub('',n)).strip().lower())
    print(len(A),C,len(miss)); [print(e) for e in ex]
