"""Rodada 12: rosa = bandana classica (r10 2.2) com oculos de coracao; azul-claro = hippie psicodelico, no novo."""
import math, numpy as np
from PIL import Image
from arreios import *
from gm_tools import _f
from cubo import prancha
import rodada4 as r4, rodada6 as r6, rodada7 as r7, rodada10 as r10

MG, BLU = r7.MG, r7.BLU
PU = [C(h) for h in ['#5B3C9A', '#6B48B3', '#8464D6', '#9A7CE7']]      # la roxa GM
LIM = [C(h) for h in ['#889E1E', '#9AB432', '#A5BC3D']]                 # la lima GM

def croma(c, k):
    l = oklab(np.array([c])); l[0, 1:] *= k; return rgb(l)[0]

# ---------------- oculos de coracao ----------------
def coracao(a, aro, lente):
    for cx in (17, 33):
        for y in range(72, 84):
            for x in range(cx - 8, cx + 8):
                X = (x - (cx - 0.5)) / 5.3; Y = -(y - 78.3) / 5.3
                f = (X * X + Y * Y - 1) ** 3 - X * X * Y ** 3
                if f > 0: continue
                X2, Y2 = X * 1.3, (Y + 0.12) * 1.3
                dentro = (X2 * X2 + Y2 * Y2 - 1) ** 3 - X2 * X2 * Y2 ** 3 <= 0
                if not dentro: put(a, x, y, aro[0] if y < 77 else aro[1], 0.004)
                else: put(a, x, y, mix(lente, W[2], max(0, y - 75) / 9), 0.004)
        put(a, cx - 4, 76, W[3], 0); put(a, cx - 3, 76, W[3], 0); put(a, cx - 4, 77, W[3], 0)
    for x in range(24, 27): put(a, x, 76, aro[0], 0.004)
    for x in list(range(4, 10)) + list(range(41, 47)): put(a, x, 76, aro[0], 0.004); put(a, x, 77, aro[1], 0.004)

def rosa(var):
    a = r10.bandana(2)
    a[64:90, :] = 0                                   # tira os Lennon
    if var == 1: coracao(a, (G[2], G[0]), mix(P[4], W[3], 0.3))       # aro dourado, lente rosa
    else: coracao(a, (MG[1], MG[0]), mix(P[5], W[3], 0.45))           # aro magenta, lente rosa-clara
    return a

# ---------------- hippie psicodelico ----------------
def pos3d(x, y):
    """texel -> (theta, r) sobre a cabeca: r cresce do centro do topo para baixo pelas laterais."""
    if 32 <= x < 64 and y < 32:
        X, Z, d = x - 32, y, 0
    else:
        u = x % 32; d = y - 32
        if x < 32: X, Z = 0, u
        elif x < 64: X, Z = u, 32
        elif x < 96: X, Z = 32, 32 - u
        else: X, Z = 32 - u, 0
    th = math.atan2(Z - 16, X - 16); r = math.hypot(X - 16, Z - 16) + d * 1.2
    return th, r, X, Z, d

def area_lenco(x, y): return (32 <= x < 64 and y < 32) or (32 <= y <= 42)

def pal_hippie():
    """azul-claro dominante em 5 valores + acentos da GM com croma contida."""
    azul = [mix(BLU[0], BK_, 0.0) for BK_ in [BLU[0]]] + [BLU[1], BLU[2], BLU[3], mix(BLU[3], W[3], 0.35)]
    ac = [croma(PU[2], 0.8), croma(MG[3], 0.7), croma(Y[4], 0.75), croma(LIM[1], 0.8)]
    return azul, ac

def psicodelico(var):
    a = novo(); azul, ac = pal_hippie()
    # sequencia de faixas: 2 azuis para cada acento (azul predomina ~70%)
    seq = [azul[0], azul[2], ac[0], azul[4], azul[1], ac[1], azul[3], azul[2], ac[2], azul[0], azul[3], ac[3], azul[4], azul[1]]
    for y in range(0, 43):
        for x in range(128):
            if not area_lenco(x, y): continue
            th, r, X, Z, d = pos3d(x, y)
            if var == 1:   # tie-dye em espiral, centro no topo
                f = th / (2 * math.pi) * 3 + r / 4.2
            else:          # ondas derretidas (marmorizado anos 60)
                f = (X + 4 * math.sin(Z / 4.5 + d / 3)) / 4.0 + 1.6 * math.sin((Z + d * 1.5) / 6 + X / 9)
            i = math.floor(f) % len(seq); t = f - math.floor(f)
            c = seq[i]
            if t > 0.78: c = mix(c, seq[(i + 1) % len(seq)], (t - 0.78) / 0.22 * 0.5)   # borda tingida, macia
            if d > 0: c = dl(c, -0.012 * d)                                               # sombra descendo
            put(a, x, y, c, 0.007)
    for (x0, x1) in SIDES:
        for x in range(x0, x1): put(a, x, 42, dl(a[42, x, :3], -0.06), 0)
    no_grosso(a, azul)
    # Lennon, lente rosada (aprovado)
    lens = mix(P[4], W[3], 0.35)
    for cx in (18, 32):
        for y in range(72, 84):
            for x in range(cx - 6, cx + 6):
                rr = math.hypot(x - (cx - 0.5), y - 77.5)
                if rr > 4.6: continue
                put(a, x, y, (G[2] if y < 77 else G[0]) if rr > 3.7 else mix(lens, W[1], max(0, y - 75) / 8), 0.004)
        put(a, cx - 2, 76, W[3], 0)
    for x in range(22, 28): put(a, x, 76 if x in (22, 27) else 75, G[1], 0.004)
    for x in list(range(4, 14)) + list(range(36, 47)): put(a, x, 77, G[0], 0.004)
    return a

def no_grosso(a, azul):
    """no grande nas costas; pontas largas (5 px) saindo para baixo e para os lados, em leque."""
    cx, cy = 111.5, 41
    for s in (-1, 1):
        for i in range(15):
            t = i / 14
            px = cx + s * (3 + i * 0.95); py = cy + 2 + i * 0.62          # ~33 graus abaixo da horizontal
            w = 5 - (2 if i > 11 else 0)
            for k in range(-w // 2 + 1, w // 2 + 2):
                x, y = int(round(px)), int(round(py + k))
                if not (96 <= x < 128): continue
                c = mix(azul[3], azul[1], (k + 2) / 5)
                if i % 5 == 2 and k == 0: c = azul[0]                     # dobrinha do tecido
                if i == 14 or (i > 11 and k == w // 2 + 1): c = azul[0]
                put(a, x, y, c, 0.006)
    for y in range(36, 47):                                                 # no por cima
        for x in range(106, 118):
            e = ((x - cx) / 4.6) ** 2 + ((y - cy) / 4.2) ** 2
            if e > 1: continue
            c = mix(azul[4], azul[1], (y - 37) / 9)
            if e > 0.7: c = azul[0]
            put(a, x, y, c, 0.006)

if __name__ == '__main__':
    p = {'pink_1': rosa(1), 'pink_2': rosa(2), 'light_blue_1': psicodelico(1), 'light_blue_2': psicodelico(2)}
    for n, a in p.items(): Image.fromarray(a.astype(np.uint8), 'RGBA').save(f'{OUT}/{n}.png')
    prancha(r6.BODY, [('1.1  rosa: coracao, aro dourado', p['pink_1']), ('1.2  rosa: coracao, aro magenta', p['pink_2']),
                      ('2.1  azul-claro: tie-dye espiral', p['light_blue_1']), ('2.2  azul-claro: ondas derretidas', p['light_blue_2'])],
            _f(26), S=6).save(f'{OUT}/prancha12.png')
