# Rodada 2: tampa do gaveteiro + corpo da maleta sem os dois trincos, fundo simples como o bau GM
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from bau1 import *
import bau1
esc=pix('',lambda c:c[0]>c[1]*1.8 and c[0]<95,P19+'item/copper_pickaxe.png')     # vinho escuro do cabo das ferramentas de cobre
R['e']=ramp(np.concatenate([np.unique(esc,axis=0),de_hex(['#612D2C','#B14D34','#CB634C','#D07257','#DB9888','#E3A494'])]))
def do_bau(x,y,ganho,desl):   # mesmo desenho do bau GM, em cobre
    g=abrir(caminho('entity/chest/normal'),False)[y:y+14,x:x+14]; f=F(14,mat='e'); f.L=oklab(g[...,:3])[...,0]*ganho+desl; return f
def fundo_simples():
    f=do_bau(28,19,1,0); f.L=f.L[::-1]; b=F(14,L=.70).borda(.04,-.04,-.02)
    for y in range(14):
        for x in range(14):
            if min(x,y,13-x,13-y)<2: f.L[y,x]=b.L[y,x]-(.05 if min(x,y,13-x,13-y)==1 else 0); f.m[y,x]='c'
    return f
def forro_liso():
    f=F(14,L=.60).borda(-.03,-.05,-.04); f.r(2,2,11,11,d=-.05); f.r(2,2,11,2,d=-.05); f.r(2,11,11,11,d=.07); return f
def final(forr):
    t=F(14,L=.71).borda(.04,-.05,-.03); t.r(2,2,11,11,.50,m='a'); t.r(2,2,11,2,d=-.05,m='a'); t.r(2,11,11,11,d=.04,m='a'); alca(t,6,4,9,'f')
    tf,tl,tt=lado_t(),lado_t(),lado_t(); bf,bl,bt=lado_b(),lado_b(),lado_b()
    for b in(bf,bl,bt): painel(b,2,3,11,7)
    bf.r(6,1,7,3,d=-.06)    # sombra do ferrolho
    return monta(t,tf,tl,tt,bf,bl,bt,fundo_simples(),forr,fundo(),(.82,.74,.50,.66))
if __name__=='__main__':
    ops=[('atual (baú GM)',abrir(caminho('entity/chest/normal'),False)),('4. Tampa com serrote',final(forro())),('5. Tampa lisa',final(forro_liso()))]
    for i,(n,a) in enumerate(ops[1:],4): Image.fromarray(a.astype(np.uint8),'RGBA').save(f'{OUT}/copper-{i}.png')
    prancha(ops,f'{OUT}/bau-rodada2.png','Baú de cobre: tampa do gaveteiro + corpo da maleta')
