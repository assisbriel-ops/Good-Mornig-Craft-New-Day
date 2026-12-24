# 1x1 "Caracol depois da chuva": folha larga, gota pendurada, jardim desfocado e sol voltando. Verdes do canônico da casa e do musgo, casco no mel e na terracota.
from base27 import *
t=Tela(32,32,9); X,Y=t.xx,t.yy; r=np.random.default_rng(3)
def abre(c,a=.14,n=7):
    m=H(c) if isinstance(c,str) else c.mean(0); o=np.repeat(m[None],n,0); s=np.linspace(-1,1,n); o[:,0]+=a*s; o[:,2]+=.012*s; return o
GR=abre('#6B9A30',.19); FOL=ramp('block/moss_block'); CAS=abre(ramp('block/orange_terracotta'),.17); MEL=abre('#DDBB78',.13); PEL=abre('#D9BFA0',.13)
def R(x0,y0,x1,y1): return (X>=x0)&(X<x1)&(Y>=y0)&(Y<y1)
t.lab[:]=t.rampa_campo(['#E9EFC4','#B9D08E','#86AC5C','#5F8A48'],(X+Y*1.1)/62)
for cx,cy,s,c,a in [(6,7,5,'#FFF3C4',.7),(15,4,3,'#FEEDD7',.5),(27,8,3.5,'#DDE7A8',.5),(28,20,4,'#7FA85A',.6),(3,18,3,'#D7E3A0',.5)]: t.pintar(t.suave(t.elip(cx,cy,s,s),1.),H(c),a)
# folha com ponta caída, vista de cima, e folhagem escura embaixo
for cx_,cy_,rx,ry,v in [(5,31,7,3,.12),(17,32,8,2.6,.2),(28,31,5,3,.08)]: t.pintar(t.suave(t.elip(cx_,cy_,rx,ry),.7),P(GR,v),.7)
xs=np.arange(-1,31.1,.5); sup=22.6-1.0*np.sin((xs+1)/22*np.pi).clip(0)+np.clip(xs-19,0,99)**1.7*.105; esp=6.4*np.sin(np.clip((xs+9)/40.3,0,1)*np.pi)**.8
m=t.poly(list(zip(xs,sup))+list(zip(xs[::-1],(sup+esp)[::-1]))); si=np.interp(X,xs,sup); ei=np.interp(X,xs,esp); u=np.clip((Y-si)/np.maximum(ei,.5),0,1)
t.pintar(m,P(GR,.86-.42*u-.006*X)); t.pintar(m&(Y<si+1),P(GR,1.)); ner=si+ei*.52
for x in range(1,28,4): 
    y=np.interp(x,xs,sup+esp*.52); t.pintar(t.linha([(x,y),(x+3,y+3)],1)&m,P(GR,.22),.6); t.pintar(t.linha([(x,y),(x+3,y-2)],1)&m,P(GR,.5),.6)
t.pintar(m&(np.abs(Y+.5-ner)<.5),P(GR,1.),.9)
t.pintar(t.elip(14,23,9,1.1)&m,P(GR,.1),.6)
# corpo
corpo=t.poly([(4,22),(7,20),(19,19),(20,14),(22,12),(25,13),(25,16),(23,20),(21,22)])|R(5,21,22,23); t.pintar(corpo,P(PEL,.85-.05*(Y-12))); t.pintar(corpo&(Y>=21.5),P(PEL,.2)); t.pintar(t.linha([(21,18),(22,13)],1),P(PEL,1.))
for a,b in [((22,12),(20,7)),((24,12),(26,8))]: t.pintar(t.linha([a,b],1),P(PEL,.7)); t.pintar(R(b[0],b[1]-1,b[0]+1,b[1]+1),H('#3B2A20'))
t.pintar(R(25,15,27,16),P(PEL,.45))
# casco em espiral
cx,cy=12.2,13.6; d=np.hypot(X+.5-cx,(Y+.5-cy)*1.04); an=np.arctan2(Y+.5-cy,X+.5-cx); cas=d<7.6
t.pintar(cas,P(CAS,.66-.035*(X-cx)-.05*(Y-cy)))
pts=[]
for a in np.linspace(0,2*np.pi*2.05,120): R0=6.9-2.95*a/(2*np.pi); pts.append((cx-.5+R0*math.cos(a+.6),cy-.5+R0*math.sin(a+.6)))
ln=t.linha(pts,1)&cas; t.pintar(ln,P(CAS,.05),.85)
luz=np.zeros_like(ln); luz[1:,1:]=ln[:-1,:-1]; t.pintar(luz&cas&~ln,P(MEL,.85-.03*(X-cx)-.03*(Y-cy)),.6)
t.pintar(cas&(d>6.6)&(X+Y>cx+cy+3),P(CAS,.0),.45); t.pintar((((Y==8)&(X>=8)&(X<11))|((X==8)&(Y==9))),H('#FFF6EA'),.85)
# gotas
def gota(x,y,s):
    t.pintar(t.elip(x,y,s,s*1.15),H('#BFE0E8'),.85); t.pintar(t.elip(x+.3,y+s*.45,s*.6,s*.45),H('#F4FAFB'),.8); t.pintar(R(int(x-s*.5),int(y-s*.6),int(x-s*.5)+1,int(y-s*.6)+1),H('#FFFFFF'))
gota(29,29.,1.3); gota(4.5,25.6,1.2); gota(22.,26,1.)
fim(t,'caracol.png',.007)
