"""Salva a abelhinha 21 e as outras tres (brava, polen, brava com polen), com as cores das adultas."""
import sys; sys.path[:0]=['tools/filhotes','/mnt/project-files/filhotes/floresta/abelha']
from abelha1 import *
D='proximas/26.1/assets/minecraft/textures/entity/bee/'; t=abrir(OUT+'abelha-21.png'); br=abrir(A+'bee_angry.png'); C,_=fam()['C']; R=np.random.default_rng(3)
def brava(t):                                           # olho marrom e bochecha vermelha da adulta brava
    t=t.copy(); t[7,5]=br[13,11]; t[7,8]=br[13,15]; t[8,5]=br[14,11]; t[8,8]=br[14,15]; t[8,6]=t[8,6]*.5+br[14,10]*.5; t[8,7]=t[8,7]*.5+br[14,14]*.5; return t
def polen(t):                                           # tufos de polen: costas, lados e patinhas
    t=t.copy(); P={'cima':['.CC.','CC.C','.C..','...C','....'],'dir':['.C.CC','..CC.','C..C.','.....'],'esq':['C.CC.','..C.C','..C..','.C...'],'tras':['.CC.','CC..','....','....']}
    c=[c for c in ABELHINHA if c['n']=='corpo'][0]
    for n,((u,v),(w,h),*_) in zip(nomes(c),faces(c)):
        for j,s in enumerate(P.get(n,[])):
            for i,k in enumerate(s[::-1] if n=='dir' else s):
                if k=='C': t[v+j,u+i,:3]=C[R.integers(len(C))]
    for y in range(3):
        for x in(13,15): t[y,x,:3]=C[R.integers(len(C))] if y else t[y,x,:3]
    return t
V=dict(bee_baby=t,bee_angry_baby=brava(t),bee_nectar_baby=polen(t),bee_angry_nectar_baby=brava(polen(t)))
o=Image.new('RGB',(1500,460),(136,158,104)); x=20
for n,a in V.items():
    salvar(a,D+n+'.png'); m=Image.open(D+n+'.png'); q=render(m,ABELHINHA,35,20,26); o.paste(q,(x,240-q.height),q); q=render(m,ABELHINHA,215,28,22); o.paste(q,(x+40,450-q.height),q); x+=370
o.save(OUT+'abelha-final.png')
