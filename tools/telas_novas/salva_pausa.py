import sys,json,os
from pausa import *
B_=sys.argv[1]+'/proximas/%s/assets/minecraft/textures/gui/sprites/%s'
def sv(v,n,a,sc=None):
  p=B_%(v,n)+'.png';os.makedirs(os.path.dirname(p),exist_ok=True);im(a).save(p)
  if sc:json.dump({'gui':{'scaling':sc}},open(p+'.mcmeta','w'),indent=2)
sv('26.2','pause_menu/player_reporting',P['player_reporting']);sv('26.2','pause_menu/social_interactions',P['feedback'])
sv('26.4','pause_menu/feedback',P['feedback']);sv('26.4','pause_menu/other_players',P['other_players'])
sc=dict(type='nine_slice',width=200,height=20,border=dict(left=10,right=10,top=3,bottom=3))
for n,m in(('','normal'),('_highlighted','claro'),('_disabled','apagado')):sv('26.3','widget/realms_button'+n,la_redonda(m),sc)
