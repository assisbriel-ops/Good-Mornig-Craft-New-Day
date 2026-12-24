# Telas novas (2), rodadas 1 (Realms) e 2 (botoes)
from realms3 import *
from botoes3 import *
from prancha9 import Ti,F,bot
AM,CZ=(255,214,120),(210,205,195);OUT_='/mnt/project-files/telas-novas/'
def vj(v,n):return Image.open(io.BytesIO(zipfile.ZipFile(f'/tmp/w/jars/{v}.jar').read('assets/minecraft/textures/gui/'+n+'.png'))).convert('RGBA')
def fundo(w,h):
  t=Ti('gui/menu_list_background').convert('RGBA');s=Image.new('RGBA',(w,h),(0,0,0,255))
  for x in range(0,w,t.width):
    for y in range(0,h,t.height):s.paste(t.convert('RGB'),(x,y))
  return s
TX=[('Jogue com os amigos',['Quem voce chamar entra','de graca no seu mundo.']),('Minijogos',['Jogos e mapas de aventura','para a turma toda.']),('Seu servidor',['Particular e seguro,','com vaga para 3 mundos.'])]
def tela(nosso,k=3):
  W,H=250,164;s=fundo(W,H);y=8;L=[]
  for (t,ls),n in zip(TX,RE):
    texto(s,t,98,y+4,(255,255,255))
    for j,l in enumerate(ls):texto(s,l,98,y+17+j*10,(170,170,170))
    L.append((n,y));y+=52
  b=s.convert('RGB').resize((W*k,H*k),0)
  for n,y in L:
    i=(im(RE[n]) if nosso else vj('26.4','realms/'+n)).resize((80*k,45*k),0);b.paste(i,(8*k,y*k),i)
  return b
def r1():
  S=Image.new('RGB',(1590,1290),(38,36,34));d=ImageDraw.Draw(S)
  d.text((30,20),'Tela do Realms: os três desenhos',font=F(28),fill='white')
  for x,t,v in((30,'atual (do jogo)',0),(810,'nossos',1)):
    d.text((x,62),t,font=F(24),fill=AM);S.paste(tela(v),(x,98))
  for i,(k,t) in enumerate(zip(RE,('1  amigos na fogueira','2  barraca de quermesse','3  casa própria, dia e noite'))):
    x=30+i*520;d.text((x,612),t,font=F(24),fill=AM);z=fundo(64,36).resize((512,288),0).convert('RGB');b=im(RE[k]).resize((512,288),0);z.paste(b,(0,0),b);S.paste(z,(x,650))
  d.text((30,970),'4  botão do Realms apagado, em lã cinza',font=F(24),fill=AM)
  s=Ti('gui/title/background/panorama_1').resize((256,256)).crop((0,90,244,90+30)).copy();AP=np.array(Image.open(R+'../../../proximas/26.3/assets/minecraft/textures/gui/sprites/widget/realms_button_disabled.png').convert('RGBA')).astype(float);RX=np.array(Image.open(R+'../../../proximas/26.3/assets/minecraft/textures/gui/sprites/widget/realms_button.png').convert('RGBA')).astype(float)
  for x,a,t,c in((30,RX,'aceso, já aprovado',255),(810,AP,'apagado',160)):
    q=s.copy();q.alpha_composite(im(a),(22,5));u=Image.new('RGBA',(300,20));w=texto(u,'Minecraft Realms',0,0,(c,)*3)-1;texto(q,'Minecraft Realms',122-w//2,11,(c,)*3)
    S.paste(q.convert('RGB').resize((732,90*1),0) if 0 else q.convert('RGB').resize((750,92),0),(x,1040));d.text((x,1008),t,font=F(20),fill=CZ)
  S.crop((0,0,1590,1160)).save(OUT_+'telas2-rodada1.png')
def carrega(f,k=1):
  s=fundo(72,34);s.alpha_composite(im(estica(bt,56,20,10,10,3,3)),(8,7));p=im(pontos()[f*2:f*2+2]);s.alpha_composite(p,(8+28-2,7+9));return s
def r2():
  S=Image.new('RGB',(1590,1010),(38,36,34));d=ImageDraw.Draw(S)
  d.text((30,20),'Botão de alerta',font=F(28),fill='white')
  for r,(t,f) in enumerate((('atual (do jogo)',lambda q:vj('1.21.6','sprites/dialog/warning_button'+q)),('5  nosso',lambda q:im(alerta(q))))):
    for i,(q,n) in enumerate((('','normal'),('_highlighted','mouse em cima'),('_disabled','apagado'))):
      x=30+r*780+i*250;y=100;z=fundo(28,28);z.alpha_composite(f(q),(4,4));S.paste(z.convert('RGB').resize((224,224),0),(x,y));d.text((x,y+230),n,font=F(20),fill=CZ)
    d.text((30+r*780,62),t,font=F(24),fill=AM)
  d.text((30,385),'Pontinhos de carregando (na animação ao lado eles pulam)'.replace(' (na animação ao lado eles pulam)',''),font=F(28),fill='white')
  d.text((30,427),'6  em creme, no botão: os três momentos do pulo',font=F(24),fill=AM)
  for f in range(3):S.paste(carrega(f).convert('RGB').resize((504,238),0),(30+f*513,465))
  d.text((30,730),'Caixinha de digitação (teclado de outros idiomas)',font=F(28),fill='white')
  for x,t,a,b in((30,'atual (do jogo)',np.array(vj('26.4','sprites/widget/preedit')).astype(float),1),(810,'7  papel com beirinha de madeira',preedit(),3)):
    d.text((x,772),t,font=F(24),fill=AM);s=fundo(150,34);s.alpha_composite(im(estica(a,110,19,b,b,b,b)),(20,8))
    f_=Image.new('RGBA',s.size);texto(f_,'good morning',25,13,(255,255,255));fa=np.array(f_).astype(float);fa[fa[...,:3].sum(2)<300]=0;fa[...,:3]=0;f_=im(fa);s.alpha_composite(f_);S.paste(s.convert('RGB').resize((750,170),0),(x,810))
  S.crop((0,0,1590,1005)).save(OUT_+'telas2-rodada2.png')
  fr=[carrega(f).convert('RGB').resize((864,408),0) for f in range(3)];fr[0].save(OUT_+'carregando.gif',save_all=True,append_images=fr[1:],duration=300,loop=0)
r1();r2()
