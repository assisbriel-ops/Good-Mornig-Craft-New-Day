from realms3 import *
from prancha9 import Ti,F
c=im(casa('girassol'));a=np.array(c)
for n,x0,x1,y1 in(('sol',0,18,20),('flor',46,64,14)):
  m=np.nonzero(a[:y1,x0:x1,3].max(0))[0];print(n,m.min()+x0,m.max()+x0)
print('telhado',[ (np.nonzero(a[y,:,3])[0].min(),np.nonzero(a[y,:,3])[0].max()) for y in(15,)])
S=Image.new('RGB',(1590,560),(38,36,34));d=ImageDraw.Draw(S);d.text((30,20),'Casa própria com o girassol',font=F(28),fill='white')
t_=Ti('gui/menu_list_background').convert('RGB');z0=Image.new('RGB',(64,36))
for x in range(0,64,t_.width):
  for y in range(0,36,t_.height):z0.paste(t_,(x,y))
for x,t,i in((30,'10  antes',Image.open('/tmp/w/casa10.png')),(810,'14  casa no meio, tudo espaçado por igual',c)):
  d.text((x,64),t,font=F(24),fill=(255,214,120));z=z0.resize((768-18*1,432-10),0) if 0 else z0.resize((768,432),0);b=i.resize((768,432),0);z.paste(b,(0,0),b);S.paste(z,(x,100))
S.save('/mnt/project-files/telas-novas/telas2-rodada5.png')
