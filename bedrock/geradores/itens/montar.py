"""Monta para-a-base/ da frente de itens. uso: GM_REPO=<repo> BEDROCK=<bedrock-samples> python3 montar.py"""
import json,re,shutil
from arte import *
import particulas as pt
if os.path.isdir(OUT):shutil.rmtree(os.path.dirname(OUT.rstrip('/')))
g=lambda a,n,o:grava(a,'items/'+n,o)
# 1. mesma textura no Java: arte GM direta
J=vanilla_java();PASTAS=('items','models','map','trims','particle');pula=lambda n:n.startswith('items/bundle')
pula=lambda n:n.startswith('items/bundle') or n=='map/player_icon_background.png'   # sacos: outra frente; fundo branco: fica o do jogo
ESCOLHA={'items/banner_pattern.png':'item/globe_banner_pattern'}
NOVO=set()                                           # feitos à mão abaixo
for f in sorted(glob.glob(V+'**/*.png',recursive=True)):
    n=f[len(V):]
    if n.split('/')[0] not in PASTAS or pula(n):continue
    c=sorted((x for x in J.get(chave(abre(f)),()) if x in GM),key=lambda x:(x.split('/')[0]!='item',x))
    if n in ESCOLHA:c=[ESCOLHA[n]]
    if c and n not in('items/leather_chestplate.png',):
        a=gm(c[0]);v=abre(f)
        if n.startswith('items/') and a.shape[0]>a.shape[1]:a=q1(a)
        grava(a,n,c[0])
D=lambda n,j:g(q1(gm(j)),n+'.png',j) if 'items/'+n+'.png' not in FEITO else None
# 2. mesmo item, desenho do Vanilla diferente entre os dois jogos
for n in 'firefly_bush hanging_roots honeycomb ice_ball ice_crystal icicle iron_horse_armor pink_petals music_disc_flurry'.split():
    D(n,'item/'+n if 'item/'+n in GM else 'block/'+n)
D('lever','block/lever')
for s in 'boots chestplate helmet leggings shield'.split():D('empty_armor_slot_'+s,'item/empty_armor_slot_'+s)
D('boat','item/oak_boat');D('boat_dark_oak','item/dark_oak_boat');D('dragon_fireball','entity/enderdragon/dragon_fireball')
for n in 'snow_bricks packed_ice_bricks chiseled_packed_ice polished_calcite_bricks polished_calcite_slab_side'.split():D(n,'block/'+n)
for a,b in(('compass','compass'),('lodestonecompass','compass'),('recovery_compass','recovery_compass')):
    g(np.concatenate([gm(f'item/{b}_{i:02d}') for i in range(32)]),a+'_atlas.png',f'item/{b}_00..31')
g(np.concatenate([gm(f'item/clock_{i:02d}') for i in range(64)]),'watch_atlas.png','item/clock_00..63')
for i in range(16):g(luz(i),f'light_block_{i}.png',f'item/light_{i:02d} + número')
# 3. tingidos: no TGA do Bedrock o alfa 255 é a parte que o jogo pinta e o alfa quase zero é a que fica como está
def tga(pinta,fixo,al=3):
    o=pinta.copy();o[o[...,3]>0,3]=255;m=fixo[...,3]>0;o[m]=fixo[m];o[m,3]=al;return o
for p in 'helmet leggings boots horse_armor'.split():g(tga(gm('item/leather_'+p),gm(f'item/leather_{p}_overlay')),f'leather_{p}.tga','item/leather_'+p)
g(cola(gm('item/leather_chestplate'),gm('item/leather_chestplate_overlay')),'leather_chestplate.png','item/leather_chestplate')
g(tga(gm('item/wolf_armor_overlay'),np.where((gm('item/wolf_armor_overlay')[...,3:]>0),0,gm('item/wolf_armor')).astype(np.uint8)),'wolf_armor_dyed.tga','item/wolf_armor')
g(tga(gm('item/firework_star_overlay'),np.where((gm('item/firework_star_overlay')[...,3:]>0),0,gm('item/firework_star')).astype(np.uint8),4),'fireworks_charge.tga','item/firework_star')
A={1:('models/armor/leather_layer_1','models/armor/leather_layer_1_overlay'),2:('models/armor/leather_layer_2','models/armor/leather_layer_2_overlay'),'baby':('entity/equipment/humanoid_baby/leather','entity/equipment/humanoid_baby/leather_overlay')}
for k,(b,s) in A.items():
    grava(tga(gm(b),gm(s),1),f'models/armor/leather_{k}.tga',b)
    if k!='baby':grava(cola(mult(gm(b),(160,101,64)),gm(s)),f'models/armor/cloth_{k}.png',b)
# 4. poções e flechas: vidro e flecha GM, líquido na cor que o Bedrock usa (tirada do Vanilla)
def media(n,m):
    a=abre(V+n)[m].astype(float);return a[a[:,3]>0][:,:3].mean(0)
vo=abre(V+'items/potion_overlay.png');mo=vo[...,3]>0;mo[:9]=False;CLARO=vo[mo][:,:3].astype(float).mean(0)
POC={'moveSpeed':'33EBFF','moveSlowdown':'8BAFE0','digSpeed':'D9C043','digSlowdown':'4A4217','damageBoost':'FFC700','heal':'F82423','harm':'A9656A','jump':'FDFF84','confusion':'551D4A','regeneration':'CD5CAB','resistance':'9146F0','fireResistance':'FF9900','waterBreathing':'98DAC0','invisibility':'F6F6F6','blindness':'1F1F23','nightVision':'C2FF66','hunger':'587653','weakness':'484D48','poison':'87A363','wither':'736156','healthBoost':'F87D23','absorption':'2552A5','saturation':'F82423','levitation':'CEFFFF','luck':'59C106','slowFall':'F3CFB9','infested':'8C9B8C','oozing':'99FFA3','weaving':'78695A','windCharged':'BDC9FF','turtleMaster':'8D82E6','drinkable':'385DC6','freezing':'8FD3DC'}
FRASCO={'':'potion','splash':'splash_potion','lingering':'lingering_potion'}
for f in sorted(glob.glob(V+'items/potion_bottle*.png')):
    n=os.path.basename(f)[:-4];r=n[len('potion_bottle_'):];t=''
    if 'items/'+n+'.png' in FEITO:continue
    for k in('splash','lingering'):
        if r.split('_')[0]==k:t=k;r=r[len(k)+1:] or 'drinkable'
    if r=='empty':g(gm('item/'+FRASCO[t]),n+'.png',FRASCO[t]);continue
    g(cola(mult(gm('item/potion_overlay'),hx(POC[r])),gm('item/'+FRASCO[t])),n+'.png','item/'+FRASCO[t]+' + líquido')
if 'items/potion_overlay.png' not in FEITO:g(gm('item/potion_overlay'),'potion_overlay.png','item/potion_overlay')
FLE=dict(fireres='fireResistance',healing='heal',leaping='jump',nightvision='nightVision',regen='regeneration',slow='moveSlowdown',slowfalling='slowFall',strength='damageBoost',swift='moveSpeed',turtlemaster='turtleMaster',waterbreathing='waterBreathing')
for f in sorted(glob.glob(V+'items/tipped_arrow*.png')):
    n=os.path.basename(f)[:-4];r=n[len('tipped_arrow_'):]
    if 'items/'+n+'.png' in FEITO:continue
    c=hx(POC[FLE.get(r,r)]) if r else (255,255,255)
    g(cola(gm('item/tipped_arrow_base'),mult(gm('item/tipped_arrow_head'),c)),n+'.png','item/tipped_arrow')
# 5. ovos de criatura
B0,B1=gm('item/spawn_egg'),gm('item/spawn_egg_overlay')
ovo=lambda a,b:cola(mult(B0,hx(a)),mult(B1,hx(b)))
ANT=dict(cavespider='cave_spider',clownfish='tropical_fish',fish='cod',elderguardian='elder_guardian',lava_slime='magma_cube',mushroomcow='mooshroom',pigzombie='zombified_piglin',polarbear='polar_bear',skeletonhorse='skeleton_horse',wanderingtrader='wandering_trader',zombiehorse='zombie_horse',zombievillager='zombie_villager')
FEITOS=dict(agent=('D5D5D5','C64343'),npc=('4B6CB2','E0B32A'),null=('D5D5D5','B0B0B0'),mask=('C64343','E0B32A'))   # sem par no Java: cores das lãs GM
for f in sorted(glob.glob(V+'items/egg_*.png')+glob.glob(V+'items/spawn_eggs/*.png')+glob.glob(V+'items/spawn_egg*.png')):
    n=f[len(V+'items/'):]
    if 'items/'+n in FEITO:continue
    b=re.sub('^(spawn_)?egg_','',os.path.basename(f)[:-4]);b=ANT.get(b,b)
    if b=='spawn_egg':g(B0,n,'item/spawn_egg');continue
    if b=='overlay':g(B1,n,'item/spawn_egg_overlay');continue
    if b in FEITOS:g(ovo(*FEITOS[b]),n,'ovo GM');continue
    b={'tropicalfish':'tropical_fish'}.get(b,b);g(gm(f'item/{b}_spawn_egg'),n,f'item/{b}_spawn_egg')
# 6. desenhos novos
for n,a in inventor().items():g(a,n+'.png','novo: inventor')
g(cavalo_cobre(),'copper_horse_armor.png','novo');g(repinta(gm('item/iron_nugget'),COBRE[2:]),'copper_nugget.png','novo: pepita no cobre')
for md in('pale_oak','poplar'):
    for t in('boat','chest_boat','sign','hanging_sign'):g(de_madeira(t,md),f'{md}_{t}.png','novo: madeira GM')
DECS=decoracoes()
for n,a in DECS.items():grava(a,f'map/{n}.png','novo')
dj=lambda n:gm('map/decorations/'+n)
MAPAS=dict(abandoned_campsite=DECS['abandoned_camp'],ancient_city=DECS['ancient_city'],warm_ocean_ruins=DECS['warm_ocean_ruins'],desert_pyramid=DECS['desert_pyramid'],mineshaft=DECS['mineshaft'],desert_village=dj('desert_village'),jungle_temple=dj('jungle_temple'),mansion=dj('woodland_mansion'),monument=dj('ocean_monument'),nautilus=dj('red_x'),plains_village=dj('plains_village'),savanna_village=dj('savanna_village'),snowy_village=dj('snowy_village'),swamp_hut=dj('swamp_hut'),taiga_village=dj('taiga_village'),trial_chambers=dj('trial_chambers'))
for n,a in MAPAS.items():g(mapa_com(a),f'map_{n}.png','novo: mapa GM + ícone')
g(mapa_trancado(),'map_locked.png','novo')
g(padrao(ALVEN),'field_masoned_banner_pattern.png','novo');g(padrao(BORDA),'bordure_indented_banner_pattern.png','novo')
BC=dict(light_gray='silver')
for c in CORES:g(cama(c),f'bed_{BC.get(c,c)}.png','novo: entity/bed');g(arreio_pronto(c),f'harness/harness_{c}.png','novo: arreio GM')
g(cama_palha(),'straw_bed.png','novo: block/straw_bed')
rot=gm('item/music_disc_cat');L,C,H=lch(rot.astype(float))
g(repinta(rot,rampa_de(gm('block/sulfur'),n=6),(C>.05)),'music_disc_bounce.png','novo: disco GM, rótulo de enxofre')
g(lousa(8,6,3),'chalkboard_small.png','novo');g(lousa(13,7,3),'chalkboard_medium.png','novo');g(lousa(14,11,2),'chalkboard_large.png','novo')
g(portfolio(),'book_portfolio.png','novo');g(aljava(),'quiver.png','novo');g(rubi(),'ruby.png','novo')
g(flores_do_campo(),'wildflowers.png','novo');g(repinta(gm('block/red_shrub'),rampa_de(mult(gm('block/oak_leaves'),hx('A5AF30')).astype(np.uint8),n=8)),'bush.png','novo')
lv=abre(V+'items/leaf_litter.png');g(mult(gm('block/leaf_litter'),hx('A5764A')*1.0),'leaf_litter.png','block/leaf_litter')
grava(cobre_bebe(),'models/armor/copper_baby.png','novo: armadura de cobre do adulto')
# 7. mapa: ícones numa folha só (casas de 16, desenho de 8 dobrado)
o=np.zeros((64,64,4))
def cor8(n,r):
    a=dj(n);L,C,H=lch(a.astype(float));return repinta(a,oklab(np.array([hx(c) for c in r])),(a[...,3]==255))
moldura=grade('''
...nn...
nnnnnnnn
nmmmmmun
nmppppun
nmpqpqun
nmqqqqun
nuuuuuun
.nnnnnno''',dict(n=N,o=S,m='B1814A',u='7A5230',p='D9C7A5',q='A98F69'),8,8)
IC=[dj('player'),dj('frame'),dj('red_marker'),dj('blue_marker'),dj('red_x'),dj('target_point'),dj('player_off_map'),moldura,cor8('player',W('magenta')),cor8('player',W('orange')),cor8('player',W('yellow')),cor8('player',W('cyan')),cor8('target_point',W('lime')),dj('player_off_limits'),dj('woodland_mansion'),dj('ocean_monument')]
for i,a in enumerate(IC):o[i//4*16:i//4*16+16,i%4*16:i%4*16+16]=np.kron(a,np.ones((2,2,1)))
grava(o,'map/map_icons.png','map/decorations')
if 'map/trial_chambers.png' not in FEITO:grava(dj('trial_chambers'),'map/trial_chambers.png','map/decorations/trial_chambers')
# 8. acabamentos: enfeite do ícone só onde as 7 armaduras da GM têm pixel
TR=dict(helmet={(3+i,6):v for i,v in enumerate((3,5,6,7,7,7,7,6,5,3))}|{(7,5):7,(8,5):6,(7,7):5,(8,7):5},
 chestplate={(5,3):4,(10,3):4,(5,4):5,(10,4):5,(6,5):6,(9,5):6,(7,6):7,(8,6):7,(7,7):5,(8,7):5}|{(5+i,10):v for i,v in enumerate((4,6,7,7,6,4))},
 leggings={(4+i,3):v for i,v in enumerate((3,5,6,7,7,6,5,3))}|{(4,9):4,(5,9):6,(10,9):6,(11,9):4},
 boots={(1+i,11):v for i,v in enumerate((3,5,6,6,5,3))}|{(9+i,11):v for i,v in enumerate((3,5,6,6,5,3))})
for t,px in TR.items():
    a=vazio()
    for (x,y),v in px.items():a[y,x]=[v*32]*3+[255]
    ok=np.all([gm(f'item/{m}_{t}')[...,3]>0 for m in('iron','golden','diamond','netherite','chainmail','leather')],0);a[~ok]=0
    grava(a,f'trims/items/{t}_trim.png','novo')
def paleta(r):
    v=abre(V+'trims/color_palettes/copper.png');a=v.astype(float).copy();i=np.argsort(np.argsort(oklab(v[0][:,:3].astype(float))[:,0]));a[0,:,:3]=rgb(r)[i];return a
cp=gm('trims/color_palettes/copper').astype(float);l=oklab(cp[0][:,:3]);l[:,0]=l[:,0]*.72;d=cp.copy();d[0,:,:3]=rgb(l);grava(d,'trims/color_palettes/copper_darker.png','trims/color_palettes/copper mais escura')
grava(paleta(rampa_de(gm('block/resin_block'),n=8)),'trims/color_palettes/resin.png','block/resin_block')
# 9. brilho de encantamento: o arco-íris da GM. O Bedrock parece pintar de roxo por cima (conferir no jogo); no corpo ele é mais fraco no Vanilla também
b=gm('misc/enchanted_glint_item').astype(float);c=b[...,:3]
for n,k in(('enchanted_item_glint',1.0),('enchanted_actor_glint',.6)):
    o=b.copy();o[...,:3]=c*k;grava(o,f'misc/{n}.png','misc/enchanted_glint_item')
# 10. partículas
q=lambda a,n:grava(a,'particle/'+n+'.png','partículas GM')
q(pt.folha_principal(),'particles')
q(pt.fila([f'gm_fogueira_{i}' for i in range(12)],1),'campfire_smoke');q(pt.fila([f'gust_{i}' for i in range(12)],0),'gust');q(pt.fila([f'small_gust_{i}' for i in range(7)],0),'small_gust')
q(pt.fila([f'freezing_{i}' for i in range(6)],0),'freezing');q(pt.fila([f'sculk_charge_{i}' for i in range(7)],1),'sculk_charge');q(pt.fila([f'sculk_charge_pop_{i}' for i in range(4)],1),'sculk_charge_pop')
q(pt.fila([f'sculk_soul_{i}' for i in range(11)],1),'sculk_soul');q(pt.fila([f'soul_{i}' for i in range(11)],1),'soul');q(pt.fila([f'sonic_boom_{i}' for i in range(16)],1),'sonic_explosion')
q(np.concatenate([np.concatenate([gm(f'particle/cherry_{j*4+i}') for i in range(4)],1) for j in range(3)],0),'cherry_petal_atlas')
cinz=oklab(np.array([hx(c) for c in('8A8A8A','B4B4B4','D2D2D2','EEEEEE')]))
q(pt.folhas(cinz,3),'biome_tinted_leaves_atlas')
lp=rampa_de(gm('block/pale_moss_block'),n=4);q(pt.folhas(lp,3),'pale_oak_leaves_atlas')
FOL=dict(orange=W('orange'),red=W('red'),yellow=W('yellow'))
for c,w in FOL.items():
    r=oklab(np.array([hx(x) for x in(w[0],w[1],w[1],w[2])]));r[1,0]-=.03;q(pt.folhas(r,1),c+'_poplar_leaves_atlas')
bubb=gm('particle/bubble').astype(float);lb=oklab(bubb[...,:3]);lb[...,1:]=0;lb[...,0]+=.08;bubb[...,:3]=rgb(lb);q(bubb,'bubble_white')
q(gm('particle/gm_cruz_cinza'),'infested')
vap=oklab(np.array([hx(c) for c in('C4C4C4','D2D2D2','E8E8E8','FFFFFF')]));enx=rampa_de(gm('block/sulfur'),n=5)
for n,B in(('geyser_base',pt.B1),('geyser_plume',pt.B2),('geyser_poof',pt.B3),('noxious_gas',pt.B4)):
    q(np.concatenate([pt.bafo(s,enx if n=='noxious_gas' else vap,i) for i,s in enumerate(B)],0),n)
for n,j in(('trial_spawner_atlas','trial_spawner_detection_4'),('trial_spawner_ominous_atlas','trial_spawner_detection_ominous_4')):grava(pt.gm_detec(j),f'particles/{n}.png',j)
f=gm('block/fire_0');n=f.shape[0]//16;grava(np.concatenate([f[(i%n)*16:(i%n)*16+16] for i in range(32)]),'flame_atlas.png','block/fire_0')
# --- relatório
todos=[f[len(V):] for f in glob.glob(V+'**/*',recursive=True) if f.endswith(('.png','.tga')) and '_mers' not in f and f[len(V):].split('/')[0] in PASTAS+('misc','particles')]
falta=sorted(n for n in todos if n not in FEITO and not pula(n))
print(len(FEITO),'feitos; faltam',len(falta));print('\n'.join(falta))
json.dump(FEITO,open(os.environ.get('SAIDA',AQUI)+'/origem.json','w'),indent=0,ensure_ascii=False)
