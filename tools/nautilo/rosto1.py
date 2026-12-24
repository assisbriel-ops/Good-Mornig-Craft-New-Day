"""Nautilo zumbi: casco 14 com algas, pele 13 com o rosto refeito (sem cara de mascara). 17 olho da lula morto, 18 olho fundo."""
from casco1 import *
z14=np.array(Image.open('nautilo-14.png'));Md=massa(47)
CAP,PIN,TEN=map(RAMP,PELE['13'])
ALGA=dict(musgo=[(2,18,-3,4.2),(-7,17,-5,3.6),(7,2,-8,3.4),(-7,1,3,2.8),(7,17.5,5,2.3),(-3,5,-8,2.4)],
 fios=[('L',-3,16,8),('L',-6,17,6),('L',4,16,6),('L',0,18,4),('O',-5,15,8),('O',1,17,5),('O',-2,15,5),('F',2,17,6),('F',-5,17,4),('F',5,17,7),('T',3,16,7),('T',-3,17,5),('T',0,7,4)])
def passo(a,b,x): t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def monta(op):
    out=z14.copy();lab=oklab(z14[...,:3].reshape(-1,3).astype(float)).reshape(128,128,3)
    for nome,face,p,n,g,Y,X in pixels():
        x,y,z=p;L=lab[Y,X].copy()
        if nome in('casco','saia'):
            b=bolha(p,ALGA['musgo'],g)
            if b<0: L=tom(MU,.42+.22*g+.02*(y-9)-(.16 if b>-.7 else 0))
            elif fio(p,n,ALGA['fios']): L=tom(MU,.18+.2*g)
        elif nome=='corpo' and n[1]>-.5 or nome=='cima' and n[1]>.5:
            m=Md(p)*.22;dz=17.3-z                          # capuz passa macio para a pele dos tentaculos
            if n[1]>.5: b=passo(.2,4.6,dz+m*4);cor=tom(CAP,.80+.10*g-.05*max(0,abs(x)-2.5))
            else:
                b=passo(2.0,7.5,dz+m*4)*(1-passo(3.0,7.6,8-y-m*3));cor=tom(CAP,.72+.12*g-.05*(8-y)*.6-.30*passo(8.5,11,dz))
            fio_t=[.62,.50,.68,.46,.60,.44,.56,.40][min(7,int(8-y))] if abs(n[0])>.5 else [.62,.78,.55,.72,.84,.84,.72,.55,.78,.62][int(x+5)]
            pele=tom(TEN,fio_t+.08*g)
            L=cor*b+pele*(1-b)
            if .55<m+.09*g+.36 and b>.35: L=L*.45+pele*.55  # manchas esverdeadas de podre no capuz
            if abs(n[0])>.5 and nome=='corpo':
                iu,jv=int(dz),int(8-y);r=op=='18'
                if not r:                                  # o mesmo olho do vivo, leitoso, pupila quase apagada
                    if 6<=iu<9 and 2<=jv<4: L=tom(RAMP(['#BFB891','#D9D5C0','#EDEBE0']),.55+.25*(jv==2)+.2*g)
                    if (iu,jv)==(7,2): L=RAMP(['#A69F77'])[0]
                    if 6<=iu<9 and jv==4: L=L*.55+CAP[0]*.45
                else:                                      # olho pequeno, afundado
                    if (iu,jv) in((7,2),(7,3)): L=RAMP(['#EDEBE0','#D9D5C0'])[jv-2]
                    elif (iu,jv) in((8,2),(8,3),(7,4)): L=L*.35+CAP[0]*.65
                    elif (iu,jv) in((6,2),(6,3),(7,1),(8,4),(8,1)): L=L*.72+CAP[0]*.28
        out[Y,X,:3]=np.clip(np.rint(rgb(np.array(L).reshape(1,3))[0]),0,255)
    return out
if __name__=='__main__':
    for k in('17','18'): Image.fromarray(monta(k)).save(f'nautilo-{k}.png')
    F=lambda s,b=1:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
    W,H=1560,1060;o=Image.fromarray(np.linspace([104,150,164],[62,104,122],H)[:,None].repeat(W,1).astype(np.uint8));d=ImageDraw.Draw(o)
    def cola(m,cx,cy): o.paste(m,(int(cx-m.width/2),int(cy-m.height/2)),m)
    for i,(n,t,s) in enumerate([('14','atual','o rosto que parecia máscara'),('17','olho leitoso','o olho do vivo, sem brilho, pupila quase sumida'),('18','olho fundo','pequeno e afundado, como o dos nossos zumbis')]):
        im=Image.open(f'nautilo-{n}.png');cx=260+i*520
        d.text((cx,38),f'{n}  {t}',font=F(27),fill='white',anchor='mm');d.text((cx,72),s,font=F(17,0),fill='#E4EEF0',anchor='mm')
        cola(render(im,NAUTILO,140,20,17),cx,310);cola(render(im,NAUTILO,90,4,13),cx,690);cola(render(im,NAUTILO,320,28,8),cx-115,940);cola(render(im,NAUTILO,215,20,8),cx+125,940)
    o.save('nautilo-rodada7.png')
