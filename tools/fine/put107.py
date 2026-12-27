"""small named points of ui107"""
import jn; from jn import *
W='/home/claude/w/Anatomy-Atlas/'; J={k:json.load(open(W+f'data-les/marks-{f}.json')) for k,f in (('m','male'),('f','female'))}; PT={}
def put(sx,t,p,b,s,n):
    if any(x['t']==t and x['b']==b for x in J[sx]): return
    n=np.array(n,float); n/=np.linalg.norm(n); J[sx].append({'t':t,'p':[round(float(v)/1000,4) for v in p],'b':b,'s':s,'n':[round(float(v),2) for v in n],'j':2 if b.startswith(('FJ3','H_FJ3')) else 1}); PT[sx,t]=np.array(p)
def mk(sx,t,rx): return next(np.array(x['p'])*1000 for x in J[sx] if x['t']==t and re.search(rx,x['b']))
for sx in 'mf':
    Bx=BB[sx]
    for w,t,n in (('Frontal','Septum of frontal sinuses',(0,.1,1)),('Sphenoidal','Septum of sphenoidal sinuses',(0,.2,1))):
        r,l=Bx.m(f'ZO_{w}_sinus_R')[0],Bx.m(f'ZO_{w}_sinus_L')[0]; y=(r[:,1].min()+r[:,1].max())/2-(2 if w=='Frontal' else 0); a=r[np.abs(r[:,1]-y)<2]; b=l[np.abs(l[:,1]-y)<2]; a=a[a[:,0]>a[:,0].max()-1.5].mean(0); b=b[b[:,0]<b[:,0].min()+1.5].mean(0); print(sx,w,a.round(1),b.round(1)); put(sx,t,(a+b)/2,f'ZO_{w}_sinus_R','',n)
    e='FJ2770' if sx=='m' else 'VH_F_epiglotic_cartilage'; h=Bx.m(('' if sx=='m' else 'H_')+'FJ2771')[0]; th=Bx.m(('' if sx=='m' else 'H_')+'FJ2807')[0]; lo=h[h[:,1]<h[:,1].min()+3].mean(0); p=lo*.55+th.mean(0)*.45; p[2]+=1.5; put(sx,'Pre-epiglottic fat',p,e,'',(-.6,.1,.8)); print('fat',p)
    c=Bx.m(('' if sx=='m' else 'H_')+'FJ2795')[0]; put(sx,'Cuneiform tubercle of larynx',c[np.argmax(c[:,1])],('' if sx=='m' else 'H_')+'FJ2795','r',(-.2,1,-.3))
    H='' if sx=='m' else 'H_'; jf,cc=mk(sx,'Jugular fossa','3386'),mk(sx,'External opening of carotid canal','3386'); T=trimesh.Trimesh(*Bx.m(H+'FJ3386'),process=False); q=(jf+cc)/2; q[0]=max(jf[0],cc[0])+4.5; q[1]-=6
    k=T.face_normals[:,1]<-.15; c=T.triangles_center[k]; i=np.argmin(np.linalg.norm((c-q)*[1,.5,1],axis=1)); put(sx,'External opening of cochlear canaliculus',c[i],H+'FJ3386','r',T.face_normals[k][i]+[0,-.6,-.2]); print('cc',jf,cc,q,c[i])
    v=Bx.m(H+'FJ3379')[0]; u=v[:,1]-v[:,2]*.75; p=v[u>u.max()-1.2].mean(0); S_=Bx.m(H+'FJ3394')[0]; d,q=cKDTree(S_).query(p); print('sps',p,d); J[sx]=[x for x in J[sx] if x['t']!='Sphenopalatine suture']; put(sx,'Sphenopalatine suture',p,H+'FJ3379','r',(.5,-.2,-.6))
for k,f in (('m','male'),('f','female')): json.dump(J[k],open(W+f'data-les/marks-{f}.json','w'),ensure_ascii=False,separators=(',',':')); print(f,len(J[k]))
I=[]
for sx in 'mf':
    Bx=BB[sx]; g=lambda t:PT.get((sx,t),next(np.array(x['p'])*1000 for x in J[sx] if x['t']==t)); H='' if sx=='m' else 'H_'
    a=g('External opening of cochlear canaliculus'); I.append(lab(scene([(*Bx.m(H+'FJ3386'),'#e6dcc6')],np.array([0,-1,-.15]),a,26,560),np.array([0,-1,-.15]),a,26,[('CC',a),('JF',mk(sx,'Jugular fossa','3386')),('CAR',mk(sx,'External opening of carotid canal','3386'))]))
    a=g('Sphenopalatine suture'); I.append(lab(scene([(*Bx.m(H+'FJ3379'),'#e6b8a6'),(*Bx.m(H+'FJ3394'),'#e6dcc6')],np.array([.8,.1,-.7]),a,28,560),np.array([.8,.1,-.7]),a,28,[('SP',a)]))
grid('/tmp/p107.png',I,4)
