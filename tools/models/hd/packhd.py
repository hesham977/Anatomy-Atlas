import sys; sys.path.insert(0,'/home/claude/hd'); from sdf import *; import pickle, pyvista as pv, scipy.ndimage as nd; from scipy.spatial import cKDTree; from defs import MO
pv.OFF_SCREEN=True
def vnorm(V,F): return np.array(trimesh.Trimesh(V,F,process=False).vertex_normals)
def split(V,F,lab,target,N=None):     # one shaded surface cut into named parts
    if len(F)>target*1.05:
        c=V[F].mean(1); v,f=fs.simplify(V.astype('f4'),F.astype('i8'),1-target/len(F),agg=2); v=v.astype(float); f=f.astype(int); _,i=cKDTree(c).query(v[f].mean(1),workers=2); lab=np.asarray(lab)[i]; V,F=v,f; N=None
    if N is None: N=vnorm(V,F)
    out=[]
    for k in dict.fromkeys(lab.tolist()):
        f=F[lab==k]; u,ix=np.unique(f,return_inverse=True); out.append((k,V[u],ix.reshape(-1,3),N[u]))
    return out
def smooth(V,F,target=None,ang=48):
    m=trimesh.Trimesh(V,F,process=True)
    if target and len(m.faces)>target: v,f=fs.simplify(m.vertices.astype('f4'),m.faces.astype('i8'),1-target/len(m.faces),agg=3); m=trimesh.Trimesh(v,f,process=True)
    s=trimesh.graph.smooth_shade(m,angle=np.radians(ang)); return np.array(s.vertices),np.array(s.faces),np.array(s.vertex_normals)
FB={'hym':'ves','fos':'ves','par':'ves','bar':'ves','vag':'ves','fre':'lmi','fou':'lmi'}
def load(k):
    P=[]; A=P.append
    if k in('cbhd','cbsec'):
        D=pickle.load(open({'cbhd':'cb','cbsec':'cbs'}[k]+'.pkl','rb')); lab=D['P'] if k=='cbhd' else np.full(len(D['P']),'rest'); P+=split(D['V'],D['F'],lab,430000 if k=='cbhd' else 150000,D['N']); 
        for n,v,f,_ in D['X']:
            if k=='cbhd': P.append((n,)+smooth(v,f,None,80))
            else: P.append((n,v,f,np.tile([-1.,0,0],(len(v),1))))
    elif k=='sthd':
        z=np.load('stem_lab.npz'); l=z['lab'].astype(object); P+=split(z['V'].astype(float),z['F'].astype(int),l,269356); n=pickle.load(open('stem_n.pkl','rb'))
        for q,L in n['N'].items(): P.append((q,)+smooth(*(lambda m:(m.vertices,m.faces))(join([trimesh.Trimesh(np.array(a),np.array(b),process=False) for a,b in L])),None,60))
        for q in('vel','pin'): P.append((q,)+smooth(np.array(n[q][0]),np.array(n[q][1]),None,60))
    elif k=='vulhd':
        z=np.load('vul_lab.npz'); l=z['lab'].astype(object); l[l=='cut']='skin'; P+=split(z['V'].astype(float),z['F'].astype(int),l,330000); h=np.load('vul_hair.npz'); P.append(('hair',h['V'],h['F'],vnorm(h['V'],h['F'])))
    elif k=='femhd':
        for i,v,f in pickle.load(open('fem.pkl','rb')): P.append((i,)+smooth(v,f,int(len(f)*(.42 if i in('myo','vmu','tmu','endo') else .6)) if len(f)>20000 else None))
    else:
        D={}
        for q in pickle.load(open(k+'.pkl','rb')):
            if len(q)==4: 
                v,f,n=smooth(q[1],q[2],int(len(q[2])*.45) if len(q[2])>3000 else None)
                D.setdefault(q[0],[]).append((v,f,n))
            else:
                l=np.array(q[2],object)
                if k=='clit' and not any(str(a)[:2]=='c_' for a in set(l)): cc=q[0][q[1]].mean(1)-[62,-47,0]; l[(np.abs(cc[:,0])<3.2+.12*(cc[:,1]-18))&(cc[:,1]>18)&(cc[:,1]<34)&(cc[:,2]>-6)]='c_age'
                known={p[0] for p in MO[k]['p']}
                for i,v,f,n in split(q[0].astype(float),q[1].astype(int),np.array([a if a in known else FB.get(a,'lma') if FB.get(a) in known else 'lma' for a in l],object),62000): D.setdefault(i,[]).append((v,f,n))
        if k in('fgm','clit','vano'):
            from sdf import trimesh as tm
            for q in pickle.load(open(k+'.pkl','rb')):
                if len(q)==4: continue
                V0,F0,l0=np.asarray(q[0],float),np.asarray(q[1],int),np.array(q[2],object); cc=V0[F0].mean(1); zb=V0[:,2].min()
                for tag in('vag','uro','f_o'):
                    sel=(l0==tag)&(cc[:,2]<zb+3.2)
                    if sel.sum()<8: continue
                    b=cc[sel]; lo_,hi_=b.min(0),b.max(0); e=tm.creation.icosphere(subdivisions=3); e.apply_scale([(hi_[0]-lo_[0])/2+1.1,(hi_[1]-lo_[1])/2+1.1,.45]); e.apply_translation([(hi_[0]+lo_[0])/2,(hi_[1]+lo_[1])/2,zb+.5]); D.setdefault('dep',[]).append((np.array(e.vertices),np.array(e.faces),np.array(e.vertex_normals))); print(k,tag,b.mean(0).round(1),(hi_-lo_).round(1))
        for i,L in D.items():
            o=0;V=[];F=[];N=[]
            for v,f,n in L: V.append(v);F.append(f+o);N.append(n);o+=len(v)
            P.append((i,np.vstack(V),np.vstack(F),np.vstack(N)))
    return P
def go(k):
    M=MO[k]; P=load(k); ids=[p[0] for p in M['p']]; miss=set(ids)^{p[0] for p in P}; assert not miss,(k,miss)
    allv=np.vstack([p[1] for p in P]); lo,hi=allv.min(0),allv.max(0); c=(lo+hi)/2; s=28/max(hi-lo); P=[(i,(v-c)*s,f,n) for i,v,f,n in P]; H=(hi-lo)/2*s
    code={i:j+1 for j,i in enumerate(ids)}; hid=set(M.get('start',[])); at={i:[] for i in ids}; views={}
    def shot(d,parts,half):
        p=pv.Plotter(window_size=(900,700),off_screen=True); p.set_background('black'); 
        for i,v,f,n in parts: j=code[i]; p.add_mesh(pv.PolyData(v,np.c_[np.full(len(f),3),f].ravel()),color=(j*6/255,0,0),lighting=False,ambient=1.,diffuse=0,specular=0)
        up=(0,1,0) if abs(d[1])<.97 else (0,0,-1); p.enable_parallel_projection(); p.camera_position=[tuple(d*100),(0,0,0),up]; p.camera.parallel_scale=half; p.camera.clipping_range=(20,180); p.disable_anti_aliasing(); im=np.array(p.screenshot(return_img=True)); z=p.get_image_depth(); u=np.array(p.camera.up); p.close(); w=-d; r=np.cross(w,u); r/=np.linalg.norm(r); u=np.cross(r,w); return np.round(im[...,0]/6.).astype(int),z,r,u
    for v in M['v']:
        nm,az,el=v[:3]; a,b=np.radians(az),np.radians(el); d=np.array([np.sin(a)*np.cos(b),np.sin(b),np.cos(a)*np.cos(b)]); r=np.array([np.cos(a),0,-np.sin(a)]); u=np.cross(d,r); ex=lambda e: float(np.abs(((allv-c)*s)@e).max()); hy,hx,hz=ex(u),ex(r),ex(d); z=v[3] if len(v)>3 else 1.; D=max(hy,hx/1.35)/np.tan(np.radians(16))*1.10+hz*.55; ty=(v[4]*s if len(v)>4 else 0); tx=v[5]*s if len(v)>5 else 0
        views[nm]=[az,el,round(D*z,2)]+([round(tx*float(r[0]),2),round(ty,2),round(tx*float(r[2]),2)] if ty or tx else [0,0,0]); half=max(hy,hx*700/900)*1.03
        im,dep,r2,u2=shot(d,[p for p in P if p[0] not in hid],half); sc=2*half/700
        for i in ids:
            m=im==code[i]
            if m.sum()<14: continue
            dt=nd.distance_transform_edt(np.pad(m,1))[1:-1,1:-1]; yy,xx=np.unravel_index(dt.argmax(),dt.shape); pos=r2*(xx-449.5)*sc-u2*(yy-349.5)*sc+d*(100+dep[yy,xx]); at[i].append([round(float(q),2) for q in (*pos,*d)])
    for i in ids:
        if not at[i]:
            q=next(p for p in P if p[0]==i); t=trimesh.Trimesh(q[1],q[2],process=False); cc=q[1][q[2]].mean(1); j=cc[:,2].argmax() if i not in hid else np.linalg.norm(cc-np.median(cc,0),axis=1).argmin(); n_=q[3][q[2][j]].mean(0); at[i]=[[round(float(x_),2) for x_ in (*cc[j],*(n_/(np.linalg.norm(n_)+1e-9)))]]; print('  hidden',k,i)
    pack(k,[(i,(v,f,n),at[i]) for i,v,f,n in sorted(P,key=lambda p:ids.index(p[0]))],out='/home/claude/hd/out'); json.dump(views,open(f'out/{k}.json','w'))
if __name__=='__main__':
    for k in (sys.argv[1:] or MO): go(k)
