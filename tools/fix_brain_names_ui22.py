# ui22: brain region names brought to the wording used in the reference books (Gray's 42e, Snell, Blumenfeld). Safe to rerun.
import json,re
R=[(r'^(Left|Right) pontine nuclear group$',r'\1 basilar pons (basilar part of pons)'),(r'^(Left|Right) basilar part of pons$',r'\1 basilar pons (basilar part of pons)'),(r'^(Left|Right) cerebellar deep nuclei$',r'\1 deep cerebellar nuclei'),
(r'^Midline nuclear complex \(',r'Midline nuclear complex of thalamus ('),(r'^(Left|Right) anterior segment of paracentral lobule$',r'\1 paracentral lobule, rostral (anterior) part'),
(r'^(Left|Right) paracentral lobule, caudal part$',r'\1 paracentral lobule, caudal (posterior) part'),(r'^(Left|Right) pyramidal part of medulla oblongata$',r'\1 pyramid of medulla oblongata'),
(r'^(Left|Right) half of tegmentum of (pons|medulla oblongata)$',r'\1 tegmentum of \2'),(r'^(Left|Right) tegmentum of pons$',r'\1 pontine tegmentum')]
for f in('data/manifest.json','data-female/manifest.json'):
    M=json.load(open(f)); n=0
    for p in M['parts']:
        if p['s']=='brain_hra' or p['id'].startswith('Allen_'):
            for a,b in R:
                x=re.sub(a,b,p['n'])
                if x!=p['n']: p['n']=x; n+=1
    json.dump(M,open(f,'w'),ensure_ascii=False,separators=(',',':')); print(f,n)
