"""Armadura de ferro do nautilo, final: o elmo de cruzado (8) sem a aba que acompanhava o corpo. O elmo acaba reto na boca da concha. Gera ferro-10.png."""
import ferro1
from ferro1 import *
def boca(a):                                                # tudo que passa de z=8 some; ate ali a chapa vai inteira
    a=a.copy()
    for (u,v),(w,h),o,di,dj,n in faces(NAUTILO[1]):
        for j in range(h):
            for i in range(w):
                p=o+di*(i+.5)+dj*(j+.5)
                if abs(n[1])<.5: a[v+j,u+i]=p[2]<8 and n[2]<.5
                elif p[2]>8: a[v+j,u+i]=False
    return a
if __name__=='__main__':
    ferro1.AL=boca(AL);a=armadura(8);Image.fromarray(a).save('ferro-10.png')
    vivo=Image.open('vivo.png');F=lambda s,b=1:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
    W,H=1300,960;o=Image.fromarray(np.linspace([104,150,164],[62,104,122],H)[:,None].repeat(W,1).astype(np.uint8));d=ImageDraw.Draw(o)
    def cola(m,cx,cy): o.paste(m,(int(cx-m.width/2),int(cy-m.height/2)),m)
    for i,(n,t) in enumerate([(8,'antes'),(10,'depois')]):
        im=Image.open(f'ferro-{n}.png');cx=325+i*650;d.text((cx,38),t,font=F(27),fill='white',anchor='mm')
        cola(junto(vivo,im,140,20,19),cx,330);cola(junto(vivo,im,90,4,12),cx-155,770);cola(junto(vivo,im,45,25,10),cx+155,770)
    o.save('ferro-final.png')
