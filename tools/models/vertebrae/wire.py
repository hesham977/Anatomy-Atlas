import json,re
R=lambda p:open(p,newline='',encoding='utf8').read()
def W(p,s): open(p,'w',newline='',encoding='utf8').write(s)
def sub(p,a,b,n=1):
    s=R(p); assert s.count(a)==n,(p,a[:60],s.count(a)); W(p,s.replace(a,b))
L=['fr','es','pt','de','ar','zh','ja','ko','hi','it','tr','vi']; TR={}
for f in 'abc':
    for l in open(f'/home/claude/cv/tr/{f}.txt',encoding='utf8'): p=l.rstrip('\n').split('|'); TR[p[0]]=p[1:]
src=open('/home/claude/cv/tr/a.txt',encoding='utf8').read().split('\n')+open('/home/claude/cv/tr/b.txt',encoding='utf8').read().split('\n'); E=[l.split('|')[0] for l in src if l]
S=set(TR)
ALLT='Broad band in front of the bodies. It stops the spine from bending too far back.'; J=lambda x:json.dumps(x,ensure_ascii=False)
def P(k,n,c,t,x='r: .45'):
    global used
    for s in(n,t):
        if s not in S and s not in FR: raise SystemExit('no translation: '+s)
        used.add(s)
    return f"    {k}: [{J(n)}, '{c}', {J(t)}, {{ {x} }}]"
FR=json.load(open('data/txt/fr.json')); used=set(); A=lambda n:(E[n],E[n+1])
cvj=[('occ','#e6dcc6',*A(0)),('occp','#d9cba8',*A(2)),('c1','#7db7ea',*A(4)),('c1p','#a9cdec',*A(6)),('c2','#f3c553',*A(8)),('c2p','#f6dc98',*A(10)),('c3','#efe6d2','Third cervical vertebra',E[12]),('tl','#dd5349',*A(13)),('lb','#f0a08a',*A(15)),('al','#58bb77',*A(17)),('ap','#b58fd6',*A(19)),('tec','#4aa3e2',*A(21)),('aao','#ee9a3d',*A(23)),('pao','#e8c14a',*A(25)),('all','#57c7a5','Anterior longitudinal ligament',ALLT),('cao','#c9d6e2',*A(27)),('caa','#9fd0dd',*A(29)),('va','#d2403a','Vertebral arteries',E[31])]
b0=33; B=lambda n:(E[b0+n],E[b0+n+1]); lum=R('models-c.js'); lum=lum[lum.index("  lumbar: {"):lum.index("  backm: {")]; tx=lambda k:re.search(r'\n    '+k+r': \["([^"]+)", \'[^\']+\', "([^"]+)"',lum).groups()
vl=[('bc','#efe6d2',*B(0)),('bt','#e6dcc6',*B(2)),('bl','#efe0c0',*B(4)),('fac','#dd5349',*B(6)),('cap','#c9d6e2',*B(8)),('dis','#8fc4dc',*tx('dis')),('all','#57c7a5',*tx('all')),('pll','#e0a84f',*tx('pll')),('lf','#f7d04a',*tx('lf')),('isl','#b58fd6','Interspinous ligaments',E[b0+10]),('ssl','#4aa3e2','Supraspinous ligament',E[b0+11]),('itl','#a7d36a',*tx('itl'))]
t0=b0+13; ty=[]
for n,(k,c) in enumerate([('c1','#ee8d3d'),('c2','#f0a860'),('ct','#7db7ea'),('c7','#e8743b'),('t1','#d95f8a'),('tt','#f3d58a'),('t9','#e58bb0'),('t10','#c9507c'),('t11','#b58fd6'),('t12','#9670c4'),('lt','#7fcf9b'),('l5','#dd5349')]): ty.append((k,c,E[t0+2*n],E[t0+2*n+1]))
N=[E[32],E[b0+12],E[-1]]; used|=set(N)
CV="Bones and arteries: BodyParts3D, (c) The Database Center for Life Science, CC BY 4.0. Ligaments and joint capsules: drawn for this atlas on these bones, schematic; checked against Gray's Anatomy (42nd ed.), Moore and Snell."
CT="Bones: BodyParts3D, (c) The Database Center for Life Science, CC BY 4.0. Classification compared with Gray's Anatomy (42nd ed.), Moore and Snell."
def model(id,note,cr,start,views,parts): return f"  {id}: {{ key: 'm_{id}', note: {J(note)}, credit: {J(cr)}, {'start: '+J(start)+', ' if start else ''}views: {views}, parts: {{\n"+',\n'.join(P(k,n,c,t) for k,c,n,t in parts)+' } },\n'
js=model('cvj',N[0],CV,['occp','c1p','c2p','pao','tec'],"{ v_back: [180, 8, 50, 0, 0, 0], v_angle: [215, 14, 52, 0, 0, 0], v_close: [180, 12, 30, 0, 1, 0], v_front: [0, 4, 54, 0, 0, 0], v_side: [-90, 4, 54, 0, 0, 0], v_top: [180, 70, 54, 0, 0, 0] }",cvj)
js+=model('vlig',N[1],CV,['cap'],"{ v_back: [180, 8, 50, 0, 0, 0], v_angle: [215, 16, 50, 0, 0, 0], v_side: [-90, 6, 44, 0, 0, 0], v_front: [0, 6, 50, 0, 0, 0], v_top: [180, 60, 50, 0, 0, 0] }",vl)
js+=model('vtype',N[2],CT,None,"{ v_front: [0, 0, 44, 0, 0, 0], v_angle: [30, 0, 46, 0, 0, 0], v_back: [180, 0, 46, 0, 0, 0], v_top: [0, 42, 46, 0, 0, 0], v_below: [0, -40, 46, 0, 0, 0] }",ty)
sub('models-c.js',"  subocc: { key:",js+"  subocc: { key:")
ui=[l.rstrip('\n').split('|',1) for l in open('/home/claude/cv/tr/ui.txt',encoding='utf8')]
sub('i18n-c.js',"  // end detailed\n",''.join(f"  {k}: {J(v)},\n" for k,v in ui)+"  // end detailed\n")
fix=json.load(open('tools/i18n/fix.json')); raw=R('tools/i18n/fix.json'); c=0
def dump(p,d):
    s=R(p); q=dict(ensure_ascii=False)
    if s[:200].count('\n'): q['indent']=1
    else: q['separators']=(',',':') if '":"' in s[:300] or '":{"' in s[:60] else (', ',': ')
    W(p,json.dumps(d,**q)+('\n' if s.endswith('\n') else ''))
for j,l in enumerate(L):
    d=json.load(open(f'data/txt/{l}.json')); 
    for e,v in TR.items():
        if e in used or True: d[e]=v[j]; fix[l][e]=v[j]; c+=1
    dump(f'data/txt/{l}.json',d)
dump('tools/i18n/fix.json',fix); print(c,'texts; unused',S-used, 'untranslated in other languages:',[(l,s) for l in L for s in used if s not in json.load(open(f'data/txt/{l}.json'))])
# lessons
bk=json.load(open('data-les/bk.json')); l0,l1=bk['lectures'][0]['topics'],bk['lectures'][1]['topics']; m=lambda t,k:[t,'model',k]; sk={"y":"S","k":1,"x":["=skin|skin of body"],"side":"b"}
t=l0[6]; t['s'][0]['x'][1]='=(ninth|tenth|eleventh|twelfth) thoracic vertebra#ee9a3d'; t['s'][1]['x'][0]='=(second|third|fourth|fifth|sixth|seventh|eighth) thoracic vertebra'; t['tb'][0].insert(2,['**T9**','Upper half-facet; the lower one is **often absent**','Yes']); t.setdefault('lk',[]).append(m('Typical and atypical vertebrae in 3D','vtype'))
l0.append({"t":"Typical and atypical vertebrae","s":[{"y":"B","k":3,"x":["=(third|fourth|fifth|sixth) cervical vertebra#7db7ea","=(second|third|fourth|fifth|sixth|seventh|eighth) thoracic vertebra#f3c553","=(first|second|third|fourth) lumbar vertebra#58bb77","=(atlas|axis|seventh cervical vertebra.*)#ee9a3d","=(first|ninth|tenth|eleventh|twelfth) thoracic vertebra#ee9a3d","=fifth lumbar vertebra#ee9a3d"],"side":"b"},sk],
 "n":["**Typical** vertebrae show all the common features of their region. **Atypical** ones (orange) differ in shape or in their facets.","Books differ a little: some count **C7** as typical, and **T9** is atypical only when rib 10 does not reach it."],"side":"b","d":["left","post"],"dx":["ant"],"fit":["atlas","=fifth lumbar vertebra"],
 "tb":[[["Region","Typical","Atypical"],["Cervical","**C3–C6**: bifid spine, foramen transversarium, uncinate processes","**C1** ring without a body; **C2** dens; **C7** long spine, not bifid"],["Thoracic","**T2–T8**: two half-facets on each side of the body, one on the transverse process","**T1** complete facet for rib 1; **T9** often no lower half-facet; **T10** one facet; **T11, T12** one facet, none on the transverse process"],["Lumbar","**L1–L4**: large kidney-shaped body, square spine","**L5** wedge-shaped body, thick transverse processes"]]],
 "lk":[m("All vertebrae in 3D",'vtype'),m("Joints and ligaments in 3D",'vlig')]})
for k in(1,2,3): l1[k].setdefault('lk',[]).append(m('Joints and ligaments in 3D','vlig'))
l1[4].setdefault('lk',[]).append(m('Joints and ligaments of the atlas and axis in 3D','cvj'))
l1[2]['lk'].append(m('Tectorial membrane in 3D','cvj'))
l1[4]['n'].append("The **apical ligament** runs from the tip of the dens to the foramen magnum. Behind the cruciform ligament lies the **tectorial membrane**, and **anterior and posterior atlanto-occipital membranes** close the gaps to the skull.")
dump('data-les/bk.json',bk)
