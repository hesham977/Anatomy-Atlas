from parts import *
def build():
    X0=-.7; occ=fine('skull','Occipital'); c1=fine('atlas','tlas'); c2=fine('axis','xis'); c3=fine('cerv','Third cerv'); P={}
    for ax,s,o in((0,1,-42),(0,-1,41),(1,-1,1590)): n=np.zeros(3); n[ax]=s; p=np.zeros(3); p[ax]=o; occ=cutp(occ,n,p)
    P['occ']=cutp(occ,[0,0,1],[0,0,-52]); P['occp']=cutp(cutp(occ,[0,0,-1],[0,0,-52]),[0,0,1],[0,0,-80])
    P['c1']=cutp(c1,[0,0,1],[0,0,-40]); P['c1p']=cutp(c1,[0,0,-1],[0,0,-40]); P['c2']=cutp(c2,[0,0,1],[0,0,-38]); P['c2p']=cutp(c2,[0,0,-1],[0,0,-38]); P['c3']=c3
    P['tl']=band([(-11.6,1549,-25.8,7.5,2.2),(-8.6,1549.3,-29.6,7.5,2.3),(X0,1550,-32.4,9,2.4),(7.2,1549.3,-29.6,7.5,2.3),(10.2,1549,-25.8,7.5,2.2)],(0,1,0),50,k=5)
    P['lb']=sdf.join([band([(X0,1552.5,-33.2,6,1.5),(X0,1558,-30.6,5.5,1.4),(X0,1563,-26.6,6,1.3),(X0,1568.6,-22.4,8,1.2)],k=5),band([(X0,1547.6,-33.2,6,1.5),(X0,1542,-31.6,5.5,1.4),(X0,1534,-30.4,6.5,1.2)],k=5)])
    P['al']=sdf.join([sdf.tube([(X0+s*2.9,1555.2,-27),(X0+s*7,1557.4,-27.6),(X0+s*12.6,1560.3,-28)],[2.3,2.2,2.6],16) for s in(-1,1)])
    P['ap']=band([(X0,1557,-25.3,2.6,1.6),(X0,1561,-23.8,3.4,1.4),(X0,1565.6,-22.4,6,1.2)],k=3)
    P['tec']=band([(X0,1530,-30.6,13,1.),(X0,1536,-32.4,14,1.),(X0,1543,-34.6,15,1.1),(X0,1551,-35.6,17,1.1),(X0,1559,-32.4,19,1.1),(X0,1566,-26.6,19,1.1),(X0,1572,-22.4,17,1.),(X0,1577,-19.2,15,.9)],n=50,m=70,k=13)
    P['aao']=sheet2([(-15,1555.2,-19),(-8,1555.6,-16.6),(X0,1555,-15.2),(7,1555.6,-16.6),(13.6,1555.2,-19)],[(-14,1563.2,-18.5),(-8,1565.5,-17.8),(X0,1566.2,-17.6),(7,1565.5,-17.8),(12.6,1563.2,-18.5)],1.2,bulge=(0,0,.8))
    P['pao']=sheet2([(-17.5,1553,-42),(-14,1552,-47),(-8,1551.2,-52),(X0,1551,-54.2),(7,1551.2,-52),(12.8,1552,-47),(16.2,1553,-42)],[(-17,1560.6,-45),(-14.5,1561,-51.5),(-8.5,1561.2,-58),(X0,1561.3,-60.4),(7.2,1561.2,-58),(13,1561,-51.5),(15.6,1560.6,-45)],1.1,n=90)
    P['all']=band([(X0,1523.5,-12.6,14,1.4),(X0,1530,-13.4,12,1.4),(X0,1537,-15.2,10,1.4),(X0,1542.4,-12.6,8,1.4),(X0,1546.5,-11.2,6,1.3)],k=7)
    def caps(A,B,gap,r,flt):
        ka,kb=patch(A,B,gap); pts=np.vstack([A.triangles_center[ka],B.triangles_center[kb]]); o=[]
        for s in(-1,1):
            q=pts[(pts[:,0]-X0)*s>0]; q=q[flt(q,s)]; print('joint',s,len(q),q.min(0).round(),q.max(0).round()); o.append(capsule(q,r))
        return sdf.join(o)
    P['cao']=caps(occ,c1,4.2,2.1,lambda q,s:(np.abs(q[:,0]-X0)>8)&(q[:,2]<-17))
    P['caa']=caps(c1,c2,4.2,2.1,lambda q,s:(np.abs(q[:,0]-X0)>8.5)&(q[:,2]<-16))
    va=sdf.join(raw('vertebral artery$','arterial')); P['va']=cutp(cutp(va,[0,1,0],[0,1512,0]),[0,-1,0],[0,1580,0])
    return P
COL=dict(occ='#e6dcc6',occp='#d9cba8',c1='#7db7ea',c1p='#a9cdec',c2='#f3c553',c2p='#f6dc98',c3='#efe6d2',tl='#dd5349',lb='#f0a08a',al='#58bb77',ap='#b58fd6',tec='#4aa3e2',aao='#ee9a3d',pao='#e8c14a',all='#57c7a5',cao='#c9d6e2',caa='#9fd0dd',va='#d2403a')
if __name__=='__main__':
    P=build(); print({k:len(m.faces) for k,m in P.items()}); C=lambda hide:[(m,COL[k]) for k,m in P.items() if k not in hide]; c=(X0:=-.7,1548,-35)
    H=['occp','c1p','c2p','pao','tec']; I=[render(C(H+['va']),180,8,c,36,title='cruciform'),render(C(['occp','c1p','c2p','pao','va']),180,8,c,36,title='tectorial'),render(C([]),180,5,c,42,title='all behind'),render(C([]),0,2,c,42,title='front'),render(C(H+['tl','lb']),180,8,c,30,title='alar apical'),
     render([(cutp(m,[1,0,0],[-.7,0,0]),COL[k]) for k,m in P.items() if k!='va'],-90,0,c,34,title='sagittal')]; sheet(I,'/tmp/m1.jpg')
