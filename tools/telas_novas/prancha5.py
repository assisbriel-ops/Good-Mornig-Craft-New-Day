from amigos import *
F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
Ti=lambda n:Image.open(R+n+'.png').convert('RGBA')
def rosto(n,k=24):
  try:a=Ti('entity/player/'+n)
  except FileNotFoundError:a=Image.open(io.BytesIO(zipfile.ZipFile('/tmp/w/jars/26.4.1.jar').read('assets/minecraft/textures/entity/player/'+n+'.png'))).convert('RGBA')
  q=a.width//64;f_=a.crop((8*q,8*q,16*q,16*q));h=a.crop((40*q,8*q,48*q,16*q));f_=f_.copy();f_.alpha_composite(h);return f_.resize((k,k),0)
def botao(w,h=20):
  b=Ti('gui/sprites/widget/button');B_=Image.new('RGBA',(w,h));B_.paste(b.crop((0,0,w//2,20)),(0,0));B_.paste(b.crop((200-(w-w//2),0,200,20)),(w//2,0));return B_
NOMES=[('wide/steve','Steve','Online',1),('slim/alex','Alex','Jogando em um servidor',1),('wide/zuri','Zuri','Jogando num Realm',1),('slim/noor','Noor','Offline',0)]
def tela(n,W=256,H=240,vazio=False):
  s=Ti('gui/title/background/panorama_1').resize((256,256)).crop((0,16,W,16+H)).copy();s.alpha_composite(Image.new('RGBA',s.size,(0,0,0,70)))
  tw=lambda t:texto(Image.new('RGBA',(400,20)),t,0,0,(255,255,255))-1
  x0=(W-220)//2;ce=lambda t,cx,y,c=(255,255,255):texto(s,t,cx-tw(t)//2,y,c)
  ce('Amigos',W//2,6)
  if n==0:
    v=lambda q:van_('friends/'+q);bg=np.array(v('background')).astype(float);b=im(estica(bg,236,192,8,8,8,8));lu=v('background_light').resize((220,33));sp=v('list_separator_top').resize((220,2));t1=im(estica(np.array(v('tab_selected')).astype(float),110,20,1,1,1,1));t2=im(estica(np.array(v('tab')).astype(float),110,20,3,3,3,3));ic=v
    bt=lambda w:im(estica(np.array(van_('widget/button')).astype(float),w,20,3,3,3,3))
    ed=im(estica(np.array(van_('widget/text_field')).astype(float),160,20,1,1,1,1))
  else:
    a,bd=FD[n];b=im(nine(a,236,192,bd));lu=im(np.tile(luz(n),(3,14,1))[:33,:220]);sp=im(np.tile(SEP,(1,7,1))[:,:220]);t1=im(estica(aba(1),110,20,4,4,4,4));t2=im(estica(aba(0),110,20,4,4,4,4));ic=lambda q:im(IC[q]);bt=botao
    ed=Ti('gui/sprites/widget/text_field');E_=Image.new('RGBA',(160,20));E_.paste(ed.crop((0,0,80,20)),(0,0));E_.paste(ed.crop((120,0,200,20)),(80,0));ed=E_
  s.alpha_composite(b,(x0-8,39))
  s.alpha_composite(t1,(x0,19));s.alpha_composite(t2,(x0+110,19));ce('Amigos',x0+55,25);ce('Pedidos (2)',x0+165,25)
  s.alpha_composite(lu,(x0,47));s.alpha_composite(sp,(x0,80))
  def pessoa(y,p):
    q,nm,st,on=p;d_=ImageDraw.Draw(s);d_.rectangle((x0+6,y,x0+31,y+25),fill=(0,0,0,255));s.alpha_composite(rosto(q),(x0+7,y+1))
    texto(s,nm,x0+37,y+4,(255,255,255));texto(s,st,x0+37,y+15,(0,255,0) if on else (160,160,160))
  pessoa(51,NOMES[0]);s.alpha_composite(bt(20),(x0+194,54));s.alpha_composite(ic('presence_all'),(x0+196,56))
  s.alpha_composite(ed,(x0+6,85));texto(s,'Digite um apelido',x0+10,91,(160,160,160))
  for x,q in((170,'send_request'),(194,'sort_alphabetical')):
    s.alpha_composite(bt(20),(x0+x,85));i=ic(q);s.alpha_composite(i,(x0+x+(20-i.width)//2,85+(20-i.height)//2))
  if vazio:
    s.alpha_composite(cena_vazia(),(W//2-64,122))
    for k,t in enumerate(('Nenhum amigo na lista.','Mande um convite!')):ce(t,W//2,180+k*10,(170,170,170))
    return s
  for k,p in enumerate(NOMES[1:]):pessoa(111+k*29,p)
  ov=Image.new('RGBA',(24,24),(144,144,144,160));s.alpha_composite(ov,(x0+7,112));s.alpha_composite(ic('profile_highlighted'),(x0+11,116))
  return s
if __name__=='__main__':
  S=Image.new('RGB',(1620,1990),(38,36,34));d=ImageDraw.Draw(S)
  d.text((30,20),'Lista de amigos',font=F(30),fill='white')
  for i,(n,t) in enumerate(((0,'atual (do jogo)'),(15,'15  mural de madeira'),(16,'16  álbum de fotos'),(17,'17  escuro transparente'))):
    x,y=30+i%2*800,70+i//2*790;d.text((x,y),t,font=F(26),fill=(255,214,120));S.paste(tela(n).convert('RGB').resize((768,720),0),(x,y+40))
  y=1660;d.text((30,y),'Ícones, iguais nas três',font=F(26),fill='white')
  L=['friends','send_request','accept','reject','cancel','presence_all','presence_limited','presence_none','sort_alphabetical','sort_presence','profile_highlighted']
  bw=im(np.tile(g('gui/sprites/widget/button')[8:9,40:41],(20,20,1)))
  for k,q in enumerate(L):
    p=botao(20) if q!='profile_highlighted' else Image.new('RGBA',(20,20),(70,64,58,255));i=im(IC[q]);p.alpha_composite(i,((20-i.width)//2,(20-i.height)//2));z_=Image.new('RGBA',(20,20),(70,64,58,255));z_.alpha_composite(p);S.paste(z_.convert('RGB').resize((120,120),0),(30+k%6*130,y+50+k//6*130))
  d.text((860,y),'Desenho de quando ainda não há amigos',font=F(26),fill='white')
  il=Image.new('RGBA',(180,60),(44,40,38,255));il.alpha_composite(cena_vazia(),(26,4));S.paste(il.convert('RGB').resize((720,240),0),(860,y+50))
  S.save('/mnt/project-files/telas-novas/telas-rodada5.png')
