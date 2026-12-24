# Choupo (1), rodada 3: a 7. Tabua entre a 5 e a 6, topo com mais fumaca, branco no limite da GM (L 0,95: teto do carvalho palido aprovado, abaixo da la 0,967 e da neve 0,973). Rodar na raiz do repo.
import sys;sys.path.insert(0,'/mnt/project-files/choupo');sys.path.insert(0,'tools')
from madeira2 import *; from gm_tools import _img
LIM=.95
def branca3(forma,Lm,cima,baixo,cmax):
    l=oklab(b(forma))[...,0];d=l-np.median(l);L=np.where(d>0,Lm+d*cima,Lm+d*baixo)
    ax=0 if forma=='stripped_oak_log' else 1;f=np.random.default_rng(7).normal(0,1,(16,16));f=(f+.8*np.roll(f,1,ax))/1.3
    L=np.minimum(L+.007*f,LIM-.002-.004*(f<0));C=.006+(cmax-.006)*np.clip((Lm+.015-L)/.22,0,1)
    return np.dstack([np.clip(np.rint(rgb(np.dstack([L,u[0]*C,u[1]*C]))),0,255),np.full((16,16),255.)])
M=.908
def tp(f,x=1.3,c=.034): return branca3(f,M-.012,.22,x,c)
t=tp('oak_log_top');fora=np.maximum(abs(xx-7.5),abs(yy-7.5))>7;t[fora]=ajustar(b('oak_log_top'),kC=.65)[fora]
S=dict(t=branca3('oak_planks',M,.33,1.22,.029),topo=t,d=branca3('stripped_oak_log',M,.33,1.22,.029),dt=tp('stripped_oak_log_top'))
if __name__=='__main__':
    for q,nm in(('t','poplar_planks'),('topo','poplar_log_top'),('d','stripped_poplar_log'),('dt','stripped_poplar_log_top')):
        _img(S[q]).save(J+f'{nm}-7.png');L=lch(S[q])[0];c=S[q][...,:3];e=np.zeros((16,16),bool)
        for ax in(0,1):
            for z in(1,-1): e|=(c==np.roll(c,z,ax)).all(-1)
        print(nm,'med %.3f max %.3f min %.2f iguais %.0f%%'%(np.median(L),L.max(),L.min(),e.mean()*100))
    pal=abrir(Q+'pale_oak_planks.png');W,D=fundo(1120,1010,'Madeira branca do choupo: a 7 está ok?','Na parede de baixo, da esquerda: carvalho pálido, choupo 7 (tábua e descascado), lã branca, quartzo e neve.')
    for i,(n,k) in enumerate((('5 · como você viu',K[1]),('6 · como você viu',K[2]),('7 · ajustada',S))):
        X=40+i*360;D.text((X,80),n,font=ft(24),fill='white')
        for j,q in enumerate(('t','topo')): W.paste(_img(k[q]).convert('RGB').resize((156,156),0),(X+j*164,124))
        for j,(l,c) in enumerate(((casca,k['topo']),(k['d'],k['dt']))):
            c=cubo2(l,c,5);W.paste(c,(X+j*164,300),c)
    viz=[pal,S['t'],S['t'],S['d'],b('white_wool'),b('quartz_block_side'),b('snow')];im=Image.new('RGB',(16*13,16*6))
    col=[0,0,1,1,1,1,3,4,4,5,5,6,6]
    for y in range(6):
        for x,c in enumerate(col):
            a=viz[c]
            if y==5 and 2<=x<=6: a=casca if x in(2,6) else S['topo'] if x==4 else S['t']
            im.paste(_img(a).convert('RGB').crop((0,0,16,16)),(x*16,y*16))
    W.paste(im.resize((1040,480),0),(40,480));W.save(J+'madeira-rodada3.png')
