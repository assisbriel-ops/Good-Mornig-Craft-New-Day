"""O que sobrava com a cara do jogo original nas telas do Bedrock: mesmo desenho e mesma claridade, nas cores da GM.
Cinza vira madeira (escuro) e papel (claro); cor vira a la, o ouro ou a madeira GM da mesma familia. Pecas com par no Java usam a do Java.
So preenche nome que nenhuma outra frente fez. uso: python3 montar.py <repo> <bedrock-samples> <pacote> <saida>"""
import json,os,re,sys,glob
import numpy as np
from PIL import Image
R,B,K,O=[x.rstrip('/')+'/' for x in sys.argv[1:5]];B+='resource_pack/textures/'
sys.path.insert(0,R+'tools')
from gm_tools import oklab,rgb,rampa
J=R+'assets/minecraft/textures/';SAI=O+'para-a-base/textures/'
ab=lambda p:np.array(Image.open(p).convert('RGBA'))
hx=lambda s:np.array([[int(h[i:i+2],16) for i in(0,2,4)] for h in s.split()],float)
def quad(n):
    a=ab(J+n+'.png');return a[:a.shape[1]] if a.shape[0]>a.shape[1] else a
def rmp(*ns):
    l=np.concatenate([oklab(rampa(quad(n).astype(float),7)[:,:3]) for n in ns]);return l[np.argsort(l[:,0])]
def lab(s):l=oklab(hx(s));return l[np.argsort(l[:,0])]
MADEIRA=lab('2C2020 4C381F 5C402E 79553E 8F654E A7785C DDC5AB EADBC6 F4EFE6')      # botao, papel e contorno da interface GM
COR=[((12,45),rmp('block/red_wool')),((45,78),rmp('block/oak_planks')),((78,115),rmp('block/gold_block')),((115,165),rmp('block/lime_wool','block/green_wool')),
     ((165,283),rmp('block/light_blue_wool','block/blue_wool')),((283,350),rmp('block/purple_wool')),((350,372),rmp('block/red_wool'))]
def na_rampa(L,r):
    "a claridade fica; matiz e saturacao vem da rampa, sumindo perto do preto e do branco"
    a,b=np.interp(L,r[:,0],r[:,1]),np.interp(L,r[:,0],r[:,2])
    k=np.where(L<r[0,0],L/r[0,0],np.where(L>r[-1,0],(1-L)/max(1e-3,1-r[-1,0]),1));return np.stack([L,a*k,b*k],-1)
def gm(a):
    o=a.astype(float).copy();l=oklab(o[...,:3]);C=np.hypot(l[...,1],l[...,2]);h=np.degrees(np.arctan2(l[...,2],l[...,1]))%360;h=np.where(h<12,h+360,h);L=l[...,0]
    n=np.where(L[...,None]<.24,oklab(hx('2C2020'))[0],na_rampa(L,MADEIRA));n=np.where(L[...,None]>.985,oklab(hx('F4EFE6'))[0],n)
    for (p,q),r in COR:
        m=(C>.04)&(h>=p)&(h<q);r2=r;g=np.clip((C-.04)/.06,0,1) if p not in(45,78) else np.clip((C-.085)/.03,0,1)      # bege e papel ficam na madeira
        n=np.where(m[...,None],na_rampa(L,r2)*g[...,None]+n*(1-g[...,None]),n)
        if (p,q)==(45,78):m2=m&(L>.62)&(C>.11);n=np.where(m2[...,None],na_rampa(L,COR[2][1]),n)      # laranja claro e ouro
    o[...,:3]=np.clip(np.rint(rgb(n)),0,255);o[a[...,3]==0]=0;return o.astype(np.uint8)
FEITO={}
def tem(n):return any(os.path.exists(K+'textures/'+os.path.splitext(n)[0]+e) for e in('.png','.tga','.jpg'))
def salvar(n,a,como):
    if n in FEITO or tem(n):return
    p=SAI+n;os.makedirs(os.path.dirname(p),exist_ok=True)
    i=Image.fromarray(np.asarray(a,np.uint8),'RGBA')
    i.save(p,**({'orientation':1} if n.endswith('.tga') else {}))
    FEITO[n]=como
def quadro(a,n):
    "arte do Java no molde do Bedrock: inteira, centrada, em aumento inteiro"
    w,h=Image.open(B+n).size;x=np.where(a[...,3].any(0))[0];y=np.where(a[...,3].any(1))[0]
    if a.shape[0]>h or a.shape[1]>w:a=a[y[0]:y[-1]+1,x[0]:x[-1]+1]
    k=min(w//a.shape[1],h//a.shape[0])
    if k*a.shape[0]<h*.8 and k*a.shape[1]<w*.8:      # sobraria muita borda: folha menor, na mesma proporcao (o jogo estica)
        q=max(a.shape[0]/h,a.shape[1]/w);k=1;h,w=round(h*q),round(w*q)
    a=np.kron(a,np.ones((k,k,1),np.uint8));H,W=max(h,a.shape[0]),max(w,a.shape[1]);o=np.zeros((H,W,4),np.uint8);t,l=(H-a.shape[0])//2,(W-a.shape[1])//2;o[t:t+a.shape[0],l:l+a.shape[1]]=a;return o

# 1. par no Java
IT=dict(icon_apple='item/apple',icon_carrot='item/carrot',icon_cookie='item/cookie',icon_potion='item/potion',icon_sign='item/oak_sign',icon_water_bucket='item/water_bucket',icon_iron_pickaxe='item/iron_pickaxe',
 icon_map='item/filled_map',icon_book_writable='item/writable_book',icon_fish_clownfish_raw='item/tropical_fish',icon_cake='item/cake',icon_bookshelf='block/bookshelf',bookshelf_flat='block/bookshelf',sword='item/iron_sword',
 category_icon_food='item/cooked_chicken',category_icon_items='item/gold_ingot',category_icon_blocks='block/glass',seeds='item/wheat_seeds',icon_spring='block/red_tulip',icon_best3='item/diamond')
for n,j in IT.items():
    a=quad(j)
    if n=='icon_potion':
        l=quad('item/potion_overlay').astype(float);l[...,:3]*=np.array([248,36,35])/255.;m=l[...,3:]/255.;b=a.astype(float);t=b[...,3:]/255.
        o=np.zeros_like(b);o[...,3]=np.maximum(b[...,3],l[...,3]);o[...,:3]=np.where(b[...,3:]>0,b[...,:3]*t+l[...,:3]*(1-t),l[...,:3]);a=np.rint(o).astype(np.uint8)
    salvar(f'ui/{n}.png',quadro(a,f'ui/{n}.png'),j)
for a,b in dict(structure_block='structure_block',structure_block_corner='structure_block_corner',structure_block_data='structure_block_data',structure_block_load='structure_block_load',structure_block_save='structure_block_save',structure_block_export='structure_block_save',background='dirt').items():
    salvar(f'ui/{a}.png',quad('block/'+b),'block/'+b)
for a,b in dict(ImpulseSquare='command_block_front',ChainSquare='chain_command_block_front',RepeatSquare='repeating_command_block_front').items():salvar(f'ui/{a}.png',quad('block/'+b),'block/'+b)
H=J+'gui/sprites/container/'
C=dict(cartography_table_map='map',cartography_table_copy='duplicated_map',cartography_table_zoom='scaled_map')
for a,b in C.items():
    i=ab(H+f'cartography_table/{b}.png');salvar(f'ui/{a}.png',quadro(i,f'ui/{a}.png') if i.shape[0]<=66 else i,'cartography_table/'+b)
i=Image.fromarray(ab(H+'cartography_table/map.png'));l=Image.open(H+'cartography_table/locked.png').convert('RGBA');i.alpha_composite(l,(i.width-l.width-4,i.height-l.height-4));salvar('ui/cartography_table_glass.png',np.array(i),'cartography_table/map e locked')
salvar('ui/flame_full_image.png',quadro(ab(H+'furnace/lit_progress.png'),'ui/flame_full_image.png'),'furnace/lit_progress')
for c in 'black blue brown cyan gray green light_blue light_gray lime magenta orange pink purple red white yellow'.split()+['']:
    p=c+'_' if c else '';fs=[x for x in(J+f'item/{p}bundle_open_back.png',J+f'item/{p}bundle_open_front.png') if os.path.exists(x)] or [K+f'textures/items/bundle_{p}open_{t}.png' for t in('back','front')]
    if all(os.path.exists(x) for x in fs):
        i=Image.fromarray(ab(fs[0]))
        for x in fs[1:]:i.alpha_composite(Image.fromarray(ab(x)))
        salvar(f'items/bundle_{p}open.png' ,np.array(i),'item/bundle_open')
# efeitos antigos: os da GM que ja estao no pacote
for f in glob.glob(B+'gui/newgui/mob_effects/*.png'):
    n=os.path.basename(f);g=K+'textures/ui/'+n
    if os.path.exists(g):salvar('gui/newgui/mob_effects/'+n,ab(g),'ui/'+n)
# telas do editor: cenas da GM
def cena(n,j,y=.4):
    i=Image.open(J+j+'.png').convert('RGB');w,h=Image.open(B+n).size;t=round(i.width*h/w);p=round((i.height-t)*y);salvar(n,np.array(i.crop((0,p,i.width,p+t)).convert('RGBA')),j)
cena('ui/CreateNewProject.png','gui/realms/adventure');cena('ui/CreateNewProject-Flat.png','gui/realms/inspiration',.6);cena('ui/CreateNewProject-Void.png','gui/realms/new_world',0);cena('ui/sunset_keyart.png','gui/realms/new_world',.15);cena('ui/sunset_pending_keyart.png','gui/realms/new_world',.15)

# 2. fica como esta, com o motivo
MARCA=r'RealmsArt|RealmsStories|xbox4|gamerscore|storexblsignin|teams_icon|classrooms|xbl|achievements_g$|(Ben10|Frozen|HTTYD|IceAge|Jurassic|Lightyear|Minions|Nightmare|Pirates|Sonic|SpongeBob|Star_Wars|ToyStory|WDW|AdventureTime|angrybirds).*icon|icons/icon_(adventure|angry|batman|ben10|frozen|httyd|iceage|jurassic|lightyear|minions|nightmare|pirates|sonic|spongebob|starwars|toystory|wdw)|minecraft_marketplace_title|csb_title|mpp_banner_logo|subscription_|PlaceholderStore|realms_(core_logo|plus_logo|art_icon|key_art|header_art|poster|purchase)|csb_welcome|RTX_Label|sign_in_prompts|mashupicon'
ILUSTRA=r'promo_(?!background|corner)|csb_faq_|realms_faq|csb_purchase|warning_(alex|sad)|classic_skin_comp|persona_key_comp|profile_new_look|building_a_shelter|ui/crafting_table|ui/mining|ui/welcome|first_craft|inventory_(desktop|mobile|warning)|selecting_items|game_tip_animations|mine_chop_dig|hammersmashedits|marketplace_error|Scaffolding|enable_editor|qr_code|world_upgrade|update_world_chunks|rating_screen|world-preview|tnt_animated|switch_accounts|dressing_room_(animation|capes|custom|skins)|profile_screen|icon_(agent|llama|panda|deals|staffpicks)|persona_thumbnails|gift|icons/icon_|character_creator|sidebar_icons/(emotes|featured|my_characters|classic_skins)|creator_icon|purtle|fish_bevel|csb_animated|Wishlist'
FUNCAO=r'visible_creeper|missing_texture|color_picker|xyz_axis|shadow$|dice_none|player_icon_background|pixel$|trim_palette|end_portal_colors|forcefield_atlas|_none$|cape_invisible|dummy|colormap/|entity/char'
ANTIGO=r'^(entity/|gui/gui2)'
conta={k:[] for k in('refeito','marca','ilustracao','funcao','neutro','antigo','estragado')}
for f in sorted(glob.glob(B+'**/*.*',recursive=True)):
    n=os.path.relpath(f,B);s=os.path.splitext(n)[0]
    if not n.endswith(('.png','.tga','.jpg')) or re.search(r'_(mers|mer|normal|heightmap)$',s) or tem(n):continue
    if n in FEITO:conta['refeito'].append(n);continue
    if n.endswith('.jpg'):conta['antigo'].append(n);continue
    try:a=ab(f)
    except Exception:conta['estragado'].append(n);continue
    v=a[a[...,3]>0][:,:3].astype(int);u=len(v)==0 or (np.ptp(v,1).max()<6 and np.ptp(v,0).max()==0 and (v[0].max()>240 or v[0].max()<12))
    for k,q in(('funcao',FUNCAO),('antigo',ANTIGO),('marca',MARCA),('ilustracao',ILUSTRA)):
        if re.search(q,s,re.I if k=='marca' else 0):conta[k].append(n);break
    else:
        if u:conta['neutro'].append(n)
        else:salvar(n,gm(a),'recolorido');conta['refeito'].append(n)
json.dump(conta,open(O+'conta.json','w'),indent=1);print({k:len(v) for k,v in conta.items()});print('funcao',conta['funcao']);print('antigo',conta['antigo'])
