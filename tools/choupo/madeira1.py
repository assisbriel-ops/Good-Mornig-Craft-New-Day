# Choupo (1), rodada 1: cor da madeira (1 a 3). Tabua, topo, descascado e topo descascado. Rodar na raiz do repo.
import sys,os;sys.path.insert(0,'tools')
for p in ('/mnt/project-files/jardim-palido',): sys.path.insert(0,p)
from tijolo3 import cubo,cubo2,fundo,ft
from gm_tools import *; from gm_tools import _img
J='/mnt/project-files/choupo/'; P='proximas/26.3/assets/minecraft/textures/block/'
b=lambda n:abrir(caminho('block/'+n)); casca=abrir(P+'poplar_log.png')
yy,xx=np.mgrid[0:16,0:16]
def cor(a):                                   # matiz e saturacao medianas de uma textura GM
    l=oklab(a)[opaco(a)];return np.median(l,0)[1:]
def madeira(forma,ab,Lm,g):                   # desenho da GM, so troca a cor
    l=oklab(b(forma))[...,0];L=np.minimum(Lm+(l-np.median(l))*g,.93)
    k=np.clip(1-1.6*np.clip(Lm-L,0,.3),.7,1)
    return np.dstack([np.clip(np.rint(rgb(np.dstack([L,ab[0]*k,ab[1]*k]))),0,255),np.full((16,16),255.)])
def topo(ab,Lm,g):                            # aneis na madeira nova, borda na casca do choupo (carvalho -35% de saturacao)
    o=madeira('oak_log_top',ab,Lm,g);fora=np.maximum(abs(xx-7.5),abs(yy-7.5))>7
    o[fora]=ajustar(b('oak_log_top'),kC=.65)[fora];return o
OP=[('1 · Fumaça','cinza quente, da terracota',cor(b('terracotta')),.62,.95),
    ('2 · Maçã','vermelho fundo, da folha vermelha',cor(abrir(P+'red_poplar_leaves.png'))*.76,.43,.85),
    ('3 · Abóbora assada','laranja queimado, da folha laranja',cor(abrir(P+'orange_poplar_leaves.png'))*.80,.53,.85)]
K=[dict(t=madeira('oak_planks',ab,L,g),topo=topo(ab,L+.05,g*.85),d=madeira('stripped_oak_log',ab,L+.03,g),dt=madeira('stripped_oak_log_top',ab,L+.05,g*.9)) for _,_,ab,L,g in OP]
if __name__=='__main__':
    folhas=[abrir(P+c+'_poplar_leaves.png') for c in('red','orange','yellow')]
    W,D=fundo(1120,1130,'Madeira do choupo: 1, 2 ou 3?','Na parede: a tábua nova no meio, mangue à esquerda e acácia à direita. Embaixo, a árvore.')
    for i,(n,s,ab,L,g) in enumerate(OP):
        k=K[i];X=40+i*360;print(n,np.hypot(*ab).round(3),np.degrees(np.arctan2(ab[1],ab[0])).round())
        for q,nm in(('t','poplar_planks'),('topo','poplar_log_top'),('d','stripped_poplar_log'),('dt','stripped_poplar_log_top')): _img(k[q]).save(J+f'{nm}-{i+1}.png')
        D.text((X,76),n,font=ft(24),fill='white');D.text((X,110),s,font=ft(15),fill='#E3E8DA')
        for j,q in enumerate(('t','d')):
            W.paste(_img(k[q]).convert('RGB').resize((156,156),0),(X+j*164,140))
        im=Image.new('RGB',(64,48))
        G=[[b('mangrove_planks'),k['t'],k['t'],b('acacia_planks')]]*2+[[casca,k['t'],k['t'],k['d']]]
        for y in range(3):
            for x in range(4): im.paste(_img(G[y][x]).convert('RGB'),(x*16,y*16))
        W.paste(im.resize((320,240),0),(X,312))
        for j,(l,c) in enumerate(((casca,k['topo']),(k['d'],k['dt']))):
            c=cubo2(l,c,5);W.paste(c,(X+j*164,566),c)
        im=Image.new('RGBA',(80,80),(150,190,230,255))
        F=['.021.','10210','.1T0.','..T..','ttttt']
        for y,r in enumerate(F):
            for x,ch in enumerate(r):
                if ch=='.':continue
                a=casca if ch=='T' else k['t'] if ch=='t' else folhas[int(ch)]
                a=_img(a);im.paste(a,(x*16,y*16),a)
        W.paste(im.resize((320,320),0).convert('RGB'),(X,746))
    W.save(J+'madeira-rodada1.png')
    for k in K:
        q=k['t'][...,:3];e=np.zeros((16,16),bool)
        for ax in(0,1):
            for s in(1,-1): e|=(q==np.roll(q,s,ax)).all(-1)
        print('iguais %.0f%%'%(e.mean()*100))
