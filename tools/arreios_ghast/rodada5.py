import math, numpy as np
from PIL import Image
from arreios import *
from gm_tools import _f
from cubo import prancha
import rodada4 as r4

GW, LW, BK = r4.GW, r4.LW, r4.BK
PU = [C(h) for h in ['#4E289D', '#6039B1', '#734AC6', '#8261D5', '#8A6BD8', '#9875DF']]   # la roxa GM
# cinza escuro: la cinza GM descida em direcao a la preta GM
DK = [mix(BK[2], GW[0], 0.5), GW[0], GW[1], GW[2], GW[3], GW[4]]
# cinza-claro: la cinza-clara GM do meio para cima + la branca GM no topo
LT = [LW[1], LW[2], LW[3], LW[4], LW[5], mix(LW[5], W[0], 0.5)]

def detetive_escuro():
    r4.GW = DK; a = r4.detetive(); r4.GW = GW; return a

def boina_clara():
    r4.GW = LT; a = r4.boina(); r4.GW = GW
    a[64:96, 0:64] = 0
    r4.lentes(a, 'quadrado', r4.BLACK, r4.LENS)
    return a

def fez(var):
    a = novo()
    borla = [BK[5], BK[3], BK[1]] if var == 1 else [G[3], G[2], G[0]]
    # topo: roxo, botao no meio
    for v in range(32):
        for u in range(32):
            d = min(1, math.hypot((u - 15.5) / 17, (v - 15.5) / 17))
            put(a, 32 + u, v, mix(PU[5], PU[3], d ** 1.4), 0.006)
    for v in range(14, 18):
        for u in range(14, 18):
            put(a, 32 + u, v, borla[0] if (u + v) < 31 else borla[1], 0.004)
    # lados: roxo alto (32..45), filete escuro na base
    for (x0, x1) in SIDES:
        for x in range(x0, x1):
            for y in range(32, 40): put(a, x, y, mix(PU[4], PU[2], (y - 32) / 7), 0.006)
            put(a, x, 40, PU[1], 0.006); put(a, x, 41, PU[0], 0.006)
    # cordao: do botao ate a borda esquerda (u=0) em v=8, depois desce a lateral esquerda em x=8
    for u in range(0, 15):
        v = round(8 + (u / 14) * 7)
        put(a, 32 + u, v, borla[1], 0.004); put(a, 32 + u, v + 1, mix(PU[2], PU[1], 0.5), 0.004)  # sombrinha
    for y in range(32, 41):
        put(a, 8, y, borla[1], 0.004); put(a, 9, y, mix(PU[1], PU[2], 0.5) if y < 46 else PU[0], 0.004)
    # borla: no + franja que abre para baixo
    for y in range(40, 43):
        for x in range(6, 11): put(a, x, y, borla[0] if y == 40 else borla[1], 0.004)
    for y in range(43, 55):
        w = 2 + (y - 43) * 0.35
        for x in range(4, 14):
            dx = x - 8.5
            if abs(dx) > w: continue
            if y == 54 and x % 2: continue
            c = borla[0] if dx < -w / 3 else (borla[1] if dx < w / 3 else borla[2])
            if x % 2 == 0: c = mix(c, borla[2], 0.3)
            put(a, x, y, c, 0.004)
    if var == 1: r4.lentes(a, 'redondo', r4.BLACK, r4.LENS)
    else: r4.lentes(a, 'oval', r4.GOLD, r4.LENS, hastes=False)
    return a

if __name__ == '__main__':
    body = np.array(Image.open(f'{REPO}/proximas/1.21.6/assets/minecraft/textures/entity/ghast/happy_ghast.png').convert('RGBA')).astype(float)
    p = {'gray': detetive_escuro(), 'light_gray': boina_clara(), 'purple_1': fez(1), 'purple_2': fez(2)}
    for n, a in p.items(): Image.fromarray(a.astype(np.uint8), 'RGBA').save(f'{OUT}/{n}.png')
    prancha(body, [('cinza: detetive mais escuro', p['gray']), ('cinza-claro: boina clara + óculos quadrados', p['light_gray']),
                   ('1  roxo: fez, borla preta', p['purple_1']), ('2  roxo: fez, borla dourada', p['purple_2'])],
            _f(26), S=6).save(f'{OUT}/prancha5.png')
