from musica import *
F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
nb=g('block/note_block')[...,:3];lum=nb.sum(2)
gold=[nb[y,x] for y in range(16) for x in range(16) if nb[y,x,0]-nb[y,x,2]>58 and nb[y,x,1]>.74*nb[y,x,0] and lum[y,x]>240];gold=np.array(sorted(gold,key=lambda v:v.sum()))
G=lambda f:gold[int(round((len(gold)-1)*np.clip(f,0,1)))]
mesh=nb[4:12,4:12] # trama 2x2 da tela da caixa
def caixa(a,cx=15,cy=15,r=12.5):
  # circulo de 25 px centrado nas notinhas (7..22), trama e aro do note_block
  for y in range(a.shape[0]):
    for x in range(a.shape[1]):
      dx,dy=x-cx,y-cy;d=(dx*dx+dy*dy)**.5
      if d<r-1.05:
        v=mesh[y%8,x%8].copy()
        if d>r-2.2 and dy<0:v*=.75
        a[y,x,:3]=v
      elif d<r:a[y,x,:3]=G(.62-dy/r*.38-abs(dx)/r*.05+(.06 if (x*7+y*3)%5==0 else 0))
      elif d<r+1.1 and dy>0:a[y,x,:3]*=.6
def p13():
  b=f10()[0];caixa(b);return b
def p14():
  # tabua do proprio bloco musical: moldura clara e miolo mais fundo, escurecida para o texto
  wood=np.array([nb[y,x] for y in range(16) for x in range(16) if 14<nb[y,x,0]-nb[y,x,2]<=58 and lum[y,x]>150]);wood=wood[np.argsort(wood.sum(1))]
  q=lambda f:wood[int((len(wood)-1)*np.clip(f,0,1))]
  rng=np.random.default_rng(6);b=np.zeros((32,160,4));b[...,3]=255
  veio=np.repeat(rng.random((32,20)),8,1)
  for y in range(32):
    for x in range(160):
      e=min(y,31-y,x,159-x);n=(veio[y,x]-.5)*.55+(rng.random()-.5)*.25
      v=q(.45+n)*.52 if e>1 else q(.8+n)*(.86 if y<2 else .5 if y>29 else .68)
      if e==2 and y==2:v=v*.78
      b[y,x,:3]=v
  b=cantos(b);caixa(b);return b
# o jogo desenha o aviso com 30 de altura: a folha tem 30 para nada ser cortado
corta=lambda a:cantos(np.concatenate([a[:28],a[30:]],0))
B[13]=corta(p13());B[14]=corta(p14())
DY=[(230,230,230),(157,157,151),(58,179,218),(60,68,170),(22,156,156),(94,124,22),(128,199,31),(254,216,61),(249,128,29),(243,139,170),(176,46,38),(199,78,189)]
DY=[c if i==0 else tuple(min(255,int(v*1.25)) for v in c) for i,c in enumerate(DY)]
def cor(t):
  t=t%1*12;i=int(t);f_=t-i;return tuple(DY[i][k]*(1-f_)+DY[(i+1)%12][k]*f_ for k in range(3))
if __name__=='__main__':
  import json
  for n in(13,14):
    im(B[n]).save(OUT+'now_playing_%d.png'%n);json.dump({'gui':{'scaling':{'type':'nine_slice','width':160,'height':30,'border':MC[11]}}},open(OUT+'now_playing_%d.png.mcmeta'%n,'w'))
  pan=Image.open(R+'gui/title/background/panorama_1.png').convert('RGBA').crop((0,60,131,106))
  fr=[]
  for k in range(88):
    S=Image.new('RGB',(715,680),(38,36,34));d=ImageDraw.Draw(S)
    for i,(n,t) in enumerate(((13,'13  na tábua escura'),(14,'14  na madeira do bloco musical'))):
      y=15+i*335;d.text((30,y),t,font=F(26),fill=(255,214,120));s=pan.copy();s.alpha_composite(aviso(n,k%8,cor(k/88)),(8,8));S.paste(s.convert('RGB').resize((655,230),0),(30,y+45))
    fr.append(S)
  def cores(i,n):
    p=i.convert('RGB').quantize(n,dither=0);return p.getpalette()[:3*n]
  av=Image.new('RGB',(115,60))
  for i,n in enumerate((13,14)):
    s=im(estica(B[n],115,30,30));s.alpha_composite(tint(Image.new('RGBA',(1,1),(211,211,211,255)),(255,255,255)),(50,15));av.paste(s.convert('RGB'),(0,30*i))
  nt=Image.new('RGB',(4,88))
  for k in range(88):
    for j,v in enumerate((255,236,214,196)):nt.putpixel((j,k),tuple(int(c*v/255) for c in cor(k/88)))
  L=cores(av,90)+cores(nt,104)+cores(pan,40)+[int(v) for c in gold[np.linspace(0,len(gold)-1,8).astype(int)] for v in c]+[38,36,34,255,214,120,211,211,211,52,52,52,150,125,75,90,80,60]
  P_=Image.new('P',(1,1));P_.putpalette((L+[0]*768)[:768])
  q=[f_.quantize(palette=P_,dither=0) for f_ in fr]
  q[0].save('/mnt/project-files/telas-novas/aviso-musica-rodada4.gif',save_all=True,append_images=q[1:],duration=100,loop=0)
  x=Image.new('RGB',(1430,1360))
  for i,k in enumerate((0,20,41,77)):x.paste(q[k].convert('RGB'),(i%2*715,i//2*680))
  x.save('/tmp/w/g.png')
