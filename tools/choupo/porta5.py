# Choupo (1), rodada 8: porta final 17 (a 16 com argola do carvalho GM, ripas entre a 15 e a 16, branco da folha mais quente) e icone 18. Rodar na raiz do repo.
import sys;sys.path.insert(0,'/mnt/project-files/choupo');sys.path.insert(0,'tools')
from porta4 import *; from gm_tools import _img
import os
# folha 2 px mais baixa, simetrica: nervura de 2 px no centro exato (colunas 7 e 8), 14 px de largura
kk=np.where(xx2>7,xx2-8,7-xx2);H={3:0,4:1,5:2,6:3,7:4,8:5,9:5,10:6,11:6,12:6,13:6,14:5,15:5,16:4,17:3,18:2,19:1,20:0,21:0}
cont=np.zeros((32,16),bool);nerv=cont.copy();furo=cont.copy()
for y,h in H.items():
    for x in range(16):
        k=kk[y,x]
        if k==h: cont[y,x]=True
        elif k<h: (nerv if k==0 or any(y==r-k for r in(10,14,18)) else furo)[y,x]=True
FO=cont|nerv;s_=np.roll(FO,1,0)&~FO&~furo
OAK=porta('oak');org='gm-original/4.95/assets/minecraft/textures/blocks/door_wood_'
arg=(yy2>18)&(yy2<23)&(xx2>10)&(xx2<15)&(np.ptp(OAK[...,:3],axis=2)<2)       # argola: pixels literais da oak_door
dob_=metal&(xx2<2)
RIP=[.090,.030,.078,.020,.064,.038]                                          # tom de cada ripa: 15 = .02, 16 = .09
def marrom(L,Lm):
    q=np.clip(1-.9*np.clip(Lm-L,0,.3),.75,1);return np.clip(np.rint(rgb(np.dstack([L,abc[0]*q,abc[1]*q]))),0,255)
def branco(L,C): return np.clip(np.rint(rgb(np.dstack([L,u[0]*C,u[1]*C]))),0,255)
L=np.zeros((32,16));Lm=L.copy();k=0
for y in range(32):
    Lm[y]=LC+RIP[k]
    if y in JUN: L[y]=LC-.10+fd[y]*.7;k+=1
    else: L[y]=LC+RIP[k]+.022*(y==0 or y-1 in JUN)-.018*(y+1 in JUN)+fd[y]
L+=G;L[:,0]+=.012;L[:,15]-=.03;L[31]-=.05;L[s_]-=.055
L[20,12:14]-=.045;L[21,12:14]-=.03;L[23,11:15]-=.05                          # sombra da argola
F=np.dstack([marrom(L,Lm),np.where(furo,0,255.)])
F[cont,:3]=branco(.905-.0015*yy2+fb*.7,np.full((32,16),.016))[cont]
F[nerv,:3]=branco(.858+fb*.7,np.full((32,16),.021))[nerv]
F[dob_]=A0[dob_];F[arg]=OAK[arg]
# icone 10x15
I=np.zeros((16,16,4));HI={2:0,3:1,4:2,5:3,6:3,7:3,8:3,9:2,10:1,11:0}
sj=(5,8,12);k=0;ti=[.085,.03,.07,.025]
for y in range(1,16):
    for x in range(3,13):
        l=LC+ti[k]+.018*(y==1)-.03*(x==12)+fd[y,x]*.8-.02*(y-1)/14-.045*(y==15)
        if y in sj: l=LC-.09+fd[y,x]*.7
        I[y,x,:3]=marrom(np.array([[l]]),LC+ti[k])[0,0];I[y,x,3]=255
    k+=y in sj
for y,h in HI.items():
    for x in range(3,13):
        k=x-8 if x>7 else 7-x
        if k==h: I[y,x,:3]=branco(np.array([[.90]]),np.array([[.016]]))[0,0]
        elif k<h:
            if k==0 or y==9-k: I[y,x,:3]=branco(np.array([[.858]]),np.array([[.021]]))[0,0]
            else: I[y,x]=0
ioak=b('../item/oak_door');nm=(ioak[...,3]>0)&(np.ptp(ioak[...,:3],axis=2)<4)
I[nm]=ioak[nm]
if __name__=='__main__':
    print('argola px',arg.sum(),'icone metal',[tuple(map(int,p)) for p in zip(*np.nonzero(nm))])
    o=abrir(org+'lower.png');print('argola igual a original:',np.abs(o[...,:3]-OAK[16:,:,:3])[arg[16:]].max());print('simetrica:',(furo==furo[:,::-1]).all() and (FO==FO[:,::-1]).all())
    c=F[...,:3];e=np.zeros((32,16),bool)
    for ax in(0,1):
        for z in(1,-1): e|=(c==np.roll(c,z,ax)).all(-1)
    print('iguais %.0f%%'%(e[~furo].mean()*100))
    _img(F[:16]).save(J+'porta-17-top.png');_img(F[16:]).save(J+'porta-17-bottom.png');_img(I).save(J+'icone-porta-18.png')
    folhas=[abrir(P+c+'_poplar_leaves.png') for c in('red','orange','yellow')]
    W,D=fundo(1120,960,'Porta do choupo: a 17 e o ícone 18 estão ok?','Na casinha, a 17 na parede de choupo e a porta de carvalho da GM, com a mesma argola.')
    for i,(n,a) in enumerate((('16 · como você viu',E16),('17 · ajustada',F))):
        D.text((40+i*284,80),n,font=ft(22),fill='white');z=_img(a).resize((256,512),0);W.paste(z,(40+i*284,124),z)
    cn=Image.new('RGB',(80,80),(150,190,230))
    for x in range(5): f=_img(folhas[x%3]);cn.paste(f,(x*16,0),f);f=_img(folhas[(x+1)%3]);cn.paste(f,(x*16,16),f)
    for y in(2,3,4):
        for x in range(5): cn.paste(_img(casca if x==0 else S['t'] if x<3 else b('oak_planks')).convert('RGB'),(x*16,y*16))
    for x,a in((1,F),(3,OAK)): cn.paste('#4B5562',(x*16,48,x*16+16,80));z=_img(a);cn.paste(z,(x*16,48),z)
    W.paste(cn.resize((480,480),0),(608,140))
    D.text((40,662),'18 · Ícone da porta',font=ft(22),fill='white');D.rectangle((40,700,239,899),fill='#8B8B8B');z=_img(I).resize((192,192),0);W.paste(z,(44,704),z)
    D.text((324,662),'ao lado dos outros ícones',font=ft(22),fill='white')
    pal=abrir('proximas/1.21.4/assets/minecraft/textures/item/pale_oak_door.png')
    for k,a in enumerate([I]+[b('../item/'+n+'_door') for n in('oak','spruce','birch','mangrove','cherry')]+[pal]):
        X=324+k*106;D.rectangle((X,750,X+95,845),fill='#8B8B8B');z=_img(a).resize((80,80),0);W.paste(z,(X+8,758),z)
    W.save(J+'porta-rodada5.png')
