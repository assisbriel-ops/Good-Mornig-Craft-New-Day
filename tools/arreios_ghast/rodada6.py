import math, numpy as np
from PIL import Image
from arreios import *
from gm_tools import _f
from cubo import prancha
import rodada4 as r4, rodada5 as r5

BK, PU = r4.BK, r5.PU
LI = [C(h) for h in ['#4C5B0F', '#687A13', '#7C9215', '#8BA521', '#99B235', '#A1B739']]   # la lima GM
GN = [C(h) for h in ['#284709', '#355F0F', '#407113', '#4F8221', '#5D8F2D', '#669735']]   # la verde GM
BODY = np.array(Image.open(f'{REPO}/proximas/1.21.6/assets/minecraft/textures/entity/ghast/happy_ghast.png').convert('RGBA')).astype(float)

def sombra_pele(a, x, y, forca):
    """sombra da aba projetada na pele: o proprio pixel do ghast GM, mais escuro."""
    put(a, x, y, dl(BODY[y, x, :3], -forca), 0)

def palha_px(x, y, base=3):
    """trama de palha: diagonais alternadas de 2 px."""
    k = ((x // 2) + (y // 2)) % 2
    c = LI[base + 1] if k else LI[base]
    if (x + 2 * y) % 5 == 0: c = mix(c, LI[base - 1], 0.5)
    return c

def lados(f):
    for (x0, x1) in SIDES:
        for x in range(x0, x1): f(x, x0)

# ---------- aba no topo: copa no meio do topo, aba em volta; nas laterais so a borda + sombra ----------
def aba_topo(cor_copa, cor_aba, borda, fita, sombra=(0.10, 0.06, 0.03)):
    a = novo()
    for v in range(32):
        for u in range(32):
            m = min(u, v, 31 - u, 31 - v)
            if m >= 7:                      # copa
                d = math.hypot((u - 15.5) / 9, (v - 15.5) / 9)
                c = cor_copa(32 + u, v, d)
                if m == 7: c = mix(c, fita[1], 1.0)   # fita em volta da copa
                if m == 8: c = fita[0]
            elif m == 6: c = mix(cor_aba(32 + u, v), BK[1], 0.35)   # sombra da copa na aba
            else: c = cor_aba(32 + u, v)
            if m == 0: c = borda[0]
            put(a, 32 + u, v, c, 0.006)
    def lado(x, x0):
        put(a, x, 32, borda[0], 0.006); put(a, x, 33, borda[1], 0.006)
        for i, f in enumerate(sombra): sombra_pele(a, x, 34 + i, f)
    lados(lado)
    return a

# ---------- aba na lateral: copa ocupa o alto das laterais, aba + sombra embaixo ----------
def aba_lado(cor_copa, cor_topo, fita, aba, fundo=40, sombra=(0.12, 0.07, 0.03)):
    a = novo()
    for v in range(32):
        for u in range(32): put(a, 32 + u, v, cor_topo(32 + u, v, math.hypot((u - 15.5) / 16, (v - 15.5) / 16)), 0.006)
    def lado(x, x0):
        for y in range(32, fundo - 3): put(a, x, y, cor_copa(x, y, x0), 0.006)
        for i, y in enumerate(range(fundo - 3, fundo)): put(a, x, y, fita[i], 0.006)
        put(a, x, fundo, aba[0], 0.006); put(a, x, fundo + 1, aba[1], 0.006); put(a, x, fundo + 2, aba[2], 0.006)
        for i, f in enumerate(sombra): sombra_pele(a, x, fundo + 3 + i, f)
    lados(lado)
    return a

# ---------- palha (lima) ----------
FITA_V = [GN[4], GN[2], GN[1]]
def palha(var):
    if var == 1:
        a = aba_topo(lambda x, y, d: mix(palha_px(x, y, 3), LI[5], max(0, 0.5 - d * 0.5)),
                     lambda x, y: palha_px(x, y, 2), (LI[5], LI[2]), (GN[3], GN[1]))
    else:
        def copa(x, y, x0):
            return mix(palha_px(x, y, 3), LI[1], (y - 32) / 20)
        a = aba_lado(copa, lambda x, y, d: mix(palha_px(x, y, 3), LI[2], d ** 2 * 0.6), FITA_V,
                     (LI[5], LI[3], LI[1]))
    r4.lentes(a, 'redondo', r4.BLACK, mix(BK[3], GN[1], 0.25))   # oculos escuros de praia
    for cx in (17, 33): put(a, cx - 3, 75, BK[5], 0); put(a, cx - 2, 75, LG[0], 0)
    return a

# ---------- cartola (preta) ----------
def cetim(x, y, x0):
    u = x - x0
    c = mix(BK[3], BK[1], (y - 32) / 10)
    if 5 <= u <= 7: c = mix(c, BK[5], 0.7 if u == 6 else 0.4)    # brilho do cetim
    return c

def cartola(var):
    if var == 1:
        a = aba_topo(lambda x, y, d: mix(BK[4], BK[1], min(1, d)) if not (abs((x - 32) - (y)) < 1.5) else BK[5],
                     lambda x, y: BK[2], (BK[5], BK[2]), (PU[2], PU[0]))
    else:
        a = aba_lado(cetim, lambda x, y, d: mix(BK[4], BK[2], min(1, d)), [PU[3], PU[2], PU[0]],
                     (BK[5], BK[3], BK[1]))
    r4.lentes(a, 'redondo', r4.GOLD, r4.LENS)
    return a

# ---------- fez com oculos meia-lua ----------
def meia_lua(a, aro):
    a[64:96, 0:64] = 0
    for cx in (17, 33):
        for y in range(76, 84):
            for x in range(cx - 7, cx + 7):
                dx, dy = x - (cx - 0.5), y - 76
                r = math.hypot(dx, dy * 1.45)
                if r > 6.4: continue
                borda = r > 5.3 or dy == 0
                if borda: put(a, x, y, aro[0] if dy == 0 else (aro[1] if dy < 4 else aro[2]), 0.005)
                else: put(a, x, y, mix(r4.LENS, W[1], dy / 9), 0.004)
        put(a, cx - 3, 77, W[3], 0); put(a, cx - 2, 77, W[3], 0)
    for x in range(24, 27): put(a, x, 76, aro[1], 0.004)
    for x in list(range(4, 11)) + list(range(40, 47)):
        put(a, x, 76, aro[1], 0.004); put(a, x, 77, aro[2], 0.004)

if __name__ == '__main__':
    f1 = r5.fez(1); meia_lua(f1, r4.BLACK)
    f2 = r5.fez(2); meia_lua(f2, r4.GOLD)
    p = {'lime_1': palha(1), 'lime_2': palha(2), 'black_1': cartola(1), 'black_2': cartola(2), 'purple_ml1': f1, 'purple_ml2': f2}
    for n, a in p.items(): Image.fromarray(a.astype(np.uint8), 'RGBA').save(f'{OUT}/{n}.png')
    prancha(BODY, [('1.1  palha: aba no topo', p['lime_1']), ('1.2  palha: aba na lateral', p['lime_2']),
                   ('2.1  cartola: aba no topo', p['black_1']), ('2.2  cartola: aba na lateral', p['black_2'])],
            _f(26), S=6).save(f'{OUT}/prancha6a.png')
    prancha(BODY, [('3.1  fez: meia-lua preta', f1), ('3.2  fez: meia-lua dourada', f2)], _f(26), S=6).save(f'{OUT}/prancha6b.png')
