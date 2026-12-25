"""Criacao de natal no Bedrock: leva para os nomes do Bedrock a arte nova do Java que os outros geradores nao alcancam.
Roda por ultimo, por cima deles. Nada e redesenhado: so copia, corte e aumento inteiro.
uso: python3 montar.py <repo da GM> <bedrock-samples> <saida>   (saida/para-a-base e saida/skins)"""
import json,os,sys,uuid
import numpy as np
from PIL import Image
R,V,O=[x.rstrip('/')+'/' for x in sys.argv[1:4]]
V+='resource_pack/textures/';P=O+'para-a-base/textures/';A='assets/minecraft/textures/'
def java(n,v=None):return Image.open(R+(f'proximas/{v}/' if v else '')+A+n+'.png')
def px(n,v=None):return np.array(java(n,v).convert('RGBA'))
def salvar(a,n,modo=None,criar=False):
    """n com extensao. Os nomes tem que existir no jogo."""
    assert criar or os.path.exists(V+n),n
    i=a if isinstance(a,Image.Image) else Image.fromarray(np.asarray(a,np.uint8),'RGBA')
    if modo:i=i.convert(modo)
    os.makedirs(os.path.dirname(P+n),exist_ok=True);i.save(P+n,**({'orientation':1} if n.endswith('.tga') else {}))
def fechar(a):
    "folha opaca (graficos simples), igual a frente de blocos"
    o=a.copy();m=a[...,3]>127;l=a[...,:3].sum(-1).astype(int);l[~m]=9999
    o[~m,:3]=(a[np.unravel_index(l.argmin(),l.shape)][:3]*.88).astype(np.uint8);o[...,3]=255;return o
def sangrar(a):
    o=a.copy();m=a[...,3]>0;o[~m,:3]=a[m][:,:3].mean(0).astype(np.uint8);return o
def corte(i,w,h,y=.5):
    "faixa inteira da imagem na proporcao pedida, sem esticar"
    i=i.convert('RGB');a=round(i.width*h/w);t=round((i.height-a)*y);return i.crop((0,t,i.width,t+a))
cinza=lambda i:i.convert('L').convert('RGB')

# blocos
f=px('block/pale_oak_leaves','1.21.4');salvar(sangrar(f),'blocks/pale_oak_leaves.tga');salvar(fechar(f),'blocks/pale_oak_leaves_opaque.png')
s=px('block/chiseled_soulshale','26.4');salvar(s,'blocks/chiseled_soulshale.png');salvar(s,'items/chiseled_soulshale.png')
salvar(px('block/pale_oak_shelf','1.21.9'),'blocks/pale_oak_shelf.png');salvar(px('block/poplar_trapdoor','26.3'),'blocks/poplar_trapdoor.png')
# barcos e placas das madeiras novas
for m,v in(('pale_oak','1.21.4'),('poplar','26.3')):
    salvar(px('entity/boat/'+m,v),f'entity/boat/{m}_boat.png');salvar(px('entity/chest_boat/'+m,v),f'entity/boat/chest_boat_{m}.png')
for n,m in(('sign','signs/'),('hanging_sign','signs/hanging/')):salvar(px('entity/'+m+'pale_oak','1.21.4'),f'entity/pale_oak_{n}.png')
for m,v in(('pale_oak','26.2'),('poplar','26.3')):
    salvar(px('gui/signs/'+m,v)[:12],f'ui/{m}_sign.png')
# chama do cobre: a folha de particulas tem casas de 32; aqui moram a chama e a faisca do cobre
o=np.array(Image.open(sys.argv[4]).convert('RGBA')) if len(sys.argv)>4 else None
if o is not None:
    c=px('particle/copper_fire_flame','1.21.9');o[7*32:8*32,4*32:5*32]=np.kron(c,np.ones((2,2,1),np.uint8))
    ant=o[7*32+8:7*32+24,5*32+8:5*32+24].copy();m=ant[...,3]>0;l=ant[...,:3].sum(-1).astype(int)
    cor=np.unique(c[c[...,3]>0][:,:3],axis=0);cor=cor[np.argsort(cor.sum(1).astype(int))]     # faisca: mesma forma, cores da chama nova
    k=(l-l[m].min())/max(1,l[m].max()-l[m].min())*(len(cor)-1);ant[m,:3]=cor[np.rint(k[m]).astype(int)];o[7*32+8:7*32+24,5*32+8:5*32+24]=ant
    salvar(o,'particle/particles.png')
# luz e clima
salvar(java('colormap/dry_foliage','1.21.5'),'colormap/dry_foliage.png','RGB')
salvar(java('environment/end_flash','1.21.9'),'environment/end_flash.png','RGB')
salvar(java('misc/nausea'),'misc/nausea.png','L')
salvar(px('misc/powder_snow_outline'),'ui/frozen_effect.png')
# capas de mundo, servidor e pacote sem foto
serv,novo,vila=java('misc/unknown_server'),java('gui/realms/new_world'),java('gui/realms/survival_spawn')
salvar(serv,'ui/default_world.png','RGB');salvar(java('misc/unknown_pack'),'ui/missing_pack_icon.png','RGB')
for n,w,h in(('WorldDemoScreen',160,92),('WorldDemoScreen_Big',260,150),('CreateNewWorld',160,92)):salvar(corte(novo,w,h,.12),f'ui/{n}.png')
salvar(cinza(corte(novo,160,92,.12)),'ui/LoadingWorldDemoScreen.png');salvar(cinza(corte(novo,260,150,.12)),'ui/WorldDemoScreen_Big_Grayscale.png')
i=corte(novo,160,92,.12).convert('RGBA');x=java('gui/sprites/player_list/remove_player').convert('RGBA');x=x.crop(x.getbbox());x=x.resize((x.width*14,x.height*14),0)
i.alpha_composite(x,((i.width-x.width)//2,(i.height-x.height)//2));salvar(i,'ui/InvalidWorldDemoScreen.png','RGB')
salvar(corte(vila,160,92,.45),'ui/RealmDemoScreen.png')
# Alex, e os rostinhos do menu
salvar(px('entity/player/slim/alex'),'entity/alex.png')
for n,m in(('alex','slim/alex'),('steve','wide/steve')):
    a=java('entity/player/'+m).convert('RGBA');r=a.crop((8,8,16,16));r.alpha_composite(a.crop((40,8,48,16)));salvar(r.resize((24,24),0),f'ui/icon_{n}.png')

# as skins da GM viram um pacote de skins, porque as do proprio jogo sao fechadas
S=O+'skins/';os.makedirs(S+'texts',exist_ok=True);L=[];T=['skinpack.GMNewDay=Good Morning Craft: New Day']
NOMES=dict(steve='Steve',alex='Alex',ari='Ari',zuri='Zuri',kai='Kai',sunny='Sunny, jardineiro',efe='Efe, músico',makena='Makena, ceramista',noor='Noor, astrônoma')
for n,t in NOMES.items():
    for m,g,x in(('wide','geometry.humanoid.custom',''),('slim','geometry.humanoid.customSlim',' (braço fino)')):
        a=java(f'entity/player/{m}/{n}').convert('RGBA');assert a.size==(64,64);a.save(S+f'{n}_{m}.png')
        L.append(dict(localization_name=f'{n}_{m}',geometry=g,texture=f'{n}_{m}.png',type='free'));T.append(f'skin.GMNewDay.{n}_{m}={t}{x}')
u=lambda n:str(uuid.uuid5(uuid.NAMESPACE_URL,'good-morning-craft-new-day/skins/'+n))
json.dump(dict(serialize_name='GMNewDay',localization_name='GMNewDay',geometry='skinpacks/skins.json',skins=L),open(S+'skins.json','w'),indent=1)
json.dump(dict(format_version=1,header=dict(name='GM: skins',uuid=u('pacote'),version=[1,0,0]),modules=[dict(type='skin_pack',uuid=u('modulo'),version=[1,0,0])]),open(S+'manifest.json','w'),indent=1)
for l in('en_US','pt_BR'):open(S+f'texts/{l}.lang','w',encoding='utf-8').write('\n'.join(T)+'\n')
json.dump(['en_US','pt_BR'],open(S+'texts/languages.json','w'))
print(sum(len(f) for _,_,f in os.walk(P)),'texturas;',len(L),'skins')
