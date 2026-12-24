# Carregando abstrato: so cor e movimento, no espaco de 5x2 pixels
import carregando2 as c2
from carregando2 import *
def mix(L,t,ciclo=False):
  n=len(L);t=(t%1)*n if ciclo else min(max(t,0),.9999)*(n-1);i=int(t);k=t-i;return np.array(L[i%n])*(1-k)+np.array(L[(i+1)%n])*k
def onda(N=16):
  # a cor sobe e desce de coluna em coluna, com passagem macia entre as duas fileiras
  az=[rp('block/blue_wool',.7),rp('block/light_blue_wool',.6),rp('block/light_blue_wool',.98)];Q=[]
  for f in range(N):
    a=V()
    for x in range(5):
      h=.5+.5*np.sin(2*np.pi*(f/N-x/5));c=mix(az,h)
      a[0,x]=c;a[0,x,3]=255*np.clip(h*1.5-.35,0,1);a[1,x]=c;a[1,x,3]=255*np.clip(1.25-h*.95,0,1)
    Q.append((a,2))
  return Q
def respiro(N=20):
  # luz que abre do meio para as pontas e recolhe
  co=[(255,246,190,255),rp('block/yellow_wool',.95),rp('block/orange_wool',.8),rp('block/pink_wool',.6)];Q=[]
  for f in range(N):
    r=.5-.5*np.cos(2*np.pi*f/N);a=V()
    for x in range(5):
      for y in range(2):
        d=abs(x-2)/2.4;a[y,x]=mix(co,d/(.35+.65*r)*.8);a[y,x,3]=255*np.clip((.22+1.0*r-d)*3,0,1)*(1 if y else .55+.45*r)
    Q.append((a,3))
  return Q
def seda(N=20):
  # as cores do amanhecer correndo na diagonal, sem parar
  co=[rp('block/purple_wool',.75),rp('block/pink_wool',.6),rp('block/orange_wool',.75),rp('block/yellow_wool',.95),rp('block/pink_wool',.85)];Q=[]
  for f in range(N):
    a=V()
    for x in range(5):
      for y in range(2):a[y,x]=mix(co,(x*.13+y*.10-f/N),True)
    Q.append((a,3))
  return Q
if __name__=='__main__':
  c2.OP2.clear();c2.OP2.update({6:('6  atual, pontinhos',AT),15:('15  ondinha',onda()),16:('16  respiro de luz',respiro()),17:('17  cores da manhã',seda())})
  fr=[cena(t) for t in range(0,480,2)] if 0 else [cena(t) for t in range(0,480,4)] if 0 else [cena(t) for t in range(0,240,2)]
  pal=Image.new('RGB',(1240,440*6))
  for i in range(6):pal.paste(fr[i*5],(0,440*i))
  pal=pal.quantize(255);q=[f.quantize(palette=pal,dither=0) for f in fr]
  q[0].save('/mnt/project-files/telas-novas/carregando-rodada6.gif',save_all=True,append_images=q[1:],duration=100,loop=0)
  c=Image.new('RGB',(1300,480),(118,118,118))
  for j,k in enumerate((15,16,17)):
    for i,(a,n) in enumerate(c2.OP2[k][1]):
      b=im(a).resize((100,40),0);c.paste(b,(8+(i%11)*116,10+j*155+(i//11)*60),b)
  c.save('/tmp/w/c3.png');q[8].convert('RGB').save('/tmp/w/c4.png')
