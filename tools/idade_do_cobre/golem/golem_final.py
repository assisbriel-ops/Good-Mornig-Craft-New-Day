# Golem de cobre 6 (bau ambulante) final, com o ferrolho suave, e os 3 estagios. Uso: python3 golem_final.py <repo> <saida>
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from golem_novo3 import *
from golem_novo3 import _f,_img
def novo():
    G=g6(); fs=caixa(G,'nariz',.70,'f'); faixa(fs,0,0,.75); faixa(fs,1,1,.67); faixa(fs,2,2,.71); a=abrir(OUT+'/golem-novo-6.png',False); a[0:5,56:64]=G.monta()[0:5,56:64]; return a   # o 6 aprovado, so o nariz muda
def cobre(a): l=oklab(a[...,:3]); return (a[...,3]>0)&(l[...,1]>.045)
# punhos de ferro e botas de ardosia nao oxidam: as manchas ficam so no cobre
V.POS.clear(); V.POS.update({'cab':[('E',19,-2),('C',9,-1),('e',29,0),('C',25,3),('a',2,1)],
 'corpo':[('A',5,2),('B',12,0),('G',15,2),('a',21,1),('C',27,4)],
 'bd':[('a',2,3),('G',9,-1),('B',12,5)],
 'be':[('A',5,-2),('a',7,3),('B',12,2),('C',1,4)],
 'pd':[('B',5,1),('C',11,0)],
 'pe':[('B',6,0),('B',12,1)]})
def velho(a,e):   # so o cobre muda; ferro, ardosia e olhos ficam
    M=cobre(a); o=V.estagio(a,e); r=a.copy(); r[M]=o[M]; return r
def apaga(o,a,e):
    o=o.copy()
    for x in(11,15): o[11,x:x+2,:3]=V.APAGA[e][0]; o[12,x:x+2,:3]=V.APAGA[e][1]
    return o
def camada(a): e=np.zeros_like(a); s=np.zeros(a.shape[:2],bool); s[11:13,11:13]=s[11:13,15:17]=1; e[s]=a[s]; return e
def ver(a,*k,**q): return V.ver(a,*k,**q)
if __name__=='__main__':
    a6=abrir(OUT+'/golem-novo-6.png',False); n=novo(); T=[('novo','',n)]+[(t,e,velho(n,e)) for t,e in(('exposto','e'),('desgastado','w'),('oxidado','o'))]
    salvar(n,OUT+'/final-copper_golem.png'); salvar(camada(n),OUT+'/final-copper_golem_eyes.png')
    for (t,e,a),q in zip(T[1:],('exposed','weathered','oxidized')):
        for k,b in(('7',a),('8',apaga(a,n,e))): salvar(b,f'{OUT}/{q}-{k}.png'); salvar(camada(b),f'{OUT}/{q}_eyes-{k}.png')
    K=380; o=Image.new('RGB',(200+4*K,60+3*K+2*280+20),(90,110,80)); d=ImageDraw.Draw(o)
    for i,(t,e,a) in enumerate(T):
        x=190+i*K; d.text((x+6,14),t,fill='white',font=_f(28))
        for j,(g,al) in enumerate(((-30,18),(30,18),(150,18))): o.paste(V.ver(a,g,al,16.5,K-10,K-10,centro=-8.3),(x,60+j*K))
        for j,b in enumerate((a,apaga(a,n,e) if e else a)): o.paste(V.ver(b,0,0,26,K-10,270,centro=-12),(x,70+3*K+j*280))
    for j,t in enumerate(('frente','lado','costas')): d.text((20,220+j*K),t,fill='white',font=_f(26))
    for j,t in enumerate(('7.\nolhos\nsempre\nacesos','8.\nolhos vão\napagando')): d.multiline_text((20,130+3*K+j*280),t,fill='white',font=_f(26))
    o.save(OUT+'/golem-rodada4.png')
    p=Image.new('RGB',(1000,560),(90,110,80)); d=ImageDraw.Draw(p)
    for i,(t,a) in enumerate((('antes',a6),('agora',n))): d.text((20+i*490,12),t,fill='white',font=_f(28)); p.paste(V.ver(a,-20,10,38,480,500,centro=-11.5),(10+i*490,54))
    p.save(OUT+'/ferrolho.png')
