# para-raios desgastado: mesmo do 16/12 + 1 mancha de patina na cabeca; refaz o encerado
import sys, numpy as np
sys.path.insert(0,'/mnt/project-files/idade-do-cobre'); from cobre_estagios import *
P='proximas/1.21.9/assets/minecraft/textures/block/'
r=abrir(caminho('block/lightning_rod')); M=opaco(r)
p=np.zeros((16,16),bool); p[3,1:3]=True; p[4,0]=True; p[9,1]=True; p[13:16,0]=True; p[15,1]=True; p[11,0]=True
p[1,3]=True; p[0,3]=True   # mancha nova na cabeca (canto de cima)
re=estagios(r,p&M); rc=cera(re)
assert np.abs(re[2][4:]-abrir(P+'weathered_lightning_rod.png')[4:]).max()<1.5  # mastro igual ao aprovado
salvar(re[2],P+'weathered_lightning_rod.png'); salvar(rc[2],P+'waxed_weathered_lightning_rod.png')
