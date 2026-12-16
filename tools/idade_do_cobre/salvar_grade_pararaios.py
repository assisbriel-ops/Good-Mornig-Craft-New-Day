import sys, numpy as np
sys.path.insert(0,'/mnt/project-files/idade-do-cobre'); from cobre_estagios import *
from PIL import Image
P='proximas/1.21.9/assets/minecraft/textures/block/'
# grade: opcao 2 (elos alternados) aprovada
g=np.load('/mnt/project-files/idade-do-cobre/grade_forma.npy')[1]
ge=[g[:,i*16:i*16+16] for i in range(4)]; gc=cera(ge)
# para-raios
r=abrir(caminho('block/lightning_rod')); M=opaco(r)
p=np.zeros((16,16),bool); p[3,1:3]=True; p[4,0]=True; p[9,1]=True; p[13:16,0]=True; p[15,1]=True; p[11,0]=True
re=estagios(r,p&M); rc=cera(re)
nomes=['','exposed_','weathered_','oxidized_']
if '--salvar' in sys.argv:
    import shutil
    shutil.copy(P+'copper_bars.png','proximas/1.21.9/alternativos/assets/minecraft/textures/block/copper_bars.png') if False else None
    for s,a,c in zip(nomes,ge,gc): salvar(a,P+s+'copper_bars.png'); salvar(c,P+'waxed_'+s+'copper_bars.png')
    for s,a,c in zip(nomes[1:],re[1:],rc[1:]): salvar(a,P+s+'lightning_rod.png')
    for s,c in zip(nomes,rc): salvar(c,P+'waxed_'+s+'lightning_rod.png')
def cena(lst,fn):
    W=Image.new('RGBA',(16*len(lst),40),(150,190,230,255)); st=Image.open(caminho('block/stone_bricks')).convert('RGBA')
    for c,a in enumerate(lst):
        t=Image.fromarray(np.clip(np.rint(a),0,255).astype(np.uint8),'RGBA'); W.paste(st,(c*16,24)); fn(W,t,c)
    return W
def gr(W,t,c): W.paste(t,(c*16,0),t); W.paste(t.crop((0,8,16,16)),(c*16,16),t.crop((0,8,16,16)))
def rd(W,t,c):
    m=t.crop((0,4,2,16)); h=t.crop((0,0,4,4))
    W.paste(m,(c*16+7,12),m); W.paste(h,(c*16+6,8),h)
im=Image.new('RGB',(64*2*6+40,2*40*6+60),(90,110,80))
from PIL import ImageDraw; d=ImageDraw.Draw(im)
for row,(a,b,fn,nm) in enumerate(((ge,gc,gr,'grade'),(re,rc,rd,'para-raios'))):
    for col,(lst,t) in enumerate(((a,'normal'),(b,'encerado'))):
        x=10+col*(64*6+20); y=30+row*(40*6+15)
        im.paste(cena(lst,fn).resize((64*6,40*6),Image.NEAREST),(x,y)); d.text((x,y-24),nm+' '+t,fill='white',font=g._f(20) if False else None)
im.save('/mnt/project-files/idade-do-cobre/grade-pararaios-final.png')
