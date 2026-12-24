"""Casco do nautilo zumbi (pele 13 aprovada, fixa). 14 encardido, 15 gasto, 16 rachado."""
from zumbi2 import *
z13=np.array(Image.open('nautilo-13.png'));Mb=massa(21);Mc=massa(33)
LODO=RAMP(['#5C401E'])[0];TERRA=RAMP(['#503818'])[0]
FENDA=RAMP(['#33251A','#46341F'])
# rachaduras finas (lado, pontos z,y): L = direito, O = esquerdo; T = tras e C = topo usam x
RAC=[('L',[(7,9),(6,10),(6,11),(5,12),(4,12),(3,13),(3,14)]),('L',[(-8,6),(-7,6),(-6,5),(-5,5),(-4,4)]),
     ('O',[(-8,14),(-7,13),(-6,13),(-5,12),(-4,12),(-4,11)]),('O',[(3,0),(3,1),(2,2),(2,3),(1,4)]),
     ('T',[(6,14),(5,14),(4,13),(3,13),(2,12),(2,11)]),('T',[(-7,6),(-6,6),(-5,5)]),
     ('F',[(-3,17),(-3,16),(-2,15),(-1,15),(-1,14)]),('C',[(-3,7),(-3,6),(-2,5),(-2,4),(-1,3)]),('C',[(6,-5),(5,-5),(4,-4)])]
def lado(n): return 'L' if n[0]>.5 else 'O' if n[0]<-.5 else 'F' if n[2]>.5 else 'T' if n[2]<-.5 else 'C' if n[1]>.5 else 'B'
def casco(op):
    out=z13.copy();lab=oklab(z13[...,:3].reshape(-1,3).astype(float)).reshape(128,128,3);viva=oklab(ve[...,:3].reshape(-1,3).astype(float)).reshape(128,128,3)
    for nome,face,p,n,g,Y,X in pixels():
        if nome not in('casco','saia'): continue
        x,y,z=p;L=lab[Y,X].copy();listra=np.hypot(*viva[Y,X][1:])>.07;f=lado(n);a=z if f in 'LO' else x
        ij=(int(np.floor(a)),int(np.floor(z if f=='C' else y)))
        if op=='14':                                       # sujeira assenta embaixo e escorre das listras
            k=np.clip(.05+.030*max(0,11-y)+.13*max(0,Mb(p)),0,.50)
            if f in 'LOFT':                                # escorridos de 1 px, tamanhos desiguais
                h=(ij[0]*7+ord(f)*3)%11
                if h in(0,4,7) and not listra and 3<(y+h)%9<8: k+=.13
            L=L*(1-k)+LODO*k;L[0]-=.018
        if op=='15':                                       # a pintura descascou: listra some em placas
            m=Mb(p)+.25*g
            if listra and m>.10:
                c=lab[Y,X]*0+RAMP(['#A79C86'])[0];q=.88 if m>.30 else .64;L=L*(1-q)+c*q
            elif not listra: L=L*.9+RAMP(['#A79C86'])[0]*.1
            r,ang=(np.hypot(z+.5,y-9.2),np.degrees(np.arctan2(y-9.2,z+.5))%360)
            if (f in 'LO' and r>3 and (ang+r*7.5)%30<30*1.0/max(r*.52,1)*.5 or f in 'FT' and ij[1]%4==1 or f=='C' and ij[1]%4==1) and Mc(p)>-.35: L[0]-=.045   # aneis de crescimento
            L[0]-=.030
        if op=='16':
            k=np.clip(.10+.012*max(0,12-y)+.07*max(0,Mc(p)),0,.4);L=L*(1-k)+TERRA*k;L[0]-=.022
            for fc,c in RAC:
                if fc==f and ij in c: L=tom(FENDA,.6+.3*g);break
                if fc==f and (ij[0],ij[1]+1) in c: L[0]+=.035        # luz na beirada de baixo
        out[Y,X,:3]=np.clip(np.rint(rgb(np.array(L).reshape(1,3))[0]),0,255)
    return out
if __name__=='__main__':
    for k in('14','15','16'): Image.fromarray(casco(k)).save(f'nautilo-{k}.png')
    F=lambda s,b=1:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
    W,H=1880,1060;o=Image.fromarray(np.linspace([104,150,164],[62,104,122],H)[:,None].repeat(W,1).astype(np.uint8));d=ImageDraw.Draw(o)
    def cola(m,cx,cy): o.paste(m,(int(cx-m.width/2),int(cy-m.height/2)),m)
    for i,(n,t,s) in enumerate([('13','atual','a pele aprovada, casco de antes'),('14','encardido','sujeira que assentou e escorreu'),('15','desbotado','listras gastas, anéis de crescimento'),('16','rachado','mais escuro, com rachadurinhas finas')]):
        im=Image.open(f'nautilo-{n}.png');cx=235+i*470
        d.text((cx,38),f'{n}  {t}',font=F(27),fill='white',anchor='mm');d.text((cx,72),s,font=F(17,0),fill='#E4EEF0',anchor='mm')
        cola(render(im,NAUTILO,140,20,16),cx,310);cola(render(im,NAUTILO,270,4,12),cx,680);cola(render(im,NAUTILO,320,28,8),cx-105,935);cola(render(im,NAUTILO,90,4,7),cx+115,935)
    o.save('nautilo-rodada6.png')
