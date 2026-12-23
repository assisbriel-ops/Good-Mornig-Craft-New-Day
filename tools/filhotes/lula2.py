"""Lula brilhante de olhos no lugar dos da vermelha, pupila para baixo (pedido do Gabriel, 23/12), e a lulinha igual a ela (5)."""
import sys; sys.path.insert(0,'/mnt/project-files/filhotes/agua/lula'); sys.dont_write_bytecode=True
from lula1 import *
def adulta():
    v=abrir(E_+'glow_squid.png'); o=v.copy(); r=abrir(E_+'squid.png'); R=np.random.default_rng(4)
    limpos=[0,4,5,6,7,11]; pal=np.unique(np.r_[v[12:28,0:36,:3].reshape(-1,3)],axis=0); lp=oklab(pal); pal=pal[lp[:,0]<.7]; lp=oklab(pal)
    def poe(y,x,cs):
        viz=[tuple(v[y,x-1,:3]),tuple(v[y-1,x,:3]),tuple(v[y+1,x,:3]),tuple(v[y,x+1,:3])]
        cs=[c for c in cs if tuple(c) not in viz] or list(cs); v[y,x,:3]=cs[R.integers(len(cs))]
    for y in(22,23,24):                                 # onde estavam os olhos e a sombra: pixels da mesma linha
        for x in(13,14,15,20,21,22): poe(y,x,[o[y,12+k,:3] for k in limpos])
    v[16:18,13:16]=o[23:25,13:16]; v[16:18,20:23]=o[23:25,20:23]
    Lr=oklab(r[18,12:24,:3])[:,0]; q=np.median(Lr[[1,2,3,8,9,10]])/np.median(Lr[[0,4,5,6,7,11]])   # a sombrinha de baixo, na mesma medida da vermelha
    for x in(13,14,15,20,21,22):
        a=oklab(o[18,x,:3].reshape(1,3))[0]; a[0]*=q; poe(18,x,pal[np.argsort(np.linalg.norm(lp-a,axis=1))[:4]])
    return v
if __name__=='__main__':
    v=adulta(); salvar(v,OUT+'glow_squid-adulta-nova.png'); salvar(lulinha('glow_squid.png',2,v=v,alto=True),OUT+'glow_squid-5.png')
    I=lambda n:Image.open(OUT+n); F=lambda s:ImageFont.truetype(FONTE,s); o=Image.new('RGB',(1500,620),(150,160,165)); d=ImageDraw.Draw(o)
    cola=lambda m,cx,b:o.paste(m,(int(cx-m.width/2),int(b-m.height)),m)
    for cx,im,m,e,tx in((180,Image.open(E_+'squid.png'),LULA,9,'a vermelha'),(510,Image.open(E_+'glow_squid.png'),LULA,9,'brilhante atual'),(850,I('glow_squid-adulta-nova.png'),LULA,9,'brilhante nova'),(1240,I('glow_squid-5.png'),LULINHA,18,'5   lulinha brilhante')):
        d.text((cx,35),tx,font=F(26),fill='white',anchor='mm'); cola(render(im,m,30,16,e),cx,410)
        for dx,y in((-75,0),(0,90),(75,180)): cola(render(im,m,y,8,e*.42),cx+dx,590)
    o.save(OUT+'lula-rodada2.png')
