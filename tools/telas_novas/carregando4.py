# Carregando simples: barrinha neutra, no creme dos icones GM, sobre um trilho escuro (5x2)
import carregando2 as c2
from carregando2 import *
def barra(a0,a1):
  # trecho aceso de a0 a a1 (em pixels, com ponta macia)
  o=V()
  for x in range(5):
    k=max(0,min(a1,x+1)-max(a0,x))
    for y in range(2):
      c=np.array((C1,C2)[y][:3]);al=.30+.70*k;o[y,x,:3]=(c*k+np.array([20.,20,20])*.30*(1-k))/al;o[y,x,3]=255*al
  return o
def anda(N=21):return [(barra(p-2,p),2) for p in np.arange(N)/N*7]
def vaivem(N=24):return [(barra(p,p+2),2) for p in 1.5-1.5*np.cos(2*np.pi*np.arange(N)/N)]
def enche():return [(barra(0,p),2) for p in np.linspace(0,5,16)]+[(barra(0,5),6)]+[(barra(p,5),2) for p in np.linspace(0,5,16)[1:]]
if __name__=='__main__':
  c2.OP2.clear();c2.OP2.update({6:('6  atual, pontinhos',AT),18:('18  passa e volta ao início',anda()),19:('19  vai e vem',vaivem()),20:('20  enche e esvazia',enche())})
  c2.OP2[18]=('18  passa direto',anda())
  fr=[cena(t) for t in range(0,336,2)]
  pal=Image.new('RGB',(1240,440*4))
  for i in range(4):pal.paste(fr[i*7],(0,440*i))
  pal=pal.quantize(255);q=[f.quantize(palette=pal,dither=0) for f in fr]
  q[0].save('/mnt/project-files/telas-novas/carregando-rodada7.gif',save_all=True,append_images=q[1:],duration=100,loop=0)
  c=Image.new('RGB',(1240,1320))
  for i,t in enumerate((4,10,17)):c.paste(q[t].convert('RGB'),(0,440*i))
  c.save('/tmp/w/c5.png')
