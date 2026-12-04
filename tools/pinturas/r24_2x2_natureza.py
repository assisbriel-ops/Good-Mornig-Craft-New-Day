from kit import *
import math
# rodada 24 (2x2): natureza selvagem e botanica do dia a dia. Assimetria, densidade, crescimento.
# Fontes: troncos = spruce_log + dark_oak_log; copa = mangrove_leaves + moss_block + podzol_top; luz = azalea_leaves;
# pedra = cobblestone + mossy_cobblestone; dente-de-leao = block/dandelion; trevo/erva = orange_tulip (folha) + moss;
# estacoes: cerejeira = cherry_leaves, verao = azalea_leaves, outono = pumpkin_side, inverno = block/snow; galho = oak_log;
# ceu = referencia_quadros_gm (casa no morro).
TRONCO = ['#63472E', '#533B25', '#422E1B', '#332213', '#2A1C0F']
COPA = ['#95A23C', '#879339', '#788031', '#636928', '#4E5300']
MUSGO = ['#95A23C', '#909C3A', '#879339', '#7D8834', '#747E2F']
PEDRA = ['#A0A0A0', '#959595', '#878787', '#7A7A7A', '#525252']


def folhagem(t, n, area, cores, r=(2, 4), alpha=1.0):
    x0, y0, x1, y1 = area
    for _ in range(n):
        x, y = t.rng.uniform(x0, x1), t.rng.uniform(y0, y1)
        rr = t.rng.uniform(*r)
        t.pintar(t.elip(x, y, rr, rr * .75), H(cores[t.rng.integers(len(cores))]), alpha)


# ---------- 1. floresta densa ----------
def floresta(seed=241, W=64):
    t = Tela(W, 64, seed); k_w = W / 64
    t.lab[:] = t.rampa_campo(['#CDDDC5', '#B3C7B5', '#909C3A'], t.yy / 64)
    # 3 camadas de troncos: fundo palido -> frente escuro
    camadas = [(9, 1.5, .35, TRONCO[0]), (7, 2.5, .65, TRONCO[2]), (4, 4.5, 1.0, TRONCO[4])]
    rng = np.random.default_rng(seed)
    for k, (n, w, a, cor) in enumerate(camadas):
        folhagem(t, int((14 + 6 * k) * k_w), (0, -2, W, 10 + 4 * k), COPA[k:k + 3], (3 + k, 6 + k), a)
        for _ in range(int(round(n * k_w))):
            # tronco reto (sem inclinacao: o degrau no meio fazia o quadro parecer cortado)
            x = rng.uniform(-2, W + 2); rng.uniform(-1.5, 1.5)
            xi = int(round(x)); wt = int(round(w))
            t.pintar((t.xx >= xi - wt // 2) & (t.xx < xi - wt // 2 + max(wt, 1)), H(cor), a)
            t.pintar(t.xx == xi - wt // 2, H(TRONCO[0]), a * .4)
    # fachos de luz
    for x in [20, 40, 72][:2 + (W > 64)]:
        t.pintar(t.suave(t.poly([(x, 0), (x + 4, 0), (x + 14, 64), (x + 8, 64)]), 1.5), H('#CDDDC5'), .22)
    # sub-bosque: samambaias e musgo
    t.pintar(t.yy > 54 + 2 * np.sin(t.xx / 5), t.rampa_campo(MUSGO, (t.yy - 52) / 12))
    for _ in range(int(14 * k_w)):
        x = rng.uniform(0, W); y = rng.uniform(50, 60); s = rng.choice([-1, 1])
        for i in range(5):
            t.pintar(t.linha([(x, y), (x + s * (2 + i), y - 6 + i * 1.4)], 1), H(COPA[1 + i % 2]), .9)
    folhagem(t, int(10 * k_w), (0, 56, W, 66), MUSGO[:3], (2, 3))
    t.grao(0.012); t.moldura(); return t.img()


# ---------- 2. dente-de-leao na fresta das pedras ----------
def fresta(seed=242):
    t = Tela(64, 64, seed)
    rng = np.random.default_rng(seed)
    t.lab[:] = H(PEDRA[3])
    # calcamento irregular: pedras arredondadas, juntas escuras
    pts = []
    for y in range(-4, 70, 10):
        off = (y // 10) % 2 * 6
        for x in range(-6 + off, 72, 12):
            pts.append((x + rng.uniform(-2, 2), y + rng.uniform(-2, 2)))
    for (x, y) in pts:
        m = t.elip(x, y, 5.2, 4.3)
        t.pintar(m, t.rampa_campo(PEDRA[:4], (t.yy - y + 4) / 9 + rng.uniform(-.1, .1)))
    # fresta grande na diagonal, com terra e musgo
    t.pintar(t.linha([(-2, 50), (18, 40), (30, 42), (44, 28), (66, 22)], 3), H(PEDRA[4]))
    t.pintar(t.linha([(-2, 50), (18, 40), (30, 42), (44, 28), (66, 22)], 1), H('#3B1F08'))
    for _ in range(22):
        x = rng.uniform(0, 64); y = 50 - x * .45 + rng.uniform(-2, 2)
        t.pintar(t.elip(x, y, 1.2, .9), H(MUSGO[rng.integers(5)]), .9)
    # roseta de folhas dentadas saindo da fresta
    cx, cy = 30, 41
    # sombra projetada (luz do alto a esquerda): planta deitada no chao para a direita, achatada
    def sp(x, y): return (x + (cy - y) * .62 + 1, cy + (cy - y) * .12 + 1)
    som = t.linha([sp(cx, cy), sp(cx - 3, 22), sp(cx - 5, 15)], 1) | t.linha([sp(cx + 1, cy), sp(cx + 6, 26), sp(cx + 9, 19)], 1)
    for (fx, fy, r) in [(cx - 5, 13, 3.4), (cx + 9, 17, 3.4)]:
        px, py = sp(fx, fy); som |= t.elip(px, py, r * 1.1, r * .55)
    som |= t.elip(cx + 3, cy + 3, 13, 4)
    t.pintar(som, H(PEDRA[4]), .7)
    for ang in (-165, -130, -50, -15, 15, 160, 195):
        a = math.radians(ang); L = rng.uniform(12, 16)
        x2, y2 = cx + math.cos(a) * L, cy + math.sin(a) * L * .5
        folha = t.linha([(cx, cy), ((cx + x2) / 2, (cy + y2) / 2), (x2, y2)], 4)
        t.pintar(folha, H('#87942A'))
        for f in (.35, .6, .82):  # dentes
            px, py = cx + (x2 - cx) * f, cy + (y2 - cy) * f
            t.pintar(t.elip(px + math.cos(a + 1.2) * 2.2, py + math.sin(a + 1.2) * 1.6, 1.1, 1.1), H('#87942A'))
        t.pintar(t.linha([(cx, cy), (x2, y2)], 1), H('#6E782A'))
    # 2 hastes: flor aberta e flor de sementes
    t.pintar(t.linha([(cx, cy), (cx - 3, 22), (cx - 5, 15)], 1), H('#808438'))
    t.pintar(t.elip(cx - 5, 13, 3.6, 3.2), t.rampa_campo(['#E4B937', '#C8A12F'], (t.yy - 10) / 7))
    t.lab[13, cx - 5] = H('#D89500')
    t.pintar(t.linha([(cx + 1, cy), (cx + 6, 26), (cx + 9, 19)], 1), H('#808438'))
    bola = t.elip(cx + 9, 17, 3.6, 3.6)
    t.pintar(bola, H('#F0F0F0'), .7); t.pintar(t.elip(cx + 9, 17, 1.2, 1.2), H('#C5C5C5'))
    for (x, y) in [(cx + 18, 10), (cx + 22, 6), (cx + 15, 4)]:  # sementes voando
        t.lab[y, x] = H('#F0F0F0'); t.lab[y + 1, x - 1] = H('#C5C5C5')
    t.grao(0.01); t.moldura(); return t.img()


# ---------- 3. o mesmo galho nas 4 estacoes ----------
def estacoes(seed=243):
    t = Tela(64, 64, seed)
    q = [(0, 0, 32, 32), (32, 0, 64, 32), (0, 32, 32, 64), (32, 32, 64, 64)]
    ceus = [['#CCDEE9', '#B9D3E2'], ['#99CCEB', '#90C5E4'], ['#F5D8C9', '#FFEED8'], ['#E0EAED', '#C5C5C5']]
    folhas = [['#F2B0B0', '#EC8484', '#E56B6B'], ['#919D3B', '#8A9537', '#808C35'],
              ['#FE9C3A', '#E3892E', '#B87025'], None]
    rng = np.random.default_rng(seed)
    galho_pts = [(-2, 22), (12, 18), (24, 22), (36, 17), (50, 20), (66, 14)]
    for i, (x0, y0, x1, y1) in enumerate(q):
        m = (t.xx >= x0) & (t.xx < x1) & (t.yy >= y0) & (t.yy < y1)
        t.pintar(m, t.rampa_campo(ceus[i], (t.yy - y0) / 32))
        oy = y0
        g = t.linha([(x, y + oy) for x, y in galho_pts], 2) & m
        t.pintar(g, H('#65431F'))
        for (xa, ya, xb, yb) in [(12, 18, 16, 10), (36, 17, 40, 26), (24, 22, 28, 28), (50, 20, 52, 12)]:
            t.pintar(t.linha([(xa, ya + oy), (xb, yb + oy)], 1) & m, H('#4F2F14'))
        if folhas[i]:
            n = {0: 34, 1: 46, 2: 26}[i]
            for _ in range(n):
                x = rng.uniform(x0 + 1, x1 - 1); y = oy + rng.uniform(8, 28)
                r = 1.6 if i != 1 else 2.2
                t.pintar(t.elip(x, y, r, r * .8) & m, H(folhas[i][rng.integers(3)]))
        if i == 2:  # folhas caindo
            for (x, y) in [(6, 58), (14, 54), (22, 61)]:
                t.pintar(t.elip(x, y, 1.4, 1) & m, H(folhas[2][1]))
        if i == 3:  # neve em cima do galho
            t.pintar(t.linha([(x, y + oy - 2) for x, y in galho_pts], 2) & m, H('#F5F5F5'))
            for _ in range(14):
                x, y = rng.integers(x0 + 2, x1 - 2), rng.integers(y0 + 2, y1 - 2); t.lab[y, x] = H('#F5F5F5')
    # cruz divisoria em madeira da moldura
    t.pintar((np.abs(t.xx - 31.5) < 1) | (np.abs(t.yy - 31.5) < 1), H('#8F6C47'))
    t.grao(0.012); t.moldura(); return t.img()


if __name__ == '__main__':
    for f in (floresta, fresta, estacoes):
        Image.fromarray(f().astype(np.uint8)).save(f'/tmp/r24_{f.__name__}.png')


# ---------- 4 quadros 1x1 das estacoes (a partir do 2x2 aprovado) ----------
def estacao_1x1(i, seed=244):
    ceus = [['#CCDEE9', '#B9D3E2'], ['#99CCEB', '#90C5E4'], ['#F5D8C9', '#FFEED8'], ['#E0EAED', '#C5C5C5']]
    folhas = [['#F2B0B0', '#EC8484', '#E56B6B'], ['#919D3B', '#8A9537', '#808C35'],
              ['#FE9C3A', '#E3892E', '#B87025'], None]
    t = Tela(32, 32, seed + i); rng = np.random.default_rng(seed + i)
    t.lab[:] = t.rampa_campo(ceus[i], t.yy / 32)
    galho = [(-2, 20), (8, 17), (16, 20), (24, 16), (34, 14)]
    t.pintar(t.linha(galho, 2), H('#65431F'))
    for (xa, ya, xb, yb) in [(8, 17, 11, 9), (16, 20, 19, 26), (24, 16, 26, 9)]:
        t.pintar(t.linha([(xa, ya), (xb, yb)], 1), H('#4F2F14'))
    if folhas[i]:
        for _ in range({0: 22, 1: 30, 2: 16}[i]):
            x = rng.uniform(1, 31); y = rng.uniform(6, 27); r = 1.6 if i != 1 else 2.2
            t.pintar(t.elip(x, y, r, r * .8), H(folhas[i][rng.integers(3)]))
    if i == 2:
        for (x, y) in [(6, 27), (14, 25), (25, 28)]:
            t.pintar(t.elip(x, y, 1.4, 1), H(folhas[2][1]))
    if i == 3:
        t.pintar(t.linha([(x, y - 2) for x, y in galho], 2), H('#F5F5F5'))
        for _ in range(9):
            x, y = rng.integers(2, 30), rng.integers(2, 30); t.lab[y, x] = H('#F5F5F5')
    t.grao(0.012); t.moldura(); return t.img()
