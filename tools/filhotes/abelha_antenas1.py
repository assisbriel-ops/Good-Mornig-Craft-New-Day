"""Antenas da abelhinha: uma folha so por antena, do lado de dentro, como na adulta. Antes vinham dobradas e com um quadradinho preto na testa."""
import sys; sys.path[:0]=['tools','/mnt/project-files/filhotes/floresta/abelha','/mnt/project-files/filhotes/floresta']; sys.dont_write_bytecode=True
from abelha1 import *
O='/mnt/project-files/filhotes/floresta/abelha/antenas/'; D='proximas/26.1/assets/minecraft/textures/entity/bee/'
N=('bee_baby','bee_angry_baby','bee_nectar_baby','bee_angry_nectar_baby')
def ajusta(t,px):                                       # px = [(altura, fundo)] com fundo 0 = encostado na testa
    t=t.copy(); K=[t[14,7].copy(),t[15,6].copy()]; t[12:16,0:12]=0
    for y,f in px:
        t[14+y,6+f]=K[y]; t[14+y,4-f]=K[y]              # direita: face oeste; esquerda: face leste
    return t
FORMAS=dict(a=[(0,1),(1,0)],b=[(0,1),(0,0),(1,0)])
if __name__=='__main__':
    I=lambda a:Image.fromarray(np.asarray(a).round().astype('uint8'),'RGBA'); t=abrir(D+N[0])if 0 else np.array(Image.open(D+N[0]+'.png').convert('RGBA'),float)
    o=Image.new('RGB',(1600,1000),(122,143,92)); vs=((35,20,30),(0,8,18),(90,8,18),(20,45,18),(215,28,18))
    cs=[(Image.open(A+'bee.png'),ABELHA,.6),(I(t),ABELHINHA,1)]+[(I(ajusta(t,f)),ABELHINHA,1) for f in FORMAS.values()]
    for c,(im,m,k) in enumerate(cs):
        y=10
        for a,b,e in vs:
            q=render(im,m,a,b,e*k); o.paste(q,(c*400+200-q.width//2,y),q); y+=q.height+20
    o.save('/tmp/teste.png')
