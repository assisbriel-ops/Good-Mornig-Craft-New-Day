"""Extras para quem usa OptiFine ou Polytone. Sem mod, o jogo ignora estas pastas.
Uso, na raiz do repo: python3 tools/extras_mods/gerar.py [agua] [destino]
agua = gm (turquesa da GM original), meio ou gelo. destino = pasta 'assets/minecraft' (padrao: a do pacote).
Formatos: docs/extras-mods.md. Dados dos biomas: dados-biomas-1.21.1.json (temperatura, umidade e agua do jogo)."""
import json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(AQUI))
from gm_tools import *

BIOMAS = json.load(open(os.path.join(AQUI, 'dados-biomas-1.21.1.json')))
# coluna de cada bioma na grade do OptiFine (ordem de registro da 1.21.1)
ORDEM = ('the_void plains sunflower_plains snowy_plains ice_spikes desert swamp mangrove_swamp forest flower_forest '
         'birch_forest dark_forest old_growth_birch_forest old_growth_pine_taiga old_growth_spruce_taiga taiga snowy_taiga '
         'savanna savanna_plateau windswept_hills windswept_gravelly_hills windswept_forest windswept_savanna jungle '
         'sparse_jungle bamboo_jungle badlands eroded_badlands wooded_badlands meadow cherry_grove grove snowy_slopes '
         'frozen_peaks jagged_peaks stony_peaks river frozen_river beach snowy_beach stony_shore warm_ocean lukewarm_ocean '
         'deep_lukewarm_ocean ocean deep_ocean cold_ocean deep_cold_ocean frozen_ocean deep_frozen_ocean mushroom_fields '
         'dripstone_caves lush_caves deep_dark nether_wastes warped_forest crimson_forest soul_sand_valley basalt_deltas '
         'the_end end_highlands end_midlands small_end_islands end_barrens').split()
assert sorted(ORDEM) == sorted(BIOMAS)
CORES = 'orange magenta light_blue yellow lime pink gray light_gray cyan purple blue brown green red black'.split()

def cor(h): return de_hex(['#' + h])[0]
def media(p):
    a = abrir(p); return a[opaco(a) | (a[..., 3] > 0)][:, :3].mean(0)
def tinta(alvo, base):
    """Cor que o jogo tem de multiplicar em 'base' para dar 'alvo'. Se passar de 255, baixa tudo junto (mantem a matiz)."""
    t = np.asarray(alvo) / np.asarray(base) * 255; return t * min(1, 255 / t.max())
def h6(c): return hexs([np.clip(c, 0, 255)])[0]

MUSGO = media(caminho('block/moss_block'))
def agua_base(qual):
    cinza = media(caminho('block/water_still'))
    gm = tinta(media(os.path.join(REPO, 'gm-original/4.95/assets/minecraft/textures/blocks/water_still.png')), cinza)
    if qual == 'gm': return gm
    if qual == 'gelo': return tinta(media(caminho('block/blue_ice')), cinza)
    return rgb((oklab(gm) + oklab(cor('3F76E4'))) / 2)

def agua(qual):
    """Agua de cada bioma: a base, mais parte do desvio que o proprio jogo da ao bioma
    (60% da claridade, 30% da cor).
    Pantano e mangue: a base misturada com o musgo GM (65% e 45%)."""
    b, jogo, musgo = oklab(agua_base(qual)), oklab(cor('3F76E4')), oklab(MUSGO)
    out = {n: rgb(b + (oklab(cor(d['agua'])) - jogo) * [.6, .3, .3]) for n, d in BIOMAS.items()}
    for n, k in (('swamp', .65), ('mangrove_swamp', .45)): out[n] = rgb(b * (1 - k) + musgo * k)
    return out

def do_mapa(mapa, n):
    cm = abrir(caminho(f'colormap/{mapa}'), quadro=False); d = BIOMAS[n]
    t = min(max(d['temperatura'], 0), 1); u = min(max(d['umidade'], 0), 1) * t
    return cm[int((1 - u) * 255), int((1 - t) * 255), :3]

def grama(n):
    if 'swamp' in n: return MUSGO
    c = do_mapa('grass', n)
    # a floresta escura o proprio jogo escurece: mesma conta
    return np.floor((c + cor('28340A')) / 2) if n == 'dark_forest' else c
def folha(n):
    if n == 'swamp': return MUSGO
    if n == 'mangrove_swamp': return cor('8DB127')          # a folha do mangue ja foi pintada contando com esta cor
    return do_mapa('foliage', n)
TRAVADOS = ['cherry_grove', 'swamp', 'mangrove_swamp', 'badlands', 'eroded_badlands', 'wooded_badlands']

def vitoria(): return tinta(media(os.path.join(REPO, 'gm-original/4.95/assets/minecraft/textures/blocks/waterlily.png')), media(caminho('block/lily_pad')))
def ovelha(c): return tinta(media(caminho(f'block/{c}_wool')), media(caminho('entity/sheep/sheep_fur')))
def toquinha(c):
    a = abrir(caminho('entity/wolf/wolf_collar')); claro = np.percentile(a[opaco(a)][:, 0], 90)
    return tinta(media(caminho(f'block/{c}_wool')), [claro] * 3)
def portal(): t = cor('9063B5'); return t * 255 / t.max()   # roxo claro do portal do Nether GM
def micelio(): return media(caminho('block/mycelium_top'))
def abertura():   # fundo da tela da Mojang: o vermelho original, so com a matiz do corante vermelho GM (L e C mantidos)
    o, c = cor('EF323D'), abrir(caminho('item/red_dye')); L, C, H = lch(c)
    L0, C0, _ = lch(np.array([[[*o, 255]]], float)); q = opaco(c) & (C > .15); h = np.radians(np.median(H[q]))
    return rgb(np.stack([L0, C0 * np.cos(h), C0 * np.sin(h)], -1))[0, 0]
CAULE = cor('E0C71C')                                        # a cor do caule maduro, em todas as idades

def grade(cores):
    im = np.zeros((256, 256, 4)); im[..., 3] = 255; im[..., :3] = cores['plains']
    for i, n in enumerate(ORDEM): im[:, i, :3] = cores[n]
    return im

def gerar(qual, mc):
    of, pt = os.path.join(mc, 'optifine'), os.path.join(mc, 'polytone')
    def txt(p, linhas):
        os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w', encoding='utf-8').write('\n'.join(linhas) + '\n')
    A = agua(qual); FUNDO = {n: c * .22 for n, c in A.items()}
    G = {n: grama(n) for n in BIOMAS}; F = {n: folha(n) for n in BIOMAS}
    s = lambda c: h6(c)[1:].lower()

    # --- OptiFine --- (polytone_ignore: o Polytone usa os arquivos dele, mais abaixo)
    cm = os.path.join(of, 'colormap')
    for nome, c in (('water', A), ('underwater', FUNDO)):
        salvar(grade(c), f'{cm}/{nome}.png'); txt(f'{cm}/{nome}.properties', ['format=grid', 'polytone_ignore=true'])
    for nome, c, blocos in (('gm_grama', G, 'grass_block short_grass tall_grass fern large_fern potted_fern sugar_cane'),
                            ('gm_folha', F, 'oak_leaves jungle_leaves acacia_leaves dark_oak_leaves mangrove_leaves vine')):
        salvar(grade(c), f'{cm}/blocks/{nome}.png')
        txt(f'{cm}/blocks/{nome}.properties', ['format=grid', f'blocks={blocos}', f'source=~/colormap/blocks/{nome}.png', 'force_tint=false', 'polytone_ignore=true'])
    for nome in ('pumpkinstem', 'melonstem'): salvar(np.tile([*CAULE, 255], (1, 8, 1)), f'{cm}/{nome}.png')
    salvar(np.tile([*micelio(), 255], (4, 4, 1)), f'{cm}/myceliumparticle.png')
    txt(f'{of}/color.properties', ['# Good Morning Craft: New Day. Gerado por tools/extras_mods/gerar.py',
        'particle.water=ffffff', f'particle.portal={s(portal())}', f'lilypad={s(vitoria())}', f'screen.loading={s(abertura())}',
        *[f'sheep.{c}={s(ovelha(c))}' for c in CORES], *[f'collar.{c}={s(toquinha(c))}' for c in CORES]])

    # --- Polytone ---
    for n in BIOMAS:
        d = {'water_color': h6(A[n]), 'water_fog_color': h6(FUNDO[n])}
        if n in TRAVADOS:
            d.update(grass_color=h6(G[n]), foliage_color=h6(F[n]))
            if 'swamp' in n: d['grass_color_modifier'] = 'none'
        txt(f'{pt}/biome_modifiers/{n}.json', [json.dumps(d, indent=2)])
    txt(f'{pt}/block_modifiers/lily_pad.json', [json.dumps({'colormap': h6(vitoria())}, indent=2)])
    gotas = 'dripping_water falling_water dripping_dripstone_water falling_dripstone_water'.split()
    txt(f'{pt}/color.properties', [*[f'particle.{g}={s(A["plains"])}' for g in gotas],
        f'particle.reverse_portal={s(portal())}', f'particle.mycelium={s(micelio())}'])

if __name__ == '__main__':
    q = sys.argv[1] if len(sys.argv) > 1 else 'gm'
    gerar(q, sys.argv[2] if len(sys.argv) > 2 else os.path.join(REPO, 'assets', 'minecraft'))
    print({q2: h6(agua_base(q2)) for q2 in ('gm', 'meio', 'gelo')}, 'musgo', h6(MUSGO), 'vitoria', h6(vitoria()))
    print({n: h6(c) for n, c in agua(q).items() if BIOMAS[n]['agua'] != '3F76E4'}); print({c: (h6(ovelha(c)), h6(toquinha(c))) for c in CORES})
