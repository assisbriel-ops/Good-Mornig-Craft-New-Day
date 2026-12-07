"""Rodada 8: capacete de ciclista (lima) sem as 2 listras finas; lima principal + preto e branco das las GM."""
import math, numpy as np
from PIL import Image
from arreios import *
from gm_tools import _f
from cubo import prancha
import rodada4 as r4, rodada6 as r6, rodada7 as r7

BK, LI, BLU = r4.BK, r6.LI, r7.BLU
VENTS = (5, 10, 15, 21, 26)

def fundo_de(x0, x):
    if x0 == 96: return 45
    if x0 == 32: return 40
    if x0 == 64: return 40 + round(5 * ((x - 64) / 31) ** 2)
    return 40 + round(5 * ((31 - x) / 31) ** 2)

def casco(pinta_topo=None, pinta_lado=None):
    """capacete do ciclista aprovado, sem as listras finas. pinta_*(u|x, v|y, cor_lima) -> cor."""
    a = novo()
    for v in range(32):
        for u in range(32):
            d = min(1, math.hypot((u - 15.5) / 16, (v - 16) / 16))
            c = mix(LI[5], LI[3], d ** 1.5)
            if pinta_topo: c = pinta_topo(u, v, c, d)
            put(a, 32 + u, v, c, 0.005)
    for (x0, x1) in SIDES:
        for x in range(x0, x1):
            f = fundo_de(x0, x)
            for y in range(32, f):
                c = mix(LI[4], LI[2], (y - 32) / max(1, f - 33))
                if pinta_lado: c = pinta_lado(x0, x, y, c, f)
                put(a, x, y, c, 0.005)
            put(a, x, f, BK[1], 0.004); put(a, x, f + 1, BK[1], 0.004)
    return a

def respiros(a, borda=True, pula=None):
    for uc in VENTS:
        for v in range(3, 29):
            if pula and any(pula(uc + k, v) for k in (-1, 0, 1, 2)): continue
            if (uc in (5, 26)) and (v < 7 or v > 24): continue
            put(a, 32 + uc, v, BK[1], 0.004); put(a, 32 + uc + 1, v, BK[2], 0.004)
            if borda:
                put(a, 32 + uc - 1, v, dl(a[v, 32 + uc - 1, :3], 0.04), 0.004)
                put(a, 32 + uc + 2, v, dl(a[v, 32 + uc + 2, :3], -0.06), 0.004)
        for y in range(32, 36):
            put(a, 32 + uc, y, BK[1], 0.004); put(a, 32 + uc + 1, y, BK[2], 0.004)
            put(a, 96 + (31 - uc - 1), y, BK[1], 0.004); put(a, 96 + (31 - uc), y, BK[2], 0.004)

def acessorios(a):
    for y in range(41, 47):          # rodinha de regulagem atras
        for x in range(108, 116):
            if math.hypot(x - 111.5, y - 44) > 3.4: continue
            put(a, x, y, BK[2] if (x + y) % 2 else BK[4], 0.004)
    for cx in (16, 80):              # tirinhas
        for y in range(41, 56): put(a, cx, y, BK[2], 0.004); put(a, cx + 1, y, BK[1], 0.004)
        for y in range(53, 56):
            for x in range(cx - 1, cx + 3): put(a, x, y, BK[3], 0.004)
    for x in range(4, 47):           # oculos esportivos (iguais ao aprovado)
        for y in (76, 77): put(a, x, y, BK[2] if y == 76 else BK[1], 0.004)
    for y in range(72, 84):
        for x in range(8, 43):
            dx = (x - 25) / 17.5; dy = (y - 77.5) / 5.6
            if dx * dx + dy ** 4 > 1: continue
            if 23 <= x <= 27 and y >= 82: continue
            if y == 72 or (dx * dx + dy ** 4 > 0.86 and y < 77): put(a, x, y, BK[3], 0.004)
            else: put(a, x, y, mix(BLU[3], BLU[0], (y - 73) / 10), 0.004)
    for (x, y) in [(13, 74), (14, 74), (15, 74), (31, 74), (32, 74)]: put(a, x, y, mix(W[3], BLU[3], 0.4), 0)
    return a

# ---- 1: faixa branca larga no meio, frente a tras ----
def faixa_branca():
    def topo(u, v, c, d):
        if 13 <= u <= 18: return mix(W[3], W[0], d ** 1.5)
        return c
    def lado(x0, x, y, c, f):
        if x0 in (32, 96):
            u = x - x0 if x0 == 32 else 31 - (x - x0)
            if 13 <= u <= 18: return mix(W[2], W[0], (y - 32) / max(1, f - 33))
        return c
    a = casco(topo, lado); respiros(a); return acessorios(a)

# ---- 2: bicolor, traseira preta em diagonal ----
def bicolor():
    def lim_topo(u): return 12 + 3 * abs(u - 15.5) / 15.5          # v: atras da linha = preto
    def topo(u, v, c, d):
        b = lim_topo(u)
        if v < b - 0.5: return mix(BK[5], BK[3], d ** 1.5)
        if v < b + 0.5: return LI[5]
        return c
    def lado(x0, x, y, c, f):
        t = (y - 32) / max(1, f - 33)
        if x0 == 96: return mix(BK[4], BK[2], t)
        if x0 == 32: return c
        z = (x - 64) if x0 == 64 else (31 - (x - 0))                  # 0 = frente, 31 = tras
        b = 31 - 15 + (y - 32) * 1.6                                  # linha desce para tras
        if z > b + 0.5: return mix(BK[4], BK[2], t)
        if z > b - 0.5: return LI[5]
        return c
    a = casco(topo, lado); respiros(a); return acessorios(a)

# ---- 3: flecha (chevron) branca com sombra preta, apontando para a frente ----
def flecha():
    def ch(u): return 23 - 0.62 * abs(u - 15.5)                     # v do bico da flecha
    def topo(u, v, c, d):
        k = v - ch(u)
        if -2 <= k < 2: return mix(W[3], W[1], d)
        if -3 <= k < -2: return BK[3]
        return c
    def lado(x0, x, y, c, f):
        if x0 in (32, 96): return c
        z = (x - 64) if x0 == 64 else (31 - x)                        # 0 = frente
        zc = (31 - ch(0)) + (y - 32) * 0.9                            # continua a flecha descendo para tras
        k = z - zc
        if -2 <= k < 2: return mix(W[2], W[0], (y - 32) / max(1, f - 33))
        if 2 <= k < 3: return BK[3]
        return c
    a = casco(topo, lado); respiros(a, pula=lambda u, v: -4 <= v - ch(u) < 3); return acessorios(a)

if __name__ == '__main__':
    atual = np.array(Image.open(f'{REPO}/proximas/1.21.6/assets/minecraft/textures/entity/equipment/happy_ghast_body/lime_harness.png')).astype(float)
    p = {'lime_1': faixa_branca(), 'lime_2': bicolor(), 'lime_3': flecha()}
    for n, a in p.items(): Image.fromarray(a.astype(np.uint8), 'RGBA').save(f'{OUT}/{n}.png')
    prancha(r6.BODY, [('atual', atual), ('1  faixa branca larga', p['lime_1']),
                      ('2  bicolor: traseira preta', p['lime_2']), ('3  flecha branca', p['lime_3'])],
            _f(26), S=6).save(f'{OUT}/prancha8.png')
