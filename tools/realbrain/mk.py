exec(open('/tmp/w99/mri/secs.py').read().replace("__name__=='__main__'","False").split("S={}\nS['rcb']")[0])
K=dict(S);exec("S={}\nS['rcb']"+open('/tmp/w99/mri/secs.py').read().split("S={}\nS['rcb']")[1]);K.update(S)
K['rsag']=win(sag(-1,-97,5,-72,8));K['rmid']=win(sag(-1,-105,72,-72,80))
import os,json;from PIL import ImageFilter
out='/home/claude/n1/ana/data-les/real';os.makedirs(out,exist_ok=True);D={}
for k,a in K.items():
    im=Image.fromarray(a);w,h=im.size;f=3 if w<=300 else 2.2 if w<=500 else 1.25 if w<1200 else 1
    if f!=1: im=im.resize((round(w*f),round(h*f)),Image.LANCZOS)
    im.save(f'{out}/{k}.webp',quality=84,method=6);D[k]=[w,h];print(k,im.size,os.path.getsize(f'{out}/{k}.webp'))
grid(K['rmid'],'m.png',100,.95)
