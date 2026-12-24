from cena_hud import *
from PIL import ImageFont
F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
marks=[(d,x) for d in range(0,90,10) for x in sorted({90-d,91+d})]
def esc(b,y,x,k):b[y,x,:3]*=k
def m5():
  b=bg_madeira()
  for d,x in marks:
    if d==0:
      for y in(1,2,3):esc(b,y,x,.42)
    else:
      for y in((1,2,3) if d%30==0 else (2,3)):esc(b,y,x,.5 if d%30==0 else .62)
      if x+1<181:b[1 if d%30==0 else 2,x+1,:3]*=1.08
  return b
def m6():
  b=bg_madeira();n=g('entity/signs/oak')[3:14,3:25,:3].reshape(-1,3);n=n[np.argsort(n.sum(1))][:4].mean(0)
  for d,x in marks:
    b[2,x,:3]=n*.75
    if d%30==0 and d:
      b[1,x,:3]=n*.9;b[2,x,:3]=n*.62
    if d==0:b[1:4,x,:3]=n*.6
  return b
def m7():
  b=m5();h=g('item/gold_ingot').reshape(-1,4);h=h[h[:,3]>200][:,:3];h=h[np.argsort(h.sum(1))];q=lambda f:h[int((len(h)-1)*f)]
  for d,x in marks:
    if d%30==0:
      b[0,x,:3]=q(.55);b[1,x,:3]=q(.95);b[2,x,:3]=q(.7);b[3,x,:3]=q(.35);b[4,x,:3]=q(.08)
  return b
for n,f in((5,m5),(6,m6),(7,m7)):OP[n]=(f(),CONTA)
k=np.array([40,40,40,255.]);A8=np.zeros((9,9,4));A9=np.zeros((9,9,4));air=g('gui/sprites/hud/air')
for y in range(9):
  for x in range(9):
    r=((x-5)**2+(y-5)**2)**.5
    if r<=3.2:A8[y,x]=k
for y,r in enumerate(['.........','.........','.........','.........','....oo...','...o..o..','...o..o..','....oo...','.........']):
  for x,c in enumerate(r):
    if c=='o':A9[y,x]=[*(air[2,4,:3]*.55),255]
AR={0:van('air_empty'),8:im(A8),9:im(A9)}
if __name__=='__main__':
  for n in(5,6,7):
    p=O+'op%d/'%n;os.makedirs(p,exist_ok=True);im(OP[n][0]).save(p+'locator_bar_background.png')
  for n in(8,9):AR[n].save(O+'air_empty_%d.png'%n)
  S=Image.new('RGB',(1500,1440),(38,36,34));d=ImageDraw.Draw(S)
  d.text((30,20),'Trilho de madeira com marcações',font=F(28),fill='white')
  for i,(o,t) in enumerate(((2,'2  como você viu'),(5,'5  entalhes de régua'),(6,'6  preguinhos'),(7,'7  entalhes e anéis de latão'))):
    y=70+i*245;d.text((30,y),t,font=F(24),fill=(255,214,120))
    c=cena(o).convert('RGB').crop((20,34,210,74));c=c.crop((0,0,190,25));S.paste(c.resize((1330,175),0),(30,y+38))
  d.text((30,1060),'Bolha de ar vazia (o fôlego que já acabou)',font=F(28),fill='white')
  for i,(n,t) in enumerate(((0,'atual (do jogo)'),(8,'8  apagada, igual aos corações'),(9,'9  bolhinha murcha'))):
    x=30+i*480;d.text((x,1110),t,font=F(20),fill=(255,214,120))
    s=cena(2).crop((122,22,212,54));T=lambda q:Image.open(R+'gui/sprites/hud/'+q+'.png').convert('RGBA')
    for j in range(10):s.alpha_composite(T('air') if j<4 else T('air_bursting') if j==4 else AR[n],(206-9-122-j*8,3))
    S.paste(s.convert('RGB').resize((450,160),0),(x,1150))
  S.crop((0,0,1500,1340)).save('/mnt/project-files/telas-novas/telas-rodada2.png')
