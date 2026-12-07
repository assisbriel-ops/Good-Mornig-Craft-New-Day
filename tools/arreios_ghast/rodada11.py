"""Rodada 11: rosa feminino (lenco de flores grandes + laco) e hippie (flower power) em outra cor."""
import math, numpy as np
from PIL import Image
from arreios import *
from gm_tools import _f
from cubo import prancha
import rodada4 as r4, rodada6 as r6, rodada7 as r7, rodada10 as r10

MG, OR, BLU, GRN = r7.MG, r7.OR, r7.BLU, r10.GRN
PK = [P[0], P[1], P[2], P[3], P[4], P[5]]                         # la rosa GM

def area(x, y):
    """onde o lenco existe: topo inteiro + 4 laterais ate a linha 41."""
    return (32 <= x < 64 and y < 32) or (32 <= y <= 41)

def lenco(base, sombra):
    a = novo()
    for v in range(32):
        for u in range(32):
            d = min(1, math.hypot((u - 15.5) / 16, (v - 14) / 16))
            put(a, 32 + u, v, mix(base, sombra, 0.55 * d ** 1.5), 0.007)
    for (x0, x1) in SIDES:
        for x in range(x0, x1):
            for y in range(32, 42): put(a, x, y, mix(base, sombra, 0.35 + 0.5 * (y - 32) / 9), 0.007)
            put(a, x, 41, sombra, 0.006)
    return a

def flor(a, cx, cy, R, n, pet, miolo, folha=None, gira=0.0):
    """flor grande pintada: n petalas arredondadas, luz em cima a esquerda, miolo 2x2+."""
    if folha:
        for (fx, fy) in ((cx + R * 0.9, cy + R * 0.6), (cx - R * 0.8, cy + R * 0.8)):
            for y in range(int(fy - 2), int(fy + 3)):
                for x in range(int(fx - 2), int(fx + 3)):
                    if math.hypot(x - fx, (y - fy) * 1.4) <= 2.1 and area(x, y):
                        put(a, x, y, folha[1] if y < fy else folha[0], 0.006)
    for y in range(int(cy - R - 1), int(cy + R + 2)):
        for x in range(int(cx - R - 1), int(cx + R + 2)):
            if not area(x, y): continue
            dx, dy = x - cx, y - cy; r = math.hypot(dx, dy); th = math.atan2(dy, dx) + gira
            borda = R * (0.72 + 0.28 * abs(math.cos(n * th / 2)))
            if r > borda: continue
            luz = -(dx + dy) / (2 * R)                                   # luz em cima a esquerda
            t = min(1, max(0, 0.5 + 0.5 * luz + 0.25 * (r / R)))
            c = mix(pet[0], pet[2], t)
            if 0.35 * R < r < 0.55 * R and abs(math.cos(n * th / 2)) < 0.25: c = pet[0]   # vinco entre petalas
            if r <= max(1.2, R * 0.28): c = miolo[0] if dx + dy > 0 else miolo[1]
            put(a, x, y, c, 0.004)

def espalha(a, pts, **kw):
    for (x, y, R, g) in pts: flor(a, x, y, R, gira=g, **kw)

TOP_BIG = [(39, 6, 5.5, 0.3), (55, 9, 6, 1.1), (44, 21, 6.5, 0.7), (59, 25, 4.5, 0.2), (33, 28, 4, 1.4)]
SIDE_BIG = [(5, 37, 4.5, 0.5), (20, 38, 4, 1.2), (40, 37, 4.5, 0.9), (56, 38, 4, 0.1), (70, 37, 4.5, 1.0),
            (86, 38, 4, 0.6), (101, 37, 4.5, 0.3), (118, 38, 4, 1.3)]

def laco(a, cor, sombra, miolo):
    """laco grande no alto da lateral direita (dir = x 64..96): 2 asas em triangulo, no no meio, 2 pontas."""
    cx, cy = 76, 35.5
    for x in range(cx - 10, cx + 11):
        dx = abs(x - cx)
        if dx < 2: continue
        h = 1 + (dx - 2) * 0.55
        for y in range(32, 42):
            dy = y - cy
            if abs(dy) > h + 0.3: continue
            borda = dx >= 9 or abs(dy) > h - 0.7
            luz = mix(cor, W[3], 0.25) if dy < -0.5 and dx < 6 else cor
            put(a, x, y, sombra if borda else luz, 0.004)
    for y in range(34, 38):
        for x in range(cx - 1, cx + 2): put(a, x, y, miolo if y in (34, 37) else sombra, 0.004)
    for i, y in enumerate(range(38, 47)):
        for s_ in (-1, 1):
            x = cx + s_ * (1 + i // 3)
            put(a, x, y, cor, 0.004); put(a, x + s_, y, sombra, 0.004)

def gatinho(a, aro, lente):
    """oculos gatinho: lente oval com a ponta de fora subindo."""
    for cx, lado in ((17, -1), (33, 1)):
        for y in range(70, 84):
            for x in range(cx - 8, cx + 8):
                dx, dy = x - (cx - 0.5), y - 78
                e = (dx / 5.6) ** 2 + (dy / 3.8) ** 2
                ponta = dx * lado > 2 and dy < -1 and dy > -4 - (dx * lado - 2) * 0.9 and dx * lado < 7.5
                if e > 1 and not ponta: continue
                if e > 0.55 or ponta: put(a, x, y, aro[0] if dy < 0 else aro[1], 0.004)
                else: put(a, x, y, mix(lente, W[2], max(0, dy + 1) / 8), 0.004)
        put(a, cx - 3, 77, W[3], 0); put(a, cx - 2, 77, W[3], 0)
    for x in range(23, 28): put(a, x, 77, aro[1], 0.004)
    for x in list(range(4, 10)) + list(range(41, 47)): put(a, x, 76, aro[1], 0.004)

def costas_no(a, cor, sombra):
    for y in range(36, 44):
        for x in range(108, 116):
            if math.hypot(x - 111.5, y - 40) <= 3.6: put(a, x, y, cor if y < 39 else sombra, 0.006)
    for (sx, d) in ((109, -1), (114, 1)):
        for i, y in enumerate(range(44, 56)):
            for k in range(3 if i < 9 else 2): put(a, sx + d * (i // 3) + k * d, y, cor if k == 0 else sombra, 0.006)

# ---- rosa 1.1: rosa clara, flores grandes rosa-escuro + laco ----
def rosa1():
    a = lenco(PK[5], PK[2])
    kw = dict(n=5, pet=(MG[0], MG[1], MG[3]), miolo=(Y[2], Y[5]), folha=(GRN[0], GRN[2]))
    espalha(a, TOP_BIG + [f for f in SIDE_BIG if not 62 <= f[0] < 92], **kw)
    laco(a, MG[3], MG[0], MG[1])
    gatinho(a, (MG[1], MG[0]), mix(PK[4], W[3], 0.3))
    return a

# ---- rosa 1.2: valor invertido, fundo magenta, flores grandes rosa-clara ----
def rosa2():
    a = lenco(MG[2], MG[0])
    kw = dict(n=5, pet=(PK[2], PK[4], PK[5]), miolo=(Y[2], Y[5]), folha=(GRN[0], GRN[2]))
    espalha(a, TOP_BIG + [f for f in SIDE_BIG if not 62 <= f[0] < 92], **kw)
    laco(a, PK[5], PK[2], PK[3])
    gatinho(a, (G[2], G[0]), mix(PK[4], W[3], 0.3))
    return a

# ---- hippie: flower power classico (margaridas retro) em azul-claro ----
def hippie():
    a = lenco(BLU[3], BLU[1])
    cores = [(OR[0], OR[1], OR[2]), (Y[1], Y[3], Y[5]), (PK[0], PK[2], PK[4]), (MG[1], MG[3], MG[5])]
    for i, (x, y, R, g) in enumerate(TOP_BIG + SIDE_BIG):
        pet = cores[i % 4]; mi = cores[(i + 1) % 4]
        flor(a, x, y, R + 0.5, 8, pet, (mi[0], mi[2]), gira=g)
    costas_no(a, BLU[2], BLU[0])
    # Lennon (aprovado no 2.1), lente rosada
    lens = mix(P[4], W[3], 0.35)
    for cx in (18, 32):
        for y in range(72, 84):
            for x in range(cx - 6, cx + 6):
                r = math.hypot(x - (cx - 0.5), y - 77.5)
                if r > 4.6: continue
                put(a, x, y, (G[2] if y < 77 else G[0]) if r > 3.7 else mix(lens, W[1], max(0, y - 75) / 8), 0.004)
        put(a, cx - 2, 76, W[3], 0)
    for x in range(22, 28): put(a, x, 76 if x in (22, 27) else 75, G[1], 0.004)
    for x in list(range(4, 14)) + list(range(36, 47)): put(a, x, 77, G[0], 0.004)
    return a

if __name__ == '__main__':
    p = {'pink_1': rosa1(), 'pink_2': rosa2(), 'light_blue_1': hippie()}
    for n, a in p.items(): Image.fromarray(a.astype(np.uint8), 'RGBA').save(f'{OUT}/{n}.png')
    prancha(r6.BODY, [('1.1  rosa: lenco de flores grandes + laco', p['pink_1']), ('1.2  rosa: fundo magenta, flores claras', p['pink_2']),
                      ('2.1  azul-claro: hippie flower power', p['light_blue_1'])], _f(26), S=6).save(f'{OUT}/prancha11.png')
