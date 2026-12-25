# Choupo (2), rodada 2: cerca e portao 5 a 7. Mesmo recorte aprovado das outras madeiras (cerca 82, portao 88), so muda a madeira. Rodar na raiz do repo.
import sys,json
sys.path[:0]=['/mnt/project-files/ajustes/cercas','/mnt/project-files/choupo','tools']
import cercas3 as C3, portao2 as P2, portao3 as P3
import porta5 as DO
from cercas1 import cerca,mover,CUBO,render,salvar
from gm_tools import *; from gm_tools import _img
from tijolo3 import fundo,ft
P='proximas/26.3/assets/minecraft/textures/block/';J='/mnt/project-files/choupo/'
branca=abrir(P+'poplar_planks.png');casca=abrir(P+'poplar_log.png')
o=oklab(abrir(caminho('block/oak_planks')))[...,0];d=o-np.median(o);Lm=np.full((16,16),DO.LC+.055)      # tabua GM na madeira clara da porta
clara=np.dstack([DO.marrom(Lm+np.where(d>0,d*.45,d*.75),Lm),np.full((16,16),255.)])
def par(p):                                    # (cerca, portao) recortados da tabua p
    ant=[(m,m.T) for m in(C3,P2,P3)]
    for m,_ in ant: m.T=lambda n:p
    r=C3.folha3('x',82),P3.folha88('x')
    for m,t in ant: m.T=t
    return r
b_,c_=par(branca),par(clara)
def mista():                                   # postes na madeira da porta, travessas brancas
    F,G=b_[0].copy(),b_[1].copy();F[:,0:4]=c_[0][:,0:4];F[10:14,4:12]=c_[0][10:14,4:12]
    G[:11,0:2]=c_[1][:11,0:2];G[:11,14:16]=c_[1][:11,14:16];G[11:13,12:16]=c_[1][11:13,12:16];return F,G
OP=[(5,'5 · Branca','tudo na tábua do choupo',b_),(6,'6 · Dois tons','poste na madeira da porta, travessas brancas',mista()),(7,'7 · Madeira da porta','tudo na madeira clara da porta',c_)]
M='assets/minecraft/models/block/gm_fence_gate'
gate=lambda t:json.load(open(M+t+'.json'))['elements']
if __name__=='__main__':
    g=abrir(caminho('block/grass_block_top'))[:16,:16];g=np.dstack([g[...,:3]*np.array([0xDF,0x68,0x27])/255,np.full((16,16),255.)])
    ch=dict(CUBO);E=[]
    def bloco(x,y,z,t):
        e=mover(CUBO,x*16,z*16,t);e['from'][1]+=y*16;e['to'][1]+=y*16;return e
    for x in range(0,7):
        for z in(-1,0,1): E.append(bloco(x,-1,z,'#g'))
    for y in(0,1): E+=[bloco(6,y,0,'#l'),bloco(0,y,0,'#p')]
    for x in(5,3,1): E+=[mover(e,x*16,0,'#c') for e in cerca('ew')]
    E+=[mover(e,4*16,0,'#q') for e in gate('')]+[mover(e,2*16,0,'#q') for e in gate('_open')]
    W,D=fundo(1120,1500,'Cerca e portão do choupo: 5, 6 ou 7?','O desenho é o mesmo das outras madeiras. Portão fechado à esquerda e aberto à direita, na grama do bioma.')
    for i,(n,t,s,(F,G)) in enumerate(OP):
        salvar(F,J+f'cerca-{n}.png');salvar(G,J+f'portao-{n}.png')
        tx={'#c':F,'#q':G,'#p':branca,'#l':casca,'#g':g};Y=76+i*455
        D.text((40,Y),t,font=ft(24),fill='white');D.text((40,Y+32),s,font=ft(16),fill='#E3E8DA')
        im=render(E,lambda k:tx[k],18,17,9.1,1060,fundo=(150,190,230),centro=(56,10,8))
        W.paste(im.crop((10,345,1050,725)),(40,Y+60))
        v=np.concatenate([F[:16,:4].reshape(-1,4),F[:6,4:].reshape(-1,4)]);print(n,np.median(lch(F[None,:,:4])[0]) if 0 else '')
    W.save(J+'cerca-rodada1.png')
