# Golem de cobre, rodada 3: o 5 (bau ambulante) com olhos alinhados e o corpo tirado da lateral do bau. Uso: python3 golem_novo3.py <repo> <saida>
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from golem_novo2 import *
from golem_novo2 import _f,_img
BAU=abrir(REPO+'/proximas/1.21.9/assets/minecraft/textures/entity/chest/copper.png',False)
r180=lambda q:q[::-1,::-1]
TAMPA={k:r180(BAU[14:19,x:x+14]) for k,x in(('dir',0),('frente',42),('esq',28),('costas',14))}   # linha 0 em cima, como se ve
CORPO={k:r180(BAU[33:43,x:x+14]) for k,x in(('dir',0),('frente',42),('esq',28),('costas',14))}
COL={8:[0,1,2,5,8,11,12,13],6:[0,1,2,11,12,13],10:[0,1,2,3,5,8,10,11,12,13]}
class Fixo:   # face com pixels prontos do bau
    def __init__(s,a): s.a=a.copy()
    def rgb(s): return s.a
def g6():
    G=g5(); par={'l':de_hex(['#D5AB5E','#C29C56'])}['l']
    for k,w in(('frente',8),('costas',8),('dir',10),('esq',10)): G.f['cab',k]=Fixo(TAMPA[k][:,COL[w]])
    for k,w in(('frente',8),('costas',8),('dir',6),('esq',6)): G.f['corpo',k]=Fixo(CORPO[k][[1,3,4,6,7,8]][:,COL[w]])
    f=G.f['cab','frente'].a
    for x in(1,5): f[1,x:x+2,:3]=par[0]; f[2,x:x+2,:3]=par[1]
    return G
def reto(a,K,E=20):   # de frente, sem perspectiva
    return V.ver(a,0,0,E,K,K,centro=-8)
if __name__=='__main__':
    V.ver.__globals__['olhos_fix']=1
    a5=g5().monta(); a6=g6().monta(); salvar(a6,OUT+'/golem-novo-6.png'); K=400
    o=Image.new('RGB',(110+4*K,70+2*K),(90,110,80)); d=ImageDraw.Draw(o)
    for i,t in enumerate(('de frente','frente','lado','costas')): d.text((114+i*K,18),t,fill='white',font=_f(28))
    for j,(n,a) in enumerate((('5',a5),('6',a6))):
        d.text((36,70+j*K+160),n,fill='white',font=_f(48))
        o.paste(reto(a,K-12),(110,70+j*K))
        for i,(g,al) in enumerate(((-30,18),(30,18),(150,18))): o.paste(V.ver(a,g,al,17,K-12,K-12,centro=-8.3),(110+(i+1)*K,70+j*K))
    b=Image.new('RGB',(o.width,300),(90,110,80)); d=ImageDraw.Draw(b); d.text((20,120),'baú',fill='white',font=_f(28))
    b.paste(bau1.render(BAU,0,11,W=388,H=288),(510,6)); q=np.concatenate([TAMPA['frente'],CORPO['frente'][1:]]); im=_img(q).resize((14*18,14*18),0); b.paste(im,(178,24)) 
    O=Image.new('RGB',(o.width,o.height+300)); O.paste(o,(0,0)); O.paste(b,(0,o.height)); O.save(OUT+'/golem-rodada3.png')
