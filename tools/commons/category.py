import requests,time,json,re,sys
S=requests.Session(); S.headers['User-Agent']='AnatomyAtlasBuilder/1.0 (https://hesham977.github.io/Anatomy-Atlas/; educational atlas)'
def api(**k):
    for _ in range(8):
        r=S.post('https://commons.wikimedia.org/w/api.php',data=dict(format='json',**k),timeout=90)
        if r.status_code==429: w=int(r.headers.get('retry-after',30))+2; print('  wait',w,flush=True); time.sleep(w); continue
        time.sleep(6); return r.json()
    return {}
I=json.load(open('info.json')); C=sys.argv[1:] or [c.strip() for c in open('cl.txt') if c.strip()]
seen=set(); 
def cat(c,d):
    if c in seen: return
    seen.add(c); k={}; n=0
    for _ in range(4):
        j=api(action='query',generator='categorymembers',gcmtitle='Category:'+c,gcmtype='file|subcat',gcmlimit=100,prop='imageinfo',iiprop='extmetadata|size|user',iiextmetadatafilter='LicenseShortName|LicenseUrl|Artist|ImageDescription|DateTimeOriginal|Categories',**k)
        for p in j.get('query',{}).get('pages',{}).values():
            if p['ns']==14: SUB.append((p['title'][9:],c)); continue
            if 'imageinfo' not in p: continue
            z=p['imageinfo'][0]; m=z['extmetadata']; g=lambda q:re.sub('<[^>]+>','',str(m.get(q,{}).get('value',''))).strip(); n+=1
            I.setdefault(p['title'],dict(w=z['width'],h=z['height'],user=z['user'],lic=g('LicenseShortName'),lu=g('LicenseUrl'),art=g('Artist')[:120],d=g('ImageDescription')[:400],date=g('DateTimeOriginal')[:30],c=g('Categories').split('|'),q=c))
        if 'continue' not in j: break
        k=j['continue']
    print(c,n,len(I),flush=True); json.dump(I,open('info.json','w'),ensure_ascii=False)
SUB=[]
for c in C: cat(c,0)
json.dump(SUB,open('sub.json','w'),ensure_ascii=False); print('SUB',SUB)
