# uso: python3 salva_carregando.py <repositorio>  (barrinha 18, passa direto)
import sys,json
from carregando4 import *
Q=anda();o=np.concatenate([a for a,_ in Q])
for v,n in(('26.2','friends/loading'),('26.4','widget/loading')):
  p=f'{sys.argv[1]}/proximas/{v}/assets/minecraft/textures/gui/sprites/{n}.png';im(o).save(p);json.dump({'animation':{'width':5,'height':2,'frametime':2}},open(p+'.mcmeta','w'),indent=2);print(p,o.shape)
