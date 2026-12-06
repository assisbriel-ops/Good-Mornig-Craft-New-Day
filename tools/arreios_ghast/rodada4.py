import math, numpy as np
from PIL import Image
from arreios import *
from gm_tools import _f
from cubo import prancha
import rodada2 as r2, rodada3 as r3

R, FUR = r2.R, r2.FUR
GW = [C(h) for h in ['#3F3F3F', '#4F4F4F', '#5D5D5D', '#6D6D6D', '#777777', '#7E7E7E']]   # la cinza GM
LW = [C(h) for h in ['#727272', '#808080', '#909090', '#9C9C9C', '#A8A8A8', '#B3B3B3']]   # la cinza-clara GM
BK = [C(h) for h in ['#1B1B1B', '#242424', '#2C2C2C', '#383838', '#464646', '#525252']]   # la preta GM
LENS = mix(W[3], LB, 0.12)

# ---------- vermelho: ponta caindo pela lateral direita ----------
def gorro2():
    a = novo()
    for v in range(32):
        for u in range(32):
            d = min(1, math.hypot((u - 15.5) / 17, (v - 15.5) / 17))
            put(a, 32 + u, v, mix(R[4], R[2], d ** 1.4), 0.008)
    for (x0, x1) in SIDES:
        for x in range(x0, x1):
            for y in range(32, 37): put(a, x, y, mix(R[3], R[2], (y - 32) / 4), 0.008)
            put(a, x, 36, R[1], 0.006)
            for y in range(37, 45):
                i = 2 if y < 39 else (1 if y < 42 else 0)
                if (x * 3 + y) % 7 == 0 and 38 < y < 44: i = max(0, i - 1)
                put(a, x, y, FUR[i], 0.012)
            if (x * 5) % 3: put(a, x, 45, FUR[0], 0.012)
    # no topo: a ponta sai do meio e vai ate a borda direita (u=31), em v 6..17
    for u in range(10, 32):
        t = (u - 10) / 21
        vc = 12 - 1 * t; w = 8 - 2 * t
        for v in range(32):
            s = v - vc
            if abs(s) > w: continue
            k = (s / w + 1) / 2
            put(a, 32 + u, v, R[0] if k > 0.88 else mix(R[5], R[1], k ** 1.3), 0.008)
        put(a, 32 + u, int(vc + w + 1), mix(R[1], R[2], 0.4), 0.006)   # sombra de contato
    # na lateral direita (x64..96, u = 31 - v): a ponta desce por cima do pelo
    # v 6..17 no topo -> u 14..25 -> x 78..89
    cx0 = 85.0
    for y in range(32, 50):
        t = (y - 32) / 17
        cx = cx0 + 1.5 * t; w = 6.0 - 2.5 * t
        for x in range(64, 96):
            s = x - cx
            if abs(s) > w: continue
            k = (s / w + 1) / 2
            put(a, x, y, R[0] if k > 0.85 else mix(R[4], R[1], k ** 1.3 * 0.9 + t * 0.15), 0.008)
        put(a, int(cx + w + 1), y, R[0], 0.006)   # sombra no pelo/copa
    # pompom no fim
    pc = (86.5, 54.0)
    for y in range(45, 64):
        for x in range(77, 96):
            rr = math.hypot(x - pc[0], y - pc[1])
            if rr > 7.4: continue
            if rr > 6.6 and (x + y) % 2: continue
            lz = (x - pc[0]) + (y - pc[1])
            c = mix(FUR[2], W[3], 0.6) if lz < -4 else (FUR[2] if lz < 1 else (FUR[1] if lz < 5 else FUR[0]))
            put(a, x, y, c, 0.012)
    r3.oculos_redondos(a)
    return a

# ---------- helpers ----------
def tweed(a, x, y, rmp, base=3):
    """xadrez de tweed: linhas a cada 4 px, cruzamento mais escuro, grao forte."""
    c = rmp[base]
    k = (x % 4 == 0) + (y % 4 == 0)
    if k: c = mix(c, rmp[max(0, base - 1)], 0.45 * k)
    elif (x + y) % 2 == 0: c = mix(c, rmp[min(len(rmp) - 1, base + 1)], 0.35)
    put(a, x, y, c, 0.008)

def lentes(a, forma, aro, lente=None, cxs=(17, 33), hastes=True, arow=None):
    for cx in cxs:
        for y in range(72, 84):
            for x in range(cx - 7, cx + 7):
                dx, dy = x - (cx - 0.5), y - 77.5
                if forma == 'redondo':
                    r = math.hypot(dx, dy); fora = r > 5.9; borda = r > 4.9
                elif forma == 'oval':
                    e = (dx / 5.2) ** 2 + (dy / 3.6) ** 2; fora = e > 1; borda = e > 0.55
                else:  # quadrado grosso
                    fora = abs(dx) > 6.6 or abs(dy) > 4.8 or (abs(dx) > 5.6 and abs(dy) > 3.8)
                    borda = abs(dx) > 4.6 or abs(dy) > 2.8 or (abs(dx) > 3.6 and abs(dy) > 1.8)
                if fora: continue
                if borda: put(a, x, y, aro[0] if dy < -1 else (aro[1] if dy < 2 else aro[2]), 0.005)
                elif lente is not None: put(a, x, y, mix(lente, W[1], max(0, dy + 2) / 10), 0.004)
        if lente is not None: put(a, cx - 3, 75, W[3], 0); put(a, cx - 2, 75, W[3], 0); put(a, cx - 3, 76, W[3], 0)
    if len(cxs) == 2:
        for x in range(23, 28): put(a, x, 76, aro[1], 0.004)
    if hastes:
        for x in list(range(4, 11)) + list(range(40, 47)):
            put(a, x, 76, aro[1], 0.004); put(a, x, 77, aro[2], 0.004)

GOLD = (G[3], G[2], G[0]); BLACK = (BK[4], BK[3], BK[1])

def faixa_lados(a, y0, y1, cor_fn):
    for (x0, x1) in SIDES:
        for x in range(x0, x1):
            for y in range(y0, y1): put(a, x, y, cor_fn(x, y, x0), 0.008)

# ---------- cinza ----------
def detetive():
    a = novo()
    for v in range(32):
        for u in range(32): tweed(a, 32 + u, v, GW, 4)
    for v in range(32): put(a, 47, v, GW[1], 0.006); put(a, 48, v, GW[5], 0.006)   # costura
    for u in range(32): put(a, 32 + u, 15, GW[1], 0.006); put(a, 32 + u, 16, GW[5], 0.006)
    for y in range(13, 19):
        for x in range(46, 50): put(a, x, y, GW[0] if (x in (46, 49) or y in (13, 18)) else GW[2], 0.004)  # botao
    for (x0, x1) in SIDES:
        for x in range(x0, x1):
            for y in range(32, 40): tweed(a, x, y, GW, 3 if y < 37 else 2)
            put(a, x, 40, GW[1], 0.006)
    # pala da frente (curta) e de tras (comprida)
    for x in range(32, 64):
        k = abs(x - 47.5)
        if k < 14: put(a, x, 41, GW[4], 0.006); put(a, x, 42, GW[2], 0.006)
        if k < 10: put(a, x, 43, GW[0], 0.006)
    mk = np.array(Image.open(f'{REPO}/proximas/1.21.6/assets/minecraft/textures/entity/equipment/happy_ghast_body/brown_harness.png'))[..., 3] > 0
    for y in range(41, 54):
        for x in list(range(0, 32)) + list(range(64, 128)):
            if mk[y, x]: tweed(a, x, y, GW, 3 if y < 48 else 2)
    for x in list(range(0, 32)) + list(range(64, 128)):
        for y in range(54, 0, -1):
            if a[y, x, 3] > 0 and y > 41: put(a, x, y, GW[1], 0.006); break
    for cx in (16, 80):   # cordinha das orelheiras
        for y in range(54, 59): put(a, cx, y, LW[3], 0.004)
        put(a, cx, 59, LW[1], 0.004)
    # monoculo dourado no olho direito do ghast + corrente
    lentes(a, 'redondo', GOLD, LENS, cxs=(33,), hastes=False)
    for i, (x, y) in enumerate([(39, 81), (40, 82), (41, 83), (42, 83), (43, 82), (44, 81), (45, 80), (46, 79)]):
        put(a, x, y, G[2] if i % 2 else G[0], 0)
    return a

def boina():
    a = novo()
    for v in range(32):
        for u in range(32): tweed(a, 32 + u, v, GW, 4 if v < 24 else 3)
    for v in range(8, 32): put(a, 47, v, GW[1], 0.006)
    for y in range(4, 8):
        for x in range(46, 50): put(a, x, y, GW[0] if y == 7 else GW[2], 0.004)
    for (x0, x1) in SIDES:
        for x in range(x0, x1):
            for y in range(32, 39): tweed(a, x, y, GW, 3 if y < 36 else 2)
    # pala da frente
    for x in range(32, 64):
        k = abs(x - 47.5)
        put(a, x, 39, GW[5], 0.006); put(a, x, 40, GW[3], 0.006)
        if k < 14: put(a, x, 41, GW[2], 0.006); put(a, x, 42, GW[1], 0.006)
        if k < 9: put(a, x, 43, GW[0], 0.006)
    for x in list(range(0, 32)) + list(range(64, 128)): put(a, x, 39, GW[1], 0.006)
    lentes(a, 'redondo', BLACK, LENS)
    return a

# ---------- cinza-claro ----------
def coco():
    a = novo()
    for v in range(32):
        for u in range(32):
            d = min(1, math.hypot((u - 15.5) / 16, (v - 16) / 16))
            put(a, 32 + u, v, mix(LW[5], LW[2], d ** 1.5), 0.006)
    faixa_lados(a, 32, 36, lambda x, y, x0: mix(LW[3], LW[2], (y - 32) / 3))
    faixa_lados(a, 36, 40, lambda x, y, x0: [BK[4], BK[3], BK[2], BK[1]][y - 36])
    # laco da fita na lateral esquerda (x0..32), perto de tras
    for y in range(36, 40):
        for x in range(4, 9): put(a, x, y, BK[5] if y == 36 else BK[3], 0.006)
    faixa_lados(a, 40, 41, lambda x, y, x0: LW[5])
    faixa_lados(a, 41, 43, lambda x, y, x0: LW[3] if y == 41 else LW[1])
    faixa_lados(a, 43, 44, lambda x, y, x0: LW[0])
    lentes(a, 'oval', GOLD, LENS, hastes=False)
    return a

def fedora():
    a = novo()
    for v in range(32):
        for u in range(32):
            d = min(1, math.hypot((u - 15.5) / 16, (v - 16) / 16))
            c = mix(LW[5], LW[2], d ** 1.5)
            if abs(u - 15.5) < 1.2 and 4 < v < 28: c = LW[1] if u < 16 else LW[4]   # vinco
            for px in (8, 23):                                                      # beliscadas da frente
                if math.hypot(u - px, v - 25) < 2.6: c = mix(c, LW[0], 0.45) if u < px else mix(c, LW[5], 0.4)
            put(a, 32 + u, v, c, 0.006)
    faixa_lados(a, 32, 36, lambda x, y, x0: mix(LW[3], LW[2], (y - 32) / 3))
    faixa_lados(a, 36, 39, lambda x, y, x0: [BK[4], BK[2], BK[1]][y - 36])
    for y in range(33, 39):   # peninha na lateral direita, branca da la GM
        for x in range(70, 74):
            if (x - 70) == (38 - y) // 2: put(a, x, y, W[2], 0.004); put(a, x + 1, y, W[0], 0.004)
    # aba: igual na frente, desce mais atras
    for (x0, x1) in SIDES:
        for x in range(x0, x1):
            put(a, x, 39, LW[5], 0.004)
            if x0 == 96: fundo = 45
            elif x0 == 32: fundo = 41
            elif x0 == 64: fundo = 41 + round(4 * ((x - 64) / 31) ** 2)
            else: fundo = 41 + round(4 * ((31 - x) / 31) ** 2)
            for y in range(40, fundo + 1): put(a, x, y, mix(LW[3], LW[1], (y - 40) / max(1, fundo - 40)), 0.006)
            put(a, x, fundo, LW[0], 0.006)
    lentes(a, 'quadrado', BLACK, LENS)
    return a

if __name__ == '__main__':
    body = np.array(Image.open(f'{REPO}/proximas/1.21.6/assets/minecraft/textures/entity/ghast/happy_ghast.png').convert('RGBA')).astype(float)
    p = {'red': gorro2(), 'gray_1': detetive(), 'gray_2': boina(), 'light_gray_1': coco(), 'light_gray_2': fedora()}
    for n, a in p.items(): Image.fromarray(a.astype(np.uint8), 'RGBA').save(f'{OUT}/{n}.png')
    prancha(body, [('vermelho: ponta caindo do lado', p['red']), ('1.1  cinza: detetive', p['gray_1']),
                   ('1.2  cinza: boina', p['gray_2'])], _f(26), S=6).save(f'{OUT}/prancha4a.png')
    prancha(body, [('2.1  cinza-claro: chapéu-coco', p['light_gray_1']),
                   ('2.2  cinza-claro: fedora', p['light_gray_2'])], _f(26), S=6).save(f'{OUT}/prancha4b.png')
