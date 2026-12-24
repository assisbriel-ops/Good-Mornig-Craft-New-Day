"""Prévia: todos os ícones em slots, com os desenhos novos em destaque em cima. uso: python3 previa.py saida.png"""
import json,sys
from base import *
from PIL import ImageDraw,ImageFont
O=json.load(open(os.path.dirname(OUT.rstrip('/')).replace('para-a-base','')+'origem.json'));F=lambda t:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',t)
it=[n for n in O if n.startswith('items/') and not n.startswith(('items/light_block','items/egg_')) and 'atlas' not in n]
novos=[n for n in it if O[n].startswith('novo')];res=[n for n in it if n not in novos]
def bloco(L,cols,e):
    s=16*e+8;im=Image.new('RGB',(cols*s,-(-len(L)//cols)*s),(198,186,164));d=ImageDraw.Draw(im)
    for i,n in enumerate(L):
        x,y=i%cols*s,i//cols*s;d.rectangle((x+1,y+1,x+s-2,y+s-2),fill=(139,139,139));a=abre(OUT+n)
        if n.endswith('.tga'):
            t=a[...,3]==255;a=a.copy()
            if 'fireworks' not in n:a[t,:3]=mult(a,(160,101,64))[t][:,:3]
            a[a[...,3]>0,3]=255
        a=Image.fromarray(a[:a.shape[1]],'RGBA');a=a.resize((16*e,16*e),0);im.paste(a,(x+4,y+4),a)
    return im
A=bloco(novos,16,5);B=bloco(res,2*16,2);B=bloco(res,A.width//40,2)
im=Image.new('RGB',(A.width+40,A.height+B.height+150),(236,228,210));d=ImageDraw.Draw(im)
d.text((20,14),'Desenhos novos',font=F(26),fill=(74,51,32));im.paste(A,(20,54));y=54+A.height+20;d.text((20,y),'Arte da GM levada para o Bedrock',font=F(26),fill=(74,51,32));im.paste(B,(20,y+40));im.save(sys.argv[1]);print(len(novos),len(res),im.size)
