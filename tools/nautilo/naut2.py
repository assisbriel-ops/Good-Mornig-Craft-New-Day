"""Nautilo 1 com olhos no jeito da GM (pedido do Gabriel, 24/12). So a regiao do olho muda."""
from molde import *
import naut1 as N
E_='/home/user/assisbriel-ops/good-mornig-craft-new-day/assets/minecraft/textures/entity/'
lula=abrir(E_+'squid/squid.png')[...,:3]; fox=abrir(E_+'fox/fox.png')
print(hexs(lula[15:19,12:18].reshape(-1,3)))
branco,pup=['#%02X%02X%02X'%tuple(int(v) for v in lula[y,x]) for y,x in((17,13),(16,14))]
N.OLHO.update(b=branco,p='#2F2F2F',s='#7A3A18')
CAP=['#7A3A18','#904622','#B5592F','#C06C30','#CD7F45','#D9935C'];TEN=['#8E5A48','#B47F68','#CDA48C','#DEBFA8','#EAD5C2'];PT=['#D1C9B6','#E6DFCD']
TOPO={(2,3),(6,3),(4,4),(8,4)}
def faz(u,v,m,lado): return N.pinta(N.casco1,N.bicho(CAP,TEN,PT,dict(u=u,v=v,m=m),(TOPO,lado)))
A={'4':faz(7,3,['p'],{(4,1),(3,4),(10,1),(5,0),(8,0),(9,4)}),
   '5':faz(6,2,['bpb','bbb'],{(4,1),(3,4),(10,1),(5,0),(8,0)})}
if __name__=='__main__':
    base=np.array(Image.open('nautilo-1.png'))
    for k,a in A.items():
        a=a.astype(np.uint8)
        if k=='5':                                        # sombrinha embaixo, como na lula
            for x in(6,7,8):
                for X in(x,37-x): a[72,X,:3]=ajustar(a[72:73,X:X+1].astype(float),dL=-.07)[0,0,:3]
        dif=(a!=base).any(-1);ys,xs=np.nonzero(dif);print(k,dif.sum(),ys.min(),ys.max(),xs.min(),xs.max())
        Image.fromarray(a).save(f'nautilo-{k}.png')
    F=lambda s,b=1:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
    W,H=1560,1130;o=Image.fromarray(np.linspace([104,150,164],[62,104,122],H)[:,None].repeat(W,1).astype(np.uint8));d=ImageDraw.Draw(o)
    def cola(m,cx,cy): o.paste(m,(int(cx-m.width/2),int(cy-m.height/2)),m)
    for i,(n,t,s) in enumerate([('1','como estava',''),('4','pontinho','como golfinho, axolote, raposa e baiacu'),('5','olho de lula','branco com a pupila em cima, parente da nossa lula')]):
        im=Image.open(f'nautilo-{n}.png');cx=260+i*520
        d.text((cx,38),f'{n}  {t}',font=F(27),fill='white',anchor='mm');d.text((cx,72),s,font=F(17,0),fill='#E4EEF0',anchor='mm')
        cola(render(im,NAUTILO,140,20,17),cx,310);cola(render(im,NAUTILO,90,5,18),cx,720);cola(render(im,NAUTILO,180,30,6),cx-110,1020);cola(render(im,NAUTILO,140,20,5),cx+110,1020)
    o.save('nautilo-rodada2.png')
