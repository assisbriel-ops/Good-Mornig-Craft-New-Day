"""Gera as texturas de blocos da GM com os nomes do Bedrock.
uso: python3 montar.py <repo da GM> <bedrock-samples> [saida]
nomes.json = par Bedrock -> Java dos blocos de textura igual; o resto (cortes, tintas, arte nova) esta aqui."""
import sys,os,glob,json,re
import numpy as np
from PIL import Image
AQUI=os.path.dirname(os.path.abspath(__file__))
G,V=[os.path.abspath(p)+'/' for p in sys.argv[1:3]]
O=(os.path.abspath(sys.argv[3]) if len(sys.argv)>3 else AQUI)+'/'
sys.path.insert(0,G+'tools');sys.path.insert(0,AQUI)
from gm_tools import oklab,rgb,rampa,repintar
RP=V+'resource_pack/';VB=RP+'textures/blocks/';OB=O+'para-a-base/textures/blocks/'
VER='1.21.2 1.21.4 1.21.5 1.21.6 1.21.7 1.21.9 1.21.11 26.1 26.2 26.3 26.4'.split()
RAIZ=[G+'assets/minecraft/textures/']+[G+f'proximas/{v}/assets/minecraft/textures/' for v in VER]
def achar(n):
    p=None
    for r in RAIZ:
        if os.path.exists(r+n+'.png'):p=r+n+'.png'      # a versao mais nova vence
    return p
def abre(p):return np.array(Image.open(p).convert('RGBA'))
def tex(n):
    p=achar(n)
    if not p:raise SystemExit('sem textura GM: '+n)
    return abre(p)
def b(n):return tex('block/'+n)
def q(n,i=0):                                            # quadro i de uma tira
    a=b(n);w=a.shape[1];return a[i*w:(i+1)*w].copy()
def van(n):
    for e in('.png','.tga'):
        if os.path.exists(VB+n+e):return abre(VB+n+e)
def ljson(p):
    t=open(p,encoding='utf-8-sig').read()
    t=re.sub(r'("(?:\\.|[^"\\])*")|//[^\n]*|/\*.*?\*/',lambda m:m.group(1) or '',t,flags=re.S)
    return json.loads(re.sub(r',(\s*[}\]])',r'\1',t))
EXT={}
for p in glob.glob(VB+'**/*',recursive=True):
    if p.endswith(('.png','.tga')) and not re.search(r'_mers?\.|(lava|water)_\w+_normal\.',p):EXT.setdefault(os.path.relpath(p,VB)[:-4],[]).append(p[-4:])
NOMES=json.load(open(AQUI+'/nomes.json'));SAI={}
def vazio(h=16,w=16):return np.zeros((h,w,4),np.uint8)
def tinta(a,c):o=a.copy();o[...,:3]=np.rint(a[...,:3]*np.array(c,float)/255.);return o
def mapa_cor(m,t=.8,r=.4):
    a=np.array(Image.open(achar('colormap/'+m)).convert('RGB'));return a[int((1-r*t)*255),int((1-t)*255)]
def fechar(a):
    """Folha opaca (graficos simples): fundo na cor mais escura da propria folha, 12% mais escura."""
    o=a.copy();m=a[...,3]>127;l=a[...,:3].sum(-1).astype(int);l[~m]=9999
    o[~m,:3]=(a[np.unravel_index(l.argmin(),l.shape)][:3]*.88).astype(np.uint8);o[...,3]=255;return o
def sangrar(a):
    """Cor nos pixels transparentes (nao aparece; evita borda escura de longe)."""
    m=a[...,3]>0
    if m.all() or not m.any():return a
    o=a.copy();o[~m,:3]=a[m][:,:3].mean(0).astype(np.uint8);return o
def cola(base,a,x,y):
    h,w=a.shape[:2];r=base[y:y+h,x:x+w];m=a[...,3:4]/255.
    r[...,:3]=np.rint(a[...,:3]*m+r[...,:3]*(1-m));r[...,3]=np.maximum(r[...,3],a[...,3]);return base
def rmp(n,k=7):return rampa(q(n).astype(float),k)
def pinta(a,r,ganho=1.,L=None):return np.clip(np.rint(repintar(a.astype(float),r,ganho,L)),0,255).astype(np.uint8)
def cor(r,i):return np.array([*np.rint(r[i][:3]),255],np.uint8)

# ---------- 1. pares diretos ----------
for k,n in NOMES.items():SAI[k]=b(n)
for k,n in {'bamboo_leaf':'bamboo_large_leaves','bamboo_small_leaf':'bamboo_small_leaves','beehive_top':'beehive_end','big_dripleaf_side1':'big_dripleaf_side',
 'cocoa_stage_2':'cocoa_stage2','coral_purple':'bubble_coral_block','coral_red':'fire_coral_block','eyeblossom_eyes_blooming':'open_eyeblossom_emissive',
 'firefly_bush_firefly':'firefly_bush_emissive','glazed_terracotta_purple':'purple_glazed_terracotta','icicle_frustrum':'icicle_frustum','jukebox_bottom':'jukebox_side',
 'lightning_rod_powered':'lightning_rod_on','redstone_torch_on':'redstone_torch','stripped_poplar_side_log':'stripped_poplar_log','structure_block_export':'structure_block_save',
 'trial_spawner_top':'trial_spawner_top_active','trial_spawner_top_open':'trial_spawner_top_ejecting_reward','weeping_vines_base':'weeping_vines_plant','weeping_vines_bottom':'weeping_vines',
 'wheat_stage_0':'wheat_stage0','tallgrass':'short_grass','grass_side_snowed':'grass_block_snow','kelp_a':'kelp_plant','kelp_b':'kelp_plant','kelp_c':'kelp_plant','kelp_d':'kelp_plant',
 'kelp_top':'kelp','kelp_top_bulb':'kelp','seagrass_doubletall_bottom_b':'tall_seagrass_bottom','seagrass_doubletall_top_b':'tall_seagrass_top','pumpkin_stem_disconnected':'pumpkin_stem',
 'noteblock':'note_block'}.items():SAI[k]=b(n)
for p in glob.glob(VB+'*_pottery_pattern.png'):
    n=os.path.basename(p)[:-4];SAI[n]=tex('entity/decorated_pot/'+n)
for n in('decorated_pot_base','decorated_pot_side'):SAI[n]=tex('entity/decorated_pot/'+n)
SAI['barrier']=tex('item/barrier');SAI['structure_void']=tex('item/structure_void')
for k,n in dict(conduit_wind_horizontal='wind',conduit_wind_vertical='wind_vertical',conduit_cage='cage').items():SAI[k]=tex('entity/conduit/'+n)
SAI['conduit_cage']=SAI['conduit_cage'][:16,:32]
SAI['conduit_base']=tex('entity/conduit/base')[:12,:24]
SAI['conduit_closed']=tex('entity/conduit/closed_eye')[:8,:8];SAI['conduit_open']=tex('entity/conduit/open_eye')[:8,:8]

# ---------- 2. cortes e montagens ----------
for i in range(4):                                       # ghast seco: 10x10 no canto
    for k,n in dict(front='north',back='south',left='west',right='east',top='top',bottom='bottom').items():
        a=vazio();a[:10,:10]=b(f'dried_ghast_hydration_{i}_{n}')[:10,:10];SAI[f'dried_ghast_state_{i+1}_{k}']=a
for k,n in {'':'chain','copper_':'copper_chain','exposed_copper_':'exposed_copper_chain','weathered_copper_':'weathered_copper_chain','oxidized_copper_':'oxidized_copper_chain'}.items():
    c=b(n);nome=k+'chain'
    for j in(0,1):
        a=vazio();a[:,:3]=c[:,3*j:3*j+3];SAI[f'{nome}{j+1}']=a
SAI['dried_kelp_side_b']=b('dried_kelp_side')[:,::-1]
for k in EXT:                                            # topo do painel de vidro: no Bedrock ocupa a largura toda
    if k.startswith('glass_pane_top'):
        c=k[15:].replace('silver','light_gray');s=b((c+'_stained_' if c else '')+'glass_pane_top')
        a=s.copy();a[:,:8]=s[:,7:8];a[:,8:]=s[:,8:9];SAI[k]=a
l0,l1=b('redstone_dust_line0'),b('redstone_dust_line1')
SAI['redstone_dust_line']=np.rot90(l0).copy()
SAI['redstone_dust_cross']=cola(cola(l0.copy(),np.rot90(l1).copy(),0,0),b('redstone_dust_dot'),0,0)
t=b('tripwire');f=t[:2];a=vazio()
for i in range(4):a[2*i:2*i+2]=f
SAI['trip_wire']=a
gl=b('grass_block_side');ov=b('grass_block_side_overlay');a=gl.copy();m=ov[...,3]>127
a[...,3]=0;a[m]=ov[m];a[m,3]=255;SAI['grass_side']=a     # opaco = parte que o jogo tinge
GR,FO=mapa_cor('grass'),mapa_cor('foliage')
SAI['grass_side_carried']=cola(gl.copy(),tinta(ov,GR),0,0);SAI['grass_side_carried'][...,3]=255
SAI['grass_carried']=tinta(b('grass_block_top'),GR)
for k,n in dict(tallgrass_carried='short_grass',fern_carried='fern',double_plant_fern_carried='large_fern_top',double_plant_grass_carried='tall_grass_top').items():SAI[k]=tinta(b(n),GR)
SAI['vine_carried']=tinta(b('vine'),FO);SAI['carried_waterlily']=tinta(b('lily_pad'),(0x20,0x80,0x30))
BET,PIN,MAN=(0x80,0xA7,0x55),(0x61,0x99,0x61),(0x92,0xC6,0x48)
for k,(n,c) in dict(leaves_oak=('oak',FO),leaves_big_oak=('dark_oak',FO),leaves_jungle=('jungle',FO),leaves_acacia=('acacia',FO),leaves_birch=('birch',BET),leaves_spruce=('spruce',PIN),mangrove_leaves=('mangrove',MAN)).items():
    SAI[k+'_carried']=tinta(b(n+'_leaves'),c);SAI[k+'_opaque']=fechar(b(n+'_leaves'))
SAI['azalea_leaves_opaque']=fechar(b('azalea_leaves'));SAI['azalea_leaves_flowers_opaque']=fechar(b('flowering_azalea_leaves'));SAI['cherry_leaves_opaque']=fechar(b('cherry_leaves'))
for c in('red','orange','yellow'):SAI[c+'_poplar_leaves_opaque']=fechar(b(c+'_poplar_leaves'))
SAI['seagrass_carried']=q('seagrass')
for p in('command_block','chain_command_block','repeating_command_block'):
    for s in('front','back','side','conditional'):SAI[f'{p}_{s}_mipmap']=q(f'{p}_{s}')
SAI['command_block']=q('command_block_front')
SAI['fire_0_placeholder']=q('fire_0');SAI['fire_1_placeholder']=q('fire_1');SAI['lava_placeholder']=q('lava_still');SAI['portal_placeholder']=q('nether_portal')
# agua: cinza tingido pelo bioma; a claridade media fica a mesma do Bedrock
def agua(n,alvo,alfa,cor=None):
    a=b(n).astype(float);a[...,:3]*=alvo/a[...,:3].mean()
    if cor:a[...,:3]=a[...,:3]*np.array(cor)/alvo*.95
    a[...,3]=alfa;return np.clip(np.rint(a),0,255).astype(np.uint8)
AZ=(68,150,235)
SAI['water_still_grey']=agua('water_still',172,240);SAI['water_flow_grey']=agua('water_flow',172,255);SAI['cauldron_water']=agua('water_still',205,176)
SAI['water_still']=agua('water_still',172,255,AZ);SAI['water_flow']=agua('water_flow',172,255,AZ)
SAI['water_placeholder']=SAI['water_still'][:16];SAI['cauldron_water_placeholder']=SAI['cauldron_water'][:16]
# bau: frente, lado e topo tirados do bau GM (a face do Java e guardada de cabeca para baixo)
def bau(p,pre,topo='top'):
    e=tex('entity/chest/'+p);v=lambda x0,y0,x1,y1:e[y0:y1,x0:x1][::-1]
    def face(x):
        a=np.concatenate([v(x,14,x+14,19)[:5],v(x,33,x+14,43)[1:]]);return a
    def cheio(a):return np.pad(a,((1,1),(1,1),(0,0)),'edge')
    fr=face(42);fe=e[1:5,1:3][::-1];fr=fr.copy();fr[3:7,6:8]=fe
    SAI[pre+'front']=cheio(fr);SAI[pre+'side']=cheio(face(0));SAI[pre+topo]=cheio(e[0:14,28:42])
    for k in('front','side',topo):SAI[pre+k][...,3]=255
bau('normal','chest_');bau('ender','ender_chest_')
bau('trapped','_t_');SAI['trapped_chest_front']=SAI.pop('_t_front');SAI.pop('_t_side');SAI.pop('_t_top')
for s,p in {'copper':'copper_chest_inventory_','copper_exposed':'exposed_copper_chest_inventory_','copper_weathered':'weathered_copper_chest_inventory_','copper_oxidized':'oxidized_copper_chest_inventory_'}.items():bau(s,p)
# cama vermelha (rosto de cima, lados com os pes)
c=tex('entity/bed/red');tab=q('oak_planks')
SAI['bed_head_top']=c[6:22,6:22];SAI['bed_feet_top']=c[28:44,6:22]
def cama(lado,pes):
    a=vazio();a[7:13]=lado
    for x in pes:a[13:16,x:x+3]=tab[1:4,x:x+3]
    a[a[...,3]>0,3]=255;return a
la=lambda y:np.rot90(c[y:y+16,0:6],-1)
SAI['bed_head_side']=cama(la(6)[::-1],[13]);SAI['bed_feet_side']=cama(la(28)[::-1],[0])
SAI['bed_head_end']=cama(c[0:6,6:22][::-1],[0,13]);SAI['bed_feet_end']=cama(c[22:28,22:38][::-1],[0,13])
# portal do End / passagem: o cubo do inventario com o ceu estrelado da GM
ep=tex('entity/end_portal')
for k in('end_portal','end_gateway'):
    v=van(k);h,w=v.shape[:2];L=ep[...,:3].sum(-1)     # um pedaco do ceu com 15% de estrelas
    y,x=min(((y,x) for y in range(0,236,4) for x in range(0,236,4)),key=lambda c:abs((L[c[0]:c[0]+h,c[1]:c[1]+w]>380).mean()-.15))
    a=ep[y:y+h,x:x+w].copy();a[...,3]=v[...,3];SAI[k]=a
# sino
s=tex('entity/bell/bell_body');a=vazio();a[0:7,1:7]=s[6:13,6:12];a[7:9,0:8]=s[21:23,8:16];SAI['bell_side']=a
a=vazio();a[0:8,0:8]=s[13:21,8:16];a[1:7,1:7]=s[0:6,6:12];SAI['bell_top']=a
a=vazio();a[0:8,0:8]=b('bell_bottom')[::2,::2];SAI['bell_bottom']=a

# ---------- 3. arte nova ----------
from arte_nova import criar
SAI.update(criar(globals()))

# ---------- 4. animacoes: a tira segue o numero de quadros que o jogo pede ----------
def linha(n):
    """GM: lista de quadros por tique e se mistura."""
    p=achar('block/'+n);a=abre(p);w=a.shape[1];k=a.shape[0]//w
    if not os.path.exists(p+'.mcmeta'):return a,[0],True
    an=json.load(open(p+'.mcmeta')).get('animation')
    if an is None:return a,[0],True
    ft=an.get('frametime',1);seq=[]
    for f in an.get('frames',range(k)):
        i,t=(f['index'],f.get('time',ft)) if isinstance(f,dict) else (f,ft);seq+=[i]*t
    return a,seq,bool(an.get('interpolate'))
FL=ljson(RP+'textures/flipbook_textures.json');FN=[];feito={}
EXTRA={'water_still_grey':'water_still','water_flow_grey':'water_flow','cauldron_water':'water_still','firefly_bush_firefly':'firefly_bush_emissive','kelp_a':'kelp_plant','kelp_b':'kelp_plant','kelp_c':'kelp_plant','kelp_d':'kelp_plant','kelp_top':'kelp','kelp_top_bulb':'kelp','seagrass_doubletall_bottom_b':'tall_seagrass_bottom','seagrass_doubletall_top_b':'tall_seagrass_top'}
for f in FL:
    k=f['flipbook_texture'][len('textures/blocks/'):]
    if k.startswith('bubble_column'):continue            # tira propria, mesmo ritmo do jogo
    n=EXTRA.get(k) or NOMES.get(k)
    if not n:raise SystemExit('animacao sem origem: '+k)
    a,seq,mist=linha(n);a=SAI[k];w=a.shape[1];v=van(k);nv=v.shape[0]//v.shape[1]
    fr=f.get('frames');N=(max(fr)+1) if isinstance(fr,list) else nv
    if len(set(seq))==1:idx=[seq[0]]*N;tk=f.get('ticks_per_frame',1)
    else:
        D=len(seq);ts=[len(list(1 for _ in g)) for _,g in __import__('itertools').groupby(seq)]
        if not isinstance(fr,list) and len(set(ts))==1:N=len(ts)      # sem lista: vale a tira inteira da GM
        idx=[seq[int((i+.5)*D/N)] for i in range(N)];tk=max(1,round(D/N))
        e=dict(f);e['ticks_per_frame']=tk
        if not mist:e['blend_frames']=False
        if e!=f:FN.append(e)
    if k not in feito:feito[k]=np.concatenate([a[i*w:(i+1)*w] for i in idx])
SAI.update(feito)
for k in('water_still','water_flow'):SAI[k]=SAI[k][:van(k).shape[0]]
ch=[c for c,v in ljson(RP+'textures/terrain_texture.json')['texture_data'].items() if v['textures']=='textures/blocks/furnace_front_on']
for c in ch:FN.append({'flipbook_texture':'textures/blocks/furnace_front_on','atlas_tile':c,'ticks_per_frame':4,'blend_frames':False})   # fornalha acesa: no original e parada

# ---------- 5. variacoes, cobre encerado e faces proprias ----------
T=ljson(RP+'textures/terrain_texture.json')['texture_data'];BL=ljson(RP+'blocks.json');TN={};BN={}
VARS={}
MB=G+'assets/minecraft/models/block/'
for p in sorted(glob.glob(G+'assets/minecraft/blockstates/*.json')):
    n=os.path.basename(p)[:-5];s=json.load(open(p)).get('variants',{})
    v=s.get('')
    if n.startswith('waxed') or not isinstance(v,list) or len(v)<2:continue
    l=[]
    for e in v:
        m=e['model'].split('/')[-1];tx=None
        if os.path.exists(MB+m+'.json'):
            t=json.load(open(MB+m+'.json')).get('textures',{});tx=(t.get('side') or t.get('all') or '').split('/')[-1]
        l.append((tx or m,e.get('weight',1)))
    base={'snow_block':'snow'}.get(l[0][0],l[0][0]);VARS[base]=[(base,l[0][1])]+l[1:]
JB={}                                                    # nome java -> caminho bedrock principal
for k,n in NOMES.items():
    if n in VARS:JB.setdefault(n,[]).append(k)
VP={}
for n,l in VARS.items():
    for k in JB[n]:
        VP['textures/blocks/'+k]=[{'path':'textures/blocks/'+k,'weight':l[0][1]}]+[{'path':'textures/blocks/gm/'+x,'weight':w} for x,w in l[1:]]
    for x,_ in l[1:]:SAI['gm/'+x]=b(x)
def troca(x,f):
    if isinstance(x,str):return f(x)
    if isinstance(x,list):return [troca(y,f) for y in x]
    if 'path' in x:y=f(x['path']);return {**x,**y} if isinstance(y,dict) and 'variations' not in y else (y if isinstance(y,dict) else {**x,'path':y})
    return x
SEM_VAR={'grass_bottom','grass_carried_bottom'}
for k,v in T.items():
    if k in SEM_VAR or re.search('slab|wall|particle|skull',k):continue   # no Java so o bloco cheio varia
    n=troca(v['textures'],lambda p:{'variations':VP[p]} if p in VP else p)
    if n!=v['textures']:TN[k]={**v,'textures':[n] if isinstance(n,dict) else n}
# giro sorteado: a GM trava onde o Java nao gira
GIRA={'lava','podzol','grass_path','dirt_with_roots','sculk'}
def bl(k):
    if k not in BN:BN[k]=json.loads(json.dumps(BL[k]))
    return BN[k]
for k,v in BL.items():
    if isinstance(v,dict) and v.get('isotropic') and k not in GIRA:
        i=v['isotropic'];bl(k)['isotropic']=False if i is True else {f:False for f in i}
def nova(chave,arq,java):SAI[arq]=b(java);TN[chave]={'textures':'textures/blocks/'+arq};return chave
INV={'textures/blocks/'+k:n for k,n in NOMES.items()}
for k,v in BL.items():
    if not k.startswith('waxed_') or not isinstance(v,dict) or 'textures' not in v:continue
    tx=v['textures'];ch={tx} if isinstance(tx,str) else set(tx.values());mp={}
    for c in ch:
        falta=[];ok=[]
        def enc(p):
            n=INV.get(p);w=n and 'waxed_'+n
            if not w or not achar('block/'+w):falta.append(p);return p
            ok.append(p)
            SAI['gm/'+w]=b(w);return 'textures/blocks/gm/'+w
        if c not in T:continue
        nt=troca(T[c]['textures'],enc)
        if ok:mp[c]='gm_waxed_'+c;TN[mp[c]]={'textures':nt}
    if mp:bl(k)['textures']=mp.get(tx,tx) if isinstance(tx,str) else {f:mp.get(c,c) for f,c in tx.items()}
def faces(k,**fs):
    """troca so as faces ditas; side = os 4 lados"""
    if k not in BL:print('fora do blocks.json:',k);return
    e=bl(k);tx=e['textures'];tx={'up':tx,'down':tx,'side':tx} if isinstance(tx,str) else dict(tx)
    for f,c in fs.items():
        if f in('north','south','east','west') and 'side' in tx:
            s=tx.pop('side');tx.update(north=s,south=s,east=s,west=s)
        tx[f]=c
    e['textures']=tx
def g(n):return nova('gm_'+n,'gm/'+n,n)
for m in 'coal copper diamond emerald gold iron lapis redstone'.split():
    t=g(f'deepslate_{m}_ore_top')
    for k in(f'deepslate_{m}_ore',f'lit_deepslate_{m}_ore'):
        if k in BL:faces(k,up=t,down=t)
for k in('chiseled_sandstone','chiseled_red_sandstone'):t=g(k+'_top');faces(k,up=t,down=t)
for k in('cut_sandstone','cut_red_sandstone'):faces(k,up=g(k+'_top'))
t=g('coal_block_top');faces('coal_block',up=t,down=t)
faces('dripstone_block',up=g('dripstone_block_top'),down=g('dripstone_block_bottom'))
faces('loom',south=g('loom_back'));faces('end_portal_frame',down=g('end_portal_frame_bottom'))
for k in('sponge','wet_sponge'):faces(k,up=g(k+'_top'),down=g(k+'_bottom'))
faces('fletching_table',south=g('fletching_table_side_alvo'),down='fletching_table_top');faces('cartography_table',down='loom_bottom')
for k in('polished_andesite','polished_diorite','polished_granite'):
    t=g(k+'_slab_top');faces(k+'_slab',up=t,down=t,side=g(k+'_slab_side'))
for k in('polished_blackstone','polished_deepslate','polished_tuff','polished_calcite','polished_cinnabar'):faces(k+'_slab',side=g(k+'_slab_side'))
faces('quartz_slab',side=g('quartz_slab_side'))

# ---------- 6. cores de grama e folhagem ----------
OC=O+'para-a-base/textures/colormap/';os.makedirs(OC,exist_ok=True)
for n in('grass','foliage'):Image.open(achar('colormap/'+n)).convert('RGB').save(OC+n+'.png')

# ---------- gravar ----------
falta=[k for k in EXT if k not in SAI];sobra=[k for k in SAI if k not in EXT and not k.startswith('gm/')]
if falta or sobra:print('FALTA',falta,'SOBRA',sobra)
for k,a in SAI.items():
    for e in EXT.get(k,['.png']):
        p=OB+k+e;os.makedirs(os.path.dirname(p),exist_ok=True);im=np.asarray(a).astype(np.uint8)
        if e=='.tga' and k not in('grass_side','grass_side_snowed'):im=sangrar(im)
        o=van(k)
        if e=='.png' and o is not None and o[...,3].min()==255:
            im=im.copy();im[im[...,3]>200,3]=255             # sobra de 1 a 8 no alfa
            if im[...,3].min()==0:im=sangrar(im)
        if e=='.tga' and k=='grass_side_snowed':im=im.copy();im[...,3]=0
        Image.fromarray(im,'RGBA').save(p)
J=O+'juntar/';os.makedirs(J+'textures',exist_ok=True)
def grava(p,d):json.dump(d,open(J+p,'w'),indent=1,ensure_ascii=False)
grava('textures/terrain_texture.json',{'resource_pack_name':'vanilla','texture_name':'atlas.terrain','padding':8,'num_mip_levels':4,'texture_data':TN})
grava('textures/flipbook_textures.json',FN);grava('blocks.json',{'format_version':BL.get('format_version','1.1.0'),**BN})
print(len(SAI),'texturas;',len(VARS),'blocos com variacao;',len(TN),'chaves;',len(BN),'blocos;',len(FN),'animacoes')
