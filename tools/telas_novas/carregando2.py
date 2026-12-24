# Carregando, ideias novas. O jogo desenha sempre num espaco de 5x2 pixels, sobre o botao apagado (LoadingButton/SpriteIconButton)
from botoes3 import *
from prancha9 import Ti,F
def rp(n,q):
  a=g(n).reshape(-1,4);a=a[a[:,3]>200][:,:3];a=a[np.argsort(a.sum(1))];return (*a[int((len(a)-1)*q)],255)
V=lambda:np.zeros((2,5,4))
def P_(o,x,y,c):
  if 0<=x<5:o[y,x]=c
def lagarta():
  c1,c2,c3=[rp('block/lime_wool',q) for q in(.55,.8,.97)];cab=rp('block/yellow_wool',.9);Q=[]
  for x in range(-2,5):
    a=V()
    for i,c in enumerate((c1,c2,c1)):P_(a,x+i,1,c)
    P_(a,x+3,1,cab);Q.append((a,5))
    b=V();P_(b,x+1,1,c1);P_(b,x+2,0,c3);P_(b,x+1,0,c2);P_(b,x+3,1,cab);P_(b,x+3,0,c2) if 0 else None;Q.append((b,4))
  return Q
def nascer():
  s=g('environment/sun').reshape(-1,4)[:,:3];s=s[s.sum(1)>330];s=s[np.argsort(s[:,1])];o,a,y=[(*s[int((len(s)-1)*q)],255) for q in(.03,.45,.97)]
  h=rp('block/purple_wool',.35);r=rp('block/orange_wool',.5);cl=(255,246,190,255)
  L=dict(h=h,r=r,o=o,a=a,y=y,c=cl);f=lambda s:art(s.split(),L)
  S=['..... hhhhh','..... hhrhh','..... hrorh','..r.. roaor','..a.. oayao','.aya. ayyya','.ycy. aycya']
  Q=[(f(k),4) for k in S]+[(f('y.c.y aycya'),6),(f('.ycy. aycya'),6)]*2
  return Q+[(f(k),3) for k in S[::-1][1:]]
def pavio():
  k1,k2=rp('item/lead',.5),rp('item/lead',.8);z=(78,74,70,255);f3,f2,f1=[rp('block/campfire_fire',q) for q in(.97,.6,.15)];Q=[]
  for x in range(5):
    for t in range(2):
      a=V()
      for i in range(5):a[1,i]=z if i<x else (k1 if i%2 else k2)
      a[1,x]=f3;P_(a,x,0,f2 if t==0 else (0,0,0,0));P_(a,x+(1 if t else -1),0,f1);
      if x:a[1,x-1]=f1
      Q.append((a,4))
  a=V();a[1]=z;a[0,3]=f2;a[1,4]=f3;a[0,4]=f3;a[1,3]=f2;Q.append((a,4));b=V();b[1]=z;b[1,4]=f1;Q.append((b,6));return Q
AT=[(pontos()[i*2:i*2+2],6) for i in range(3)]
OP2={6:('6  atual, pontinhos',AT),11:('11  lagartinha',lagarta()),12:('12  sol nascendo',nascer()),13:('13  pavio aceso',pavio())}
def quadro(Q,t):
  t%=sum(n for _,n in Q)
  for a,n in Q:
    if t<n:return a
    t-=n
def cena(t):
  S=Image.new('RGB',(1240,440),(38,36,34));d=ImageDraw.Draw(S)
  for i,(k,(nome,Q)) in enumerate(OP2.items()):
    x=20+i*305;d.text((x,16),nome,font=F(24),fill=(255,214,120))
    p=im(quadro(Q,t))
    for w,h,W,H,y in((71,30,4,4,60),(17,12,17,17,205)):
      s=FD.crop((0,0,w,h)).copy()
      if w==71:s.alpha_composite(im(estica(ds,56,20,10,10,3,3)),(7,5))
      else:s=im(estica(ds,56,20,10,10,3,3)).crop((20,4,37,16))
      s.alpha_composite(p,((w-5)//2,(h-2)//2));S.paste(s.convert('RGB').resize((w*W,h*H),0),(x,y))
  return S
t_=Ti('gui/menu_list_background').convert('RGB');FD=Image.new('RGBA',(96,64))
for x in range(0,96,t_.width):
  for y in range(0,64,t_.height):FD.paste(t_,(x,y))
if __name__=='__main__':
  fr=[cena(t) for t in range(0,240,2)]
  pal=Image.new('RGB',(1240,440*4))
  for i in range(4):pal.paste(fr[i*17],(0,440*i))
  pal=pal.quantize(255)
  q=[f.quantize(palette=pal,dither=0) for f in fr]
  q[0].save('/mnt/project-files/telas-novas/carregando-rodada4.gif',save_all=True,append_images=q[1:],duration=100,loop=0)
  c=Image.new('RGB',(1240,440*4))
  for i,t in enumerate((12,24,34,44)):c.paste(fr[t//2],(0,440*i))
  c.save('/tmp/w/c.png')
  c=Image.new('RGB',(1300,300),(110,110,110))
  for j,k in enumerate((11,12,13)):
    for i,(a,n) in enumerate(OP2[k][1]):
      b=im(a).resize((60,24),0);c.paste(b,(5+(i%18)*70,10+j*90+(i//18)*32),b)
  c.save('/tmp/w/c2.png')
