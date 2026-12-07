"""Rodada 14: rosa coracao simplificado, aviador azul (pelego caramelo, azul mais fechado), branco = tiara de penas."""
import math, numpy as np
from PIL import Image
from arreios import *
from gm_tools import _f
from cubo import prancha
import rodada4 as r4, rodada6 as r6, rodada12 as r12, rodada13 as r13

BK, RD, AZ0, GRY, LG, croma, FUR = r4.BK, r13.RD, r13.AZ, r13.GRY, r13.LG, r12.croma, r13.FUR
MR = [C(h) for h in ['#3E2405', '#5D360B', '#7F460E', '#8C551A', '#9A6629', '#A26D34', '#AA7639']]   # la marrom GM
OR = [C(h) for h in ['#AC5E24', '#C76E2E', '#D67E3E', '#E69356']]                                  # la laranja GM
apaga = r13.apaga_oculos

# ---------------- rosa: coracao mais simples ----------------
def rosa_simples():
    a = r12.rosa(1); apaga(a)
    aro = croma(dl(P[0], -0.05), 1.15)            # um rosa so no aro
    lente = mix(RD[0], BK[1], 0.55)               # lente escura no vinho do aro
    for cx in (17, 33):
        for y in range(72, 84):
            for x in range(cx - 8, cx + 8):
                X = (x - (cx - 0.5)) / 5.6; Y = -(y - 78.4) / 5.6
                if (X * X + Y * Y - 1) ** 3 - X * X * Y ** 3 > 0: continue
                X2, Y2 = X * 1.5, (Y + 0.15) * 1.5
                dentro = (X2 * X2 + Y2 * Y2 - 1) ** 3 - X2 * X2 * Y2 ** 3 <= 0
                put(a, x, y, lente if dentro else aro, 0.004)
        put(a, cx - 3, 77, mix(P[4], lente, 0.4), 0)
    for x in list(range(4, 10)) + list(range(24, 27)) + list(range(41, 47)): put(a, x, 76, aro, 0.004); put(a, x, 77, aro, 0.004)
    return a

# ---------------- azul: aviador antigo ajustado ----------------
def aviador_ajustado():
    old = r13.AZ[:]
    r13.AZ[:] = [croma(dl(c, -0.04), 0.88) for c in old]       # azul ~4% mais escuro, -12% saturacao
    a = r13.aviador_antigo()
    r13.AZ[:] = old
    PEL = [croma(MR[3], 0.8), croma(MR[5], 0.8), croma(MR[6], 0.8)]   # pelego caramelo (la marrom GM, croma -20%)
    for y in range(40, 64):
        for x in range(128):
            px = a[y, x, :3]
            if a[y, x, 3] and np.abs(px - np.array([r13.FUR[i] for i in range(3)])).sum(1).min() < 40:
                put(a, x, y, PEL[(x + y) % 3], 0.01)
    return a

# ---------------- branco: tiara de penas ----------------
def pena(a, x0, y0, L, tilt, ponta, larg=2, faixas=None, contorno=None):
    """pena pendurada: raque central, barbas dos dois lados, ponta afinando, pluma macia na base."""
    contorno = contorno or mix(LG[1], MR[5], 0.3)
    for i in range(L):
        t = i / (L - 1)
        cx = x0 + tilt * i
        w = larg * (math.sin(math.pi * min(1, t * 1.15 + 0.08)) ** 0.6)
        if t > 0.85: w *= (1 - t) / 0.15
        for dx in range(-4, 5):
            x = int(round(cx + dx)); y = y0 + i
            if abs(dx) > w + 0.4: continue
            if dx == 0: c = mix(MR[5], LG[1], 0.6)                                  # raque
            elif abs(dx) > w - 0.6: c = contorno                                     # borda
            else: c = W[2] if dx < 0 else FUR[1]
            if faixas and faixas(t, dx) is not None and dx != 0: c = faixas(t, dx)
            if t > 0.82 and ponta is not None and dx != 0: c = ponta
            put(a, x, y, c, 0.006)
    for k in range(3):                                                               # pluma macia em cima
        put(a, x0 - 1 + k, y0, mix(W[3], FUR[0], 0.3), 0.01)

def conta(a, x, y, cor):
    put(a, x, y, cor[1], 0.004); put(a, x + 1, y, cor[0], 0.004); put(a, x, y + 1, cor[0], 0.004); put(a, x + 1, y + 1, MR[1], 0.004)

def fio(a, x, y0, y1):
    for y in range(y0, y1): put(a, x, y, MR[2] if y % 2 else MR[3], 0.004)

def tiara(a):
    """tiara trancada de couro (la marrom GM) em volta da cabeca, linhas 36-39, tranca em diagonal."""
    for (x0, x1) in SIDES:
        for x in range(x0, x1):
            for y in range(36, 40):
                k = (x + (y if (x // 3) % 2 else -y)) % 3
                put(a, x, y, [MR[5], MR[4], MR[2]][k] if y < 39 else MR[1], 0.006)

def penas(var):
    a = novo(); tiara(a)
    WOOD = (MR[3], MR[6])
    if var == 1:   # penas brancas com listras marrons (barradas), contas de madeira
        bar = lambda t, dx: mix(MR[4], LG[0], 0.3) if (int(t * 16) % 4 == 0 and t > 0.3) else None
        ponta = mix(MR[2], GRY[1], 0.3)
    else:          # penas brancas com mancha laranja e ponta caramelo (foto 3)
        bar = lambda t, dx: (croma(OR[1], 0.85) if 0.35 < t < 0.6 and abs(dx) >= 1 else
                             (croma(MR[6], 0.85) if t > 0.6 and abs(dx) >= 2 else None))
        ponta = croma(MR[5], 0.85)
    # costas (x 96..127): cacho principal
    spec_costas = [(100, 42, 21, 0.06), (108, 45, 19, -0.04), (116, 42, 21, 0.04), (123, 45, 18, -0.06)]
    # laterais, na metade de tras (esq: x pequeno = tras; dir: x grande = tras)
    spec_lados = [(5, 42, 20, 0.04), (13, 45, 16, -0.04), (82, 45, 16, 0.04), (90, 42, 20, -0.04)]
    for (x, y, L, tl) in spec_costas + spec_lados:
        fio(a, x, 40, y - 2); conta(a, x, y - 3, WOOD)
        pena(a, x, y, L, tl, ponta, 3.4, bar)
    for (x, y) in ():                                 # continhas no meio dos fios
        conta(a, x, y, WOOD)
    # oculos boho: redondos, aro de latao fino, lente ambar degrade (citrino GM)
    for cx in (17, 33):
        for y in range(72, 84):
            for x in range(cx - 7, cx + 7):
                r = math.hypot(x - (cx - 0.5), y - 77.5)
                if r > 5.4: continue
                if r > 4.5: put(a, x, y, G[1] if y < 78 else G[0], 0.004)
                else: put(a, x, y, mix(mix(CIT[0], MR[2], 0.35), CIT[3], (y - 73) / 9), 0.004)
        put(a, cx - 2, 75, mix(W[3], CIT[3], 0.4), 0)
    for x in list(range(4, 12)) + list(range(23, 28)) + list(range(38, 47)): put(a, x, 76, G[0], 0.004)
    return a

if __name__ == '__main__':
    p = {'pink_final': rosa_simples(), 'blue_final': aviador_ajustado(), 'white_1': penas(1), 'white_2': penas(2)}
    for n, a in p.items(): Image.fromarray(a.astype(np.uint8), 'RGBA').save(f'{OUT}/{n}.png')
    r13.prancha_frente([('rosa: coracao simples', p['pink_final'])], _f(26)).save(f'{OUT}/prancha14_rosa.png')
    prancha(r6.BODY, [('azul: aviador ajustado', p['blue_final']), ('1  branco: penas barradas', p['white_1']),
                      ('2  branco: penas laranja e caramelo', p['white_2'])], _f(26), S=6).save(f'{OUT}/prancha14.png')
