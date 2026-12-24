import io,contextlib
import realms3 as rr
from realms3 import *
from prancha9 import Ti,F
S=Image.new('RGB',(1590,440),(38,36,34));d=ImageDraw.Draw(S)
d.text((30,20),'Casa própria: uma planta no lugar da lua',font=F(28),fill='white')
def fundo(w,h):
  t=Ti('gui/menu_list_background').convert('RGB');s=Image.new('RGB',(w,h))
  for x in range(0,w,t.width):
    for y in range(0,h,t.height):s.paste(t,(x,y))
  return s
for i,(p,t) in enumerate((('carvalho','8  carvalho'),('cerejeira','9  cerejeira florida'),('girassol','10  girassol'))):
  x=30+i*516;d.text((x,66),t,font=F(24),fill=(255,214,120));z=fundo(64,36).resize((512,288),0);b=im(casa(p)).resize((512,288),0);z.paste(b,(0,0),b);S.paste(z,(x,104))
S.save('/mnt/project-files/telas-novas/telas2-rodada3.png')
