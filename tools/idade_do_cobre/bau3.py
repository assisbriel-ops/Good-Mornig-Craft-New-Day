# Rodada 3: o 5 com o fundo em outra cor escura, chapa lisa, sem as ripas do bau de madeira
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from bau2 import *
import bau2
def escuro(fonte,C):   # matiz da peca GM, na claridade do buraco do bau GM
    l=oklab(np.array(fonte,float)); m=np.median(l,0); h=np.arctan2(m[2],m[1]); Ls=np.linspace(.15,.45,8)
    return np.stack([Ls,np.cos(h)*C*(Ls/.3),np.sin(h)*C*(Ls/.3)],1)
cc=pix('block/cut_copper'); cc=cc[np.argsort(oklab(cc)[:,0])][:60]      # rejunte escuro do cobre lapidado
R['q']=escuro(cc,.034); R['g']=escuro(pix('block/copper_bulb',lambda c:c[2]>c[0]),.012)
def fundo_chapa(mat):
    def f_():
        b=F(14,L=.70).borda(.04,-.04,-.02); r=np.random.default_rng(3); g=r.normal(0,.004,(14,14))
        for y in range(14):
            for x in range(14):
                k=min(x,y,13-x,13-y)
                if k==1: b.L[y,x]-=.05
                if k>=2:
                    dist=max(abs(x-6.5),abs(y-6.5)); b.m[y,x]=mat
                    b.L[y,x]=.325-.026*dist+(.012 if y>6 else 0)+g[y,x]    # escurece para as paredes
        return b
    return f_
def com(mat): bau2.fundo_simples=fundo_chapa(mat); return bau2.final(forro_liso())
if __name__=='__main__':
    ops=[('atual (baú GM)',abrir(caminho('entity/chest/normal'),False)),('6. Cobre queimado',com('q')),('7. Grafite',com('g'))]
    for i,(n,a) in enumerate(ops[1:],6): Image.fromarray(a.astype(np.uint8),'RGBA').save(f'{OUT}/copper-{i}.png')
    prancha(ops,f'{OUT}/bau-rodada3.png','Baú de cobre: cor do fundo, sem as ripas')
