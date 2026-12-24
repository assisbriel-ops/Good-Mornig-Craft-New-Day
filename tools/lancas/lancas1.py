# Lancas GM, rodada 1. Rodar na raiz do repositorio. s = distancia da ponta na diagonal, d = lado (negativo = claro)
import sys; sys.path.insert(0,'tools')
from gm_tools import *
from gm_tools import _f
import numpy as np
from PIL import Image, ImageDraw
A='assets/minecraft/textures/item/'; P='proximas/1.21.9/assets/minecraft/textures/item/'
def px(p,f):
    a=np.array(Image.open(p).convert('RGBA')).astype(float); c=a[a[...,3]>127][:,:3]
    q=oklab(c); l=np.c_[q[:,0],np.hypot(q[:,1],q[:,2]),np.degrees(np.arctan2(q[:,2],q[:,1]))%360]; m=np.array([bool(f(*v)) for v in l])
    assert m.any(),p
    c=c[m]; l=l[m]; return c[np.argsort(l[:,0])]
hue=lambda H:H%360
R={ # toda cor sai de pixel de ferramenta GM
 'mad':px(A+'wooden_pickaxe.png',lambda L,C,H:C>.04),
 'preto':px(A+'iron_pickaxe.png',lambda L,C,H:C<.02 and L<.45),
 'pedra':px(A+'stone_shovel.png',lambda L,C,H:C<.02),
 'pedrae':px(A+'stone_axe.png',lambda L,C,H:C<.02),
 'verm':px(A+'iron_pickaxe.png',lambda L,C,H:C>.08),
 'cobre':px(P+'copper_shovel.png',lambda L,C,H:C>.08 and L>.55),
 'cobree':px(P+'copper_pickaxe.png',lambda L,C,H:L<.45 and C>.05 and H<35),
 'ferro':px(A+'iron_sword.png',lambda L,C,H:C<.02 and L>.6),
 'aco':px(A+'iron_shovel.png',lambda L,C,H:C<.02 and L<.65),
 'prata':px(A+'golden_axe.png',lambda L,C,H:C<.02 and L>.5),
 'ouro':px(A+'golden_sword.png',lambda L,C,H:C>.05 and 70<H<115 and L>.6),
 'joia':px(A+'golden_pickaxe.png',lambda L,C,H:C>.1 and H<60),
 'diam':px(A+'diamond_sword.png',lambda L,C,H:C>.02 and H>180),
 'cinza':px(A+'diamond_pickaxe.png',lambda L,C,H:C<.03 and L<.7),
 'neth':px(A+'netherite_sword.png',lambda L,C,H:C>.08 and H<45),
 'dneth':px(A+'netherite_pickaxe.png',lambda L,C,H:C>.08 and H>60),
}
def cor(r,t):
    q=R[r]; k=oklab(q)[:,0]; return q[np.abs(k-(k[0]+np.clip(t,0,1)*(k[-1]-k[0]))).argmin()]
def lam(s,d,w,claro=.95,esc=.2,fio=0):  # lamina: lado claro, nervura, lado escuro
    if abs(d)>w: return None
    return (claro+esc)/2-(claro-esc)/2*d/max(w,1)+(.18 if d==0 else 0)
def haste(r,t=.5): return lambda s,d:(r,t+(.22 if d<=0 else -.22)) if d in(0,1) and s>=12 else None
def rabo(s,d,s0,r='verm'): # pontas da amarracao
    if (s,d) in {(s0,2),(s0+1,3),(s0+2,4),(s0+3,5),(s0+2,2),(s0+3,3),(s0+4,4)}: return (r,.65-.12*(d-2))
def faixa(s,d,a,b,r,w=1,t=.6): # luva
    if a<=s<=b and abs(d)<=w: return (r,t-.3*d/max(w,1))
W=lambda tab,s:max(np.interp(s,*zip(*tab)),1 if s==1 else 0)
def l1(s,d,F):
    w=W([(0,0),(4,1),(9,2),(12,2)],s)
    if s<=11 and abs(d)<=w: return('mad',lam(s,d,w,1,.55))
    return faixa(s,d,12,14,'preto') or haste('mad',.45)(s,d)
def l2(s,d,F):
    w=W([(0,0),(3,1.5),(8,3.6),(10,3.6),(14,1)],s)
    if s<=14 and abs(d)<=w: return('mad',lam(s,d,w,.95,.3))
    return faixa(s,d,15,18,'preto') or haste('mad',.45)(s,d)
def l3(s,d,F):
    w=W([(0,0),(9,4.6),(11,4.6),(13,2)],s)
    if (s,d) in {(5,-2),(8,3),(9,-4),(11,4)}: return None
    if s<=13 and abs(d)<=w: return('pedra',(.35 if s<4 else .75 if d<-1 else .5 if d<=1 else .15)+(.2 if (s,d) in {(4,0),(6,-2),(7,-1),(9,1),(10,0)} else 0))
    return faixa(s,d,14,17,'verm') or rabo(s,d,18) or haste('mad')(s,d)
def l4(s,d,F):
    w=W([(0,0),(3,2),(15,2.2)],s)
    if (s,d) in {(6,1),(9,-2),(12,-1),(11,2)}: return None
    if s<=15 and abs(d)<=w: return('pedrae',(.95 if d<0 else .7 if d==0 else .3)-(.25 if s%5==0 else 0))
    if s in(16,17,19,20) and abs(d)<=1: return('verm',.6-.2*d)
    return haste('mad')(s,d)
def l5(s,d,F):
    w=W([(0,0),(3,2),(7,4),(10,4),(14,1.5)],s)
    if s<=14 and abs(d)<=w: return('cobre',lam(s,d,w,1,.1))
    return faixa(s,d,15,21,'cobree') or haste('mad')(s,d)
def l6(s,d,F):
    w=W([(0,0),(11,5),(14,5.5)],s)
    if (s<=11 and abs(d)<=w) or (12<=s<=14 and 3<=abs(d)<=w): return('cobre',lam(s,d,w,1,.1))
    return faixa(s,d,12,19,'cobree') or haste('mad')(s,d)
def l7(s,d,F):
    w=W([(0,0),(4,2),(10,3),(13,1.4)],s)
    if s<=13 and abs(d)<=w: return('ferro',lam(s,d,w,1,.15))
    if 16<=s<=20 and 2<=d<=8-(2 if s==18 else 1 if s in(17,19) else 0): return('verm',.95-.12*((d//2)%2)-.12*(s-16)/2)
    return faixa(s,d,14,21,'preto') or haste('aco',.55)(s,d)
def l8(s,d,F):
    w=W([(0,0),(4,2),(9,2.6),(13,1.4)],s)
    if s<=13 and abs(d)<=w: return('ferro',lam(s,d,w,1,.15))
    if (15<=s<=16 and abs(d)<=5) or (s in(13,14) and abs(d) in(5,6)): return('ferro',.55-.07*d)
    return faixa(s,d,14,18,'preto') or faixa(s,d,19,21,'verm') or rabo(s,d,22) or haste('aco',.55)(s,d)
def l9(s,d,F):
    w=W([(0,0),(5,2.2),(9,2),(13,1)],s)
    if s<=12 and abs(d)<=w: return('ouro',lam(s,d,w,1,.2))
    a=abs(d)
    if (s,a) in {(12,2),(11,3),(12,4),(10,4),(11,5),(9,5),(8,6),(9,7),(10,8),(11,7)}: return('ouro',.75 if d<0 else .4)
    if 13<=s<=15 and a<=1: return('joia',.6-.3*d)
    if s in(16,17) and a<=2: return('ouro',.6-.2*d)
    return faixa(s,d,18,21,'preto') or haste('prata',.55)(s,d)
def l10(s,d,F):
    w=W([(0,0),(4,1.5),(6,2),(9,4.6),(11,5),(12,3),(15,1.2)],s)
    if s in(10,11) and abs(d)<=1: return('joia',.6-.3*d)
    if s<=14 and abs(d)<=w: return('ouro',lam(s,d,w,1,.15))
    return faixa(s,d,15,16,'joia') or faixa(s,d,17,21,'preto') or haste('prata',.55)(s,d)
def seg(s,d):
    if d in(0,1) and s>=15: return ('cinza',(.85 if (s//3)%2 else .25)-.15*d)
def l11(s,d,F):
    w=W([(0,0),(5,3.2),(10,4),(14,2)],s)
    if s<=14 and abs(d)<=w:
        t=.95 if d<0 and s<9 else .7 if d<0 else .45 if s<8 else .15
        return('diam',t+(.15 if d==0 else 0))
    return faixa(s,d,15,17,'preto',2) or seg(s,d)
def l12(s,d,F):
    w=W([(0,0),(4,2),(12,2.6),(14,2)],s)
    if s<=14 and abs(d)<=w: return('diam',.95 if d<0 else .75 if d==0 else .3)
    a=abs(d)
    if 8<=s<=15 and a>=3 and abs(a-(6-(s-8)*.4))<=min(1.3,(s-7)*.6): return('diam',.75 if d<0 else .2)
    return faixa(s,d,15,18,'preto',2) or seg(s,d)
def hn(s,d,F):
    if d in(0,1) and s>=15:
        if s>=F-8 : return('dneth',.65-.3*d)
        return('preto',.6-.35*d)
def l13(s,d,F):
    a=abs(d)
    w=W([(0,0),(4,1.4),(14,2)],s)
    if s<=14 and a<=w: return('neth',lam(s,d,2,.95,.2))
    c=13-W([(2,0),(5,.5),(8,3.5)],a)
    if 2<=a<=8 and abs(s-c)<=(1.1 if a<7 else .6): return('neth',.7 if d<0 else .35)
    return faixa(s,d,15,17,'dneth',2) or hn(s,d,F)
def l14(s,d,F):
    c=W([(0,0),(3,-2.6),(7,-1.2),(11,.6),(17,0)],s); w=W([(0,.3),(3,1.1),(7,2),(12,2.4),(17,1.2)],s)
    if s<=17 and abs(d-c)<=w: return('neth',.95 if d-c>w-1.3 else .6 if d-c>-.6 else .2)
    return faixa(s,d,18,20,'dneth',2) or hn(s,d,F)
L=[l1,l2,l3,l4,l5,l6,l7,l8,l9,l10,l11,l12,l13,l14]
def faz(f,N=16,mao=False):
    o=np.zeros((N,N,4)); rng=np.random.default_rng(5)
    for y in range(N):
        for x in range(N):
            r=f((N-1)-(x-y),x+y-(N-1),2*(N-1)); j=rng.uniform(-.09,.09)
            if r: o[y,x,:3]=cor(r[0],r[1]+j); o[y,x,3]=255
    return Image.fromarray(np.rint(o[:,::-1] if mao else o).astype(np.uint8),'RGBA')
if __name__=='__main__':
    from PIL import ImageFont
    M=[('madeira','wooden'),('pedra','stone'),('cobre','copper'),('ferro','iron'),('ouro','golden'),('diamante','diamond'),('netherita','netherite')]
    E=8; C=150; X0=170
    im=Image.new('RGB',(X0+7*C,1090),(60,60,60)); D=ImageDraw.Draw(im); y=16
    f=_f(22)
    for i,(n,_) in enumerate(M): D.text((X0+i*C+C//2-6,y+10),n,font=f,fill='white',anchor='mm')
    def lin(y,ims,rot,h=136,e=E):
        D.text((14,y+h//2),rot,font=_f(20),fill='white',anchor='lm')
        for i,a in enumerate(ims):
            D.rectangle((X0+i*C,y,X0+i*C+136,y+h-1),fill=(139,139,139)); a=a.resize((a.width*e,a.height*e),0)
            im.paste(a,(X0+i*C+(137-a.width)//2,y+(h-a.height)//2),a)
    lin(44,[Image.open((P if m=='copper' else A)+m+'_sword.png').convert('RGBA').crop((0,0,16,16)) for _,m in M],'espada\nGM (atual)')
    lin(190,[Image.open(f'vanilla/1.21.11/textures/item/{m}_spear.png').convert('RGBA') for _,m in M],'lança do\njogo hoje')
    y=346
    for k in(0,1):
        for i in range(7): D.text((X0+i*C+68,y+12),str(2*i+1+k),font=_f(26),fill=(255,220,120),anchor='mm')
        lin(y+30,[faz(L[2*i+k]) for i in range(7)],'no inventário'); 
        lin(y+176,[faz(L[2*i+k],32,True) for i in range(7)],'na mão',136,4); y+=346
    im=im.crop((0,0,im.width,y)); im.save('/mnt/project-files/lancas/lancas-rodada1.png')
