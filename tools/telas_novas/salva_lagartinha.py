# uso: python3 salva_lagartinha.py <repositorio>
import sys,json,os
from carregando2 import *
Q=lagarta();o=np.concatenate([a for a,_ in Q]);m={'animation':{'width':5,'height':2,'frames':[{'index':i,'time':n} for i,(_,n) in enumerate(Q)]}}
for v,n in(('26.2','friends/loading_lagartinha'),('26.4','widget/loading_lagartinha')):
  p=f'{sys.argv[1]}/alternativos/proximas/{v}/assets/minecraft/textures/gui/sprites/{n}.png';os.makedirs(os.path.dirname(p),exist_ok=True);im(o).save(p);json.dump(m,open(p+'.mcmeta','w'),indent=2);print(p,o.shape)
