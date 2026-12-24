# uso: python3 salva_botoes.py <repositorio>
import sys,json,os
from realms3 import *
from botoes3 import *
def sv(v,n,a,meta=None):
  p=f'{sys.argv[1]}/proximas/{v}/assets/minecraft/textures/gui/{n}.png';os.makedirs(os.path.dirname(p),exist_ok=True);im(a).save(p);print(p,a.shape)
  if meta:json.dump(meta,open(p+'.mcmeta','w'),indent=2)
sv('26.3','realms/minigames',RE['minigames'])
sv('26.3','realms/private_server',casa('girassol'))
for q in('','_highlighted','_disabled'):sv('1.21.6','sprites/dialog/warning_button'+q,alerta(q))
an={'animation':{'width':5,'height':2,'frametime':6}}
sv('26.2','sprites/friends/loading',pontos(),an);sv('26.4','sprites/widget/loading',pontos(),an)
sv('26.1','sprites/widget/preedit',preedit(),{'gui':{'scaling':{'type':'nine_slice','width':200,'height':20,'border':3}}})
