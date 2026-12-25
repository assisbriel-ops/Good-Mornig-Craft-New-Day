"""Prancha numerada das 53, em papel da GM, e conferencia de tamanho e transparencia contra o original."""
import os,sys
from PIL import Image,ImageDraw,ImageFont
D='/mnt/project-files/criacao-de-natal/';O=D+'bedrock-dicas/originais/';N=D+'bedrock-loja/para-a-base/textures/'
L=[l.split(' | ')[0][9:] for l in open(D+'bedrock-loja/lista.txt') if l.startswith('textures/')]
f=lambda t:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',t)
for p in L:
    a,b=Image.open(O+p).convert('RGBA'),Image.open(N+p);assert a.size==b.size and b.mode=='RGBA',p
    ta,tb=a.getchannel('A').getextrema()[0]<255,b.getchannel('A').getextrema()[0]<255
    if ta!=tb:print('transparencia diferente',p,ta,tb)
print(len(L),'conferidas')
BI,GE=L[:16],L[16:];gr=[p for p in GE if max(Image.open(N+p).size)>=80];pq=[p for p in GE if p not in gr]
W=1800;im=Image.new('RGB',(W,4000),(0xEA,0xDB,0xC6));d=ImageDraw.Draw(im);C=(0x5C,0x40,0x2E);y=24;k=0
d.text((30,y),'Bichos da loja e a turma posando',font=f(40),fill=C);y+=70
def bloco(t,Q,c,S,H):
    global y,k
    d.text((30,y),t,font=f(26),fill=C);y+=44;w=(W-40)//c
    for i,p in enumerate(Q):
        k+=1;x=20+i%c*w;yy=y+i//c*(H+12);d.rounded_rectangle((x+5,yy,x+w-5,yy+H),10,fill=(0xA8,0xB8,0x9C))
        a=Image.open(N+p).convert('RGBA');a=a.crop(a.getbbox());q=min((w-26)/a.width,(H-44)/a.height)
        if q>1:q=int(q);a=a.resize((a.width*q,a.height*q),0)
        else:a=a.resize((int(a.width*q),int(a.height*q)),Image.LANCZOS)
        im.paste(a,(x+(w-a.width)//2,yy+36+(H-44-a.height)//2),a);d.text((x+14,yy+6),str(k),font=f(22),fill=C)
    y+=((len(Q)-1)//c+1)*(H+12)+20
bloco('Bichos',BI,6,0,270);bloco('Cenas e poses',gr,5,0,300);bloco('Ícones',pq,9,0,200)
im.crop((0,0,W,y+10)).save(D+'bedrock-loja/prancha.png')
open(D+'bedrock-loja/numeros.txt','w').write('\n'.join(f'{i+1} {p}' for i,p in enumerate(BI+gr+pq)))
