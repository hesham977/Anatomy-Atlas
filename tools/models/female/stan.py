from gpk import *
f='female_reproductive_system.glb';M=raw(f);L=load(f);P=[]
MP={'Uterus_CutAway':'uts','UterusVagina':'utw','Bartholin':'bar','Bulb':'bul','Crus':'cli','Ischiocav':'isc','Broad':'brl','Fallop':'tub','Ovaries_Edit':'ova','Sacrum':'sac','RoundL':'rnd','Puboanalis':'pua','Hymenal':'lab','illio':'ili','Pubococ':'pco','Bladder':'bla','Superficial':'stp','Deep':'dtp','Pelvis':'hip','Tendin':'ten','Merged':'rec'}
for n,m in L:
    i=next(v for k,v in MP.items() if n.startswith(k));mt=m.visual.material.name;lb,cc=comps(m);k=np.bincount(lb)
    if i=='lab':
        r=lb==k.argsort()[-2]
        # the caruncles sit in the back part between the two folds
        P.append(('uro',mt)+sub(m,r));P.append(('lab',mt)+sub(m,~r))
    elif i=='hip':
        r=lb==np.array([j for j in range(len(k)) if k[j]<3000])[0];P.append(('sym',mt)+sub(m,r));P.append(('hip',mt)+sub(m,~r))
    else: P.append((i,mt)+sub(m,np.ones(len(m.faces),bool)))
T=tex(M,'fp-',{'int':'Large_intestine_M','lig':'Round_ligament_M','hip':'Pelvis_M','mus':'MUSCLES','bla':'Bladder_M','lab':'Labia_minora_M','ova':'Ovaries_M','sac':'Sacrum_M','brl':'Broad_ligament_M','ves':'VestibulCrusBatholin','ute':'Uterus_and_vagina_M.001'})
B=['hip','sym','sac'];al=[p[0] for p in P]
print(model(f,P,T,[(0,5),(180,5),(-90,5),(90,5),(0,-75),(0,80),(40,10),(-40,10)],[B,['uts'],[a for a in dict.fromkeys(al) if a not in B+['uts']]],'fpelv'))
