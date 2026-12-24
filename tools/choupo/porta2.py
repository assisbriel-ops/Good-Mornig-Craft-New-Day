# Choupo (1), rodada 5: porta 8 (folha) em outras cores, 11 a 13. Contorno e nervuras na madeira branca. Rodar na raiz do repo.
import sys;sys.path.insert(0,'/mnt/project-files/choupo');sys.path.insert(0,'tools')
from porta1 import *; from gm_tools import _img
cr=lambda n,k=1.:cor(abrir(P+n+'.png'))*k
def tinta(ab,Lm,g):
    Lx=Lm+d*g;Lx=Lx+fibra(21,True,.006);k=np.clip(1-1.5*np.clip(Lm-Lx,0,.3),.7,1)
    o=np.dstack([np.clip(np.rint(rgb(np.dstack([Lx,ab[0]*k,ab[1]*k]))),0,255),np.where(m,255.,0)])
    o[folha,:3]=alvo(.895+(L0-.59)*1.0)[folha];o[metal]=A0[metal];return o
C=[('11 · Maçã','vermelho da folha vermelha',tinta(cr('red_poplar_leaves',.80),.44,1.)),
   ('12 · Abóbora','laranja da folha laranja',tinta(cr('orange_poplar_leaves',.85),.63,1.1)),
   ('13 · Casca','marrom do tronco do choupo',tinta(cor(casca),.41,.95))]
if __name__=='__main__':
    for n,(_,_,a) in zip((11,12,13),C): _img(a[:16]).save(J+f'porta-{n}-top.png');_img(a[16:]).save(J+f'porta-{n}-bottom.png')
    T_=[('8 · Branca','como você viu',A)]+C
    folhas=[abrir(P+c+'_poplar_leaves.png') for c in('red','orange','yellow')]
    W,D=fundo(1120,1000,'Porta de folha: que cor? 8, 11, 12 ou 13','O contorno e as nervuras são da madeira branca. Embaixo, cada porta numa casinha de choupo.')
    for i,(n,s,a) in enumerate(T_):
        X=40+i*264;D.text((X,76),n,font=ft(22),fill='white');D.text((X,106),s,font=ft(15),fill='#E3E8DA')
        q=_img(a).resize((240,480),0);W.paste(q,(X,136),q)
        cn=Image.new('RGB',(48,64),(150,190,230))
        for x in range(3): f=_img(folhas[(x+i)%3]);cn.paste(f,(x*16,0),f)
        for y in(1,2,3):
            for x in range(3): cn.paste(_img(casca if x==0 else S['t']).convert('RGB'),(x*16,y*16))
        cn.paste('#4B5562',(16,32,32,64));q=_img(a);cn.paste(q,(16,32),q);W.paste(cn.resize((240,320),0),(X,632))
    W.save(J+'porta-rodada2.png')
