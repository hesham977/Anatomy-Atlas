"""Writes data-les/regions.json for the start page (home.js): titles of the lectures and cases, number of questions. Run it after a change of lectures, questions or cases (python3 tools/regions.py). The links from a bone to its page of muscles (A) are kept."""
import json,os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'));f='data-les/regions.json';D=json.load(open(f,encoding='utf8'))
D['L']={m:[l['t'] for l in json.load(open(f'data-les/{m}.json',encoding='utf8'))['lectures']] for m in D['L']}
D['Q']={s['id']:s['n'] for s in json.load(open('data-qbank/index.json',encoding='utf8'))['sets']}
D['C']=[[c['id'],c['region'],c['title']] for c in json.load(open('data-qbank/cases.json',encoding='utf8'))['cases']]
json.dump(D,open(f,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
