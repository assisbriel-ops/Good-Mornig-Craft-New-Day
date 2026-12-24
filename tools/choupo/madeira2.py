# Choupo (1), rodada 2: madeira branca (4 a 6), fumaca (terracota) so nas frestas e sombras. Rodar na raiz do repo.
import sys;sys.path.insert(0,'/mnt/project-files/choupo');sys.path.insert(0,'tools')
from madeira1 import *; from gm_tools import _img
Q='proximas/1.21.4/assets/minecraft/textures/block/'
u=cor(b('terracotta'));u=np.array([np.cos(np.radians(67)),np.sin(np.radians(67))])  # fumaca da opcao 1, 10 graus menos rosada: tao clara, a original lia rosa
def branca(forma,Lm,cima,baixo,cmax):         # claro quase plano e branco; so o escuro da GM desce e ganha a fumaca
    l=oklab(b(forma))[...,0];d=l-np.median(l);L=np.where(d>0,Lm+d*cima,Lm+d*baixo);ax=0 if forma=='stripped_oak_log' else 1;f=np.random.default_rng(7).normal(0,1,(16,16));f=(f+.8*np.roll(f,1,ax))/1.3   # fibra no sentido da tabua
    L=np.minimum(L+.007*f,.985)
    C=.004+(cmax-.004)*np.clip((.95-L)/.22,0,1)
    return np.dstack([np.clip(np.rint(rgb(np.dstack([L,u[0]*C,u[1]*C]))),0,255),np.full((16,16),255.)])
def conj(baixo,cmax,Lm):
    t=branca('oak_log_top',Lm-.015,.30,baixo*.75,cmax);fora=np.maximum(abs(xx-7.5),abs(yy-7.5))>7
    t[fora]=ajustar(b('oak_log_top'),kC=.65)[fora]
    return dict(t=branca('oak_planks',Lm,.38,baixo,cmax),topo=t,d=branca('stripped_oak_log',Lm,.38,baixo,cmax),dt=branca('stripped_oak_log_top',Lm-.015,.30,baixo*.75,cmax))
OP=[('4 · Branca suave','fumaça bem leve nas frestas',.62,.016,.94),('5 · Branca','fumaça leve, frestas mais visíveis',1.0,.024,.935),('6 · Branca marcada','a fumaça da 1 inteira nas frestas',1.45,.034,.93)]
K=[conj(x,c,L) for _,_,x,c,L in OP]
if __name__=='__main__':
    folhas=[abrir(P+c+'_poplar_leaves.png') for c in('red','orange','yellow')];pal=abrir(Q+'pale_oak_planks.png')
    W,D=fundo(1120,1130,'Madeira branca do choupo: 4, 5 ou 6?','Na parede: a branca no meio, carvalho pálido à esquerda e bétula à direita. Embaixo, a árvore.')
    for i,(n,s,*_) in enumerate(OP):
        k=K[i];X=40+i*360
        for q,nm in(('t','poplar_planks'),('topo','poplar_log_top'),('d','stripped_poplar_log'),('dt','stripped_poplar_log_top')): _img(k[q]).save(J+f'{nm}-{i+4}.png')
        D.text((X,76),n,font=ft(24),fill='white');D.text((X,110),s,font=ft(15),fill='#E3E8DA')
        for j,q in enumerate(('t','d')): W.paste(_img(k[q]).convert('RGB').resize((156,156),0),(X+j*164,140))
        im=Image.new('RGB',(64,48));G=[[pal,k['t'],k['t'],b('birch_planks')]]*2+[[casca,k['t'],k['t'],k['d']]]
        for y in range(3):
            for x in range(4): im.paste(_img(G[y][x]).convert('RGB'),(x*16,y*16))
        W.paste(im.resize((320,240),0),(X,312))
        for j,(l,c) in enumerate(((casca,k['topo']),(k['d'],k['dt']))):
            c=cubo2(l,c,5);W.paste(c,(X+j*164,566),c)
        im=Image.new('RGBA',(80,80),(150,190,230,255))
        for y,r in enumerate(['.021.','10210','.1T0.','..T..','ttttt']):
            for x,ch in enumerate(r):
                if ch=='.':continue
                a=_img(casca if ch=='T' else k['t'] if ch=='t' else folhas[int(ch)]);im.paste(a,(x*16,y*16),a)
        W.paste(im.resize((320,320),0).convert('RGB'),(X,746))
        for q in k:
            c=k[q][...,:3];e=np.zeros((16,16),bool)
            for ax in(0,1):
                for z in(1,-1): e|=(c==np.roll(c,z,ax)).all(-1)
            print(n,q,'iguais %.0f%%'%(e.mean()*100),'L',oklab(c)[...,0].min().round(2),np.median(oklab(c)[...,0]).round(2),oklab(c)[...,0].max().round(2))
    W.save(J+'madeira-rodada2.png')
