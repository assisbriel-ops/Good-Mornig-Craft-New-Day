# Choupo (2), rodada 4: barco 11, no padrao das outras madeiras. Desenho do barco de betula GM (fundo de 24/12) no branco do choupo; bau, mastro e bandeira intactos. Rodar na raiz do repo.
import sys,os
sys.path[:0]=['/mnt/project-files/ajustes/cercas','/mnt/project-files/choupo','tools']
import porta5 as DO
from cercas1 import render,salvar
from gm_tools import *; from gm_tools import _img
from tijolo3 import fundo,ft
A='assets/minecraft/textures/';J='/mnt/project-files/choupo/';O=J+'barco-11/'
def branqueia(a,m,md,k=1.):
    L=oklab(a[...,:3])[...,0];d=L-md;N=np.minimum(np.where(d>0,.905+d*.33,.905+d*k),.945)
    o=a.copy();o[m,:3]=DO.branco(N,.006+.026*np.clip((.923-N)/.22,0,1))[m];return np.rint(o)
bo=abrir(A+'entity/boat/birch.png');cb=abrir(A+'entity/chest_boat/birch.png')
m=bo[...,3]>0;md=np.median(oklab(bo[...,:3])[...,0][19:,:64][m[19:,:64]])
R={'entity/boat/poplar':branqueia(bo,m,md)}
c=cb.copy();assert (cb[:64][m]==bo[m]).all();c[:64][m]=R['entity/boat/poplar'][m];R['entity/chest_boat/poplar']=c
ib=abrir(A+'item/birch_boat.png');ic=abrir(A+'item/birch_chest_boat.png')
ch=oklab(ib[...,:3]);yy,_=np.mgrid[0:16,0:16];casco=(ib[...,3]>0)&(yy>=8);L=ch[...,0];mi=np.median(L[8:10][casco[8:10]])
I=branqueia(ib,casco,mi,.62);R['item/poplar_boat']=I
assert (ic[casco]==ib[casco]).all();q=ic.copy();q[casco]=I[casco];R['item/poplar_chest_boat']=q
def barco():
    f=lambda x0,y0,x1,y1,t='#b':{'uv':[x0/8,y0/4,x1/8,y1/4],'texture':t}
    def cx(a,b,u,v,w,h,d,eixo):                # caixa do modelo do barco: w comprido, h alto, d fino
        fr=f(u+d,v+d,u+d+w,v+d+h);tr=f(u+2*d+w,v+d,u+2*d+2*w,v+d+h);la=f(u,v+d,u+d,v+d+h);tp=f(u+d,v,u+d+w,v+d)
        F={'north':fr,'south':tr,'east':la,'west':la} if eixo=='x' else {'east':fr,'west':tr,'north':la,'south':la}
        t=dict(tp); 
        if eixo=='z': t['rotation']=90
        return {'from':a,'to':b,'faces':{**F,'up':t}}
    return [{'from':[-14,0,-8],'to':[14,3,8],'faces':{'up':f(34,3,62,19),'north':f(3,0,31,3),'south':f(3,0,31,3),'east':f(0,3,3,19),'west':f(0,3,3,19)}},
        cx([-14,3,-10],[14,9,-8],0,35,28,6,2,'x'),cx([-14,3,8],[14,9,10],0,43,28,6,2,'x'),cx([-16,3,-9],[-14,9,9],0,19,18,6,2,'z'),cx([14,3,-8],[16,9,8],0,27,16,6,2,'z')]
if __name__=='__main__':
    for n,a in R.items(): os.makedirs(os.path.dirname(O+n),exist_ok=True);_img(a).save(O+n+'.png')
    W,D=fundo(1120,800,'Barco do choupo: o 11 está ok?','O desenho, o baú e a bandeirinha são os mesmos dos outros barcos.')
    pin=lambda w:abrir(A+f'entity/boat/{w}.png')
    for k,(t,a) in enumerate((('11 · Choupo',R['entity/boat/poplar']),('Bétula, para comparar',bo))):
        D.text((40+k*540,80),t,font=ft(22),fill='white');z=render(barco(),lambda n:a,35,32,12,500,fundo=(120,165,215),centro=(0,4,0));W.paste(z.crop((0,90,500,410)),(40+k*540,116))
    D.text((40,460),'Ícones do barco e do barco com baú, ao lado dos outros',font=ft(22),fill='white')
    for k,a in enumerate((I,q)): D.rectangle((40+k*190,500,40+k*190+179,679),fill='#8B8B8B');z=_img(a).resize((160,160),0);W.paste(z,(50+k*190,510),z)
    for k,w in enumerate(('oak','birch','cherry','mangrove','acacia','spruce')):
        for j,s in enumerate(('boat','chest_boat')):
            X,Y=440+k*108,500+j*92;D.rectangle((X,Y,X+87,Y+87),fill='#8B8B8B');z=Image.open(A+f'item/{w}_{s}.png').convert('RGBA').resize((80,80),0);W.paste(z,(X+4,Y+4),z)
    W.save(J+'barco-rodada1.png')
