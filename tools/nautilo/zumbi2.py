"""Nautilo zumbi, rodada 2: o MESMO desenho do adulto 5, so que zumbi. Sem sangue, sem alga, sem rombo."""
from zumbi1 import *
from collections import namedtuple
# pele: (capuz, pintinha, tentaculos) lidos do zumbi, do cavalo zumbi e do couro/capuz do nautilo vivo
PELE={'12':(['#4A4828','#55532D','#69673F','#7D7A41','#8F8B46'],['#BBB772','#C6C286'],['#55532D','#858458','#A49F5F','#BBB772','#C6C286']),
      '13':(['#4A3220','#5E4428','#745634','#86683F','#94774A'],['#A49F5F','#BBB772'],['#5F5D3C','#858458','#A0996B','#A69F77','#BFB891'])}
def massa(sem):                                            # manchas largas e macias de velhice
    r=np.random.default_rng(sem);g=r.normal(0,1,(12,12,12))
    def f(p):
        q=(p+16)/3.5;i=np.floor(q).astype(int);t=q-i;v=0
        for a in(0,1):
            for b in(0,1):
                for c in(0,1): v+=g[(i[0]+a)%12,(i[1]+b)%12,(i[2]+c)%12]*(t[0] if a else 1-t[0])*(t[1] if b else 1-t[1])*(t[2] if c else 1-t[2])
        return v
    return f
M_=massa(5)
def zumbi(op):
    out=ve.copy();lab=oklab(ve[...,:3].reshape(-1,3).astype(float)).reshape(128,128,3);cap,pin,ten=map(RAMP,PELE[op])
    velho=RAMP(['#694923'])[0]                             # sujeira de madeira velha
    for nome,face,p,n,g,Y,X in pixels():
        x,y,z=p;L=lab[Y,X].copy();C=np.hypot(L[1],L[2])
        if nome in('casco','saia'):
            L[0]-=.075+.018*np.clip(M_(p),-1,2)+.004*max(0,7-y);L[1:]*=.92;k=(.24 if C>.07 else .08)+.05*np.clip(M_(p),0,2);L=L*(1-k)+velho*k;L[1]-=.012 if C>.07 else .004
        elif nome=='fundo': L[0]-=.04
        elif nome=='corpo' and abs(n[0])>.5:
            iu,jv=int(17.3-z),int(8-y)
            if 6<=iu<9 and 2<=jv<4: L=tom(RAMP(['#D9D5C0','#EDEBE0']),.35+.3*(jv==2)+.2*g)      # olho branco, sem pupila
            elif 6<=iu<9 and jv in(1,4): L=tom(cap,.02+.05*g)                                     # olheira
            elif jv>=5: L=tom(ten,.12+.95*(L[0]-.50)/.35)
            elif L[0]>.75: L=tom(pin,.5+.3*g)
            else: L=tom(cap,.30+1.9*(L[0]-.47))
        elif nome in('corpo','cima') and C>.075 or nome=='corpo' and n[1]>.5:
            L=tom(pin,.5+.3*g) if L[0]>.75 else tom(cap,.62+1.9*(L[0]-.60))
        else: L=tom(ten,.10+.95*(L[0]-.45)/.42)
        out[Y,X,:3]=np.clip(np.rint(rgb(np.array(L).reshape(1,3))[0]),0,255)
    return out
if __name__=='__main__':
    for k in('12','13'):
        a=zumbi(k);Image.fromarray(a).save(f'nautilo-{k}.png')
        z=a.astype(int);m=z[...,3]>0;ig=np.zeros(m.shape,bool)
        for ax in(0,1):
            for s in(1,-1): ig|=(np.roll(z,s,ax)==z).all(-1)&m
        print(k,round(ig.sum()/m.sum(),3))
    F=lambda s,b=1:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
    W,H=1560,1060;o=Image.fromarray(np.linspace([104,150,164],[62,104,122],H)[:,None].repeat(W,1).astype(np.uint8));d=ImageDraw.Draw(o)
    def cola(m,cx,cy): o.paste(m,(int(cx-m.width/2),int(cy-m.height/2)),m)
    for i,(n,t,s) in enumerate([('5','o vivo, aprovado',''),('12','pele de zumbi','o verde do nosso zumbi e do cavalo zumbi'),('13','apagado','o capuz virou marrom murcho, tentáculos esverdeados')]):
        im=Image.open(f'nautilo-{n}.png');cx=260+i*520
        d.text((cx,38),f'{n}  {t}',font=F(27),fill='white',anchor='mm');d.text((cx,72),s,font=F(17,0),fill='#E4EEF0',anchor='mm')
        cola(render(im,NAUTILO,140,20,17),cx,310);cola(render(im,NAUTILO,90,4,13),cx,690);cola(render(im,NAUTILO,320,28,8),cx-115,940);cola(render(im,NAUTILO,180,10,8),cx+125,940)
    o.save('nautilo-rodada5.png')
