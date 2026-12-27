"""named points on vessels, nerves, muscles and bones (nutrient foramina and other sites), for both bodies and both sides"""
import subprocess,io,contextlib
exec(open('pk.py').read().split("W=[]; bad=[]")[0])
G='/home/claude/w/Anatomy-Atlas/data-les/'; J={s:json.load(open(G+f'marks-{s}.json')) for s in('male','female')}
c=lambda *a:np.array(a,float); Lf=lambda n:n.replace('Right ','Left ').replace('right ','left ')
tm={}
def mesh(Bx,x):
    k=(Bx.d,x['id'])
    if k not in tm: tm[k]=trimesh.Trimesh(*Bx.m(x),process=False)
    return tm[k]
def ray(m,o,d):
    d=c(*d)/np.linalg.norm(d); o=c(*o)+0.; loc,_,t=trimesh.ray.ray_triangle.RayMeshIntersector(m).intersects_location([o-d*400],[d]); 
    if not len(loc):
        v=m.vertices; e=v-o; r=np.linalg.norm(e-np.outer(e@d,d),axis=1); k=r<r.min()+.6; assert r.min()<5,'no hit %.1f'%r.min(); w=v[k]; return near(m,w[np.argmin(w@d)])
    i=np.argmin((loc-o)@d); n=m.face_normals[t[i]]; return loc[i],(n if n@d<0 else -n)
def ext(m,y,d):                                        # the point of the shaft at height y that stands furthest towards d
    s=m.section(plane_origin=[0,y,0],plane_normal=[0,1,0]); v=np.vstack(s.discrete); d=c(*d)/np.linalg.norm(d); ce=(v.min(0)+v.max(0))/2; e=v-ce; e=e/np.linalg.norm(e,axis=1)[:,None]; p=v[np.argmax(e@d)]; return near(m,p)
def near(m,p):
    q,_,t=trimesh.proximity.closest_point(m,p[None]); return q[0],m.face_normals[t[0]]
F_,B_,L_,M_=(0,0,-1),(0,0,1),(1,0,0),(-1,0,0)          # looking direction: from the front, the back, the right side, the left
P=[] # (part id or name, label, kind, args)
a=P.append
H=lambda n,f:(lambda v:v[:,1].max()-f*(v[:,1].max()-v[:,1].min()))(B.m(n)[0])
for n,f,d,t in (('humerus',.57,(.9,0,.45),0),('radius',.34,(.4,0,.92),0),('ulna',.36,(-.3,0,.95),0),('femur',.42,(.2,0,-1),0),('tibia',.33,(-.35,0,-.94),0),('fibula',.45,(.5,0,-.87),0)): a((f'Right {n}','Nutrient foramen of '+n,'ext',(H(f'Right {n}',f),d)))
a(('Right hip bone','Site of triradiate cartilage (fused in the adult)','ray',((0,897,-13),L_)))
a(('Right femur','Site of capsular retinacula of hip joint','ray',((-107,874,0),B_)))
a(('Right lumbosacral trunk','Anterior ramus of L4','near',(-29.5,1010,-22))); a(('Right lumbosacral trunk','Anterior ramus of L5','ray',((-29,985,0),F_)))
a(('Right sciatic nerve','Anterior ramus of S1','ray',((-28,953,0),F_))); a(('Right sciatic nerve','Anterior ramus of S2','ray',((-32.5,938,0),F_))); a(('Right sciatic nerve','Anterior ramus of S3','ray',((-34,922,0),F_)))
a(('Right median nerve','Lateral root of median nerve','ray',((-135,1387,0),F_))); a(('Right median nerve','Medial root of median nerve','ray',((-133,1380,0),F_)))
a(('Pulmonary trunk','Bifurcation of pulmonary trunk','ray',((27,1369,0),F_)))
a(('Sphenoid part of right middle cerebral artery','M1 segment (sphenoidal)','ray',((-25,1616.5,0),F_)))
a(('FJ1694','M2 segment (insular)','ray',((-46,1640,0),F_)))
a(('Posterior temporal branch of right middle cerebral artery','M3 segment (opercular)','ray',((-59,1641,0),F_))); a(('Posterior temporal branch of right middle cerebral artery','M4 segment (cortical)','near',(-70,1625,-45)))
a(('Right semispinalis capitis','Spinalis capitis (medial fibres, inconstant)','near',(-3,1510,-80)))
a(('Right thyro-arytenoid','External part of thyro-arytenoid','ray',((0,1485,8),L_)))
a(('Right pubococcygeus','Puboanalis (medial fibres to the anal canal)','near',(-8,850,-48)))
a(('Right levator palpebrae superioris','Superior tarsal muscle (on the under surface)','ray',((-30,1600,58),(0,1,0)))); a(('Right inferior rectus','Inferior tarsal muscle (site, from the fascia of the inferior rectus)','ray',((-29,1590,54),(0,1,0))))
a(('FJ3441','Thoracic part of inferior vena cava','ray',((-15,1262,0),F_))); a(('FJ3659','Abdominal part of inferior vena cava','ray',((-13,1100,0),F_)))
a(('Right posterior tibial artery','Tibioperoneal trunk (tibiofibular trunk)','ray',((-84.6,392,0),B_)))
a(('Right dorsal carpal branch of ulnar artery','Dorsal carpal network (rete)','near',(-258,868,5))); a(('Right superior lateral genicular artery','Genicular anastomosis (patellar network)','near',(-112,488,3)))
a(('CORD_cn5_L','Sensory root of trigeminal nerve','ray',((-19,1600,-10),(0,-1,0)))); a(('CORD_cn5_L','Motor root of trigeminal nerve','ray',((-17,1600,-8),(0,-1,0))))
a(('CORD_cn8_L','Vestibular nerve (upper part of the bundle)','top',())); a(('CORD_cn8_L','Cochlear nerve (lower part of the bundle)','bot',()))
a(('Sphenoid bone','Pterion','near',(-55.5,1624.2,23.8))); a(('Right temporal bone','Asterion','near',(-59,1596,-64.2))); a(('Frontal bone','Bregma','near',(-2,1705.8,10.8))); a(('Occipital bone','Inion','near',(-.6,1582.5,-100.5))); a(('Sacrum and coccyx','Sacrococcygeal joint','near',(-.7,895.8,-90)))
VW=[]; have={s:{(x['t'],x['b']) for x in J[s]} for s in J}
def put(s,t,p,n,b,sd):
    if (t,b) in have[s]: print('dup',s,t); return
    have[s].add((t,b)); J[s].append({'t':t,'p':[round(float(q)/1000,4) for q in p],'b':b,'s':sd,'n':[round(float(q),2) for q in n]})
FM=json.load(open('/home/claude/w/Anatomy-Atlas/data-female/manifest.json'))['parts']; fid={x['id'] for x in FM}
for q,t,k,g in P:
    x=B.I.get(q) or B.N[q]; m=mesh(B,x)
    try: p,n=ray(m,*g) if k=='ray' else ext(m,*g) if k=='ext' else near(m,c(*g)) if k=='near' else (lambda v,z:near(m,v[np.abs(v[:,0]-np.median(v[:,0]))<1.5][(np.argmax if z else np.argmin)(v[np.abs(v[:,0]-np.median(v[:,0]))<1.5][:,1])]))(m.vertices,k=='top')
    except AssertionError: print('NO HIT',q,t); continue
    bone=x['s']=='skeletal'; one='ight' not in x['n']; print(t,'|',p.round(1),n.round(2)); VW.append((x,t,p))
    put('male',t,p,n,x['id'],'' if one else 'r')
    todo=[(x,p,n,'' if one else 'r')]
    if not bone and not one:
        y=[z for z in B.X if z['s']==x['s'] and z['n']==Lf(x['n'])]
        r=min(((np.linalg.norm(near(mesh(B,z),p*[-1,1,1])[0]-p*[-1,1,1]),z) for z in y),key=lambda e:e[0]); 
        if r[0]<8: pl,nl=near(mesh(B,r[1]),p*[-1,1,1]); put('male',t,pl,nl,r[1]['id'],''); todo.append((r[1],pl,nl,''))
        else: print('  left off',round(r[0],1))
    for z,pp,nn,sd in todo:
        own=F.I.get('H_'+z['id']) or F.I.get(z['id']); w=None
        if own and not (bone and own['s']=='skeletal' and 'VH_' in own['id']):
            (va,fa),(vb,fb)=B.m(z),F.m(own)
            if fa.shape==fb.shape and (fa==fb).all(): j=cKDTree(va).query(pp,k=6)[1]; w=pp+(vb[j]-va[j]).mean(0)
        if w is None: w=warp(pp[None],'x',900,8.)[0][0]
        cand=[F.I[i] for i in ('H_'+z['id'],z['id']) if i in F.I] or [e for e in F.X if e['n']==z['n'] and e['s'][:4]==z['s'][:4]]
        if bone and x['n'] in('Right femur','Right tibia','Right hip bone'): cand=[e for e in F.X if e['s']=='skeletal' and re.search({'Right femur':'femur','Right tibia':'tibia','Right hip bone':'ilium|ischium|pubis'}[x['n']],e['n'],re.I) and re.search('right',e['n'],re.I) and 'cartilage' not in e['n'].lower()]
        if not cand: print('  no female part',z['n']); continue
        r=min(((np.linalg.norm(near(mesh(F,e),w)[0]-w),i,e) for i,e in enumerate(cand)),key=lambda e:e[:2]); pf,nf=near(mesh(F,r[2]),w); 
        if r[0]>6: print('  female off',round(r[0],1),r[2]['n'])
        if r[0]<16: put('female',t,pf,nf,r[2]['id'],sd); VW.append((dict(r[2],f=1),t,pf))
if '-w' in sys.argv:
    for s in J: json.dump(J[s],open(G+f'marks-{s}.json','w'),ensure_ascii=False,separators=(',',':')); print(s,len(J[s]))
pickle.dump(VW,open('soft.pkl','wb'))
