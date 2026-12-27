from fview import *; import lm
fj=json.load(open(W+'data-les/marks-female.json')); n0=len(fj)
fj=[x for x in fj if not (re.search(r'^(Second|Third|Fourth|Fifth|Sixth|Seventh) costal notch$',x['t']))]
v,f=rf(fi['VH_F_coccyx']); lm._c['f:cx']=(v,f,np.array(trimesh.Trimesh(v,f,process=False).vertex_normals),None)
sheet('/tmp/cx.jpg',[('f:cx',s) for s in 'FBL'],3)
json.dump(fj,open(W+'data-les/marks-female.json','w'),ensure_ascii=False,separators=(',',':')); print(n0,len(fj)); print([x for x in fj if 'occy' in x['t']])
fj=json.load(open(W+'data-les/marks-female.json'))
for t,s,x,y in [('Base of coccyx','F',270,112),('Coccygeal horn','B',450,140),('Transverse process of coccyx','F',30,150),('Apex of coccyx','F',290,550)]:
    P,u=pick('f:cx',s,x,y); q=next(q for q in fj if q['t']==t and q['b']=='VH_F_coccyx'); q['p']=[round(float(a)/1000,4) for a in P]; q['n']=[round(float(a),2) for a in u]
json.dump(fj,open(W+'data-les/marks-female.json','w'),ensure_ascii=False,separators=(',',':'))
