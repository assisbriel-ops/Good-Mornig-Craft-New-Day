# Leva 1 de ferramentas e itens. Rodar na raiz do repo: python3 leva1.py <pasta_saida>
import sys, os
sys.path.insert(0, 'tools')
from gm_tools import *
from gm_tools import _f
OUT = sys.argv[1]; rng = np.random.default_rng(12)
_c = {}
def tinta(src, n):
    """Pixels reais da GM perto do degrau n (0..8) da rampa de src."""
    if (src, n) not in _c:
        a = abrir(caminho(src)); px = a[opaco(a)][:, :3]; px = px[oklab(px)[:, 0] >= .30]
        b = np.zeros((1, len(px), 4)); b[0, :, :3] = px; b[..., 3] = 255
        alvo = rampa(b, 9)[n][:3]
        d = np.linalg.norm(oklab(px) - oklab(np.array([alvo], float)), axis=1)
        _c[src, n] = px[d <= max(.014, d.min())]
    return _c[src, n]
def pinta(g, leg):
    a = np.zeros((16, 16, 4)); g = [l.ljust(16, '.')[:16] for l in g]; g += ['.' * 16] * (16 - len(g))
    for y in range(16):
        for x in range(16):
            if g[y][x] != '.':
                p = tinta(*leg[g[y][x]]); a[y, x, :3] = p[rng.integers(len(p))]; a[y, x, 3] = 255
    return a
def pts(f): return [''.join(f(x, y) or '.' for x in range(16)) for y in range(16)]
RED = 'block/red_wool'
P = {}

def f(x, y):                                   # 1 espada de faz de conta
    u, v = x + 15 - y, x - 15 + y
    if 8 <= u <= 10 and abs(v) <= 2: return 's' if (u + v) % 4 < 2 else 'S'
    if 8 <= u <= 10 and abs(v) <= 7: return 'g' if u == 10 else 'G'
    if 11 <= u <= 27 and abs(v) <= min(3, 28 - u): return 'a' if v <= -2 else 'c' if v >= 2 else 'b'
    if 5 <= u <= 7 and abs(v) <= 1: return 's' if u in (6,) else 'g' if v < 0 else 'G'
    if 3 <= u <= 4 and abs(v) <= 2: return 'g' if v < 0 else 'G'
P['wooden_sword'] = pinta(pts(f), dict(a=('block/birch_planks',6), b=('block/birch_planks',5), c=('block/birch_planks',3), g=('item/stick',6), G=('item/stick',1), s=('item/string',5), S=('item/string',0)))

P['stone_hoe'] = pinta([                       # 2 foice de pedra
"................","....bbaaa.......","..baaaaaaab.....",".baaabbbbaaRhh..",".aabb....bRRhH..",".ab.......RRH...",
".b.......hHr....","........hH.r....",".......hH..r....","......hH........",".....hH.........","....hH..........","...hH...........","..hH............"],
 dict(a=('item/flint',3), b=('item/iron_ingot',4), c=('item/iron_ingot',1), h=('item/stick',6), H=('item/stick',1), R=(RED,5), r=(RED,1)) | dict(a=('item/iron_ingot',7)))

def f(x, y):                                   # 3 pa de jardim
    u, v = x + y, x - y
    if 3 <= u <= 11 and abs(v) <= min(4, u - 2): return 'w' if v == 0 and u < 10 else 'd' if u == 11 or v >= 3 else 'a' if v < 0 else 'b'
    if 12 <= u <= 13 and abs(v) <= 1: return 'k'
    if 14 <= u <= 19 and abs(v) <= 1: return 'h' if v > 0 else 'H'
    if 20 <= u <= 26 and abs(v) <= min(4, u - 18):
        if u >= 25: return 'R' if v > -1 else 'r'
        if abs(v) >= 3 or u <= 21: return 'k'
P['iron_shovel'] = pinta(pts(f), dict(w=('item/iron_shovel',8), a=('item/iron_shovel',7), b=('item/iron_shovel',5), d=('item/iron_shovel',3), k=('item/iron_shovel',1), h=('item/stick',6), H=('item/stick',1), R=(RED,6), r=(RED,2)))

P['shears'] = pinta(["................","..a..........a..","..aab......baa..","...ab......ba...","...aab....baa...","....aab..baa....",
".....aabbaa.....","......akka......","......bkkb......","..RRRrb..bRRRr..",".RR..rr..RR..rr.",".R....r..R....r.",".R....r..R....r.",".Rr..rr..Rr..rr.","..rrrr....rrrr.."],
 dict(a=('item/iron_shovel',7), b=('item/iron_shovel',4), k=('item/iron_shovel',1), R=(RED,7), r=(RED,3)))  # 4

P['flint_and_steel'] = pinta(["............y...","...........oyo..","...........oyo..","..K.K.K.K..oKo..","..w.w.w.w...w...",".pwpwpwpwp..W...",
".RRRRRRRRr..w...",".RccccccRr..w...",".RccyyccRr..W...",".RcyyyycRr..w...",".RccyyccRr..w...",".RccccccRr..W...",".rrrrrrrrr..w...",".ggggggggG..w...",".GGGGGGGGG......"],
 dict(y=('item/gold_ingot',4), o=('item/blaze_powder',5), K=('item/redstone',2), w=('block/birch_planks',7), W=('block/birch_planks',5), p=('item/paper',1), R=(RED,6), r=(RED,2), c=('item/paper',6), g=('item/gunpowder',2), G=('item/gunpowder',0)))  # 5

P['goat_horn'] = pinta(["................","........ggggg...",".......gDDDDDG..",".......gDDDDDG..",".......GgggGGG..",".......aaabbcc..",
"......aaaabbcc..",".G....aaabbbc...",".gg..aaaabbcc...","..aaRRaaabbc....","..aaRraabbcc....","...bRrbbccc.....","....Rrccc.......","....R.r.........","......r........."],
 dict(g=('item/gold_ingot',5), G=('item/gold_ingot',0), D=('item/goat_horn',0), a=('item/flint',7), b=('item/flint',2), c=('item/goat_horn',3), R=(RED,6), r=(RED,1)))  # 6

P['totem_of_undying'] = pinta(["................",".....RRRRRR.....","...RRLLRRRRRr...","..RRLRRRRRRRRr..","..RRccccccccRr..",".RRcEEccccEEcRr.",
".RRccccccccccRr.",".RRccKKccwwccRr.",".RRccKKccwwccRr.",".RRccccCCccccRr.",".RRRccEEEEccRRr.",".RgRRccccccRRgr.","..rggRRggRRggr..","..rrRggRRggRrr..","....rrrrrrrr...."],
 dict(R=(RED,5), r=(RED,1), L=(RED,8), c=('item/paper',2), C=('item/paper',0), E=('block/spruce_planks',5), K=('block/spruce_planks',2), w=('item/string',8), g=('item/gold_ingot',4)))  # 7

def f(x, y):                                   # 8 catavento
    X, Y = x - 7, y - 6
    if abs(X) <= 1 and abs(Y) <= 1 and abs(X) + abs(Y) <= 1: return 'g' if X + Y < 1 else 'G'
    if max(abs(X), abs(Y)) <= 5:
        if X <= 0 and Y < 0 and abs(X) <= abs(Y): return 'B' if X < -1 or Y > -3 else 'b'
        if X > 0 and Y <= 0 and abs(Y) <= abs(X): return 'w' if Y < -1 else 'W'
        if X >= 0 and Y > 0 and abs(X) <= abs(Y): return 'B' if X > 1 else 'b'
        if X < 0 and Y >= 0 and abs(Y) <= abs(X): return 'w' if Y > 1 else 'W'
    if x in (7, 8) and 7 <= y <= 15: return 'h' if x == 7 else 'H'
P['wind_charge'] = pinta(pts(f), dict(B=('block/light_blue_wool',7), b=('block/light_blue_wool',2), w=('item/wind_charge',7), W=('item/wind_charge',2), g=('item/gold_ingot',5), G=('item/gold_ingot',0), h=('item/stick',7), H=('item/stick',1)))

P['fermented_spider_eye'] = pinta(["................","....LLLLLLLL....","....lLlLlLlL....",".....GGGGGG.....","...gaaaaaaaag...","..gwaaaaeeeaag..",
"..gwaeeaeIIeag..","..gaeeeeeIKeag..","..geIIeeaeeabg..","..geIKeeaaaabg..","..gaeeeaeeeabg..","..gaaaaaeIIebg..","..gaabbbbeebbg..","...gbbbbbbbbg...","....GGGGGGGG...."],
 dict(L=(RED,6), l=('item/paper',5), g=('item/potion',3), G=('item/potion',1), w=('item/potion',7), a=('item/golden_apple',6), b=('item/golden_apple',3), e=('item/string',3), I=('item/spider_eye',2), K=('block/spruce_planks',2)))  # 9

P['golden_apple'] = pinta(["........hH......","........hH......","........hH......","...aaaa.hHaab...","..aaaaaabbaaab..",".aawwaaaaaaaabb.",".awwaaaaaaaaabb.",".awaaaaaaaaabbd.",
".aaaaaaaaaaabbd.",".aaaaaaaaaaabbd.",".baaaaaaaaabbdd.","..baaaaaaabbdd..","..bbaaabbbbbdd..","...bbbbdbbbdd...","....bdd..ddd....","....d......d...."],
 dict(a=('item/gold_ingot',4), b=('item/gold_ingot',1), d=('item/gold_ingot',0), w=('item/paper',8), h=('block/birch_planks',7), H=('block/birch_planks',4)))  # 10

P['echo_shard'] = pinta(["................",".......ab.......","......aabb......","......aabbc.....",".....aaabbc.....",".....aaybbcc....","....aaaybyccc...","....ayaybycyc...",
"...ayyaybyyyyc..","....ayaybycyc...","....aaaybyccc...",".....aaybbcc....",".....aaabbc.....","......aabbc.....","......aabb......",".......ab......."],
 dict(y=('block/sculk_sensor_tendril_active',7), a=('entity/warden/warden',8), b=('entity/warden/warden',4), c=('entity/warden/warden',0)))  # 11 cristal que guarda uma onda de som

P['gunpowder'] = pinta(["................","......qp........","....qqppPp......","...qppppPPpP....","..MMMMMMMMMmm...","..WWvWWvWWvVv...",".WWWvWWvWWvVVv..",".WWccccccWvVVv..",
".WWccoccWWvVVv..".replace('ccoccW','ccoocc'),".WWcoyyocWvVVv..".replace('coyyoc','coyyoc'),".WWccooccWvVVv..",".MMMMMMMMMMmmm..","..WWvWWvWWvVv...","..WWvWWvWWvVv...","...VVvVVvVVv.qp."],
 dict(q=('item/gunpowder',2), p=('entity/warden/warden',1), P=('entity/warden/warden',0), M=('item/iron_ingot',7), m=('item/iron_ingot',2), W=('block/barrel_top',7), V=('block/barrel_top',4), v=('block/barrel_top',2), c=('item/paper',4), o=('item/blaze_powder',2), y=('item/gold_ingot',4)))  # 12

NOMES = ['Espada de faz de conta','Foice de pedra','Pá de jardim','Tesoura de costura','Caixa de fósforos','Berrante com ouro',
         'Totem daruma','Catavento','Olhos em conserva','Maçã do amor dourada','Cristal com onda de som','Barril de pólvora']
os.makedirs(OUT + '/artes', exist_ok=True)
for k, a in P.items(): salvar(a, f'{OUT}/artes/{k}.png')
# prancha: numero, atual, nova e as duas no slot
S, CW, CH = 10, 400, 262
im = Image.new('RGB', (4 * CW + 20, 3 * CH + 20), (90, 110, 80)); d = ImageDraw.Draw(im)
for i, (k, a) in enumerate(P.items()):
    x, y = 15 + i % 4 * CW, 12 + i // 4 * CH; at = abrir(caminho('item/' + k))
    d.text((x, y), str(i + 1), fill='white', font=_f(34))
    d.text((x + 50, y + 12), NOMES[i], fill=(240, 240, 225), font=_f(20))
    for j, t in enumerate((at, a)):
        s = slots([t], [5, 11][j]); im.paste(s, (x + [0, 125][j], y + [100, 46][j]))
    d.text((x + 24, y + 76), 'atual', fill=(240, 240, 225), font=_f(16))
    s1 = slots([a], 2); im.paste(s1, (x + 352 - 5, y + 220 - 14))
im.save(OUT + '/prancha-leva-1.png')
