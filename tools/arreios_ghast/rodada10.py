"""Rodada 10: preto (quepe de policia / xerife) e rosa (bandana hippie + oculos John Lennon)."""
import math, numpy as np
from PIL import Image
from arreios import *
from gm_tools import _f
from cubo import prancha
import rodada4 as r4, rodada6 as r6, rodada7 as r7

BK = r4.BK
SV = [C(h) for h in ['#727272', '#909090', '#B3B3B3', '#DDDDDD']]   # la cinza-clara GM + la branca GM (prata)
GR_ = [C(h) for h in ['#3F3F3F', '#4F4F4F', '#5D5D5D', '#6D6D6D']]  # la cinza GM
GRN = [C(h) for h in ['#4C5B0F', '#687A13', '#7C9215']]             # la lima GM escura (folhinhas)

def topo_domo(a, rmp, gr=0.006, cx=15.5, cy=16):
    for v in range(32):
        for u in range(32):
            d = min(1, math.hypot((u - cx) / 16, (v - cy) / 16))
            put(a, 32 + u, v, mix(rmp[-1], rmp[1], d ** 1.5), gr)

def lados(a, y0, y1, fn):
    for (x0, x1) in SIDES:
        for x in range(x0, x1):
            for y in range(y0, y1): put(a, x, y, fn(x, y, x0), 0.006)

# ======================= PRETO =======================
def quepe():
    """quepe de policia: copa preta, faixa xadrez, pala brilhante cobrindo a sobrancelha, distintivo prata."""
    a = novo()
    K = [BK[1], BK[2], BK[3], BK[4], BK[5]]
    topo_domo(a, K)
    for u in range(32): put(a, 32 + u, 0, BK[1], 0.004); put(a, 32 + u, 31, BK[1], 0.004)
    lados(a, 32, 37, lambda x, y, x0: mix(BK[4], BK[2], (y - 32) / 4))
    # faixa xadrez (cinza-clara / preta), 2 linhas de quadradinhos 2x2
    lados(a, 37, 41, lambda x, y, x0: SV[1] if ((x // 2) + ((y - 37) // 2)) % 2 == 0 else BK[1])
    lados(a, 41, 42, lambda x, y, x0: BK[0])
    # pala na frente: cobre a sobrancelha (linhas 42-44), brilho em cima
    for x in range(32, 64):
        k = abs(x - 47.5)
        if k < 15.5:
            put(a, x, 42, BK[5] if 4 < k < 12 else BK[3], 0.004)
            put(a, x, 43, BK[2], 0.004)
        if k < 13: put(a, x, 44, BK[0], 0.004)
    # distintivo (escudo prata) na frente, centro
    for y in range(32, 41):
        for x in range(44, 52):
            dx = abs(x - 47.5); r = y - 32
            if r <= 5 and dx > 3.6: continue
            if r > 5 and dx > 3.6 - (r - 5) * 1.2: continue
            c = SV[3] if (x + y) % 5 == 0 else (SV[2] if dx < 2 else SV[1])
            if r == 0: c = SV[3]
            put(a, x, y, c, 0.004)
    put(a, 47, 35, G[1], 0); put(a, 48, 35, G[1], 0); put(a, 47, 36, G[0], 0); put(a, 48, 36, G[0], 0)
    # oculos aviador espelhado (aro dourado, lente fume)
    r4.lentes(a, 'quadrado', r4.BLACK, BK[2])   # oculos do xerife (aprovado 06-12)
    return a

def xerife():
    """chapeu de xerife sem aba: copa com vinco no meio, fita de couro, estrela dourada na frente."""
    a = novo()
    for v in range(32):
        for u in range(32):
            d = min(1, math.hypot((u - 15.5) / 16, (v - 16) / 16))
            c = mix(BK[5], BK[2], d ** 1.5)
            k = abs(u - 15.5)
            if k < 1.5 and 4 < v < 28: c = BK[1]                       # vinco central
            elif 1.5 <= k < 3 and 4 < v < 28: c = dl(c, 0.05 if u > 15.5 else -0.03)
            put(a, 32 + u, v, c, 0.006)
    lados(a, 32, 38, lambda x, y, x0: mix(BK[4], BK[2], (y - 32) / 5))
    # fita marrom (couro, la marrom GM) com fivelinha dourada na lateral
    BR = [C(h) for h in ['#5D360B', '#7F460E', '#955D20']]   # la marrom GM
    lados(a, 38, 41, lambda x, y, x0: BR[2] if y == 38 else (BR[1] if y == 39 else BR[0]))
    for y in range(38, 41):
        for x in (74, 75, 76): put(a, x, y, G[2] if y == 38 else G[1], 0.004)
    lados(a, 41, 42, lambda x, y, x0: BK[1])
    # estrela de 5 pontas dourada na frente (9x9)
    cx, cy = 47.5, 36.6
    for y in range(31, 42):
        for x in range(41, 55):
            ang = math.atan2(y - cy, x - cx) + math.pi / 2
            rr = math.hypot(x - cx, y - cy)
            lim = 1.9 + 2.9 * max(0, math.cos(2.5 * ((ang % (2 * math.pi / 5)) - math.pi / 5) * 2 / 2)) ** 3 if False else 1.9 + 3.0 * (abs(((ang / (2 * math.pi / 5)) % 1) - 0.5) * 2) ** 2
            if y >= 32 and rr <= lim:
                put(a, x, y, G[3] if (y - cy) < -0.5 and x < cx + 1 else (G[2] if rr < lim - 1 else G[0]), 0.004)
    # oculos escuros quadrados pretos
    r4.lentes(a, 'quadrado', r4.BLACK, BK[2])
    return a

# ======================= ROSA =======================
def flor(a, x, y, petala, miolo):
    for dx, dy in ((0, -1), (-1, 0), (1, 0), (0, 1)): put(a, x + dx, y + dy, petala, 0.004)
    put(a, x, y, miolo, 0)

def bandana(var):
    """lenco amarrado cobrindo a cabeca, no atras + pontas caindo; estampa florida (1) ou bandana classica (2)."""
    a = novo()
    base = [P[0], P[1], P[2], P[4], P[5]]
    topo_domo(a, base, 0.007, cy=13)
    lados(a, 32, 41, lambda x, y, x0: mix(P[3], P[1], (y - 32) / 8))
    lados(a, 41, 42, lambda x, y, x0: P[0])
    def estampa(pts):
        for (x, y) in pts:
            if var == 1:
                flor(a, x, y, W[2] if (x * 7 + y) % 3 else Y[5], Y[2] if (x * 7 + y) % 3 else P[0])
                put(a, x + 2, y + 1, GRN[2], 0.004)
            else:
                for dx, dy in ((0, 0), (1, 0), (0, 1)): put(a, x + dx, y + dy, P[0], 0.004)   # gotinha paisley
                put(a, x + 1, y + 1, W[2], 0); put(a, x - 1, y - 1, W[1], 0)
    pts = []
    for j, v in enumerate(range(3, 31, 6)):
        for u in range((j % 2) * 3 + 2, 31, 6): pts.append((32 + u, v))
    for (x0, x1) in SIDES:
        for j, y in enumerate((34, 38)):
            for x in range(x0 + 2 + (j % 2) * 3, x1 - 1, 6): pts.append((x, y))
    estampa(pts)
    if var == 2:   # borda classica da bandana: filete claro + pontinhos, na barra
        lados(a, 39, 40, lambda x, y, x0: W[1] if x % 3 else P[0])
        for u in range(32): put(a, 32 + u, 1, W[1] if u % 3 else P[1], 0.004); put(a, 32 + u, 30, W[1] if u % 3 else P[1], 0.004)
    # no atras (centro das costas) + 2 pontas caindo
    for y in range(36, 44):
        for x in range(108, 116):
            if math.hypot(x - 111.5, y - 40) <= 3.6: put(a, x, y, P[3] if y < 39 else P[1], 0.006)
    for (sx, d) in ((109, -1), (114, 1)):
        for i, y in enumerate(range(44, 56)):
            w = 3 if i < 9 else 2
            for k in range(w):
                x = sx + d * (i // 3) + k * d
                put(a, x, y, P[2] if k == 0 else P[1], 0.006)
    # oculos John Lennon: redondos pequenos, aro fino dourado
    lens = mix(P[4], W[3], 0.35) if var == 1 else mix(CIT[3], W[3], 0.35)
    for cx in (18, 32):
        for y in range(72, 84):
            for x in range(cx - 6, cx + 6):
                r = math.hypot(x - (cx - 0.5), y - 77.5)
                if r > 4.6: continue
                if r > 3.7: put(a, x, y, G[2] if y < 77 else G[0], 0.004)
                else: put(a, x, y, mix(lens, W[1], max(0, y - 75) / 8), 0.004)
        put(a, cx - 2, 76, W[3], 0)
    for x in range(22, 28): put(a, x, 76 if x in (22, 27) else 75, G[1], 0.004)
    for x in list(range(4, 14)) + list(range(36, 47)): put(a, x, 77, G[0], 0.004)
    return a

if __name__ == '__main__':
    p = {'black_1': quepe(), 'black_2': xerife(), 'pink_1': bandana(1), 'pink_2': bandana(2)}
    for n, a in p.items(): Image.fromarray(a.astype(np.uint8), 'RGBA').save(f'{OUT}/{n}.png')
    prancha(r6.BODY, [('1.1  preto: quepe de policia', p['black_1']), ('1.2  preto: xerife', p['black_2']),
                      ('2.1  rosa: bandana florida + Lennon', p['pink_1']), ('2.2  rosa: bandana classica + Lennon', p['pink_2'])],
            _f(26), S=6).save(f'{OUT}/prancha10.png')
