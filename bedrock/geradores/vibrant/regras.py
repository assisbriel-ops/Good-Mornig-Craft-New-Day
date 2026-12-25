"""O que brilha, o que e metal e o que e vidro na GM. Matiz em graus OKLCH: vermelho 29, laranja 55, amarelo 100, verde 145, ciano 200, azul 255, roxo 305."""
import re
VERM,LARA,CIANO,ROXO=(10,45),(38,100),(170,262),(275,335)
FORA=set()
# nome: (onde acende, forca, None)
_quente=lambda f,c=.13,l=.6:(('cor',LARA,c,l),f,None)
_verm=lambda f,c=.14,l=.35:(('cor',VERM,c,l),f,None)
_frio=lambda f,c=.03,l=.62:(('cor',CIANO,c,l),f,None)
_roxo=lambda f,c=.05,l=.4:(('cor',ROXO,c,l),f,None)
_tudo=lambda f:(('tudo',),f,None)
_nada=(('nada',),0,None)
LUZ={'glowstone':_tudo(28),'shroomlight':_tudo(14),'beacon':_tudo(110),'glow_lichen':_tudo(7),'portal':_tudo(13),'portal_placeholder':_tudo(13),
'sea_lantern':(('claro',.72),34,None),'redstone_lamp_on':(('claro',.7),90,None),'pumpkin_face_on':(('claro',.9),48,None),
'fire_0':_tudo(12),'fire_1':_tudo(12),'soul_fire_0':_tudo(12),'soul_fire_1':_tudo(12),'campfire':_tudo(45),'soul_campfire':_tudo(45),
'campfire_log_lit':_quente(45),'soul_campfire_log_lit':_roxo(45,.08,.5),'lava_still':_tudo(24),'lava_flow':_tudo(24),'lava_placeholder':_tudo(40),'magma':_quente(8,.13,.5),
'lantern':_quente(60,.08,.7),'soul_lantern':_roxo(60,.06,.5),'torch_on':(('claro',.82,.5),38,None),'soul_torch':(('cor',ROXO,.01,0,.5),38,None),'redstone_torch_on':_verm(38,.05),
'furnace_front_on':_quente(40),'blast_furnace_front_on':_quente(50),'smoker_front_on':_quente(50),
'respawn_anchor_top':_quente(40,.07),'crying_obsidian':_roxo(11,.05,.5),'dragon_egg':_roxo(14,.05,.55),'end_rod':(('claro',.9),45,None),'endframe_eye':_roxo(28,.08,.3),
'rail_activator_powered':_verm(45),'rail_golden_powered':_verm(45),'rail_detector_powered':_verm(45),'repeater_on':_verm(26),'comparator_on':_verm(26),
'redstone_block':_tudo(3),'observer_back_lit':_verm(60,.12),'crafter_top_crafting':_verm(70),'crafter_top_triggered':_verm(40),
'creaking_heart_side_active':_quente(40,.12,.55),'creaking_heart_top_active':_quente(40,.12,.55),
'cave_vines_body_berries':(('cor',(45,80),.14,.6),38,None),'cave_vines_head_berries':(('cor',(45,80),.14,.6),38,None),
'eyeblossom_blooming':_quente(38),'eyeblossom_eyes_blooming':_tudo(38),'firefly_bush_firefly':_tudo(80),
'weeping_vines_base':(('claro',.88),8,None),'weeping_vines_plant':(('claro',.88),8,None),'brewing_stand':_quente(16,.13,.55),'sea_pickle':(('claro',.93),50,None),
'calibrated_sculk_sensor_input_side':_quente(18),'sculk_sensor_side':_quente(24,.1),'sculk_sensor_tendril_active':_quente(20,.05,.75),
'sculk_catalyst_side_bloom':(('cor',(100,140),.1,.7),20,None),'sculk_catalyst_top_bloom':(('cor',(100,140),.05,.7),16,None),'sculk_shrieker_can_summon_inner_top':_verm(60,.09),
**{f'vault_front_{a}{b}':(('claro',.86),64,None) for a in('on','ejecting') for b in('','_ominous')}}
for i in range(1,5):LUZ[f'respawn_anchor_side{i}']=_quente(40,.07)
for x in('crafter_east','crafter_west','crafter_south','crafter_north'):
    LUZ[x+'_crafting']=_verm(60);LUZ[x+'_triggered']=_verm(40)
for x in('copper','exposed_copper','weathered_copper','oxidized_copper'):
    n={'copper':1,'exposed_copper':.85,'weathered_copper':.7,'oxidized_copper':.55}[x]
    for y in('','_powered'):LUZ[f'{x}_bulb_lit{y}']=(('diferenca','blocks/%s'+x+'_bulb',.1,.6),int(58*n),None)
    LUZ[x+'_lantern']=(('cor',(190,275),.02,.7),56,None)
LUZ['copper_torch']=(('cor',(190,275),.02,.7),38,None)
for x in('ochre','pearlescent','verdant'):
    for y in('side','top'):LUZ[f'{x}_froglight_{y}']=_tudo(16)
for x in('trial_spawner_side_active','trial_spawner_top_active','trial_spawner_top_ejecting_reward','trial_spawner_top_open'):LUZ[x]=LUZ[x+'_ominous']=_frio(45)

# minerios: (rochas em volta, [metal, brilho, aspereza, luz que atravessa])
_ped=['blocks/stone','blocks/cobblestone'];_ard=['blocks/deepslate/deepslate','blocks/deepslate/deepslate_top'];_net=['blocks/netherrack']
_v={'coal':[0,0,150,0],'iron':[110,0,130,0],'gold':[150,0,115,0],'copper':[110,0,130,0],'diamond':[0,0,85,90],'emerald':[0,0,85,90],'lapis':[0,0,120,40],'redstone':[0,3,130,40]}
MINERIO={}
for n,v in _v.items():MINERIO[n+'_ore']=(_ped,v);MINERIO[f'deepslate_{n}_ore']=MINERIO[f'deepslate_{n}_ore_top']=(_ard,v)
MINERIO['nether_gold_ore']=(_net,_v['gold']);MINERIO['quartz_ore']=(_net,[0,0,120,60])
MINERIO['gilded_blackstone']=(['blocks/blackstone'],_v['gold'])

# materia unica: sem recorte de metal dentro
UM_SO=re.compile(r'blocks/(gm/)?(waxed_)?(crying_)?(obsidian|((exposed|weathered|oxidized)_)?(cut_|chiseled_)?copper(_block|_grate|_bars|_trapdoor|_door_\w+|_chain\d)?\d*$|raw_\w+_block|coal_block|\w*log_\w+|cake_\w+|turtle_egg|straw_bed|\w*froglight|rocky|grass_)|/painting/|^painting/')
VIDRO=re.compile(r'blocks/(\w*glass|\w*ice\b|ice|packed_ice|blue_ice|frosted|water|\w*slime|honey_)|items/(potion|glass)')
PAINEL='blocks/concrete_white'  # aparelhos de laboratorio: tinta fosca
GUIA={}
def nome_base(k):
    n=k.split('/')[-1]
    if k.startswith('blocks/gm/'):n=re.sub(r'^waxed_','',n);n=re.sub(r'\d+$','',n) if not n.startswith('respawn') else n
    return n if k.startswith('blocks') else k
def variantes(n):
    r=re.sub(r'^waxed_','',n);a=[r,re.sub(r'\d+$','',r)];b=a[-1]
    a+=[re.sub(r'_(top|bottom|side|face|slab_side|slab_top|side_alvo|footprint|coin|back)$','',b)]
    return a+NOMES.get(a[-1],NOMES.get(b,[]))
CORES={'light_gray':'silver'}
NOMES={'cobblestone':['cobblestone'],'copper':['copper_block'],'stone_bricks':['stonebrick'],'bookshelf_':['bookshelf'],'bookshelf':['bookshelf'],'quartz':['quartz_block_top'],
'sand':['sand'],'coarse_dirt':['coarse_dirt'],'dark_prismarine':['prismarine_dark'],'prismarine':['prismarine_rough'],'prismarine_bricks':['prismarine_bricks'],
'loom':['loom_side'],'end_portal_frame':['endframe_side'],'fletching_table':['fletcher_table_side2'],'sponge':['sponge'],'wet_sponge':['sponge_wet'],'dripstone_block':['dripstone_block'],
'chiseled_red_sandstone':['red_sandstone_top'],'cut_red_sandstone':['red_sandstone_top'],'chiseled_sandstone':['sandstone_top'],'cut_sandstone':['sandstone_top'],
'polished_andesite':['stone_andesite_smooth'],'polished_diorite':['stone_diorite_smooth'],'polished_granite':['stone_granite_smooth'],'polished_deepslate':['polished_deepslate'],
'nether_wart_block':['nether_wart_block'],'mud':['mud'],'snow':['snow'],'soul_sand':['soul_sand']}
for c in 'white orange magenta light_blue yellow lime pink gray light_gray cyan purple blue brown green red black'.split():NOMES[c+'_concrete']=['concrete_'+CORES.get(c,c)]
GUIA['blocks/stripped_poplar_side_log']='blocks/planks_birch'
for x in('crimson_log','warped_stem'):
    for y in('side','top'):GUIA[f'blocks/huge_fungus/{x}_{y}']='blocks/log_oak'
GUIA['items/boat_dark_oak']='items/boat_darkoak';GUIA['items/spawn_egg']=GUIA['items/spawn_egg_overlay']='items/spawn_eggs/spawn_egg_cow'
# itens que brilham: a regra manda; os outros itens nao acendem
LUZI={'items/'+a:b for a,b in {'glowstone_dust':_tudo(14),'fireball':_quente(60),'fireworks_charge':_nada,'dye_powder_glow':_frio(30),'blaze_rod':_quente(30,.12,.7),'blaze_powder':_quente(24,.1,.7),
'nether_star':(('claro',.85),30,None),'soul_campfire':_roxo(45,.07,.5),'campfire':_quente(50),'dragon_fireball':_roxo(70),'copper_lantern':LUZ['copper_lantern'],'exposed_copper_lantern':LUZ['copper_lantern'],
'weathered_copper_lantern':LUZ['copper_lantern'],'oxidized_copper_lantern':LUZ['copper_lantern'],'lantern':_quente(50,.08,.7),'soul_lantern':_roxo(50,.06,.5),'glow_berries':_quente(30),'firefly_bush':(('cor',(60,110),.1,.8),60,None),
'dragons_breath':_roxo(26,.07),'experience_bottle':(('cor',(100,150),.1,.7),16,None),'end_crystal':_roxo(10),'redstone_dust':_verm(8),'sea_pickle':(('claro',.93),40,None),'ender_eye':_nada,'ender_pearl':_nada,'magma_cream':_quente(10),
'bucket_lava':_quente(45),'echo_shard':_nada,'recovery_compass_atlas':_frio(50),'glow_item_frame':_tudo(4)}.items()}
LUZ.update(LUZI)

# itens de metal: (nomes, onde, [metal, aspereza]). "cabo" = tudo menos o cabo de madeira; "cinza" = so o que e cinza
ITEM_METAL=[(re.compile(r'items/(wood|stone)_|_hanging_sign|spawn_egg|egg_|dye_|potion|harness|light_block|door_(birch|dark|spruce|jungle|acacia|wood)|\w*(oak|cherry|crimson|warped|poplar|mangrove|bamboo)_door|resin'),None,None),
(re.compile(r'items/((iron|gold|copper|netherite|diamond|chainmail)_(axe|hoe|pickaxe|shovel|sword|boots|helmet|chestplate|leggings|horse_armor|nugget|ingot|chain)|spear/(iron|gold|copper|diamond|netherite)|trident|mace|\w*copper_(chain|door)|door_iron|spyglass|clock|watch|bell|\w*lantern|\w*trial_key|raw_(iron|gold|copper))'),'cabo',[95,125]),
(re.compile(r'items/(bucket_|cauldron|hopper|minecart|compass|lodestonecompass|recovery_compass|shears|flint_and_steel|chain|iron_bars|crossbow|saddle)'),'cinza',[95,125])]
def metal_item(k):
    for r,o,v in ITEM_METAL:
        if r.match(k) or (o is None and r.search(k)):return o,v
    return None,None
# mobs, efeitos e particulas que brilham (os nao citados seguem a posicao do original, porque o molde e o mesmo)
for x in('entity/chest/ender','entity/sign_crimson','entity/sign_warped','entity/zombie/drowned','entity/zombie/drowned_baby','entity/panda/panda_baby','entity/bee/bee_baby','entity/llama/decor/decor_purple',
 'entity/skeleton/stray','entity/parched/parched','entity/skeleton/bogged_clothes','entity/iron_golem/iron_golem','entity/witch','entity/endermite','entity/dragon/dragon','entity/nautilus/zombie_nautilus','entity/nautilus/zombie_nautilus_coral'):LUZ[x]=_nada
for x,f in {'entity/shulker/spark':60,'entity/creeper/creeper_armor':40,'entity/wither_boss/wither_armor_white':14,'entity/wither_boss/wither_armor_blue':40,'entity/wither_boss/wither_invulnerable':12,'entity/endercrystal/endercrystal_beam':12,
 'entity/glow_squid/glow_squid':14,'entity/glow_squid/glow_squid_baby':14,'entity/vex/vex':12,'entity/vex/vex_charging':18,'entity/allay/allay':18,'entity/blaze':12,'entity/experience_orb':50,'flame_atlas':12,
 'particle/raid_omen':60,'particle/trial_omen':60,'particle/shriek':28,'particle/sonic_explosion':44,'particle/vibration_signal':40,'particle/vault_connection':60,'particle/sculk_charge':40,'particle/sculk_charge_pop':40,'particle/sculk_soul':30,'particle/soul':30}.items():LUZ[x]=_tudo(f)
LUZ['entity/slime/magmacube']=LUZ['entity/slime/magmacube_v2']=(('cor',LARA,.14,.68),16,None)
LUZ['entity/wither_boss/wither']=(('claro',.93),13,None)
SEM_ATRAVESSAR=re.compile(r'entity/(\w*boat|chest|\w*sign|.*armor|spear|saddle|minecart)')
