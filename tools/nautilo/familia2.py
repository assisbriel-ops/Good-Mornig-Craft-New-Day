"""Armaduras do nautilo, segunda dupla. 12 diamante = elmo de cristal, 13 netherita = kabuto de samurai. Cores das armaduras GM do mesmo material."""
import familia1
from familia1 import *
_d=paleta(A_+'models/armor/diamond_layer_1.png',A_+'item/diamond_helmet.png',A_+'entity/horse/armor/horse_armor_diamond.png')
CRI=rampa(_d,lambda q:CRO(q)>.025 and 180<mat(q)<260 and q[0]>.6,8);FUR=rampa(_d,lambda q:CRO(q)>.015 and 160<mat(q)<260 and q[0]<.5,3)
ACO=rampa(_d,lambda q:CRO(q)<.006 and q[0]>.5,5);CORT=rampa(_d,lambda q:CRO(q)>.06 and mat(q)<45,5);FAIXA=rampa(_d,lambda q:50<mat(q)<95 and CRO(q)>.07,4)
_n=paleta(A_+'models/armor/netherite_layer_1.png',A_+'item/netherite_helmet.png',A_+'item/netherite_chestplate.png')
LACA=rampa(_n,lambda q:CRO(q)>.08 and mat(q)<45,7);LAM=rampa(_n,lambda q:CRO(q)<.01,6);ORO=rampa(_n,lambda q:50<mat(q)<95 and CRO(q)>.07,4)
def cristal(p,n,g,lat,topo,fr,tr):
    x,y,z=p;a=z if lat else x;xi,yi,zi=(int(np.floor(q)) for q in p);ai=int(np.floor(a))
    if topo:                                                  # calota de aco com gema facetada no meio
        q=abs(x)+abs(z)
        if q<5: return tom(CRI,.95-.10*q*(1 if x*z>0 else .4)+.04*g) if q<4 else tom(ACO,.95)
        return tom(ACO,.55+.10*g+(.2 if q<6 else 0)-(.18 if abs(x)>6 or abs(z)>7 else 0))
    if yi>=16: return tom(ACO,.55+.10*g+(.18 if yi==16 else 0)*0)
    gema=abs(a)+abs(y-15)*1.1 if fr else 99
    if gema<2.2: return tom(CRI,1.0-.12*(gema>1.2)-.25*(y<14))
    if yi in(14,15): return tom(FAIXA,(.85 if yi==15 else .35)+.10*g)
    if y<6:                                                   # cortina vermelha do nosso peitoral
        return tom(CORT,[.75,.55,.30,.12][ai%4]+.08*g+.02*(y-3)) if yi>0 else tom(FAIXA,.5+.15*g)
    if yi==6: return tom(FAIXA,.35+.10*g)
    if fr and 9<=yi<=12 and abs(ai+.5) in(2.5,3.5,4.5): return tom(FUR,.3+.2*(yi-9)/3+.1*g)   # viseira do elmo de diamante GM
    if fr and xi in(-1,0): return tom(CRI,.88+.06*g)
    # facetas: losangos com um lado claro e o outro na sombra, brilho na diagonal
    k=(ai+8)%8;h=yi-7;v=abs(k-3.5)+abs(h-3.5);t=.42+.03*(y-10)+.05*g
    t+=(.20 if k<4 else -.06) if v<4.2 else (.02 if k<4 else .16)*(1 if h>3 else -.6)
    if (ai-yi)%16 in(3,): t=.98
    if (ai-yi)%16 in(5,) : t=.86
    return tom(CRI,t)
CHIFRE={(-2,13),(-3,13),(-3,14),(-4,14),(-4,15),(-5,15),(-5,16),(-5,17),(-6,16),(-6,17)}
def kabuto(p,n,g,lat,topo,fr,tr):
    x,y,z=p;a=z if lat else x;xi,yi,zi=(int(np.floor(q)) for q in p);ai=int(np.floor(a))
    if topo:                                                  # gomos da calota, saindo do botao dourado
        q=np.hypot(x,z*.88)
        if q<1.4: return tom(ORO,.9+.1*g)
        if q<2.4: return tom(ORO,.35+.1*g)
        s=((np.degrees(np.arctan2(z*.88,x))+22.5)%45)/45
        return tom(LACA,.74-.42*(s<1.1/q)+.20*(1.1/q<s<2.2/q)+.06*g-.012*q)
    if fr:
        m=xi if xi<0 else -1-xi
        if (m,yi) in CHIFRE: return tom(ORO,.55+.09*(yi-13)+.08*g)
        if m==-1 and yi in(12,13,14): return tom(ORO,.95+.05*g) if yi==13 else tom(ORO,.6+.1*g)
    if yi>=12: # calota
        t=.52+.045*(y-12)+.07*g
        if ai%4==0: t-=.24
        if ai%4==1: t+=.12
        return tom(LACA,t)
    if yi==11: return tom(ORO,.80+.12*g)
    if yi==10: return tom(LACA,.10+.08*g)
    k=(yi-0)%3;t=[.12,.42,.72][k]+.09*g+.012*(y-5)             # saia de laminas com cordoes vermelhos
    if k==1 and ai%3==1: return tom(LACA,.72+.12*g)
    if k==0 and ai%3==1: return tom(LACA,.30+.10*g)
    if yi==0: return tom(ORO,.45+.12*g)
    return tom(LAM,t)
familia1.PECA={12:cristal,13:kabuto};familia1.FUNDO={12:FUR,13:LAM}
if __name__=='__main__':
    familia1.BASE_={12:CRI,13:LAM}
    for k in familia1.PECA: Image.fromarray(veste(k)).save(f'arm-{k}.png')
    vivo=Image.open('vivo.png');F=lambda s,b=1:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
    W,H=1560,1080;o=Image.fromarray(np.linspace([104,150,164],[62,104,122],H)[:,None].repeat(W,1).astype(np.uint8));d=ImageDraw.Draw(o)
    def cola(m,cx,cy): o.paste(m,(int(cx-m.width/2),int(cy-m.height/2)),m)
    for i,(n,t,s) in enumerate([(12,'diamante, elmo de cristal','vidro com brilho, faixa com a gema e cortina vermelha'),(13,'netherita, samurai','laca vermelha, chifres e lâminas com cordão')]):
        im=Image.open(f'arm-{n}.png');cx=290+i*560
        d.text((cx,38),f'{n}  {t}',font=F(25),fill='white',anchor='mm');d.text((cx,72),s,font=F(17,0),fill='#E4EEF0',anchor='mm')
        cola(junto(vivo,im,140,20,17),cx,320);cola(junto(vivo,im,270,4,9),cx-125,690);cola(junto(vivo,im,320,30,8),cx+130,690);cola(junto(vivo,im,180,8,9),cx-125,930);cola(junto(vivo,im,220,25,8),cx+130,930)
    d.text((1345,38),'já salvas',font=F(25),fill='white',anchor='mm')
    for i,(f,t) in enumerate([('ferro-10','ferro'),('arm-10','cobre'),('arm-11','ouro')]):
        cola(junto(vivo,Image.open(f+'.png'),140,20,10),1345,215+i*320);d.text((1345,355+i*320),t,font=F(17,0),fill='#E4EEF0',anchor='mm')
    o.save('armaduras-rodada3.png')
