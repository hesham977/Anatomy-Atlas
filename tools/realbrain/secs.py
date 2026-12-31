from gr import *
S={}   # id: (picture)
rot=lambda a:a[::-1,::-1]
S['rm1']=rot(win(ax1(-56,-14,14,-52,-28),58,150,1))
S['rm2']=rot(win(ax1(-50,-14,14,-54,-24),58,150,1))
S['rp1']=rot(win(ax1(-42,-24,24,-54,-12),58,140,1))
S['rp2']=rot(win(ax1(-30,-22,22,-56,-10),58,140,1))
S['rmb1']=rot(win(ax1(-17,-22,22,-46,-8),58,150,1))
S['rmb2']=rot(win(ax1(-10,-25,25,-40,6),58,165,1))
if __name__=='__main__':
    for i,k in enumerate(S): grid(S[k],f'q{i}.png',50,3 if S[k].shape[1]<300 else 2.2);print(k,S[k].shape)
    for n,(a,b) in enumerate([(0,1),(2,3),(4,5)]):
        A=Image.open(f'q{a}.png');B=Image.open(f'q{b}.png');C=Image.new('RGB',(A.width+B.width,max(A.height,B.height)));C.paste(A,(0,0));C.paste(B,(A.width,0));C.save(f'qq{n}.png')
S={}
S['rcb']=rot(win(ax1(-33,-57,57,-98,-10),58,None,.9))
S['rcor']=win(cor(-2,-72,72,-50,80),58,None,.9)
S['rcor2']=win(cor(-22,-72,72,-50,80),58,None,.9)
S['rax']=win(ax2(4,-75,75,-105,72),58,None,.9)
