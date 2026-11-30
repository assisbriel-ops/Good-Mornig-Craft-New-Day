from kit import *
import math

# rodada 12: formatos grandes com pontos de vista variados (de cima, perspectiva de um ponto, de costas)
# sem rostinho; paletas mais contidas, como os quadros GM da ponte e da floresta
TRIGO = ['#E9C89E', '#D7B890', '#C5A684', '#9D8162']                 # block/wheat_stage7
ARADO = ['#855E4A', '#734F3D', '#674432', '#613F2E', '#593A2B']      # block/farmland
CAMINHO = ['#75503F', '#714C3A', '#6D4836', '#6A4736']               # block/dirt_path_top
CENOURA = ['#B1BB42', '#9FA83B', '#8F9735']                          # block/carrots_stage3
BETERRABA = ['#657E48', '#445936']                                   # block/beetroots_stage3
FENO = ['#F8C67F', '#F9B85A', '#F0AF53', '#D6983F', '#A04823']       # block/hay_block_side
MUSGO = ['#95A23C', '#919D3B', '#8A9638', '#7D8834', '#747E2F']      # block/moss_block
CAPIM = ['#BCBA4F', '#B0AE41', '#A1A034', '#969527', '#7C7C29']      # block/short_grass
AGUA = ['#8BC6E8', '#7FB8E0', '#6CA0E0', '#5687B8']                  # agua GM (r4/r9)
PEDRA = ['#AAAAAA', '#9F9F9F', '#969696', '#8A8A8A']                 # block/stone
FUNDA = ['#545454', '#4D4D4D', '#4A4A4A', '#434343', '#393939']      # block/deepslate
TUFO = ['#7A7A7A', '#767676', '#717171', '#6D6D6D', '#585858']       # block/tuff
TORA = ['#9B6A38', '#82582E', '#6F4A25', '#5E3D1B', '#4D2E14']       # block/oak_log
TRILHO = ['#D3D3D3', '#CCCCCC', '#B2B2B2']                           # block/rail
DORMENTE = ['#503118', '#472911']                                    # block/rail
LANT = ['#FFDE9F', '#FFA837']                                        # block/lantern
CALC = ['#F9F9F9', '#F5F5F5', '#E9E9E9', '#E3E3E3', '#DADADA']       # block/calcite
ESPRUCE = ['#63472E', '#533C25', '#4B3521', '#3E2B1B']               # block/spruce_log


def ret(t, x0, y0, x1, y1): return t.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])


def sombra(t, m, dx, dy, forca=.35):
    """sombra projetada (luz vindo de cima-esquerda)"""
    s = np.roll(np.roll(m, dy, 0), dx, 1) & ~m
    lab = t.lab.copy(); lab[..., 0] -= 0.09
    t.pintar(t.suave(s, .6) * (~m), lab, forca * 2.2)


# ---------------- 1. campos vistos de cima (4x4) ----------------
def campos(seed=121):
    t = Tela(128, 128, seed)
    t.lab[:] = t.rampa_campo(CAPIM[1:4], (t.xx + t.yy) / 256)
    # riacho em curva atravessando
    rio_c = 64 + 22 * np.sin(t.yy / 26) + t.yy * .25 - 16
    rio = np.abs(t.xx - rio_c) < 5 + 1.5 * np.sin(t.yy / 9)
    margem = np.abs(t.xx - rio_c) < 7 + 1.5 * np.sin(t.yy / 9)
    t.pintar(margem & ~rio, H('#C5A684'), .7)
    t.pintar(rio, t.rampa_campo(AGUA, (np.abs(t.xx - rio_c)) / 6))
    for y in range(6, 128, 13): t.pintar(t.linha([(rio_c[y, 0] - 2, y), (rio_c[y, 0] + 1, y + 1)], 1) & rio, H('#BAD4E3'), .6)
    esq = t.xx < rio_c - 8; dir_ = t.xx > rio_c + 8
    # canteiros em faixas (lado esquerdo, levemente inclinados)
    lote = esq & (t.yy > 10) & (t.yy < 74) & (t.xx > 6)
    faixa = ((t.yy + t.xx * .18) // 6).astype(int) % 4
    cores = [TRIGO, ARADO, CENOURA, TRIGO]
    for k in range(4):
        m = lote & (faixa == k)
        t.pintar(m, t.rampa_campo(cores[k], ((t.yy + t.xx * .18) % 6) / 6))
    sulco = lote & (((t.yy + t.xx * .18) % 6) < 1)
    t.pintar(sulco, H(ARADO[3]), .6)
    # canteiro de beterraba com pontinhos
    bet = dir_ & (t.yy > 72) & (t.yy < 118) & (t.xx < 122)
    t.pintar(bet, t.rampa_campo(ARADO, (t.yy - 72) / 46))
    for y in range(76, 116, 5):
        for x in range(0, 128, 5):
            if bet[y, x]:
                t.pintar(t.elip(x + .5, y + .5, 1.6, 1.2), t.rampa_campo(BETERRABA, (t.yy - y + 1) / 2)); t.lab[y + 1, x] = H('#853B4A')
    # trigo grande no alto a direita
    tri = dir_ & (t.yy > 6) & (t.yy < 62) & (t.xx < 122)
    t.pintar(tri, t.rampa_campo(TRIGO, (t.xx - 70) / 60))
    for x in range(60, 124, 3): t.pintar(t.linha([(x, 7), (x - 6, 61)], 1) & tri, H(TRIGO[2]), .5)
    # caminho de terra
    cam = t.linha([(0, 92), (20, 88), (40, 84), (52, 80), (rio_c[80, 0] + 10, 70), (100, 66), (128, 66)], 4)
    t.pintar(cam, t.rampa_campo(CAMINHO, (t.xx) / 128))
    # pontinha de tabuas sobre o riacho
    py = 76; px = int(rio_c[py, 0])
    tab = ret(t, px - 9, py - 4, px + 9, py + 4)
    sombra(t, tab, 2, 2)
    t.pintar(tab, t.rampa_campo(['#A87D49', '#926D3F', '#795B36'], (t.yy - py + 4) / 8))
    for x in range(px - 9, px + 10, 3): t.pintar(t.linha([(x, py - 4), (x, py + 4)], 1), H('#674E2D'), .8)
    # fardos de feno redondos (vistos de cima)
    for (x, y) in [(84, 30), (96, 40), (104, 24)]:
        f = t.elip(x, y, 4, 4); sombra(t, f, 2, 2)
        t.pintar(f, t.rampa_campo(FENO[:4], np.hypot(t.xx - x + 2, t.yy - y + 2) / 7))
        t.pintar(t.elip(x, y, 1.6, 1.6) & ~t.elip(x, y, .7, .7), H(FENO[3]), .7)
    # telhado da casinha (de cima: duas aguas)
    hx, hy = 24, 100
    casa = ret(t, hx - 12, hy - 8, hx + 12, hy + 8)
    sombra(t, casa, 3, 3, .45)
    t.pintar(ret(t, hx - 12, hy - 8, hx + 12, hy), t.rampa_campo(['#C3553D', '#CE7055'], (t.yy - hy + 8) / 8))
    t.pintar(ret(t, hx - 12, hy, hx + 12, hy + 8), t.rampa_campo(['#97442D', '#C3553D'], (t.yy - hy) / 8))
    for x in range(hx - 10, hx + 12, 3): t.pintar(t.linha([(x, hy - 8), (x, hy + 8)], 1) & casa, H('#97442D'), .35)
    t.pintar(t.linha([(hx - 12, hy), (hx + 12, hy)], 1), H('#D58472'))
    t.pintar(ret(t, hx + 5, hy - 6, hx + 8, hy - 3), H('#8A8A8A'))  # chamine
    # arvores (copas redondas com sombra)
    for (x, y, r) in [(8, 6, 8), (50, 112, 9), (116, 118, 8), (70, 8, 6), (122, 76, 6), (40, 64, 6)]:
        c = t.elip(x, y, r, r); sombra(t, c, 3, 3, .5)
        t.pintar(c, t.rampa_campo(MUSGO, np.hypot(t.xx - x + r * .4, t.yy - y + r * .4) / (r * 1.5)))
        for k in range(3):
            a = k * 2.1; t.pintar(t.elip(x + r * .4 * math.cos(a), y + r * .4 * math.sin(a), r * .3, r * .3), H(MUSGO[0]), .35)
    # ovelhinhas (pontos brancos com cabecinha)
    for (x, y) in [(10, 114), (17, 119), (8, 122)]:
        o = t.elip(x, y, 2.4, 1.8); sombra(t, o, 1, 1)
        t.pintar(o, H('#F0F0F0')); t.lab[y, x + 2] = H('#525252')
    t.grao(0.009); t.moldura()
    return t.img()


# ---------------- 2. galeria da mina (4x3, perspectiva de um ponto) ----------------
def mina(seed=123):
    W, Hh = 128, 96
    t = Tela(W, Hh, seed)
    vx, vy = 70, 44
    # profundidade: distancia ate o ponto de fuga
    dxn = (t.xx - vx) / 64; dyn = (t.yy - vy) / 52
    r = np.maximum(np.abs(dxn), np.abs(dyn))
    t.lab[:] = t.rampa_campo(PEDRA[::-1] + FUNDA[:2], 1 - r)
    piso = (t.yy > vy) & (np.abs(dxn) < dyn * 1.1)
    t.pintar(piso, t.rampa_campo(['#9E9591', '#948A85', '#8F827C', '#7D6E68'], 1 - dyn))  # gravel
    # fundo escuro
    t.pintar(np.clip(1 - r * 5, 0, 1), H('#272E31'), .9)
    # minerios nas paredes
    for (x, y, c) in [(14, 20, '#D03E37'), (20, 70, '#5972A7'), (112, 16, '#FEBF44'), (118, 64, '#D03E37'), (36, 30, '#FEBF44'), (100, 30, '#5972A7')]:
        for (a, b) in [(0, 0), (2, 1), (1, 3)]: t.pintar(t.elip(x + a, y + b, 1.2, 1), H(c), .85)
    # trilhos convergindo
    for s in (-1, 1):
        pts = [(vx + s * 2, vy + 2), (vx + s * 28, Hh)]
        t.pintar(t.linha(pts, 1), H(TRILHO[1]))
        t.pintar(t.linha([(vx + s * 2 + s, vy + 3), (vx + s * 28 + s * 3, Hh)], 1), H(TRILHO[2]), .7)
    for k in range(1, 14):
        z = k ** 1.7 / 13 ** 1.7; y = vy + 3 + z * (Hh - vy - 3)
        hw = 3 + z * 32
        t.pintar(t.linha([(vx - hw, y), (vx + hw, y)], max(1, int(z * 3))), t.rampa_campo(DORMENTE, z * np.ones_like(t.yy)), .9)
    for s in (-1, 1):  # redesenha trilho por cima
        t.pintar(t.linha([(vx + s * 2, vy + 2), (vx + s * 28, Hh)], 1), H(TRILHO[0]))
    # portais de madeira (escoras) diminuindo
    for k, z in enumerate([1.0, .55, .3, .16]):
        hw = 70 * z; top = vy - 50 * z; bot = vy + 54 * z; e = max(1, int(5 * z))
        cor = t.rampa_campo(TORA, np.full_like(t.yy, 1 - z))
        for s in (-1, 1):
            x = vx + s * hw
            t.pintar(ret(t, x - e / 2, top, x + e / 2, bot), cor)
        t.pintar(ret(t, vx - hw - e, top, vx + hw + e, top + e), cor)
    # lanternas penduradas com brilho
    for (x, y, z) in [(42, 16, 1), (58, 32, .55), (66, 38, .3)]:
        t.brilho(t.elip(x, y, 2 * z + .5, 2 * z + .5), LANT[0], 10 * z + 2, .7)
        t.pintar(t.linha([(x, y - 8 * z - 2), (x, y - 2 * z)], 1), H('#525252'))
        t.pintar(ret(t, x - 2 * z - .5, y - 2 * z, x + 2 * z + .5, y + 3 * z + 1), H('#696969'))
        t.pintar(t.elip(x, y + .5 * z + .5, 1.2 * z + .4, 1.6 * z + .4), H(LANT[0]))
    # carrinho de mina parado no primeiro plano a esquerda
    cx, cy = 26, 82
    t.pintar(t.elip(cx, cy + 12, 16, 2.4), H('#272E31'), .4)
    caixa = t.poly([(cx - 16, cy - 8), (cx + 14, cy - 8), (cx + 11, cy + 8), (cx - 13, cy + 8)])
    t.pintar(caixa, t.rampa_campo(['#A3A3A3', '#8D8D8D', '#7E7E7E', '#696969'], (t.xx - cx + 16) / 30))
    t.pintar(t.linha([(cx - 16, cy - 8), (cx + 14, cy - 8)], 2), H('#C8C8C8'))
    t.pintar(ret(t, cx - 13, cy - 11, cx + 11, cy - 8), t.rampa_campo(['#525252', '#3C3C3C'], (t.xx - cx + 13) / 24))  # carvao
    for (x, y) in [(cx - 8, cy - 11), (cx, cy - 12), (cx + 6, cy - 11)]: t.pintar(t.elip(x, y, 3, 2), H('#383838'))
    for x in (cx - 8, cx + 7):
        t.pintar(t.elip(x, cy + 9, 3, 3), H('#2C2C2C')); t.pintar(t.elip(x, cy + 9, 1, 1), H('#8D8D8D'))
    t.grao(0.009); t.moldura()
    return t.img()


# ---------------- 3. beira do penhasco, de costas (3x4) ----------------
def penhasco(seed=127):
    t = Tela(96, 128, seed)
    t.lab[:] = t.rampa_campo(['#A9C3D2', '#BAD4E3', '#E9E3D7', '#F5D8C9', '#F4D0BF'], t.yy / 78)
    # montanha distante flutuando no mar de nuvens
    mt = t.poly([(52, 54), (66, 30), (72, 36), (80, 26), (94, 54)])
    t.pintar(mt, t.rampa_campo(['#777E7E', '#8D9898', '#A2A8A8'], (t.xx - 52) / 42))
    t.pintar(mt & (t.yy < 35 + (t.xx % 3)), H('#E9E9E9'), .9)
    t.pintar(t.linha([(74, 40), (75, 60)], 1), H('#EEF4F9'), .8)  # cascatinha
    # camadas de nuvem
    for k, (y, a, cor) in enumerate([(56, 3, CALC[2]), (66, 4, CALC[1]), (78, 5, CALC[0])]):
        n = t.yy > y + a * np.sin(t.xx / (7 + k * 3) + k)
        t.pintar(t.suave(n, .8), t.rampa_campo([cor, CALC[3]], (t.yy - y) / 30), .95)
    # passaros distantes (tracinhos)
    for (x, y) in [(20, 22), (26, 18), (31, 24)]:
        t.pintar(t.linha([(x - 2, y), (x, y + 1), (x + 2, y)], 1), H('#777E7E'), .8)
    # penhasco em primeiro plano, diagonal
    pen = t.poly([(0, 86), (30, 92), (60, 100), (96, 116), (96, 128), (0, 128)])
    t.pintar(pen, t.rampa_campo(TUFO, (t.yy - 86) / 42))
    topo = pen & ~t.poly([(0, 90), (30, 96), (60, 104), (96, 120), (96, 128), (0, 128)])
    t.pintar(topo, t.rampa_campo(MUSGO[1:], (t.xx) / 96))
    for x in range(4, 96, 5):
        y = 86 + x * .3 if x < 60 else 100 + (x - 60) * .45
        t.pintar(t.linha([(x, y + 1), (x + 1, y - 2)], 1), H(CAPIM[0]), .7)
    for (x0, y0, x1, y1) in [(10, 100, 18, 114), (40, 106, 46, 122), (70, 112, 74, 126)]:
        t.pintar(t.linha([(x0, y0), (x1, y1)], 1), H(TUFO[4]), .6)
    # viajante sentado de costas, capa e mochila
    fx, fy = 36, 92
    capa = t.poly([(fx - 6, fy - 12), (fx + 6, fy - 12), (fx + 8, fy + 3), (fx - 8, fy + 3)])
    t.pintar(capa, t.rampa_campo(['#A12525', '#841A1A', '#752C2E'], (t.xx - fx + 8) / 16))
    t.pintar(t.elip(fx, fy - 15, 4.4, 4.6), t.rampa_campo(['#5E3D1B', '#4D2E14'], (t.xx - fx + 4) / 8))  # cabelo (de costas)
    t.pintar(t.poly([(fx - 5, fy - 10), (fx + 5, fy - 10), (fx + 4, fy - 7), (fx - 4, fy - 7)]), H('#841A1A'))  # gola
    mochila = ret(t, fx - 4, fy - 8, fx + 4, fy)
    t.pintar(mochila, t.rampa_campo(['#9F7846', '#8C6A51'], (t.xx - fx + 4) / 8))
    t.pintar(t.linha([(fx - 4, fy - 4), (fx + 4, fy - 4)], 1), H('#6F4A25'))
    t.pintar(t.elip(fx + 5, fy - 2, 1.8, 3), H('#CEC6B6'))  # cantil/rolo de mapa
    # bastao de caminhada apoiado
    t.pintar(t.linha([(fx + 10, fy - 18), (fx + 14, fy + 4)], 1), H(TORA[2]))
    t.grao(0.009); t.moldura()
    return t.img()


if __name__ == '__main__':
    for n, f in [('campos', campos), ('mina', mina), ('penhasco', penhasco)]:
        Image.fromarray(f().astype(np.uint8)).save(f'r12_{n}.png')
