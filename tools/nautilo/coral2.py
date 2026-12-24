"""Nautilo zumbi com corais, final: a 1 (recife vivo) com um tubo azul a menos nas costas (pedido do Gabriel). Gera coral-4.png."""
import coral1
from coral1 import *
_apara=coral1.apara
def apara(s,m=None):
    r=_apara(s,m)
    if s is TUFO['azul','',0]: r=r.copy();r[:,8:]=0          # sai o tubo baixinho, colado no coral vermelho
    return r
coral1.apara=apara
if __name__=='__main__':
    Image.fromarray(faz('1')).save('coral-4.png')
    F=lambda s,b=1:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
    W,H=1300,900;o=Image.fromarray(np.linspace([104,150,164],[62,104,122],H)[:,None].repeat(W,1).astype(np.uint8));d=ImageDraw.Draw(o)
    def cola(m,cx,cy): o.paste(m,(int(cx-m.width/2),int(cy-m.height/2)),m)
    for i,(n,t) in enumerate([('1','antes'),('4','depois')]):
        im=Image.open(f'coral-{n}.png');cx=325+i*650;d.text((cx,38),t,font=F(27),fill='white',anchor='mm')
        cola(render(im,CORAL,320,20,18),cx,310);cola(render(im,CORAL,0,6,12),cx-150,735);cola(render(im,CORAL,40,20,10),cx+150,735)
    o.save('coral-final.png')
