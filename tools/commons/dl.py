# Wikimedia media rules: standard thumbnail size, one connection, honour Retry-After, stop when refused repeatedly
import json,requests,os,time,hashlib
O=[o for o in json.load(open('cand.json')) if o['n'] or o['s']]; os.makedirs('raw',exist_ok=True)
S=requests.Session(); S.headers['User-Agent']='AnatomyAtlasBuilder/1.0 (https://hesham977.github.io/Anatomy-Atlas/; educational atlas)'
k=bad=0
for o in O:
    f='raw/'+hashlib.md5(o['t'].encode()).hexdigest()[:12]+'.jpg'
    if os.path.exists(f): continue
    u=o['u'].split('?')[0]; p=u.split('/commons/')[1]; n=p.rsplit('/',1)[1]
    r=S.get(f'https://thumb.wikimedia.org/wikipedia/commons/thumb/{p}/960px-{n}',timeout=60)
    if r.status_code==200: open(f,'wb').write(r.content); k+=1; bad=0
    else:
        bad+=1; w=int(r.headers.get('retry-after') or 5); print(r.status_code,w,o['t'],flush=True)
        if bad>8: print('STOP',flush=True); break
        if r.status_code==429: time.sleep(w+1)
    time.sleep(.6)
    if k%100==0: print('ok',k,flush=True)
print('END',k,flush=True)
