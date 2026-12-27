from show import *; from br import *
def scn(Bx,s,d,ctr,rad,ex=[]): 
    P_=Bx.P(s+r' (seventh|eighth|ninth|tenth|eleventh) rib$','#e6dcc6')+Bx.P(s+r' (sixth|seventh|fifth) costal cartilage','#9fc4dd')+ex
    return ax(scene(P_,np.array(d,float),np.array(ctr,float),rad,700),np.array(d,float),np.array(ctr,float),rad,700)
if __name__=='__main__':
    for x in B.X:
        if re.search(r'Right (seventh|eighth|ninth|tenth) rib$',x['n']):
            v=B.m(x)[0]; e=v[v[:,2]>v[:,2].max()-12]; print(x['id'],x['n'],v.min(0).round(),v.max(0).round(),'front end',e.mean(0).round(1),e.min(0).round(1),e.max(0).round(1))
    v=B.m('Right seventh costal cartilage')[0]
    for y in range(1185,1265,10): k=np.abs(v[:,1]-y)<3; print(y,v[k].min(0).round(1),v[k].max(0).round(1))
    grid('/tmp/cc.png',[scn(B,'Right',(-.5,0,1),(-90,1190,60),90),scn(B,'Right',(-1,0,.3),(-90,1190,60),90)],2)
