# Choupo (2), rodada 3: placas 8 a 10. Desenho das placas GM de carvalho, tabua no branco do choupo; muda a estaca e a viga. Rodar na raiz do repo.
import sys,os
sys.path[:0]=['/mnt/project-files/ajustes/cercas','/mnt/project-files/choupo','tools']
import porta5 as DO
from cercas1 import cerca,mover,CUBO,render,salvar,f
from gm_tools import *; from gm_tools import _img
from tijolo3 import fundo,ft
P='proximas/26.3/assets/minecraft/textures/block/';J='/mnt/project-files/choupo/'
A='assets/minecraft/textures/';Q='proximas/26.2/'+A
branca=abrir(P+'poplar_planks.png');casca=abrir(P+'poplar_log.png')
SRC={'block/poplar_sign':Q+'block/oak_sign.png','block/poplar_hanging_sign':Q+'block/oak_hanging_sign.png','gui/signs/poplar':Q+'gui/signs/oak.png','gui/hanging_signs/poplar':A+'gui/hanging_signs/oak.png','item/poplar_sign':A+'item/oak_sign.png','item/poplar_hanging_sign':A+'item/oak_hanging_sign.png'}
def estaca(n,a):                               # onde fica a estaca (ou a viga da pendurada)
    y,x=np.mgrid[0:a.shape[0],0:a.shape[1]]
    return {'block/poplar_sign':(x>=28)&(y<30),'block/poplar_hanging_sign':(y<14),'gui/signs/poplar':y>=12,'gui/hanging_signs/poplar':y<2,'item/poplar_sign':y>=11,'item/poplar_hanging_sign':y<0}[n]
kb=oklab(casca)[...,0];ab_e=np.median(oklab(casca).reshape(-1,3),0)
def monta(modo):
    r={}
    for n,p in SRC.items():
        a=abrir(p);l=oklab(a[...,:3]);L=l[...,0];C=np.hypot(l[...,1],l[...,2]);m=a[...,3]>0;est=estaca(n,a)&m;met=m&(C<.02)&('hanging' in n)&((L>.44)|('block' not in n))
        if n=='item/poplar_sign':
            la=np.array([(a[y,:,3]>0).sum() for y in range(16)]);est=m&(la<6)[:,None]
        o=a.copy();t=m&~est&~met;yf,xf=np.mgrid[0:a.shape[0],0:a.shape[1]];fr=t&{'block/poplar_sign':(yf>=2)&(yf<14)&(xf>=1)&(xf<25),'block/poplar_hanging_sign':(yf>=16)&(yf<26)&(xf>=2)&(xf<16)}.get(n,t);md=np.median(L[fr]);d=L-md
        N=np.where(d>0,.905+d*.30,.905+d*.62);ult=t&~np.vstack([t[1:],np.zeros((1,t.shape[1]),bool)]);N=np.where((d<-.13)&~ult&fr,.905+d*1.35,N)          # prego e letra seguem escuros
        C_=.006+.026*np.clip((.923-N)/.22,0,1);o[t,:3]=DO.branco(np.minimum(N,.945),C_)[t]
        e=est&~met
        if e.any():
            de=L-np.median(L[e])
            if modo=='porta': v=DO.marrom(DO.LC+.04+de*.8,np.full(L.shape,DO.LC+.04))
            elif modo=='casca': v=np.clip(np.rint(rgb(np.dstack([ab_e[0]+de*.8,np.full(L.shape,ab_e[1]),np.full(L.shape,ab_e[2])]))),0,255)
            else: N=.86+de*.6;v=DO.branco(np.minimum(N,.93),.006+.026*np.clip((.923-N)/.22,0,1))
            o[e,:3]=v[e]
        r[n]=np.rint(o)
    return r
OP=[(8,'8 · Estaca da porta','tábua branca, estaca e viga na madeira da porta',monta('porta')),(9,'9 · Estaca de casca','tábua branca, estaca e viga na casca escura',monta('casca')),(10,'10 · Toda branca','igual à cerca',monta('branca'))]
if __name__=='__main__':
    W,D=fundo(1120,1330,'Placas do choupo: 8, 9 ou 10?','O desenho é o das placas GM de carvalho. Da esquerda: placa, placa pendurada e os dois ícones.')
    for i,(n,t,s,K) in enumerate(OP):
        Y=76+i*405;D.text((40,Y),t,font=ft(24),fill='white');D.text((40,Y+32),s,font=ft(16),fill='#E3E8DA')
        cn=Image.new('RGB',(64,40),(150,190,230))
        for x in range(4):
            for y in range(3): cn.paste(_img(branca if x>1 else casca if x==0 else branca).convert('RGB'),(x*16,y*16))
        for k,(g,e) in enumerate((('gui/signs/poplar',12),('gui/hanging_signs/poplar',18))):
            a=K[g];X=40+k*330;D.rectangle((X,Y+66,X+309,Y+385),fill='#96BEE6')
            z=_img(a).resize((a.shape[1]*e,a.shape[0]*e),0);W.paste(z,(X+(310-z.width)//2,Y+66+(320-z.height)//2),z)
        for k,g in enumerate(('item/poplar_sign','item/poplar_hanging_sign')):
            X=710+k*190;D.rectangle((X,Y+66,X+179,Y+245),fill='#8B8B8B');z=_img(K[g]).resize((160,160),0);W.paste(z,(X+10,Y+76),z)
        for k,z in enumerate((K['item/poplar_sign'],abrir(A+'item/oak_sign.png'),abrir(A+'item/birch_sign.png'),abrir(A+'item/cherry_sign.png'))):
            X=710+k*94;D.rectangle((X,Y+296,X+87,Y+383),fill='#8B8B8B');z=_img(z).resize((80,80),0);W.paste(z,(X+4,Y+300),z)
        D.text((710,Y+264),'ao lado das outras',font=ft(16),fill='#E3E8DA')
        for g,a in K.items(): p=f'{J}placa-{n}/{g}.png';os.makedirs(os.path.dirname(p),exist_ok=True);_img(a).save(p)
    W.save(J+'placa-rodada1.png')
