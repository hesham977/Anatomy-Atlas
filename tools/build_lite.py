#!/usr/bin/env python3
"""Build data-les/lite.json, the texts of the light offline version (lite.html): all lecture notes, the questions that need no
picture, and the clinical cases. Run after the lectures or questions change:   python3 tools/build_lite.py
It also writes the fingerprint of the files into sw.js, so that browsers renew their saved copy."""
import hashlib, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
load = lambda p: json.loads((ROOT / p).read_text('utf-8'))

L = []
for m in load('data-les/index.json'):
    for i, x in enumerate(load(f"data-les/{m['id']}.json")['lectures'], 1):
        L.append({'id': f"{m['id']}.{i}", 'm': m['id'], 'g': m['t'], 't': x['t'],
                  'T': [{k: q[k] for k in ('t', 'n', 'tb', 'cl') if q.get(k)} for q in x['topics']]})
Q, left = [], 0
for s in load('data-qbank/index.json')['sets']:
    for q in load('data-qbank/' + s['file'])['questions']:
        if q.get('img'):
            left += 1
            continue
        Q.append({'id': q['id'], 's': s['id'], 'q': q['stem'], 'o': q['options'], 'a': q['answer'], 'e': q['explanation'],
                  **({'w': q['why']} if q.get('why') else {})})
C = [{'id': c['id'], 'r': c['region'], 't': c['title'], 'x': c['scenario'], 'k': c['key'],
      'Q': [{'id': q.get('id'), 'q': q['stem'], 'o': q['options'], 'a': q['answer'], 'e': q['explanation'], **({'w': q['why']} if q.get('why') else {})}
            for q in c['questions']]} for c in load('data-qbank/cases.json')['cases']]
assert not any(q.get('img') for c in load('data-qbank/cases.json')['cases'] for q in c['questions']), 'a case needs a picture'
(ROOT / 'data-les/lite.json').write_text(json.dumps({'L': L, 'Q': Q, 'C': C}, ensure_ascii=False, separators=(',', ':')) + '\n', 'utf-8')

sw = ROOT / 'sw.js'
s = sw.read_text('utf-8')
h = hashlib.sha256()
for f in re.search(r'const FILES = \[(.*?)\]', s, re.S)[1].replace("'", '').replace('\n', ' ').split(','):
    h.update((ROOT / f.strip()).read_bytes().replace(b'\r\n', b'\n') if not f.strip().endswith('.png') else (ROOT / f.strip()).read_bytes())
sw.write_text(re.sub(r"const V = '[^']*'", f"const V = '{h.hexdigest()[:10]}'", s), 'utf-8')
print(f"{len(L)} lectures, {sum(len(x['T']) for x in L)} topics, {len(Q)} questions ({left} with pictures left out), {len(C)} cases, "
      f"{(ROOT / 'data-les/lite.json').stat().st_size / 1e6:.1f} MB")
