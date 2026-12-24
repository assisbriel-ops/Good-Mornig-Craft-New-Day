# Desgastado, rodada 2: cada mancha posta a mao, com as proprias manchas do weathered_copper GM (luz em cima, sombra embaixo)
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from oxidado1 import *
from gm_tools import _f
import bau1
BL=abrir(caminho('block/weathered_copper')); VB=oklab(BL[...,:3])[...,1]<-.01
def carimbo(x,y,w,h):
    s=np.ix_(range(y,y+h),[c%16 for c in range(x,x+w)]); return BL[s][...,:3],VB[s]
S={'A':carimbo(1,2,4,4),'B':carimbo(10,2,2,2),'C':carimbo(12,5,2,2),'D':carimbo(5,7,4,4),'E':carimbo(11,7,6,6),'F':carimbo(2,12,4,4),'G':carimbo(8,12,4,4)}
# (mancha, u, v): u da a volta no bau (frente, direita, costas, esquerda), v desce da borda; v negativo dobra para a tampa
SIMPLES=[('D',54,-2),('G',1,8),('B',3,4),('A',8,-2),('E',11,4),('F',20,9),('D',22,-2),('C',18,2),('A',30,6),('E',36,-1),('B',32,1),('G',35,9),('C',43,2),('E',45,4),('F',51,9)]
DUPLO=[('D',86,-2),('G',3,8),('C',7,3),('A',10,-2),('F',17,9),('B',19,4),('A',22,1),('E',27,5),('F',37,9),('D',38,-2),('C',33,1),('A',46,6),('E',52,-1),('B',49,1),('G',57,9),('D',62,4),('C',67,1),('F',69,9),('E',77,4),('C',75,2),('F',83,9)]
def mapa(lista,per):
    m={};som=set()
    for n,u,v in lista:
        c,k=S[n]
        for j in range(k.shape[0]):
            for i in range(k.shape[1]):
                if k[j,i]:
                    m[((u+i)%per,v+j)]=c[j,i]
                    if j+1==k.shape[0] or not k[j+1,i]: som.add(((u+i)%per,v+j+1))
    return m,som-set(m)
def coords(p,W):   # pixel 3D -> lugares na volta
    x,y,z=p; per=2*W+28; e=.01; X=1+W; out=[]
    f=lambda q:int(np.floor(q))
    lados=[(15-z,x-1),(X-x,W+15-z),(z-1,W+14+X-x),(x-1,2*W+14+z-1)]
    for d,u in lados:
        if abs(d)<e: return [(f(u)%per,f(14-y))]
    if abs(y-14)<e:
        k=min(d for d,_ in lados)
        out=[(f(u)%per,-1-f(d)) for d,u in lados if d<k+e]
    return out
def desgasta(a,P,W,lista):
    M=cobre(a); L=oklab(a[...,:3])[...,0]; o=a.copy(); l=leva(CW,L); m,som=mapa(lista,2*W+28); troca=[]
    for y,x in zip(*np.where(M)):
        if np.isnan(P[y,x,0]): continue
        for c in coords(P[y,x],W):
            if c in m: troca.append((y,x,m[c])); break
            if c in som: l[y,x,0]-=.055; break
    o[M,:3]=rgb(l[M])
    for y,x,c in troca: o[y,x,:3]=c
    return np.rint(o)
def faz():
    ps,pd=posicoes(True),posicoes(False)
    return desgasta(abrir(T+'.png',False),ps['s'],14,SIMPLES),{k:desgasta(abrir(f'{T}_{k}.png',False),pd[k],30,DUPLO) for k in('left','right')}
def costas(fn,*a,**k):
    v=bau1.render.__defaults__; i=list(v); i[2]=145; bau1.render.__defaults__=tuple(i)
    try: return fn(*a,**k)
    finally: bau1.render.__defaults__=v
if __name__=='__main__':
    s,m=faz()
    for k,a in {'':s,'_left':m['left'],'_right':m['right']}.items(): Image.fromarray(a.astype(np.uint8),'RGBA').save(f'{OUT}/ox-weathered-13{k}.png')
    o=Image.new('RGB',(1130,900),(90,110,80)); d=ImageDraw.Draw(o); t=lambda x,y,q:d.text((x,y),q,fill='white',font=_f(23)); t(24,14,'13. Baú de cobre desgastado: manchas postas uma a uma')
    b=Image.fromarray(BL.astype(np.uint8),'RGBA').resize((192,192),0); o.paste(b,(20,180),b); t(20,145,'bloco GM')
    for j,(q,f) in enumerate((('frente',lambda fn,*a,**k:fn(*a,**k)),('costas',costas))):
        t(240,70+j*415,q); o.paste(f(render,s,0,15,W=360,H=370),(230,105+j*415)); o.paste(f(render_d,m,0,14,530,370,7),(590,105+j*415))
    o.save(f'{OUT}/desgastado-rodada2.png')
