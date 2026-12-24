"""Filhote do nautilo (molde proprio de 64x64), rodada 1. Desenho a mao por face, cores do adulto 5."""
from moldeb import *
import naut1 as N
from naut1 import tom,RAMP,CR,LA,grao
va=np.array(Image.open(VB).convert('RGBA'))
LADO={'6':["  ...o.o.","  oo.o.o.","  ..o..o.","  ..dk..o","....kd.o.",".........",".......oo","........."],
      '7':["  .....o.","  .....o.","  ....o..","  ..dk...","....kd..o",".......o.",".........","........."]}
PARES={'6':dict(cap=['#904622','#B5592F','#C06C30','#CD7F45','#D9935C'],ten=['#8E5A48','#B47F68','#CDA48C','#DEBFA8','#EAD5C2']),
       '7':dict(cap=['#CD7F45','#D6976B','#DEB08E','#E6C4A8','#EDD6C2'],ten=['#B47F68','#CDA48C','#DEBFA8','#EAD5C2','#F2E4DD'])}
OLHO=['bp','bb']                                               # olho da lulinha: 2x2, pupila em cima, do lado de tras
def pinta(op):
    out=np.zeros_like(va);G_=grao(7);S=LADO[op];cap,ten=RAMP(PARES[op]['cap']),RAMP(PARES[op]['ten'])
    def lado(z,y): return S[int(np.clip(8-y,0,7))][int(np.clip(5.5-z,0,8))]
    def casco(nome,n,p,g):
        x,y,z=p
        if nome=='fundo': return N.miolo(nome,n,p*2,g)
        t=.74+.03*(y-4)+.045*g
        if n[1]<-.5: return tom(CR,t-.05)
        if abs(n[0])>.5: c=lado(z,y);t-=.012*max(0,abs(z)-2)
        else:
            t-=.03*max(0,abs(x)-1.5);m=1 if abs(x)<1.2 else 0      # bico no meio das listras, como no adulto
            if n[1]>.5: c=lado(max(z-m,-3.4),7.5)
            elif n[2]<-.5: c=S[int(np.clip(8-y-m,0,7))][8]
            else: c=S[int(np.clip(8-y+m,0,3))][2]
            c='o' if c in 'dk' else c
        if c=='o': return tom(LA,.55+.09*g+.03*(y-4))
        if c=='d': return tom(LA,.30+.1*g)
        if c=='k': return tom(LA,.08+.1*g)
        return tom(CR,t)
    def bicho(nome,n,p,g):
        x,y,z=p;iu=int(8.5-z);jv=int(4-y)
        if nome=='cara': return tom(RAMP(PARES['6']['ten']),.05+.1*g)
        if nome=='corpo':
            if abs(n[0])>.5:
                if iu in(3,4) and jv in(1,2): return RAMP(['#2F2F2F' if OLHO[jv-1][iu-3]=='p' else N.OLHO_B])[0]
                if jv==3:
                    if op=='7' and iu in(3,4): return RAMP(['#E07A70','#EB8A8A'])[0 if g<0 else 1]*.6+cap[3]*.4   # bochecha
                    return tom(ten,.42+.08*g)
                if op=='6' and (iu,jv) in((2,0),(2,2)): return tom(CR,.8)
                return tom(cap,.58+.06*g-(.3 if iu>5 else 0)-.08*jv)
            if n[1]<-.5: return tom(ten,.3+.07*g)
            if op=='6' and (int(x+2.5),iu) in((1,2),(3,3)): return tom(CR,.8)
            return tom(cap,.86+.06*g-.04*abs(x))
        k=int(x+2.5) if abs(n[1])>.5 else int(4-y)
        ton=([.62,.85,.70,.88,.60][k%5] if abs(n[1])>.5 else [.76,.52,.80,.46][k%4])-(.16 if nome=='dentro' else 0)-(.2 if n[1]<-.5 else 0)
        return tom(ten,ton+.05*g+.05*(z-7.4))
    for c in FILHOTE:
        f=casco if c['n'] in('casco','saia','fundo') else bicho
        for ((u,v),(w,h),o,di,dj,n) in faces(c):
            for j in range(h):
                for i in range(w):
                    if v+j>=64 or u+i>=64 or not va[v+j,u+i,3]: continue
                    p=o+di*(i+.5)+dj*(j+.5);q=np.floor(p*2+20).astype(int)%48
                    out[v+j,u+i]=np.r_[np.clip(np.rint(rgb(np.array(f(c['n'],n,p,G_[tuple(q)])).reshape(1,3))[0]),0,255),255]
    return out
N.OLHO_B='#CBCBCB'
if __name__=='__main__':
    for k in '67':
        a=pinta(k);Image.fromarray(a).save(f'nautilo-{k}.png')
        z=a.astype(int);m=z[...,3]>0;ig=np.zeros(m.shape,bool)
        for ax in(0,1):
            for s in(1,-1): ig|=(np.roll(z,s,ax)==z).all(-1)&m
        print(k,round(ig.sum()/m.sum(),3))
    F=lambda s,b=1:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
    W,H=1560,1080;o=Image.fromarray(np.linspace([104,150,164],[62,104,122],H)[:,None].repeat(W,1).astype(np.uint8));d=ImageDraw.Draw(o)
    def cola(m,cx,cy): o.paste(m,(int(cx-m.width/2),int(cy-m.height/2)),m)
    A=Image.open('nautilo-5.png')
    for i,(n,t,s) in enumerate([('6','igual ao pai','as mesmas listras e pintinhas, em miniatura'),('7','recém-nascido','concha quase lisa, bicho clarinho de bochecha rosada')]):
        im=Image.open(f'nautilo-{n}.png');cx=390+i*780
        d.text((cx,38),f'{n}  {t}',font=F(28),fill='white',anchor='mm');d.text((cx,74),s,font=F(18,0),fill='#E4EEF0',anchor='mm')
        cola(render(im,FILHOTE,140,20,34),cx-150,310);cola(render(im,FILHOTE,90,4,21),cx+215,230);cola(render(im,FILHOTE,320,28,18),cx+215,430)
        big=render(A,NAUTILO,140,20,14);sm=render(im,FILHOTE,140,20,14);b=1010      # mesma escala
        o.paste(big,(cx-330,b-big.height),big);o.paste(sm,(cx+110,b-sm.height),sm)
        d.text((cx,1045),'pai e filho lado a lado',font=F(16,0),fill='#E4EEF0',anchor='mm')
    o.save('nautilo-rodada3.png')
