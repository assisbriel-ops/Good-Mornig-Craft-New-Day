"""Folhas de partículas do Bedrock montadas com as partículas da GM."""
from base import *
P=lambda n:gm('particle/'+n).astype(float)
def amp(a,n):return np.kron(a,np.ones((n//a.shape[0],n//a.shape[1],1)))
def fila(ns,vert):return np.concatenate([P(n) for n in ns],0 if vert else 1)
def tinge_val(a,ramp):return repinta(a,ramp)
def folha_principal():
    """particles.png em 512x512 (casas de 32): o jogo lê em proporção, então os desenhos de 16 e 32 da GM cabem sem perder pixel."""
    o=np.zeros((512,512,4))
    def poe(cx,cy,a,n=32,dx=0):o[cy*32:cy*32+n,cx*32+dx:cx*32+dx+n]=amp(a,n)
    for i in range(8):
        poe(i,0,P(f'generic_{i}'));poe(i,8,P(f'effect_{i}'));poe(i,9,P(f'spell_{i}'));poe(i,11,P(f'glitter_{i}'));poe(i,12,P(f'spark_{i}'))
    for i in range(16):poe(i,10,P(f'explosion_{i}'))
    poe(0,1,P('splash_0'));poe(1,1,P('gm_pesca_1'))
    for i in range(4):poe(3+i,1,P(f'splash_{i}'))
    bol=P('bubble');cz=bol.copy();cz[...,:3]=oklab(bol[...,:3])[...,:1]**1*0+rgb(np.concatenate([oklab(bol[...,:3])[...,:1]+.08,np.zeros(bol.shape[:2]+(2,))],-1))
    poe(0,2,bol);poe(1,2,gm('entity/fishing_hook'));poe(2,2,cz)
    f=P('flash');o[64:192,128:256]=amp(f,128)
    ch=P('flame');lv=P('lava');fv=rampa_de(gm('item/emerald'),n=9);al=rampa_de(P('soul_fire_flame').astype(np.uint8),n=9)
    poe(0,3,ch);poe(2,3,P('soul_fire_flame'));poe(4,7,repinta(ch,fv))
    def centro(cx,cy,a):o[cy*32+8:cy*32+24,cx*32+8:cx*32+24]=a       # o jogo recorta só os 4x4 do meio
    centro(1,3,lv);centro(3,3,repinta(lv,al));centro(5,7,repinta(lv,fv))
    poe(0,4,P('note'));poe(1,4,P('critical_hit'));poe(2,4,P('enchanted_hit'))
    poe(0,5,P('heart'));poe(1,5,P('gm_bravo'));poe(2,5,P('gm_flor'))
    ros=gm('entity/villager/villager');poe(3,5,ros[8:18,8:16] if False else np.pad(ros[8:16,8:16],0))
    ag=rampa_de(gm('particle/splash_0'),n=4);ag[:,0]+=.25
    azul=oklab(np.array([hx(c) for c in('5E97B0','93BDDC','B8D5FF')]))
    poe(0,6,repinta(P('drip_hang'),azul));poe(1,6,repinta(P('drip_fall'),azul));poe(2,6,P('gm_brilho_x_1'))
    poe(0,7,P('drip_hang'));poe(1,7,P('drip_fall'));poe(2,7,P('drip_land'))
    for g,c in enumerate(('E0B32A','C873D0','959595','5188CF')):
        r=oklab(np.array([hx(c)]));r=np.concatenate([r-[.10,0,0],r,r+[.10,0,0]])
        for i in range(3):poe(g*3+i,13,repinta(P(f'gm_conduite_{i}'),r))
    for i,c in enumerate('abcdefghijklmnopqrstuvwxyz'):poe(*((i+1,14) if i<15 else (i-15,15)),P('sga_'+c))
    return o
def folhas(cor,linhas):
    """Folhinhas caindo: 4 desenhos, 7x7, em `linhas` tons. Forma da folha da GM: redondinha, com nervura."""
    D=['''
.....k.
..lLLk.
.lLLkL.
.LLkLm.
.LkLm..
.kmm...
.......''','''
.k.....
.kLl...
.LkLLl.
.mLkLL.
..mLkL.
...mmk.
.......''','''
.......
..lLl..
.lLLLL.
kkkkkk.
.LLLLm.
..mmm..
.......''','''
..lL...
.lLkL..
.LLkLm.
.LLkLm.
.LLkLm.
..LkL..
...k...''']
    o=vazio(7*linhas,28)
    for j in range(linhas):
        l=cor.copy();l[:,0]-=.05*j;c=rh4(l)
        for i,d in enumerate(D):o[j*7:j*7+7,i*7:i*7+7]=grade(d,dict(zip('kmLl',c)),7,7)
    return o
def rh4(l):return ['%02X%02X%02X'%tuple(int(round(v)) for v in c) for c in rgb(l)]
def nuvens(ns,ramp,alfa=None):
    o=[]
    for n,esc,dy in ns:
        a=P(n) if isinstance(n,str) else n;s=np.zeros((16,16,4));k=max(1,int(round(16*esc)));i=(np.arange(k)*a.shape[0]/k).astype(int);b=a[i][:,i];y0=min(16-k,max(0,(16-k)//2+dy));x0=(16-k)//2
        s[y0:y0+k,x0:x0+k]=b;o.append(repinta(s,ramp) if ramp is not None else s)
    return np.concatenate(o,0)
def bafo(s,r,semente,q=3,topo=None):
    """Bola de vapor da GM: bolas redondas com espiral de luz por dentro (a língua das fumaças gm_*), em 3 tons."""
    g=np.random.default_rng(semente);yy,xx=np.mgrid[0:16,0:16]+.5;a=np.zeros((16,16));m=np.zeros((16,16),bool)
    for cx,cy,rr in s:
        d=np.hypot(xx-cx,yy-cy);an=np.arctan2(yy-cy,xx-cx);dentro=d<rr;v=1.0+(( cx-xx)+(cy-yy))/(rr*4.5)
        esp=np.cos(an-d*1.9)>.35;v=np.where((d>rr*.25)&esp&(d<rr*.86),v-.45,v);a=np.where(dentro,v,a);m|=dentro
    o=np.zeros((16,16,4));t=np.clip((a-.45)/1.0,0,1)*(len(r)-1);o[...,:3]=rgb(r[np.rint(t).astype(int)]);o[...,3]=m*255;return o
B1=[[(6,4,2.6),(10,8,2.6)],[(6,6,4),(10,9,3.6)],[(6,6,5),(10,9,4)],[(8,7.5,5.6)],[(7,7.5,5),(12,4,2.5)],[(7,9,4.6),(9,3.5,2.4)],[(7,8.5,3.8),(7,2.5,2)],[(4.5,4,2),(10,8.5,3)]]
B2=[[(6,8,4.4),(4,13,2)],[(8,9.5,5.5)],[(6,8,5),(11,10,4.5)],[(8,10,6),(7,5,3.6)],[(7,6,5),(11,10,5)],[(9,7,5.4),(5,11,4.6)],[(5.5,6,5),(10.5,9,5.6)],[(5.5,6,5),(10.5,10,5.6),(11,4.5,4)]]
B3=[[(6,4,2.6),(10,8,2.6)],[(6,7,4),(11,9,3)],[(6,6,4.6),(9.5,8,4.4)],[(8,7.5,5.4)],[(7,8.5,4.6),(12.5,3,2)],[(6.5,8,4),(12,4,2)],[(7,9,2.8),(11,3,1.3)],[(8,8,2),(11,4,.9)]]
B4=[[(4.5,11,4),(11,11,4.4),(8,8.5,4)],[(5,11,4.4),(11,11,4.4),(8,6,4.4)],[(7,4,3.4),(13,5,2.2),(5,11,3),(11,12,3.6)],[(8,3,2.2),(4,9,3.4),(12,7,2.2),(10,13,3)],[(6,10,2.8),(9,4,1.8),(13,8,2),(12,13,2)],[(5,10,2.6),(12,6,1.8),(9,14,1.5)],[(6,8,2.2),(12,4,1.3),(10,13,1.3)],[(5,4,1.6),(11,6,1)]]
def gm_detec(n):
    """Luz do gerador do desafio: coluna que encolhe em 5 quadros."""
    a=P(n);r=rampa_de(a.astype(np.uint8),n=6);o=np.zeros((8,8,4));c=rgb(r)
    for x,hh in enumerate((6,3,3,1,1)):
        for y in range(hh):o[y,x]=[*c[min(5,int(x*1.0)+ (4-y if y<4 else 0)//1)],255]
    return o
