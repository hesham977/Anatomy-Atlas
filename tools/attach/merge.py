from base import *; import pickle
out=pickle.load(open('zout.pkl','rb')); A={x['id'][3:]:x for x in X if x['s']=='attach_z'}
key=lambda n: re.sub(r'\W+','_',re.sub(r'\.([oe])(\d*)\.?([lr]?)$',lambda x:f'_{x[1]}{x[2]}_{x[3].upper()}',n)).strip('_')
rol={}; nm={}
for k,x in A.items():
    b=re.match(r'(.*)_([oe])\d*_[LR]$',k); 
    if not b: continue
    n=re.sub(r' \((left|right)\)$','',x['n']); a=n.split(': '); rol[b[1],b[2]]=a[1] if len(a)>1 else 'origin'; nm[b[1],b[2]]=a[0]; nm.setdefault(b[1],a[0])
R=[]; used=set()
for n,(q,f,b,d) in out.items():
    if not n.endswith('r') or re.search('ligament|Trochanteric|tubercle|trochanter',n): continue
    k=key(n); m=re.match(r'(.*)_([oe])\d*_R$',k)
    if not m: print('?',n); continue
    base,l=m[1],m[2]; other='e' if l=='o' else 'o'; r=rol.get((base,l)) or ({'origin':'insertion','insertion':'origin'}[rol[base,other]] if (base,other) in rol else {'o':'origin','e':'insertion'}[l]); name=nm.get((base,l)) or nm.get(base) or re.sub(r' muscles?$','',re.sub(r'\.\w+$','',n)).strip('()')
    if k in A: v,g=raw(A[k]); used.add(k); src='A'
    else: v,g=q,f; src='Z'
    R.append(dict(n=name,r=r,v=v,f=g,src=src,z=n,b=b))
for k,x in A.items():
    if k.endswith('_R') and k not in used: v,g=raw(x); a=re.sub(r' \((left|right)\)$','',x['n']).split(': '); R.append(dict(n=a[0],r=a[1] if len(a)>1 else 'origin',v=v,f=g,src='A',z=k,b=''))
pickle.dump(R,open('patch.pkl','wb')); print(len(R)); import collections; g=collections.OrderedDict()
for x in sorted(R,key=lambda x:(x['n'],x['r'])): g.setdefault(x['n'],[]).append(x['r'][0]+x['src'])
print(' | '.join(f'{k} {",".join(v)}' for k,v in g.items()))
