# Tractology: every pathway on its own, drawn for one side, neuron by neuron (first, second, third, fourth order) in brain millimetres and along the cord of each body.
# Original drawings for this atlas: schematic course and calibre in the Allen Human Reference Atlas 3D 2020 brain (CC BY 4.0). The order of the neurons follows the standard description of neuroanatomy textbooks.
import pickle,numpy as np
COL={1:'#2f8fff',2:'#ffb000',3:'#ff3d6e',4:'#35d07f'}
ORD={1:'1st',2:'2nd',3:'3rd',4:'4th'}
def add_tracts(add,tb,mid,kt,ki,ur,segy,K,hd,tube,curve,join,blob,DG,body):
    c1=ki(segy['C1'][0]); seg=lambda n,f=.5:ki(segy[n][0]*(1-f)+segy[n][1]*f)
    def B(P):   # brain points, x signed: minus = right side of the body
        out=[]
        for p in P: p=np.array(p,float); out.append(tb([[-abs(p[0]),p[1],p[2]]],'L' if p[0]<0 else 'R')[0] if abs(p[0])>2 else mid([p])[0])
        return out
    C=lambda i,u,v:kt(ur(i),u,v)                                                   # cord point, u minus = right
    run=lambda i0,i1,u,v,n=14:[kt(i,u,v) for i in np.linspace(ur(i0),ur(i1),n).astype(int)]
    def ball(c,r): v,f=blob((0,0,0),(1,1,1),14); return np.asarray(v)*r/1000+np.asarray(c),f
    def fib(P,r=1.05,arrow=26,end=True,body_=None):                                   # a nerve fibre with arrow heads in the direction of the impulse
        P=np.asarray(P,float); L=np.linalg.norm(np.diff(P,axis=0),axis=1).sum()*1000; V=curve(P,int(np.clip(L/2.2,10,150))); G=[tube(V,r*1.55/1000,10)]; s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(V,axis=0),axis=1))]*1000
        at=lambda t:np.array([np.interp(t,s,V[:,j]) for j in range(3)]); n=int(round(s[-1]/arrow)) if s[-1]>16 else 0
        for q in (np.arange(n)+.55)/max(n,1)*s[-1]: a,b=at(max(0,q-3.6)),at(min(s[-1],q+3.6)); G.append(tube(np.array([a,a*.99+b*.01,a*.45+b*.55,b]),np.array([1.9,3.7,2.0,.1])/1000,14))
        if end: G.append(ball(V[-1],r*2.2))
        return G
    RS=3.3
    def neuron(tr,o,text,fibres,cells,marks=()):   # cells: [(place, name)]
        G=[]; 
        for F in fibres: G+=fib(*F) if isinstance(F,tuple) else fib(F)
        for c,_ in cells: G.append(ball(c,RS))
        v,f=join(G); id=f'NV_y_{tr}_{o}'; add(id,f'{ORD[o]}-order neuron: {text}',v,f,COL[o]); EX[id]=[[n,*[round(float(x),5) for x in c],o] for c,n in cells]+[[n,*[round(float(x),5) for x in c],0] for c,n in marks]
    EX={}
    # ---------------------------------------------------------------- entry from the right side of the body
    def entry(lev):
        g=DG[lev]; i=seg(lev); k=kt(i,0,0); o=g-kt(int(np.abs(K[:,1]-g[1]).argmin()) if g[1]>K[-1][1] else len(K)-1,0,0); o=o*[1,0,1]; o/=np.linalg.norm(o); rec=g+o*.036+np.array([0,-.012,.004]); rt=[g*.62+C(i,-.95,-.52)*.38+np.array([0,.002,0]),C(i,-.95,-.52)] if lev[0]!='L' else [g*.9+C(i,-.95,-.52)*.1,g*.5+C(i,-.95,-.55)*.5,C(i,-.95,-.52)]
        return g,rec,i,rt
    gA,rA,iA,rtA=entry('C6'); gL,rL,iL,rtL=entry('L4')
    dA,dL=(gA,'Dorsal root ganglion (C6)'),(gL,'Dorsal root ganglion (L4)'); REC=lambda n='Receptor in skin, upper limb',m='Receptor in skin, lower limb':[(rA,n),(rL,m)]
    VPL=B([(17,-21.5,1.6)])[0]; VPM=B([(13.4,-20.6,2)])[0]; cV=[(VPL,'Ventral posterolateral nucleus (VPL)')]
    armC=B([(17.6,-21,4),(24.5,-21.5,18),(31,-26,38),(40,-27,54)]); legC=B([(17.6,-21.5,4),(22.5,-23.5,16),(18,-30,42),(6,-35,63)]); face=B([(13.8,-20.5,2.6),(22,-19,12),(31,-17,24),(54,-14,34)])
    third=lambda tr:neuron(tr,3,'VPL nucleus of thalamus → posterior limb of internal capsule → postcentral gyrus',[[VPL]+armC,[VPL]+legC],cV,[(armC[-1],'Postcentral gyrus: upper limb area'),(legC[-1],'Postcentral gyrus: lower limb area'),(armC[1],'Internal capsule, posterior limb')])
    # 1 posterior column - medial lemniscus
    nc,ng=B([(-3.6,-47,-63)])[0],B([(-1.4,-48,-64.5)])[0]
    neuron('dcml',1,'dorsal root ganglion → gracile and cuneate fasciculi (same side) → gracile and cuneate nuclei',[[rA,gA,*rtA,C(iA-6,-.44,-.62),*run(iA-12,c1+2,-.42,-.62,8),nc],[rL,gL,*rtL,C(iL-6,-.18,-.64),*run(iL-12,c1+2,-.15,-.66,20),ng]],[dA,dL],REC()+[(C((iA+c1)//2,-.42,-.62),'Cuneate fasciculus (T6 and above)'),(C(seg('T9'),-.15,-.66),'Gracile fasciculus (below T6)')])
    ml=B([(1.1,-38.4,-58),(1.2,-37.2,-54),(1.9,-34.6,-47),(4.4,-34.4,-38),(6.6,-33,-28),(9.4,-26.5,-16),(13,-24.5,-7)])+[VPL]
    neuron('dcml',2,'gracile and cuneate nuclei → internal arcuate fibres (cross) → medial lemniscus → VPL',[[nc]+B([(-3.4,-43.6,-62.4),(-1.2,-40.4,-61.2),(.6,-39,-60)])+ml,([ng]+B([(-2.2,-45,-64),(-1.4,-41,-63),(.4,-39.4,-61.6)])+ml[:2],1.05,30,False)],[(nc,'Cuneate nucleus'),(ng,'Gracile nucleus')],[(B([(0,-39.8,-61)])[0],'CROSSING: sensory decussation (medulla)'),(ml[4],'Medial lemniscus')]); third('dcml')
    # 2, 3 spinothalamic tracts
    def stt(tr,u,v,off,name,up):
        ce=[]; F1=[];F2=[]; top=B([(7.6+off,-40.4,-60),(8.6+off,-41.0,-52),(9+off,-39.2,-44),(9.6+off,-36.4,-34),(10.4+off,-32.3,-22),(11+off*.6,-28.3,-12),(15,-25,-4)])+[VPL]
        for r,g,i,rt,n in((rA,gA,iA,rtA,'C6'),(rL,gL,iL,rtL,'L4')):
            j=i-up; sg=C(j,-.42,-.42); ce.append((sg,'Substantia gelatinosa')); F1.append([r,g,*rt,C(i-up*.5,-.62,-.62),C(j,-.52,-.50),sg]); F2.append([sg,C(j-1,-.22,-.12),C(j-2,0,.20),C(j-4,u*.6,v*.8)]+run(j-8,c1+2,u,v,8 if n=='C6' else 20)+(top if n=='C6' else B([(7.6+off,-40.4,-60)])))
        neuron(tr,1,'dorsal root ganglion → posterolateral tract (Lissauer) → substantia gelatinosa, same side',F1,[dA,dL],REC(*(('Pain, temperature receptor, upper limb','Pain, temperature receptor, lower limb') if tr=='lstt' else ('Touch and pressure receptor, upper limb','Touch and pressure receptor, lower limb'))))
        neuron(tr,2,f'posterior horn → anterior white commissure (crosses) → {name} → spinal lemniscus → VPL',F2,[ce[0],ce[1]],[(C(iA-up-2,0,.20),'CROSSING: anterior white commissure'),(C(seg('T4'),u,v),name[0].upper()+name[1:]),(top[3],'Spinal lemniscus')]); third(tr)
    stt('lstt',.62,.30,0,'lateral spinothalamic tract',7); stt('astt',.42,.72,-.6,'anterior spinothalamic tract',12)
    # 4 trigeminal
    g5=DG['g5']; pr=B([(-9.4,-36.4,-31)])[0]; sp=B([(-5.8,-45.0,-64.5)])[0]; en=B([(-18.5,-26,-34),(-13.5,-32,-32.5)]); rc=g5+np.array([-.006,-.004,.045]); rj=g5+np.array([-.010,-.030,.034]); tl=B([(8.2,-33.4,-28),(10,-27.6,-14),(12,-23,-4)])+[VPM]
    neuron('ttl',1,'trigeminal ganglion → principal sensory nucleus (touch) and spinal nucleus (pain, temperature)',[[rc,g5,*en,pr],([rj,g5,*[x+np.array([0,-.0012,0]) for x in en],*B([(-9.6,-37.6,-35),(-9,-39.5,-42),(-8.2,-42,-50),(-7.1,-44,-58)]),sp],.9)],[(g5,'Trigeminal ganglion')],[(rc,'Face: touch (V1, V2, V3)'),(rj,'Face and teeth: pain, temperature'),(B([(-8.6,-41,-46)])[0],'Spinal tract of trigeminal nerve')])
    neuron('ttl',2,'trigeminal nuclei → cross → trigeminal lemniscus → VPM',[[pr]+B([(-4,-34.6,-31),(0,-34,-29.8),(4.6,-33.8,-29)])+tl,([sp]+B([(-2.4,-42,-61),(.8,-39.8,-58),(4,-38.2,-50),(6.4,-36.4,-40)])+tl[:1],.9,30,False)],[(pr,'Principal sensory nucleus (touch)'),(sp,'Spinal nucleus (pain, temp.)')],[(B([(0,-34,-29.8)])[0],'CROSSING: pons (touch)'),(B([(0,-40.4,-59)])[0],'CROSSING: medulla (pain, temperature)'),(tl[1],'Trigeminal lemniscus')])
    neuron('ttl',3,'VPM nucleus of thalamus → internal capsule → face area of postcentral gyrus',[[VPM]+face],[(VPM,'Ventral posteromedial nucleus (VPM)')],[(face[-1],'Postcentral gyrus: face area')])
    # 5, 6, 7 cerebellar tracts
    iC=seg('L2'); cl=C(iC,-.17,-.20)
    neuron('psc',1,'dorsal root ganglion → nucleus dorsalis (Clarke), same side',[[rL,gL,*rtL,C(iL-5,-.3,-.62),*run(iL-8,iC+3,-.22,-.62,3),cl]],[dL],[(rL,'Muscle spindle, tendon organ, joint')])
    neuron('psc',2,'nucleus dorsalis → posterior spinocerebellar tract (same side) → inferior peduncle → cerebellar cortex',[[cl,C(iC-3,-.55,-.28)]+run(iC-7,c1+2,-.84,-.30,20)+B([(-9,-45,-60),(-11,-43.6,-49),(-11.4,-44.6,-41),(-9,-52,-32),(-6,-66,-24)])],[(cl,'Nucleus dorsalis (Clarke)')],[(C(seg('T4'),-.84,-.30),'Posterior spinocerebellar: NO crossing'),(B([(-11.3,-44,-45)])[0],'Inferior cerebellar peduncle'),(B([(-6,-66,-24)])[0],'Cerebellar cortex, same side')])
    cl2=C(iL-4,-.30,-.24)
    neuron('asc',1,'dorsal root ganglion → base of the posterior horn (nucleus dorsalis)',[[rL,gL,*rtL,C(iL-2,-.62,-.5),cl2]],[dL],[(rL,'Muscle spindle, tendon organ, joint')])
    neuron('asc',2,'posterior horn → crosses → anterior spinocerebellar tract → superior peduncle → crosses back → cerebellar cortex',[[cl2,C(iL-6,0,.20),C(iL-9,.55,.18)]+run(iL-13,c1+2,.88,.14,20)+B([(9.6,-40.4,-58),(10.6,-37.4,-44),(11.4,-36.4,-32),(8.6,-38.6,-22),(5,-45,-22.5),(0,-54,-20),(-6,-63,-17)])],[(cl2,'Nucleus dorsalis (Clarke)')],[(C(iL-6,0,.20),'1st CROSSING: cord'),(B([(0,-54,-20)])[0],'2nd CROSSING: inside the cerebellum'),(C(seg('T4'),.88,.14),'Anterior spinocerebellar tract'),(B([(8.6,-38.6,-22)])[0],'Superior cerebellar peduncle'),(B([(-6,-63,-17)])[0],'Cerebellar cortex, same side')])
    ac=B([(-6,-45.4,-61)])[0]
    neuron('ccb',1,'dorsal root ganglion → cuneate fasciculus (same side) → accessory cuneate nucleus',[[rA,gA,*rtA,C(iA-6,-.52,-.60),*run(iA-12,c1+2,-.52,-.60,8),ac]],[dA],[(rA,'Muscle spindle, tendon organ, joint'),(C((iA+c1)//2,-.52,-.60),'Cuneate fasciculus')])
    neuron('ccb',2,'accessory cuneate nucleus → posterior external arcuate fibres → inferior peduncle → cerebellar cortex',[[ac]+B([(-8.4,-44.8,-56),(-10.6,-43.8,-50),(-12,-44.4,-42),(-11.4,-53,-34),(-16,-66,-28)])],[(ac,'Accessory cuneate nucleus')],[(B([(-11.7,-44,-45)])[0],'Inferior cerebellar peduncle: NO crossing'),(B([(-16,-66,-28)])[0],'Cerebellar cortex, same side')])
    # 8, 9, 10 other ascending tracts
    def ho(tr,lab):
        h=C(iA-3,-.40,-.22); neuron(tr,1,'dorsal root ganglion → posterior horn, same side',[[rA,gA,*rtA,C(iA-1,-.62,-.46),h]],[dA],[(rA,lab)]); return h
    h=ho('stec','Pain, temperature and touch receptors'); sc=B([(5.4,-33.6,-6.6)])[0]
    neuron('stec',2,'posterior horn → crosses → spinotectal tract → superior colliculus',[[h,C(iA-5,0,.20),C(iA-7,.40,.42)]+run(iA-11,c1+2,.60,.52,8)+B([(7,-39.4,-60),(7.4,-37.6,-46),(8.4,-34.6,-30),(8.4,-33.8,-16)])+[sc]],[(h,'Posterior horn neuron')],[(C(iA-5,0,.20),'CROSSING: cord'),(C((iA+c1)//2,.60,.52),'Spinotectal tract'),(sc,'Superior colliculus')])
    h=ho('sret','Pain receptors')
    neuron('sret',2,'posterior horn → spinoreticular tract (mostly uncrossed) → reticular formation',[[h,C(iA-6,-.55,.1)]+run(iA-10,c1+2,-.60,.40,8)+B([(-6,-40,-59),(-4.4,-38.8,-46),(-4,-36,-32),(-3.8,-31,-17)])],[(h,'Posterior horn neuron')],[(C((iA+c1)//2,-.60,.40),'Spinoreticular tract: mostly uncrossed'),(B([(-4.4,-38.8,-46)])[0],'Reticular formation of medulla'),(B([(-4,-36,-32)])[0],'Reticular formation of pons'),(B([(-3.8,-31,-17)])[0],'Reticular formation of midbrain')])
    h=ho('sol','Skin and proprioceptive organs'); io=B([(6,-35.2,-53)])[0]
    neuron('sol',2,'posterior horn → crosses → spino-olivary tract → inferior olivary nucleus',[[h,C(iA-5,0,.20),C(iA-7,.45,.5)]+run(iA-11,c1+2,.70,.70,8)+B([(6.6,-37,-61)])+[io]],[(h,'Posterior horn neuron')],[(C(iA-5,0,.20),'1st CROSSING: cord'),(C((iA+c1)//2,.70,.70),'Spino-olivary tract')])
    neuron('sol',3,'inferior olivary nucleus → crosses → inferior peduncle → cerebellar cortex (climbing fibres)',[[io]+B([(2.6,-37,-53),(0,-38,-52.6),(-5,-40.6,-51.6),(-10.4,-43.4,-48),(-12,-46,-41),(-12.4,-56,-33),(-15,-68,-29)])],[(io,'Inferior olivary nucleus')],[(B([(0,-38,-52.6)])[0],'2nd CROSSING: medulla'),(B([(-11.4,-44.4,-45)])[0],'Inferior cerebellar peduncle'),(B([(-15,-68,-29)])[0],'Cerebellar cortex')])
    # ---------------------------------------------------------------- descending tracts: from the left hemisphere to muscles of the right side
    def low(tr,levs,mus,w=''):    # interneuron and lower motor neuron
        F2=[];F3=[];c2=[];c3=[];m=[]
        for lv,mu in zip(levs,mus):
            i=seg(lv,.3); a=C(i,-.34,-.05); b=C(i+15,-.40,.42); g=DG[lv]; o=g-kt(int(np.abs(K[:,1]-g[1]).argmin()) if g[1]>K[-1][1] else len(K)-1,0,0); o=o*[1,0,1]; o/=np.linalg.norm(o); an=np.array([0,0,.004]); e=g+o*.042+np.array([0,-.016,.012]); F2.append(([a,C(i+7,-.30,.16),b],.85)); mid_=[g*.5+C(i+16,-.8,.9)*.5+an*.6] if lv[0]!='L' else [g*.45+C(i+16,-.8,.9)*.55+an*.6,g*.9+C(i+16,-.8,.9)*.1+an]
            F3.append([b,C(i+16,-.62,.98),*mid_,g+an+o*.003,g+o*.018+an*.6,e]); c2.append((a,f'Interneuron, grey matter ({lv})')); c3.append((b,f'Anterior horn cell, LMN ({lv})')); m.append((e,mu))
        neuron(tr,2,'interneuron in the grey matter of the cord',F2,c2); neuron(tr,3,'anterior horn cell (lower motor neuron) → anterior root and spinal nerve → muscle',F3,c3,m); return [x[0] for x in c2]
    pA=[(36,-19,55),(29,-17,40),(25.5,-14.5,20),(19.5,-10,8),(13.5,-15.5,-14),(10.5,-19,-22),(7,-24,-33),(4.4,-30.5,-44),(3.4,-33.6,-56),(2.9,-37.0,-62.5)]; pL=[(6,-26,64),(16,-23,42),(23.5,-19,20),(21.5,-17.5,8),(17.5,-17.5,-14),(12.5,-19,-22),(8.4,-24,-33),(5,-30.5,-44),(3.6,-33.6,-56),(2.9,-37.4,-63.5)]
    ce=low('lcst',['C7','L3'],['Muscles of the upper limb','Muscles of the lower limb']); cx=[C(c1+2,.18,-.05),C(c1+5,-.12,-.18),C(c1+9,-.45,-.30)]; mk=[(B([pA[2]])[0],'Internal capsule, posterior limb'),(B([(12.4,-16.6,-17)])[0],'Crus cerebri (midbrain)'),(B([(3.6,-33,-54)])[0],'Pyramid (medulla)')]
    neuron('lcst',1,'motor cortex (upper motor neuron) → internal capsule → pyramid → crosses → lateral corticospinal tract',[B(pA)+cx+run(c1+14,seg('C7',.3)-4,-.60,-.32,6)+[C(seg('C7',.3)-1,-.48,-.2),ce[0]],B(pL)+cx+run(c1+14,seg('L3',.3)-4,-.62,-.36,22)+[C(seg('L3',.3)-1,-.48,-.2),ce[1]]],[(B([pA[0]])[0],'Motor cortex: upper limb area'),(B([pL[0]])[0],'Motor cortex: lower limb area')],mk+[(cx[1],'CROSSING: decussation of pyramids'),(C(seg('T5'),-.62,-.36),'Lateral corticospinal tract')])
    ce=low('acst',['C8'],['Muscles: neck, trunk, proximal limb']); i=seg('C8',.3)
    neuron('acst',1,'motor cortex → internal capsule → pyramid → anterior corticospinal tract (same side) → crosses at its level',[B([(18,-20,66),(21,-20,44),(24.5,-17,20),(20.5,-13.5,8),(15.5,-16.5,-14),(11.5,-19,-22),(7.6,-24,-33),(4.6,-30.5,-44),(3.4,-33.6,-56),(2.6,-37,-63.5)])+[C(c1+3,.16,.60)]+run(c1+8,i-5,.16,.64,8)+[C(i-2,0,.24),ce[0]]],[(B([(18,-20,66)])[0],'Motor cortex: trunk area')],mk+[(C(i-2,0,.24),'CROSSING: at the segment where it ends'),(C((c1+i)//2,.16,.64),'Anterior corticospinal tract')])
    nf=B([(-6,-36,-42)])[0]; nh=B([(-1.4,-43.6,-55)])[0]; if_=B([(-3.4,-36.6,-40.4)])[0]; ih=B([(-2.2,-40.6,-52.4)])[0]
    hd_=[(51,-3,34),(36,-9,28),(25.5,-9,18),(17.5,-5.5,8),(11,-14,-14),(9.5,-18,-22),(6.4,-24,-33)]
    neuron('cbt',1,'face and tongue area of motor cortex → genu of internal capsule → crus cerebri → cross to the motor nuclei',[B(hd_+[(3,-30,-38),(0,-34,-40.2)])+[if_],(B(hd_[-1:]+[(4.4,-31,-45),(2.2,-36,-50.6),(0,-38.6,-51.6)])+[ih],.95,30)],[(B([hd_[0]])[0],'Motor cortex: face, tongue')],[(B([hd_[2]])[0],'Internal capsule, genu'),(B([(0,-34,-40.2)])[0],'CROSSING: pons (lower face)'),(B([(0,-38.6,-51.6)])[0],'CROSSING: medulla (tongue)')])
    neuron('cbt',2,'interneuron beside the motor nucleus',[([if_,nf],.8,99),([ih,nh],.8,99)],[(if_,'Interneuron (pons)'),(ih,'Interneuron (medulla)')])
    neuron('cbt',3,'motor nucleus of the cranial nerve (lower motor neuron) → cranial nerve → muscle',[[nf]+B([(-3,-40.4,-40),(-1.4,-41,-37.6),(-3.6,-40,-36),(-8.6,-36.6,-41),(-12.2,-35,-46.6),(-26,-25,-43),(-38,-12,-50),(-46,6,-56)]),[nh]+B([(-3.4,-39,-55.4),(-5.9,-34,-55),(-13.5,-28.5,-57.5),(-20,-14,-66),(-14,14,-68)])],[(nf,'Motor nucleus of facial nerve (VII)'),(nh,'Nucleus of hypoglossal nerve (XII)')],[(B([(-46,6,-56)])[0],'Lower facial muscles'),(B([(-14,14,-68)])[0],'Muscles of the tongue')])
    def des(tr,cell,cn,Pb,u,v,lv,mu,txt,marks,cross=None):
        ce=low(tr,lv,mu); F=[]
        for n,l in enumerate(lv): j=seg(l,.3); F.append([B([cell])[0]]+B(Pb)+run(c1+4,j-4,u,v,8 if l[0]=='C' else 22)+[C(j-1,u*.8,v*.6),ce[n]])
        neuron(tr,1,txt,F,[(B([cell])[0],cn)],[(B([p])[0],t) for p,t in marks]+[(C((c1+seg('C6'))//2,u,v),cross)])
    des('rub',(4.4,-21,-9.6),'Red nucleus (left)',[(1.6,-19.6,-11.2),(-1.6,-20.6,-13.4),(-6,-26,-21),(-8.6,-34,-36),(-8.6,-39,-52),(-7,-41.6,-62)],-.72,-.10,['C7'],['Flexor muscles of the upper limb'],'red nucleus → crosses at once → rubrospinal tract',[((0,-20,-12.2),'CROSSING: ventral tegmental (midbrain)')],'Rubrospinal tract')
    des('tec',(4.6,-33,-6.4),'Superior colliculus (left)',[(3.4,-27,-9),(0,-25,-10.4),(-1.4,-29,-19),(-1.6,-37,-36),(-1.6,-41,-52),(-1.4,-41,-63)],-.18,.78,['C4'],['Muscles that turn the head and neck'],'superior colliculus → crosses → tectospinal tract',[((0,-25,-10.4),'CROSSING: dorsal tegmental (midbrain)')],'Tectospinal tract')
    des('ves',(-7.6,-40.4,-41),'Lateral vestibular nucleus (right)',[(-7,-39.6,-48),(-5.6,-38.6,-58),(-4.4,-38.6,-65)],-.40,.80,['C7','L3'],['Extensor muscles of the upper limb','Extensor muscles of the lower limb'],'lateral vestibular nucleus → vestibulospinal tract, same side',[],'Vestibulospinal tract: NO crossing')
    des('prs',(-3.4,-34.6,-32),'Reticular formation of pons (right)',[(-3,-37.4,-44),(-2.4,-39.6,-56),(-2.2,-39.6,-65)],-.20,.56,['C7','L3'],['Muscles of the trunk, upper limb','Muscles of the lower limb'],'pontine reticular formation → anterior column, mostly same side',[],'Pontine reticulospinal: mostly uncrossed')
    des('mrs',(-4.4,-39.2,-49),'Reticular formation of medulla (right)',[(-4.6,-40.4,-57),(-4.4,-40.6,-65)],-.52,.06,['C7','L3'],['Muscles of the trunk, upper limb','Muscles of the lower limb'],'medullary reticular formation → lateral column, crossed and uncrossed',[],'Medullary reticulospinal tract')
    t1=seg('T1'); lh=C(t1,-.44,-.02); gT=DG['T1']; sx=kt(seg('C3'),0,0)+np.array([-.024,0,.030]); st=gT+np.array([-.001,-.004,.026])
    neuron('hyp',1,'hypothalamus → brain stem (lateral tegmentum) → lateral horn of T1, same side',[B([(-3,-3.4,-9.6),(-4.6,-14,-10),(-8,-31,-21),(-9,-37,-38),(-8,-41,-54),(-6.6,-41.6,-63)])+run(c1+4,t1-3,-.74,-.02,10)+[lh]],[(B([(-3,-3.4,-9.6)])[0],'Hypothalamus')],[(B([(-9,-38.4,-44)])[0],'Lateral medulla: NO crossing')])
    neuron('hyp',2,'lateral horn of T1 (preganglionic) → sympathetic trunk → superior cervical ganglion',[[lh,C(t1+1,-.62,.9),gT+np.array([0,0,.006]),st,st*.5+sx*.5+np.array([-.002,0,.002]),sx]],[(lh,'Lateral horn, T1 (ciliospinal centre)')],[(st,'Sympathetic trunk (apex of the lung)')])
    neuron('hyp',3,'superior cervical ganglion (postganglionic) → plexus of internal carotid artery → dilator pupillae',[[sx]+B([(-27,-17,-60),(-22,-13,-46),(-13,-5,-39),(-11.5,6,-34),(-17,22,-34),(-27,47,-37),(-31,68,-37)])],[(sx,'Superior cervical ganglion')],[(B([(-12,-1,-37)])[0],'Internal carotid artery, cavernous sinus'),(B([(-31,69,-37)])[0],'Dilator pupillae, upper eyelid')])
    # ---------------------------------------------------------------- special senses
    LG=B([(22.4,-24.6,-5.6)])[0]; rtN=(-28,49.5,-37); rtT=(34,49.8,-37); bn=B([(-27.6,51.6,-37)])[0]; bt=B([(34.6,51.8,-37)])[0]; gn=B([rtN])[0]; gt=B([rtT])[0]
    neuron('vis',1,'bipolar cell of the retina (rods and cones are the receptors)',[([B([(-27,55.5,-37)])[0],bn,gn],.8,99),([B([(35.4,55.5,-37)])[0],bt,gt],.8,99)],[(bn,'Bipolar cell'),(bt,'Bipolar cell')],[(B([(-27,55.8,-37)])[0],'Nasal retina, right eye'),(B([(35.4,55.8,-37)])[0],'Temporal retina, left eye')])
    neuron('vis',2,'ganglion cell of the retina → optic nerve → chiasm (nasal fibres cross) → optic tract → lateral geniculate body',[[gn]+B([(-24,40,-33.6),(-12,19,-22.6),(-3.4,7.6,-19.6),(1.4,4.6,-19.2),(9.6,-3,-17.6),(16,-13,-14.4),(20.6,-20.5,-9.6)])+[LG],[gt]+B([(27,40,-33.6),(13.6,19,-22.6),(5.6,7,-19.6),(9,1,-18.6),(15.4,-12,-14.8)])],[(gn,'Ganglion cell, right eye'),(gt,'Ganglion cell, left eye')],[(B([(0,5.4,-19.4)])[0],'CROSSING: optic chiasm (nasal fibres only)'),(B([(12.8,-8,-16)])[0],'Optic tract')])
    neuron('vis',3,'lateral geniculate body → optic radiation → visual cortex (calcarine sulcus)',[[LG]+B([(29,-26,-1),(33.4,-42,5),(28,-64,9.6),(15,-82,8),(6,-91,6)]),[LG]+B([(29,-14,-9),(36,-16,-11),(39.4,-34,-6),(33,-60,-1),(17,-80,-1),(6,-89,-1.6)])],[(LG,'Lateral geniculate body')],[(B([(6,-91,6)])[0],'Cuneus (lower half of the field)'),(B([(6,-89,-1.6)])[0],'Lingual gyrus (upper half of the field)'),(B([(36.4,-15.6,-11)])[0],"Meyer's loop")])
    sg_=B([(-37,-14,-49)])[0]; cn=B([(-12.8,-42,-45.6)])[0]; ic=B([(5.6,-38.4,-10.8)])[0]; icr=B([(-5.6,-38.4,-10.8)])[0]; mg=B([(16.2,-26.6,-5.9)])[0]
    neuron('aud',1,'spiral ganglion → cochlear nerve → cochlear nuclei, same side',[[B([(-43,-11,-49)])[0],sg_]+B([(-28,-26,-46),(-16,-38,-46)])+[cn]],[(sg_,'Spiral ganglion')],[(B([(-43,-11,-49)])[0],'Hair cells of the organ of Corti')])
    so=B([(6.8,-34.6,-38.8)])[0]; sor=B([(-7,-34.8,-38.8)])[0]
    neuron('aud',2,'cochlear nuclei → trapezoid body (most cross) → superior olivary nucleus of both sides',[[cn]+B([(-9.6,-37.6,-41),(-4,-33.6,-40.6),(0,-33.2,-40.2),(3.6,-33.6,-39.6)])+[so],([cn]+B([(-10,-37.6,-41)])+[sor],.7,60)],[(cn,'Cochlear nuclei')],[(B([(0,-33.2,-40.2)])[0],'CROSSING: trapezoid body (pons)')])
    neuron('aud',3,'superior olivary nucleus → lateral lemniscus → inferior colliculus (relay) → its brachium → medial geniculate body',[[so]+B([(8.6,-35.6,-31),(8.8,-36,-23),(7.4,-37.6,-15)])+[ic]+B([(8.4,-37,-9),(12,-33.4,-7.6)])+[mg],([sor]+B([(-8.6,-35.6,-31),(-8.8,-36,-23),(-7.4,-37.6,-15)])+[icr],.7,34)],[(so,'Superior olivary nucleus'),(sor,'Superior olive, same side')],[(B([(8.8,-36,-24)])[0],'Lateral lemniscus'),(ic,'Inferior colliculus'),(icr,'Uncrossed fibres')])
    ac_=B([(24,-26,-5),(32,-25,0),(40,-22,7),(47,-20,9.6)]); neuron('aud',4,'medial geniculate body → acoustic radiation → transverse temporal gyrus',[[mg]+ac_],[(mg,'Medial geniculate body')],[(ac_[-1],'Auditory cortex (BA 41, 42)')])
    ob=B([(-3.2,42,-35)])[0]
    neuron('olf',1,'olfactory receptor neuron in the nasal mucosa → cribriform plate → olfactory bulb',[[B([(-3.6,43,-52)])[0],B([(-3.4,43,-43)])[0],ob]],[(B([(-3.6,43,-49)])[0],'Olfactory receptor neurons')])
    neuron('olf',2,'mitral cell of the olfactory bulb → olfactory tract → lateral stria → primary olfactory cortex',[[ob]+B([(-3.6,38,-34.4),(-6,26,-31),(-9.4,13,-20.4),(-14,10,-19.2),(-20,7,-19.6),(-25,3,-21.4)])],[(ob,'Mitral cells (olfactory bulb)')],[(B([(-6,26,-31)])[0],'Olfactory tract'),(B([(-25,3,-21.4)])[0],'Primary olfactory cortex: NO thalamus')])
    gg=B([(-33,-18,-42)])[0]; ig=B([(-29,-26,-58)])[0]; ns=B([(-4.8,-41.6,-47)])[0]; vr=B([(-13.4,-20.6,2)])[0]
    neuron('gus',1,'ganglia of VII (front two thirds of the tongue), IX (back third), X (epiglottis) → solitary nucleus',[[B([(-10,30,-66)])[0],B([(-24,8,-60)])[0],gg]+B([(-24,-27,-44.6),(-13.4,-36,-47)])+[ns],[B([(-10,12,-70)])[0],B([(-22,-6,-68)])[0],ig]+B([(-18.5,-35.5,-51),(-10.4,-40,-49.8)])+[ns]],[(gg,'Geniculate ganglion (VII)'),(ig,'Inferior ganglion of IX')],[(B([(-10,30,-66)])[0],'Taste buds, front two thirds'),(B([(-10,12,-70)])[0],'Taste buds, back third')])
    neuron('gus',2,'solitary nucleus (upper part) → central tegmental tract (same side) → VPM',[[ns]+B([(-4.6,-38.4,-40),(-4.8,-35.4,-30),(-5.4,-30,-17),(-8.6,-24.4,-6)])+[vr]],[(ns,'Solitary nucleus (upper part)')],[(B([(-4.8,-35.4,-30)])[0],'Central tegmental tract: same side')])
    neuron('gus',3,'VPM nucleus of thalamus → internal capsule → taste cortex (insula and frontal operculum)',[[vr]+B([(-20,-16,7),(-27,-8,12),(-35,4,9),(-42,9,10)])],[(vr,'Ventral posteromedial nucleus (VPM)')],[(B([(-42,9,10)])[0],'Taste cortex: insula, frontal operculum')])
    vg=B([(-29,-26,-44)])[0]; vn=B([(-7,-41,-42)])[0]; vp=B([(16,-20.4,-.4)])[0]
    neuron('vsn',1,'vestibular ganglion → vestibular nerve → vestibular nuclei (some fibres straight to the cerebellum)',[[B([(-38,-26,-44)])[0],vg]+B([(-16,-38,-45)])+[vn],([B([(-15,-39,-44.6)])[0]]+B([(-12.4,-45,-40),(-8,-52,-38),(-3,-50,-38)]),.75,40)],[(vg,'Vestibular ganglion')],[(B([(-38,-26,-44)])[0],'Semicircular ducts, utricle, saccule'),(B([(-3,-50,-38)])[0],'Flocculonodular lobe')])
    neuron('vsn',2,'vestibular nuclei → both sides → thalamus (ventral posterior nuclei)',[[vn]+B([(-2.4,-39.6,-38),(1.6,-38,-34),(4.6,-34.6,-26),(7.6,-29,-14),(12.4,-23.4,-5)])+[vp]],[(vn,'Vestibular nuclei')],[(B([(0,-38.8,-36)])[0],'CROSSING: pons (both sides)')])
    neuron('vsn',3,'thalamus → internal capsule → vestibular cortex (parieto-insular, near the face area)',[[vp]+B([(23,-20,9),(32,-22,17),(44,-24,20)])],[(vp,'Ventral posterior nuclei')],[(B([(44,-24,20)])[0],'Vestibular cortex (parieto-insular)')])
    return EX
