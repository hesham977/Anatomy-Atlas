from parts import *
from scipy.spatial.transform import Rotation as Ro
O=['First','Second','Third','Fourth','Fifth','Sixth','Seventh','Eighth','Ninth','Tenth','Eleventh','Twelfth']
def build():
    P={}; R=Ro.from_euler('yx',[-32,44],degrees=True).as_matrix()   # turned to the side and tipped forwards: the upper surface and one side are seen
    def put(m,k,x,y,s):
        c=m.bounds.mean(0); m=m.copy(); m.vertices=((m.vertices-c)*s)@R.T; m.vertices-=m.bounds.mean(0); m.vertices+=[x,y,0]; P.setdefault(k,[]).append(m)
    for i in range(7): put(fine('atlas','tlas') if i==0 else fine('axis','xis') if i==1 else fine('cerv',O[i]+' cerv'),['c1','c2','ct','ct','ct','ct','c7'][i],(i-3)*80,112,1.4)
    for i in range(12): put(fine('thor',O[i]+' thor'),['t1']+['tt']*7+['t9','t10','t11','t12'],0,0,1) if 0 else put(fine('thor',O[i]+' thor'),(['t1']+['tt']*7+['t9','t10','t11','t12'])[i],(i%6-2.5)*93,34 if i<6 else -40,1.18)
    for i in range(5): put(fine('lumb',O[i]+' lumb'),'lt' if i<4 else 'l5',(i-2)*112,-124,1.15)
    return {k:sdf.join(v) for k,v in P.items()}
COL=dict(c1='#ee8d3d',c2='#f0a860',ct='#7db7ea',c7='#e8743b',t1='#d95f8a',tt='#f3d58a',t9='#e58bb0',t10='#c9507c',t11='#b58fd6',t12='#9670c4',lt='#7fcf9b',l5='#dd5349')
if __name__=='__main__':
    P=build(); print({k:len(m.faces) for k,m in P.items()}); cv2.imwrite('/tmp/m3.jpg',render([(m,COL[k]) for k,m in P.items()],0,0,(0,0,0),300,W=1300))
