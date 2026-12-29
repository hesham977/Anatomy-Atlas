import json,re,sys; from pain import PAIN; from mus import MUS; from org import ORG
R='/home/claude/w/Anatomy-Atlas/'; J=lambda s: json.dumps(s,ensure_ascii=False); AR={}
def T(p):
    if not p or not p[0]: return None
    assert AR.get(p[0],p[1])==p[1] or True; AR.setdefault(p[0],p[1]); return p[0]
rx=lambda s: '/'+s.replace('/','\\/')+'/i'
ORDN='first second third fourth fifth sixth seventh eighth ninth tenth eleventh twelfth'.split()
def atx(a):
    m=re.match(r'\^\(?([a-z|]+?)\)? (cervical|thoracic|lumbar) vertebra',a)
    if m: return a+'$|%s vertebra [CTL]?(%s)$'%(m[2],'|'.join(str(ORDN.index(x)+1) for x in m[1].split('|')))
    return a.replace('^body of sternum','^body of sternum|^sternum$').replace('^(right )?hip bone','^(right )?hip bone|^right ilium \\(compact')
def card(k,q):
    o=[f"n: {J(T(q['n']))}",f"at: {rx(atx(q['at']))}",f"dir: {q['dir']}",f"r: {q['r']}",f"depth: {q['depth']}"]
    for a in('off','e','z','sys'): 
        if a in q: o.append(f"{a}: {json.dumps(q[a])}")
    for a in('mid','left'):
        if q.get(a): o.append(f'{a}: 1')
    for a in('gone','thin'):
        if q.get(a): o.append(f'{a}: {rx(q[a])}')
    if q.get('sex'): o.append(f"sex: '{q['sex']}'")
    if q['depth']<3 : o.append('deep: %d'%(1 if k in('chest','upback','lowback','abd','hfl','pec') else 0))
    o.append('s: ['+', '.join('['+', '.join([rx(s[0]),J(T(s[1])),J(T(s[2]) or '')]+([J(s[3])] if len(s)>3 else []))+']' for s in q['s'])+']')
    for a in('i','derm','ex','act','test','les','exr','surf'):
        if q.get(a): o.append(f'{a}: {J(T(q[a]))}')
    for a in('red','ref'):
        if q.get(a): o.append(f'{a}: {J([T(x) for x in q[a]]) if isinstance(q[a],list) else J(T(q[a]))}')
    o.append('go: '+J([[g[0],T(g[1])] for g in q.get('go',[])])); return f'  {k}: {{ '+', '.join(o)+' },'
V=re.search(r'\?v=(ui\d+)',open(R+'app.js').read()).group(1)
out=['// 3D Anatomy Atlas - (c) Prof. Hesham N. Mustafa - program code: AGPL-3.0','/* Texts of the body guide (bodymap.js): painful places, groups of muscles, organs. Written by tools/bodyguide/gen.py. */']
for n,D in(('PAIN',PAIN),('MUS',MUS),('ORG',ORG)): out+=[f'export const {n} = {{']+[card(k,q) for k,q in D.items()]+['};']
open(R+'bodytext.js','w').write('\n'.join(out)+'\n')
UI={'Where does it hurt?':'أين الألم؟','Muscles':'العضلات','Organs':'الأعضاء','Body guide':'دليل الجسم','Show':'أظهر','Bones, vessels and nerves':'العظام والأوعية والأعصاب','Whole body':'الجسم كله','Previous':'السابق','Next':'التالي','Tap a place on the body, or choose from the list.':'اضغط على أي مكان في الجسم أو اختر من القائمة.','Red flags: see a doctor at once':'علامات خطر: راجع الطبيب فورًا','Structures that can hurt here':'تراكيب قد تسبب الألم هنا','Muscles of the group':'عضلات المجموعة','Parts and neighbours':'الأجزاء وما يجاورها','Skin area (dermatome)':'منطقة الجلد (Dermatome)','Referred pain, and why':'الألم المحوّل وسببه','Examine':'الفحص','Action of the group':'عمل المجموعة','Test its power':'اختبار القوة','Damage to its nerve':'إصابة العصب','An exercise that shows the action':'تمرين يوضح الحركة','Where it lies under the skin':'موضعه تحت الجلد','Where its pain is felt, and why':'أين يُحس ألمه ولماذا','Go on in the atlas':'أكمل في الأطلس','Origin':'المنشأ','Insertion':'المغرز','Nerve':'العصب','Action':'العمل',
'Choose a painful place. The atlas opens a window in the skin and shows which structures can give the pain, and why.':'اختر مكان الألم. يفتح الأطلس نافذة في الجلد ويوضح التراكيب التي قد تسبب الألم ولماذا.','Choose a group of muscles: attachments, nerve, action, how it is tested and what is lost when its nerve is damaged.':'اختر مجموعة عضلات: المنشأ والمغرز والعصب والعمل، وكيف تُختبر، وما يُفقد عند إصابة عصبها.','Choose an organ: where it lies under the skin, how it is examined and where its pain is felt.':'اختر عضوًا: موضعه تحت الجلد، وكيف يُفحص، وأين يُحس ألمه.','For learning anatomy only. It does not diagnose or treat. Anyone who is ill should see a doctor; in an emergency call the local emergency number.':'لتعلم التشريح فقط، وليس للتشخيص أو العلاج. على المريض مراجعة الطبيب، وفي الطوارئ اتصل برقم الإسعاف المحلي.'}
p=R+'data/txt/ar.json'; A=json.load(open(p)); added=0; diff=[]
for e,a in {**AR,**UI}.items():
    k=e if e not in A else ('b:'+e if A[e]!=a else None)
    if k and k not in A: A[k]=a; added+=1
    elif k and A[k]!=a and k.startswith('b:'): diff.append(e)
json.dump(A,open(p,'w'),ensure_ascii=False,separators=(',',':')); print('added',added,'strings',len(AR),'differ',diff[:10],'miss ar',[e for e,a in AR.items() if not a])
# coverage on both bodies
for sx in('data','data-female'):
    P=json.load(open(R+sx+'/manifest.json'))['parts']
    for nm,D in(('PAIN',PAIN),('MUS',MUS),('ORG',ORG)):
        for k,q in D.items():
            if q.get('sex') and (q['sex']=='female')!=(sx=='data-female'): continue
            ok=lambda p: q.get('mid') or not re.search(r'\bleft\b',p['n'],re.I)
            for s in q['s']+[(atx(q['at']),('AT',))]:
                h={p['s'] for p in P if re.search(s[0],p['n'],re.I) and ok(p) and not re.match(r"neuro|cord|attach|variants|repro_s|pelvis|pregnancy|brain_hra",p["s"])} if k!='cord' else {p['s'] for p in P if re.search(s[0],p['n'],re.I)}
                need=set(q.get('sys') or ['arterial','arterial_h','venous','venous_h','nerves_z'])|{'integumentary','skeletal','skeletal_h','skeletal_d','connective','connective_h','muscular','muscular_h','muscular_z'}
                if not h&need: print(sx,nm,k,s[1][0],'NOT LOADED' if h else 'NONE',h)
ms=json.load(open(R+'data-les/muscles.json')); print([s[3] for q in MUS.values() for s in q['s'] if len(s)>3 and s[3] not in ms])
