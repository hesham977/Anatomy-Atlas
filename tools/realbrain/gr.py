import numpy as np;from PIL import Image,ImageDraw,ImageFont
z=np.load('p100.npz');ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',18)
def sag(x,y0,y1,z0,z1): 
    s=z['sa'][list(z['sak']).index(x)];return s[int((z0+72)*10):int((z1+72)*10),int((y0+134)*10):int((y1+134)*10)][::-1]
def ax1(k,x0,x1,y0,y1): s=z['a1'][list(z['a1k']).index(k)];return s[int((y0+105)*10):int((y1+105)*10),int((x0+62)*10):int((x1+62)*10)][::-1]
def ax2(k,x0,x1,y0,y1): s=z['a2'][list(z['a2k']).index(k)];return s[int((y0+134)*10):int((y1+134)*10),int((x0+98)*10):int((x1+98)*10)][::-1]
def cor(k,x0,x1,z0,z1): s=z['co'][list(z['cok']).index(k)];return s[int((z0+72)*10):int((z1+72)*10),int((x0+98)*10):int((x1+98)*10)][::-1]
def win(a,lo=55,hi=None,g=.9):
    a=a.astype('f4');hi=hi or np.percentile(a[a>70],99);return (np.clip((a-lo)/(hi-lo),0,1)**g*255).astype('u1')
def grid(a,f,st=100,sc=1):
    im=Image.fromarray(a).convert('RGB').resize((int(a.shape[1]*sc),int(a.shape[0]*sc)));d=ImageDraw.Draw(im)
    for i in range(0,a.shape[1],st): d.line([(i*sc,0),(i*sc,im.height)],fill=(90,140,60));d.text((i*sc+2,2),str(i),fill=(255,255,0),font=ft)
    for i in range(0,a.shape[0],st): d.line([(0,i*sc),(im.width,i*sc)],fill=(90,140,60));d.text((2,i*sc+2),str(i),fill=(255,255,0),font=ft)
    im.save(f)
