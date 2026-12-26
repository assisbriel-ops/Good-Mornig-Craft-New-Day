"""Partículas do telefone iguais às aprovadas no Java.
uso: python3 montar.py PACOTE ORIGINAIS REPO
PACOTE = pacote do Bedrock aberto; ORIGINAIS = bedrock-samples/resource_pack; REPO = repositório da GM (arte do Java).
Roda por último, por cima de qualquer versão, e pode repetir. Não mexe em ui/ nem no manifest.
1. particles.png: poção, crítico, golpe mágico, conduíte e pingo trocados na folha do jogo (vale mesmo se o jogo ignorar o passo 2).
2. particles/*.json: cópia do original em que só o desenho muda, lido de textures/particle/gm_particulas.png.
   Serve para as partículas que no Bedrock dividem a mesma casa da folha e no Java da GM têm desenho próprio.
3. flame_atlas.png: fogo em volta de quem queima, com o fogo da fogueira da GM."""
import json,os,re,sys
import numpy as np
from PIL import Image
PAC,ORI,REPO=sys.argv[1:4]
J=REPO+'/assets/minecraft/textures/particle/'
def P(n):return np.array(Image.open(J+n+'.png').convert('RGBA'))
def amp(a,n):return np.kron(a,np.ones((n//a.shape[0],n//a.shape[1],1),np.uint8))
def limpa(a):a=a.copy();a[a[...,3]==0]=0;return a
def seq(n,*q):return [f'{n}_{i}' for i in q]

# 1. folha do jogo
C=32;f=PAC+'/textures/particle/particles.png';o=np.array(Image.open(f).convert('RGBA'));m=PAC+'/textures/particle/particles_mers.tga'
mers=np.array(Image.open(m).convert('RGBA')) if os.path.exists(m) else None
def poe(cx,cy,n):
    o[cy*C:cy*C+C,cx*C:cx*C+C]=amp(P(n),C)
    if mers is not None and mers.shape[0]==512:mers[cy*C:cy*C+C,cx*C:cx*C+C]=(0,0,222,20)
POCAO=seq('gm_pocao',0,1,2,3,3,5,6,7)            # ordem do effect.json do Java
for i,n in enumerate(POCAO):poe(7-i,8,n)           # o jogo anda da direita para a esquerda
poe(8,8,'gm_pocao_0')                              # e quase todos começam na casa 8, vazia no original
poe(1,4,'gm_critico_0');poe(2,4,'gm_magico_0')
for i in range(12):poe(i,13,f'gm_conduite_{i%3}')
poe(0,7,'gm_pingo_agua_pendurado');poe(1,7,'gm_pingo_agua_caindo')
Image.fromarray(limpa(o)).save(f)
if mers is not None:Image.fromarray(mers).save(m)

# 2. folha própria, casas de 16
L=[seq('gm_puf',*range(8)),seq('gm_redstone',*range(12)),seq('gm_po_caindo',*range(8)),seq('gm_vaso',*range(12)),seq('gm_portal',*range(8)),
 ['generic_5','generic_6','generic_7']+seq('gm_sopro',0,1,2,3),['gm_critico_0','gm_critico_1','gm_magico_0','gm_magico_1'],
 ['gm_flor']+seq('gm_cruz',0,1,2)+['gm_cera_x','gm_cuspe_3','gm_mel_1','gm_cuspe_2'],seq('gm_brilho_x',0,1,2),seq('gm_chuva',0,1,2,3)+seq('gm_pesca',0,1,2,3),
 ['gm_pingo_agua_pendurado','gm_pingo_agua_caindo','gm_pingo_lava_pendurado','gm_pingo_lava_caindo','gm_pingo_mel_pendurado','gm_pingo_mel_caindo','gm_gosma_pendurada_2','gm_gosma_caindo'],
 seq('gm_totem',*range(8)),seq('gm_ink',*range(7,-1,-1)),seq('generic',*range(8))+seq('gm_neve',0,1,2,3),
 seq('gm_cuspe',5,5,4,4,3,3,2,1),['gm_pontinho','gm_cruz_0','gm_cuspe_3','gm_pontinho','gm_polen_x']]
g=np.zeros((256,256,4),np.uint8)
for y,l in enumerate(L):
    for x,n in enumerate(l):g[y*16:y*16+16,x*16:x*16+16]=amp(P(n),16)
Image.fromarray(limpa(g)).save(PAC+'/textures/particle/gm_particulas.png')
def anima(y,n):return {'uv':[0,0],'uv_size':[1,1],'flipbook':{'base_UV':[0,y*16],'size_UV':[16,16],'step_UV':[16,0],'frames_per_second':n,'max_frame':n,'stretch_to_lifetime':True}}
def fixo(x,y):return {'uv':[x if isinstance(x,str) else x*16,y*16],'uv_size':[16,16]}
def sorteia(y,x0,n):return fixo(f'{x0*16} + Math.min(Math.floor(variable.particle_random_4 * {n}), {n-1}) * 16',y)
def pingo(x,preso):return fixo(f'variable.particle_age < {preso} ? {x*16} : {x*16+16}',10)
FLOR=fixo('variable.particle_random_4 < 0.667 ? 0 : 16 + Math.min(Math.floor((variable.particle_random_4 - 0.667) * 9), 2) * 16',7)
LONGO='(variable.particle_random_1 * 4 + 1)'
T={}
def para(uv,nomes):
    for n in nomes.split():T[n]=uv
para(anima(0,8),'explosion_cauldron explosion_death explosion_egg_destroy explosion_eyeofender_death explosion_labtable_fire explosion_level explosion_manual silverfish_grief knockback_roar mob_block_spawn')
para(anima(1,12),'redstone_ore_dust redstone_repeater_dust redstone_torch_dust redstone_wire_dust sculk_sensor_redstone_particle obsidian_glow_dust')
para(anima(2,8),'falling_dust falling_dust_concrete_powder falling_dust_dragon_egg falling_dust_gravel falling_dust_red_sand falling_dust_sand falling_dust_scaffolding falling_dust_top_snow')
para(anima(3,12),'dust_plume')
para(sorteia(4,0,8),'basic_portal portal_directional portal_reverse portal_east_west portal_north_south mob_portal end_chest')
para(anima(5,7),'dragon_breath_fire dragon_breath_lingering dragon_breath_trail')
para(sorteia(6,0,2),'basic_crit critical_hit evocation_fang');para(sorteia(6,2,2),'magic_critical_hit')
para(FLOR,'villager_happy crop_growth crop_growth_area');para(sorteia(7,1,3),'glow wax');para(sorteia(8,0,3),'electric_spark')
para(sorteia(9,0,4),'rain_splash');para(sorteia(9,4,4),'water_wake')
para(pingo(0,2.0),'water_drip dripstone_water_drip');para(pingo(2,2.0),'lava_drip dripstone_lava_drip');para(pingo(4,LONGO),'honey_drip');para(pingo(6,LONGO),'obsidian_tear')
para(sorteia(15,2,3),'nectar_drip spore_blossom_ambient_block_actor spore_blossom_shower')
para(anima(11,8),'totem totem_manual');para(anima(12,8),'ink');para(anima(13,12),'snowflake');para(anima(14,8),'llama_spit')
para(sorteia(15,0,2),'mycelium_dust phantom_trail lab_table_heatblock_dust')
os.makedirs(PAC+'/particles',exist_ok=True)
for n,uv in T.items():
    e=json.loads(re.sub(r'^\s*//.*$','',open(f'{ORI}/particles/{n}.json',encoding='utf-8').read(),flags=re.M));p=e['particle_effect']
    r=p['description']['basic_render_parameters'];assert r['texture']=='textures/particle/particles',n
    r['texture']='textures/particle/gm_particulas'
    p['components']['minecraft:particle_appearance_billboard']['uv']={'texture_width':256,'texture_height':256,**uv}
    json.dump(e,open(f'{PAC}/particles/{n}.json','w'),indent=1)

# 3. fogo de quem queima: a fogueira da GM, de pé redondo, que nasce, solta fagulhas e some (opção 1, aprovada em 26/12)
CF=np.array(Image.open(REPO+"/assets/minecraft/textures/block/campfire_fire.png").convert("RGBA"))
COR=[(0xFB,0x79,0x05),(0xFE,0xA0,0x10)]
def viz(m):p=np.pad(m,1);return p[:-2,1:-1]&p[2:,1:-1]&p[1:-1,:-2]&p[1:-1,2:]
def fogueira():
    q=[]
    for i in range(32):
        a=CF[(i%12)*16:(i%12)*16+16].copy();m=a[...,3]>0;xs=np.nonzero(m[15])[0];l,r=xs.min(),xs.max()
        for y,c in((15,3),(14,2),(13,1)):m[y,:l+c]=False;m[y,r-c+1:]=False      # pé redondo, solto do chão
        for _ in range(max(0,4-i,(i-23+1)//2)):m&=viz(m)                      # nasce e some encolhendo
        a[~m]=0
        if i>23:
            for k,(x,s) in enumerate(((5,0),(9,2),(11,1))):
                y=13-(i-23)-s
                if (i+k)%8<6 and 0<=y<16 and not m[y,x]:a[y,x]=(*COR[k%2],255)   # fagulhas que se soltam
        q.append(a)
    return q
Image.fromarray(limpa(np.concatenate(fogueira(),0))).save(PAC+'/textures/flame_atlas.png')
# brilho do Vibrant Visuals: a chama inteira acesa, seguindo o desenho novo
m=PAC+'/textures/flame_atlas_mers.tga'
if os.path.exists(m):
    a=np.array(Image.open(m));v=np.median(a[a[...,1]>0],0).astype(np.uint8) if (a[...,1]>0).any() else None
    if v is not None:a[:]=v;Image.fromarray(a).save(m)
print('ok',len(T),'partículas com desenho próprio')
