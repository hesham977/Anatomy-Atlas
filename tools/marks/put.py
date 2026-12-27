from fem import *; from scipy.interpolate import RBFInterpolator
O=pickle.load(open('/home/claude/lm/new.pkl','rb')); mj=json.load(open('/tmp/mm0.json')) if os.path.exists('/tmp/mm0.json') else json.load(open(W+'data-les/marks-male.json')); fj=json.load(open('/tmp/mf0.json')) if os.path.exists('/tmp/mf0.json') else json.load(open(W+'data-les/marks-female.json'))
json.dump(mj,open('/tmp/mm0.json','w'));json.dump(fj,open('/tmp/mf0.json','w'))
F={}
for x in fj: F.setdefault((x['t'],x['b']),np.array(x['p'])*1000)
def tps(n):
    A=[];B=[]
    for t,P in old(n):
        for i in MAP[n]:
            if (t,i) in F: A.append(P);B.append(F[(t,i)]); break
    return (RBFInterpolator(np.array(A),np.array(B),kernel='thin_plate_spline',smoothing=30),len(A)) if len(A)>=12 else (None,len(A))
have={(x['t'],x['b']) for x in mj}; havf={(x['t'],x['b']) for x in fj}; fem_v={}
for rx,L in O.items():
    for t,P,u,n in L:
        i=mi[n]['id']; s='r' if n.startswith('Right') or 'right' in n else ''
        if (t,i) in have: print('dup',n,t); continue
        have.add((t,i)); mj.append({'t':t,'p':[round(float(q)/1000,4) for q in P],'b':i,'s':s,'n':[round(float(q),2) for q in u]})
        T,k=tps(n) if n in MAP else (None,0)
        if n in MAP and T is not None:
            q=T(P[None])[0]; best=None
            for j in MAP[n]:
                m=trimesh.Trimesh(*rf(fi[j]),process=False); c,dd,tt=trimesh.proximity.closest_point(m,q[None])
                if best is None or dd[0]<best[0]: best=(dd[0],j,c[0],np.array(m.face_normals[tt[0]]))
            d,j,c,w=best; print(n,t,'tps from',k,'snap %.1f'%d)
        else: d,j,c,w=fem(n,P)
        if d>4: print('  far',n,t,round(d,1))
        fem_v.setdefault(n,[]).append((t,c,j)); 
        if (t,j) not in havf: havf.add((t,j)); fj.append({'t':t,'p':[round(float(q)/1000,4) for q in c],'b':j,'s':s,'n':[round(float(q),2) for q in w]})
json.dump(mj,open(W+'data-les/marks-male.json','w'),ensure_ascii=False,separators=(',',':'));json.dump(fj,open(W+'data-les/marks-female.json','w'),ensure_ascii=False,separators=(',',':')); print(len(mj),len(fj)); pickle.dump(fem_v,open('fem.pkl','wb'))
