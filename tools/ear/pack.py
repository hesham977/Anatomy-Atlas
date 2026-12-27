import pickle,numpy as np,sys
sys.path.insert(0,'/home/claude/w/Anatomy-Atlas/tools/models'); from sdf import pack
P=pickle.load(open('/home/claude/ear/P.pkl','rb')); near=lambda k,p: (lambda v:tuple(v[np.linalg.norm(v-np.array(p,float),axis=1).argmin()]))(P[k].vertices)
c=lambda k:P[k].vertices.mean(0)
A={'eac':near('eac',(-13,0,5)),'drum':near('drum',(-3.5,-6,6)),'mal':near('mal',(-2.5,4.5,4)),'inc':near('inc',(-4.5,3.5,0)),'sta':near('sta',(-.6,0,1)),'tymp':near('tymp',(4,2,9)),'antr':near('antr',(-9,9,-6)),'cells':near('cells',(-12,10,-10)),
 'vest':near('vest',(1,.5,.5)),'acan':near('acan',(2.5,9.8,-1)),'pcan':near('pcan',(1.5,1,-10)),'lcan':near('lcan',(-3.4,3,-3.5)),'crus':near('crus',(4.6,3,-5.5)),'sv':near('sv',(6,0,5.6)),'st':near('st',(5,-4.5,3)),
 'iam':near('iam',(17,3.5,1)),'cvn':near('cvn',(13.5,0,1.5)),'cocn':near('cocn',(8.5,-.6,2)),'vesn':near('vesn',(8,2.6,-.5)),'fac':near('fac',(-3,-10,-4)),'chor':near('chor',(-4,-4,-1)),'ica':near('ica',(11,-9,14)),'dura':near('dura',(-10,14,5)),'bone':near('bone',(-15,-25,-10))}
pack('earreal',[(k,P[k],A[k]) for k in A])
