import math, numpy as np
from PIL import Image
from arreios import *
from gm_tools import _f
from cubo import prancha
import rodada4 as r4, rodada6 as r6

BK, LI = r4.BK, r6.LI
MG = [C(h) for h in ['#9D48A4', '#B45ABC', '#C872D0', '#D381DD', '#D78AE2', '#E096E9']]   # la magenta GM
RD = [C(h) for h in ['#A12525', '#B53131', '#C84848']]                                     # la vermelha GM
OR = [C(h) for h in ['#BC6320', '#D57A36', '#E59052']]                                     # la laranja GM
YE = [C(h) for h in ['#DA9C00', '#D9AD29', '#E4B937']]                                     # la amarela GM
CYN = [C(h) for h in ['#37966A', '#45AE7E', '#58C392']]                                    # la ciano GM
WH = [W[1], W[2], W[3]]
BLU = [C(h) for h in ['#346EBB', '#4381CE', '#5C95DB', '#78ABE9']]                         # la azul-clara GM
MASK = np.array(Image.open(f'{REPO}/proximas/1.21.6/assets/minecraft/textures/entity/equipment/happy_ghast_body/brown_harness.png'))[..., 3] > 0

def malha(c, x, y):
    """ponto de trico: V de 2 px, lado esquerdo mais claro."""
    return dl(c, 0.025 if x % 2 == 0 else -0.02) if (y % 2 == 0) else dl(c, 0.0 if x % 2 == 0 else -0.035)

# ---------------- gorro peruano (chullo) ----------------
def faixa_padrao(var, x, d):
    """cor da faixa d (0 = alto do gorro, crescendo para baixo) na coluna x."""
    if var == 1:   # faixas de zigue-zague
        zig = abs((x % 8) - 4); d = d % 22
        spec = [(MG[2], None, 2), (WH[2], None, 1), (MG[2], YE[2], 4), (CYN[1], None, 2), (MG[1], OR[1], 4),
                (WH[2], None, 1), (RD[1], None, 2), (MG[2], CYN[2], 4), (YE[1], None, 2)]
        i0 = 0
        for j, (base, alt, n) in enumerate(spec):
            if d < i0 + n or j == len(spec) - 1:
                k = d - i0
                if alt is not None and (zig == k or zig == k - 1): return alt
                return base
            i0 += n
    else:          # losangos
        seq = ['b', 'b', 'w', 'L', 'L', 'L', 'L', 'L', 'w', 'r', 'r', 'y', 'y', 'L2', 'L2', 'L2', 'L2', 'L2', 'w', 'b', 'b', 'o', 'o']
        e = seq[d % len(seq)]
        if e in ('L', 'L2'):
            k = d - seq.index(e); n = 5
            dx = abs(((x + (3 if e == 'L2' else 0)) % 6) - 3)
            dy = abs(k - 2)
            if dx + dy <= 1: return YE[2] if e == 'L' else CYN[2]
            if dx + dy == 2: return RD[2] if e == 'L' else OR[2]
            return MG[2]
        return {'b': MG[1], 'w': WH[2], 'r': RD[1], 'y': YE[1], 'o': OR[1]}[e]

def chullo(var):
    a = novo()
    # topo: aneis concentricos das faixas, ponta no centro
    for v in range(32):
        for u in range(32):
            d = 31 - int(max(abs(u - 15.5), abs(v - 15.5)) * 2)   # 0 no centro... inverte
            band = max(0, int(max(abs(u - 15.5), abs(v - 15.5))) - 4)
            c = faixa_padrao(var, u + v, band) if band > 0 else MG[3]
            put(a, 32 + u, v, malha(c, u, v), 0.006)
    # laterais + orelheiras (recorte do aviador)
    for x in range(128):
        for y in range(32, 54):
            if y < 40 or MASK[y, x]:
                c = faixa_padrao(var, x, 12 + (y - 32))
                if y >= 40 and not MASK[min(y + 1, 63), x]: c = MG[0]
                put(a, x, y, malha(c, x, y), 0.006)
    # pompom no topo (centro)
    for v in range(10, 22):
        for u in range(10, 22):
            r = math.hypot(u - 15.5, v - 15.5)
            if r > 5.4: continue
            if r > 4.6 and (u + v) % 2: continue
            lz = (u - 15.5) + (v - 15.5)
            c = [YE[2], OR[2], RD[2]][0 if lz < -2 else (1 if lz < 3 else 2)] if var == 1 else [WH[2], MG[4], MG[2]][0 if lz < -2 else (1 if lz < 3 else 2)]
            put(a, 32 + u, v, c, 0.01)
    # trancinhas nas orelheiras + pompinha na ponta
    for cx in (16, 80):
        for y in range(54, 60):
            put(a, cx - 1, y, [YE[1], RD[1]][(y) % 2], 0.004); put(a, cx, y, [RD[1], CYN[1]][(y) % 2], 0.004)
        for y in range(59, 64):
            for x in range(cx - 3, cx + 3):
                if math.hypot(x - (cx - 0.5), y - 61) > 2.8: continue
                put(a, x, y, (YE[2] if var == 1 else WH[2]) if (x - cx) + (y - 61) < 0 else (OR[1] if var == 1 else MG[3]), 0.01)
    if var == 1: r4.lentes(a, 'redondo', r4.BLACK, r4.LENS)
    else: r4.lentes(a, 'oval', r4.GOLD, r4.LENS, hastes=False)
    return a

# ---------------- capacete de ciclista ----------------
def ciclista(var):
    a = novo()
    acc = [BK[3], BK[1]] if var == 1 else [BLU[2], BLU[0]]
    for v in range(32):
        for u in range(32):
            d = min(1, math.hypot((u - 15.5) / 16, (v - 16) / 16))
            put(a, 32 + u, v, mix(LI[5], LI[3], d ** 1.5), 0.005)
    # respiros compridos frente-tras (5), fundo preto, borda de luz
    for uc in (5, 10, 15, 21, 26):
        for v in range(3, 29):
            if (uc in (5, 26)) and (v < 7 or v > 24): continue
            put(a, 32 + uc, v, BK[1], 0.004); put(a, 32 + uc + 1, v, BK[2], 0.004)
            put(a, 32 + uc - 1, v, LI[5], 0.004); put(a, 32 + uc + 2, v, LI[2], 0.004)
    # faixa de destaque no meio do topo
    for v in range(32):
        put(a, 32 + 13, v, acc[0], 0.004); put(a, 32 + 18, v, acc[0], 0.004)
    # laterais: casco ate 40 (frente) / 45 (costas), respiros saindo pela frente e por tras
    for (x0, x1) in SIDES:
        for x in range(x0, x1):
            if x0 == 96: fundo = 45
            elif x0 == 32: fundo = 40
            elif x0 == 64: fundo = 40 + round(5 * ((x - 64) / 31) ** 2)
            else: fundo = 40 + round(5 * ((31 - x) / 31) ** 2)
            for y in range(32, fundo): put(a, x, y, mix(LI[4], LI[2], (y - 32) / max(1, fundo - 33)), 0.005)
            put(a, x, fundo, acc[1], 0.004); put(a, x, fundo + 1, BK[1], 0.004)
    for uc in (5, 10, 15, 21, 26):   # respiros na frente e atras
        for y in range(32, 36):
            put(a, 32 + uc, y, BK[1], 0.004); put(a, 32 + uc + 1, y, BK[2], 0.004)
            put(a, 96 + (31 - uc - 1), y, BK[1], 0.004); put(a, 96 + (31 - uc), y, BK[2], 0.004)
    # regulagem atras (rodinha)
    for y in range(41, 47):
        for x in range(108, 116):
            if math.hypot(x - 111.5, y - 44) > 3.4: continue
            put(a, x, y, BK[2] if (x + y) % 2 else BK[4], 0.004)
    # tirinhas pretas descendo
    for cx in (16, 80):
        for y in range(41, 56): put(a, cx, y, BK[2], 0.004); put(a, cx + 1, y, BK[1], 0.004)
        for y in range(53, 56):
            for x in range(cx - 1, cx + 3): put(a, x, y, acc[0] if y == 53 else BK[3], 0.004)
    # oculos esportivos: lente unica envolvente espelhada
    for x in range(4, 47):
        for y in (76, 77): put(a, x, y, BK[2] if y == 76 else BK[1], 0.004)
    lens_top = BLU[3] if var == 1 else MG[4]
    lens_bot = BLU[0] if var == 1 else BLU[1]
    for y in range(72, 84):
        for x in range(8, 43):
            dx = (x - 25) / 17.5; dy = (y - 77.5) / 5.6
            if dx * dx + dy ** 4 > 1: continue
            if 23 <= x <= 27 and y >= 82: continue
            if y == 72 or (dx * dx + dy ** 4 > 0.86 and y < 77): put(a, x, y, acc[0] if y == 72 else BK[3], 0.004)
            else: put(a, x, y, mix(lens_top, lens_bot, (y - 73) / 10), 0.004)
    for (x, y) in [(13, 74), (14, 74), (15, 74), (31, 74), (32, 74)]: put(a, x, y, mix(W[3], lens_top, 0.4), 0)
    return a

if __name__ == '__main__':
    p = {'magenta_1': chullo(1), 'magenta_2': chullo(2), 'lime_1': ciclista(1), 'lime_2': ciclista(2)}
    for n, a in p.items(): Image.fromarray(a.astype(np.uint8), 'RGBA').save(f'{OUT}/{n}.png')
    prancha(r6.BODY, [('1.1  magenta: gorro peruano, zigue-zague', p['magenta_1']), ('1.2  magenta: gorro peruano, losangos', p['magenta_2']),
                      ('2.1  lima: ciclista, preto', p['lime_1']), ('2.2  lima: ciclista, azul', p['lime_2'])],
            _f(26), S=6).save(f'{OUT}/prancha7.png')
