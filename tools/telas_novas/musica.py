from cena_hud import *
from PIL import ImageFont
OUT='/mnt/project-files/telas-novas/musica/'
N1='''
..kk..
..kjk.
..k.k.
..k.k.
..k...
wwk...
wwl...
.ll...'''.split()
N2='''
..kkkkkk
..kjjjjk
..k....k
..k....k
..k....k
wwk..wwk
wwl..wwl
.ll...ll'''.split()
PN=dict(w=(255,255,255,255),l=(214,214,214,255),k=(236,236,236,255),j=(196,196,196,255))
def notas():
  o=np.zeros((128,16,4));A,B=art(N1,PN),art(N2,PN);wave=[0,1,2,3,2,1,0,0]
  for f in range(8):
    for a,x,ph in((A,0,0),(B,7,3)):
      y=5+(1 if a is A else 0)-wave[(f-ph)%8]+1
      h,w=a.shape[:2];r=o[f*16+y:f*16+y+h,x:x+w];r[a[...,3]>0]=a[a[...,3]>0]
  return o
def cantos(a):
  for y,x in((0,0),(0,1),(1,0)):
    for yy in(y,-1-y):
      for xx in(x,-1-x):a[yy,xx]=0
  return a
def esc(a,k,s=1.0):
  a=a.copy();l=a[...,:3]@np.array([.3,.59,.11]);a[...,:3]=(l[...,None]+(a[...,:3]-l[...,None])*s)*k;return a
def madeira(k):
  t=g('gui/sprites/toast/advancement');b=t.copy()
  b[:,2:40]=t[:,60:98];return b,esc(b,k,.9)
def ap(l,W=160,H=32):return l
def f10():
  _,b=madeira(.62);b=cantos(b);return b,4
def disco(a,cx,cy,r,cor):
  d=g('item/music_disc_cat').reshape(-1,4);d=d[d[:,3]>200][:,:3];c=d[(d.max(1)-d.min(1))<16];c=c[np.argsort(c.sum(1))];q=lambda f:c[int((len(c)-1)*f)]
  for y in range(a.shape[0]):
    for x in range(a.shape[1]):
      dx,dy=x+.5-cx,y+.5-cy;R_=(dx*dx+dy*dy)**.5
      if R_<=r:
        br=abs(np.cos(np.arctan2(dy,dx)-.8))**7
        v=q(.12)*(1-.5*br)+q(.85)*.5*br
        if int(R_)%3==1:v=v*.88
        a[y,x,:3]=v
      elif R_<=r+1.1:a[y,x,:3]*=.62
def f11():
  b,_=f10();disco(b,15,15.5,12.6,None);return b,None
def f12():
  j=g('block/jukebox_side');b,_=f10();m=j[...,:3].reshape(-1,3)
  gold=m[(m[:,0]-m[:,2]>60)&(m[:,0]>120)];gold=gold[np.argsort(gold.sum(1))];dk=m[m.sum(1)<130];dk=dk[np.argsort(dk.sum(1))]
  G=lambda f:gold[int((len(gold)-1)*f)]
  for y in range(3,29):
    for x in range(3,28):
      e=min(x-3,27-x,y-3,28-y)
      c=(x in(3,27))and(y in(3,28))
      if c:continue
      if e==0:b[y,x,:3]=G(.8 if y<15 else .35)
      else:b[y,x,:3]=dk[int((len(dk)-1)*(.75 if (x+y)%2 else .15))]*(.8 if y==4 else 1)
  return b,None
B={10:f10()[0],11:f11()[0],12:f12()[0]}
MC={10:4,11:dict(left=30,right=4,top=4,bottom=4),12:dict(left=30,right=4,top=4,bottom=4)}
def estica(a,W,H,l,r=4,t=4,bo=4):
  # nine-slice como o jogo: miolo repetido
  h,w=a.shape[:2];X=[*range(l)]+[l+(i%(w-l-r)) for i in range(W-l-r)]+[*range(w-r,w)];Y=[*range(t)]+[t+(i%(h-t-bo)) for i in range(H-t-bo)]+[*range(h-bo,h)]
  return a[np.ix_(Y,X)]
f=np.array(Image.open(R+'font/ascii.png').convert('RGBA'))
def texto(s,t,x,y,c):
  n=f.shape[0]//16
  for ch in t:
    o=ord(ch);q=f[o//16*n:o//16*n+n,o%16*n:o%16*n+n]
    ws=np.nonzero(q[...,3].any(0))[0];w=(int(ws.max())+1) if len(ws) else n//2-1
    if len(ws):
      i=Image.fromarray(q);m=tint(i,c);sh=tint(i,tuple(v//4 for v in c));s.alpha_composite(sh,(x+1,y+1));s.alpha_composite(m,(x,y))
    x+=w+1
  return x
def van_(n):return Image.open(io.BytesIO(zipfile.ZipFile('/tmp/w/jars/26.4.1.jar').read('assets/minecraft/textures/gui/sprites/'+n+'.png'))).convert('RGBA')
NT=notas()
def aviso(n,q=0,cor=(110,220,120),t='C418 - Sweden'):
  W=30+78+7
  if n==0:a=np.array(van_('toast/now_playing')).astype(float);nt=np.array(van_('icon/music_notes')).astype(float);l=4
  else:a=B[n];nt=NT;l=4 if n==10 else 30
  s=im(estica(a,W,30,l));s.alpha_composite(tint(im(nt[q*16:q*16+16]),cor),(7,7));texto(s,t,30,11,(211,211,211));return s
if __name__=='__main__':
  os.makedirs(OUT,exist_ok=True);im(NT).save(OUT+'music_notes.png')
  import json
  for n in B:
    im(B[n]).save(OUT+'now_playing_%d.png'%n);json.dump({'gui':{'scaling':{'type':'nine_slice','width':160,'height':32,'border':MC[n]}}},open(OUT+'now_playing_%d.png.mcmeta'%n,'w'))
  F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
  S=Image.new('RGB',(1500,1130),(38,36,34));d=ImageDraw.Draw(S)
  d.text((30,20),'Aviso de música tocando',font=F(28),fill='white')
  pan=Image.open(R+'gui/title/background/panorama_1.png').convert('RGBA')
  for i,(n,t) in enumerate(((0,'atual (do jogo)'),(10,'10  tábua escura'),(11,'11  disco na madeira'),(12,'12  caixa de som da vitrola'))):
    x,y=30+i%2*730,70+i//2*370;d.text((x,y),t,font=F(24),fill=(255,214,120))
    s=pan.crop((0,60,142,116)).copy();s.alpha_composite(aviso(n,2),(8,8));S.paste(s.convert('RGB').resize((710,280),0),(x,y+40))
  d.text((30,820),'As notinhas pulando, quadro a quadro (o jogo vai trocando a cor)',font=F(24),fill='white')
  cs=[(120,220,90),(220,210,80),(240,150,70),(240,100,110),(220,110,210),(140,120,240),(90,170,240),(90,220,190)]
  for q in range(8):
    p=im(np.tile(np.array([[[52,36,24,255]]]),(20,20,1)).astype(float));p.alpha_composite(tint(im(NT[q*16:q*16+16]),cs[q]),(2,2));S.paste(p.convert('RGB').resize((170,170),0),(30+q*182,870))
  S.save('/mnt/project-files/telas-novas/telas-rodada3.png')
