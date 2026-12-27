# names of the bony landmarks: Arabic and Latin (German and Turkish textbooks print the Latin term)
import json,re
W='/home/claude/w/Anatomy-Atlas/'
D={}
for l in open('/home/claude/tr/marks.txt',encoding='utf8'):
    q=l.rstrip('\n').split('|'); assert len(q)==3 and all(q),l; D[q[0]]=q[1:]
O=dict(first=('الأول','primo'),second=('الثاني','secundo'),third=('الثالث','tertio'),fourth=('الرابع','quarto'),fifth=('الخامس','quinto'))
F={'calcaneus':('العقب','calcaneo'),'capitate':('العظم الكبير','osse capitato'),'cuboid':('العظم النردي','osse cuboideo'),'hamate':('العظم الكلابي','osse hamato'),'intermediate cuneiform':('العظم الإسفيني المتوسط','osse cuneiformi intermedio'),'lateral cuneiform':('العظم الإسفيني الوحشي','osse cuneiformi laterali'),'medial cuneiform':('العظم الإسفيني الإنسي','osse cuneiformi mediali'),'lunate':('العظم الهلالي','osse lunato'),'navicular':('العظم الزورقي للقدم','osse naviculari'),'pisiform':('العظم الحمصي','osse pisiformi'),'radius':('الكعبرة','radio'),'scaphoid':('العظم الزورقي','osse scaphoideo'),'talus':('الكاحل','talo'),'trapezium':('العظم المربعي','osse trapezio'),'trapezoid':('العظم شبه المنحرف','osse trapezoideo'),'triquetrum':('العظم المثلثي','osse triquetro')}
for o,(a,l) in O.items(): F[o+' metacarpal bone']=('العظم السنعي '+a,'osse metacarpi '+l); F[o+' metatarsal bone']=('العظم المشطي '+a,'osse metatarsi '+l)
for k,(a,l) in F.items(): D['Facet for '+k]=['الوجيه المفصلي مع '+a,'Facies articularis cum '+l]
N={x['t'] for s in('male','female') for x in json.load(open(W+f'data-les/marks-{s}.json'))}; T={g:json.load(open(W+f'data/txt/{g}.json')) for g in('ar','la','de','tr')}
print('no name:',sorted(N-set(D)-set(T['ar']))); print('unused:',sorted(set(D)-N)); c=0
for n in sorted(N&set(D)):
    for g in T:
        if n in T[g]: continue
        T[g][n]=D[n][0 if g=='ar' else 1]; c+=1
for g,d in T.items(): json.dump(d,open(W+f'data/txt/{g}.json','w'),ensure_ascii=False,separators=(',',':'))
print('added',c)
