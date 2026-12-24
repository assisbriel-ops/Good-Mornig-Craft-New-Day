"""Sobras da revisao: ceu, clima, rachaduras, coracoes do modo Extremo, particula da orelha-de-pau.
uso: python3 montar.py <repo da GM> <bedrock-samples> <saida>"""
import os,sys
import numpy as np
from PIL import Image
R,V,O=[x.rstrip('/')+'/' for x in sys.argv[1:4]]
G=R+'assets/minecraft/textures/'
V+='resource_pack/textures/' if os.path.isdir(V+'resource_pack') else 'textures/'
ab=lambda f:np.array(Image.open(f).convert('RGBA'))
def salvar(n,a,modo=None):
    f=O+'textures/'+n+'.png';os.makedirs(os.path.dirname(f),exist_ok=True)
    m=Image.fromarray(a.astype('uint8'),'RGBA');(m.convert(modo) if modo else m).save(f)
E=G+'environment/'
salvar('environment/clouds',ab(E+'clouds.png'))
salvar('environment/end_sky',ab(E+'end_sky.png'),'RGB')
salvar('environment/moon_phases',ab(E+'moon_phases.png'),'RGB')
sol=ab(E+'sun.png');sol[...,3]=255;salvar('environment/sun',sol)
# Vibrant Visuals: o sol sem o halo, fundo transparente
vv=sol.copy();y,x=np.mgrid[:32,:32];fora=(vv[...,:3].max(-1)<200);vv[fora]=0;salvar('environment/sun_vv',vv)
# rachaduras: o vazio do Bedrock e branco com alfa 1
for i in range(10):
    a=ab(G+f'block/destroy_stage_{i}.png');a[a[...,3]==0]=(255,255,255,1);salvar(f'environment/destroy_stage_{i}',a)
# clima: moldes do Bedrock, cores da nossa chuva e da nossa neve
w=ab(V+'environment/weather.png');ch=ab(E+'rain.png');nv=ab(E+'snow.png')
azul=ch[ch[...,3]>0][:,:3].astype(float);azul=azul[azul.sum(1).argsort()]
g=w[4:20];m=g[...,3]>0;l=g[...,:3].sum(-1).astype(float)
for c in range(32):
    ys=np.nonzero(m[:,c])[0]
    for k,yy in enumerate(ys):g[yy,c,:3]=azul[int((.25+.65*k/max(1,len(ys)-1))*(len(azul)-1))]
br=nv[nv[...,3]>200][:,:3]
s=w[:3];s[s[...,3]>0,:3]=np.median(br,axis=0)
salvar('environment/weather',w)
# coracoes do modo Extremo
H=G+'gui/sprites/hud/heart/'
for b,j in dict(heart='',absorption_heart='absorbing_',freeze_heart='frozen_',poison_heart='poisoned_',wither_heart='withered_').items():
    for s1,s2 in(('_half','half'),('','full')):
        salvar(f'ui/hardcore/{b}{s1}',ab(H+f'{j}hardcore_{s2}.png'))
        if b!='absorption_heart':salvar(f'ui/hardcore/{b}_flash{s1}',ab(H+f'{j}hardcore_{s2}_blinking.png'))
# particula da orelha-de-pau: pixels da nossa, sem vazio
a=ab(R+'proximas/26.3/assets/minecraft/textures/block/shelf_mushroom_stage1.png')
px=a[a[...,3]>200];n=len(px);salvar('particle/shelf_mushroom_particle',px[(np.arange(256)*n//256)].reshape(16,16,4))
# silhuetas dos espacos vazios: a ferraria do Bedrock troca de quadro numa tira
S=R+'proximas/1.21.4/assets/minecraft/textures/gui/sprites/container/slot/';N=R+'proximas/1.21.11/assets/minecraft/textures/gui/sprites/container/slot/'
s=lambda n:ab((N if n in('spear','nautilus_armor') else S)+n+'.png')
traco=s('helmet');traco=traco[traco[...,3]>200][0]
def contorno(item):
    m=np.pad(ab(G+'item/'+item+'.png')[...,3]>100,1);d=m[:-2,1:-1]&m[2:,1:-1]&m[1:-1,:-2]&m[1:-1,2:];o=np.zeros((16,16,4),int);o[m[1:-1,1:-1]&~d]=traco;return o
cav,sela=contorno('iron_horse_armor'),contorno('saddle')
tira=lambda l:np.concatenate([x if isinstance(x,np.ndarray) else s(x) for x in l],1)
salvar('ui/smithing_material_slot_overlay',tira('ingot redstone_dust lapis_lazuli quartz diamond emerald amethyst_shard'.split()))
salvar('ui/armors_and_tools_slot_overlay',tira(['helmet','sword','chestplate','pickaxe','leggings','axe','boots','hoe','spear','shovel',cav,'nautilus_armor']))
salvar('ui/armors_slot_overlay',tira('helmet chestplate leggings boots'.split()))
salvar('ui/templates_slot_overlay',tira(['smithing_template_armor_trim','smithing_template_netherite_upgrade']))
for b,j in dict(empty_armor_slot_boots='boots',empty_armor_slot_chestplate='chestplate',empty_armor_slot_helmet='helmet',empty_armor_slot_leggings='leggings',empty_armor_slot_shield='shield',
    empty_nautilus_slot_armor='nautilus_armor',loom_banner_empty='banner',loom_dye_empty='dye',loom_pattern_item_empty='banner_pattern',bottle_empty='potion',brewing_fuel_empty='brewing_fuel',ingot_image='ingot',lapis_image='lapis_lazuli').items():salvar('ui/'+b,s(j))
salvar('ui/empty_horse_slot_armor',cav);salvar('ui/empty_horse_slot_saddle',sela)
e=ab(G+'gui/sprites/container/anvil/error.png');ys,xs=np.nonzero(e[...,3]);print('x',ys.min(),ys.max(),xs.min(),xs.max())
c=np.zeros((15,15,4),int);k=e[ys.min():ys.max()+1,xs.min():xs.max()+1][:15,:15];c[:k.shape[0],:k.shape[1]]=k;salvar('ui/crossout',c)
