import math, numpy as np
from PIL import Image
from arreios import *
from gm_tools import _f
from cubo import prancha
import rodada2 as r2

R, FUR, CY = r2.R, r2.FUR, r2.CY
O = [C(h) for h in ['#7D4215', '#99521E', '#BC6320', '#D57A36', '#DA8343', '#E59052']]   # la laranja GM
SIDES4 = SIDES

def oculos_redondos(a, lente=False):
    for cx in (17, 33):
        for y in range(72, 84):
            for x in range(cx - 7, cx + 7):
                dx, dy = x - (cx - 0.5), y - 77.5
                r = math.hypot(dx, dy)
                if r > 5.9: continue
                if r > 4.9: put(a, x, y, G[3] if dy < -1 else (G[2] if dy < 2 else G[0]), 0.005)
    for x in range(23, 28): put(a, x, 76, G[2], 0.004)
    for x in list(range(4, 11)) + list(range(40, 47)):
        put(a, x, 76, G[2], 0.004); put(a, x, 77, G[0], 0.004)

# ---------------- gorro de Natal ----------------
def pompom(a, pts):
    """pts: lista de (x,y,r) em coords da textura e centro."""
    for (x, y, rr, cx, cy) in pts:
        pass

def gorro():
    a = novo()
    # topo: vermelho com sombra macia nas bordas
    for v in range(32):
        for u in range(32):
            d = min(1, math.hypot((u - 15.5) / 17, (v - 15.5) / 17))
            put(a, 32 + u, v, mix(R[4], R[2], d ** 1.4), 0.008)
    # ponta virada deitada no topo: do meio para o canto de tras-direita
    A0, A1 = np.array([12.0, 20.0]), np.array([25.0, 7.0])
    L = np.linalg.norm(A1 - A0); dvec = (A1 - A0) / L; nrm = np.array([dvec[1], -dvec[0]])
    for v in range(32):
        for u in range(32):
            p = np.array([u + 0.5, v + 0.5]) - A0
            t = p @ dvec / L; s = p @ nrm
            if t < 0 or t > 1.05: continue
            w = 6.5 * (1 - t) + 2.2 * t
            if abs(s) > w: continue
            k = (s / w + 1) / 2           # 0 = lado de cima/esquerda (luz), 1 = lado da sombra
            c = mix(R[5], R[2], k)
            if k > 0.82: c = R[1]
            put(a, 32 + u, v, c, 0.008)
    # sombra de contato embaixo da ponta (lado direito/frente)
    for v in range(32):
        for u in range(32):
            p = np.array([u + 0.5, v + 0.5]) - A0
            t = p @ dvec / L; s = p @ nrm
            w = 6.5 * (1 - t) + 2.2 * t
            if 0 <= t <= 1 and w < s <= w + 1.6: put(a, 32 + u, v, R[1], 0.006)
    # pompom no fim da ponta
    cx, cy = 32 + 26, 6
    for v in range(0, 14):
        for u in range(32 + 19, 64):
            rr = math.hypot(u - cx, v - cy)
            if rr > 5.8: continue
            if rr > 5.0 and (u + v) % 2: continue
            i = 2 if (u - cx) + (v - cy) < -2.5 else (1 if rr < 4.2 else 0)
            put(a, u, v, FUR[i], 0.012)
    # laterais (frente inclusa): copa vermelha 32..36, pelo 37..44, borda picotada 45
    for (x0, x1) in SIDES4:
        for x in range(x0, x1):
            for y in range(32, 37): put(a, x, y, mix(R[3], R[2], (y - 32) / 4), 0.008)
            put(a, x, 36, R[1], 0.006)
            for y in range(37, 45):
                i = 2 if y < 39 else (1 if y < 42 else 0)
                if (x * 3 + y) % 7 == 0 and 38 < y < 44: i = max(0, i - 1)
                put(a, x, y, FUR[i], 0.012)
            if (x * 5) % 3: put(a, x, 45, FUR[0], 0.012)
    oculos_redondos(a)
    return a

# ---------------- laranja: resgate ----------------
def domo(a, rmp):
    for v in range(32):
        for u in range(32):
            d = min(1, math.hypot((u - 15.5) / 16, (v - 16) / 16))
            put(a, 32 + u, v, mix(rmp[5], rmp[2], d ** 1.5), 0.006)

def resgate(var):
    a = novo(); domo(a, O)
    if var == 1:   # capacete de resgate de montanha: faixa refletiva, respiros, jugular
        for (x, y0) in [(40, 8), (55, 8), (40, 22), (55, 22)]:
            for y in range(y0, y0 + 4):
                put(a, x, y, O[0], 0.004); put(a, x + 1, y, O[1], 0.004)
        for (x0, x1) in SIDES4:
            for x in range(x0, x1):
                for y in range(32, 42): put(a, x, y, mix(O[4], O[2], (y - 32) / 9), 0.006)
                put(a, x, 36, W[3], 0.004); put(a, x, 37, LG[2], 0.004)
                put(a, x, 42, O[1], 0.006); put(a, x, 43, O[0], 0.006)
        for cxs in (16, 80):   # jugular preta com fivela
            for y in range(44, 56):
                for x in (cxs - 1, cxs): put(a, x, y, GR[0] if x == cxs else GR[1], 0.006)
            for y in range(54, 58):
                for x in range(cxs - 2, cxs + 2):
                    put(a, x, y, LG[1] if y in (54, 57) or x in (cxs - 2, cxs + 1) else GR[1], 0.004)
        # oculos: mascara ampla, borracha preta, lente clara
        for x in range(4, 47):
            for y in (76, 77, 78): put(a, x, y, GR[0] if y == 78 else GR[1], 0.006)
        for y in range(72, 84):
            for x in range(8, 43):
                dx, dy = (x - 25) / 17.5, (y - 77.5) / 6
                if dx * dx + dy ** 4 > 1: continue
                if 21 <= x <= 29 and y >= 81: continue
                inner = (x - 25) ** 2 / 14.5 ** 2 + ((y - 77.5) / 4.4) ** 4 <= 1 and not (20 <= x <= 30 and y >= 80)
                if not inner: put(a, x, y, GR[1] if y > 77 else GR[2], 0.006)
                else: put(a, x, y, mix(mix(W[3], LB, 0.15), W[1], (y - 74) / 12), 0.004)
        for (x, y) in [(13, 75), (14, 75), (13, 76), (33, 75), (34, 75)]: put(a, x, y, W[3], 0)
    else:          # bombeiro: crista, distintivo na frente, aba comprida atras (nuca)
        for v in range(32):   # crista frente-tras
            put(a, 47, v, O[5], 0.004); put(a, 48, v, O[4], 0.004); put(a, 49, v, O[1], 0.004)
        for (x0, x1) in SIDES4:
            for x in range(x0, x1):
                for y in range(32, 40): put(a, x, y, mix(O[4], O[2], (y - 32) / 7), 0.006)
                # aba: rasa na frente, crescendo pelas laterais ate a nuca
                if x0 == 32: fundo = 42
                elif x0 == 96: fundo = 52
                elif x0 == 64: fundo = 42 + int(10 * ((x - 64) / 31) ** 1.6)
                else: fundo = 42 + int(10 * ((31 - (x - 0)) / 31) ** 1.6)
                put(a, x, 40, O[5], 0.004)
                for y in range(41, fundo + 1):
                    t = (y - 41) / max(1, fundo - 41)
                    put(a, x, y, mix(O[3], O[1], t), 0.006)
                put(a, x, fundo, O[0], 0.006)
        for y in range(32, 40):   # crista descendo frente/costas
            for (xa, xb) in ((47, 49), (110, 112)):
                put(a, xa, y, O[5], 0.004); put(a, xa + 1, y, O[4], 0.004); put(a, xb, y, O[1], 0.004)
        # distintivo: escudo dourado na frente, em cima da crista
        for y in range(31 + 1, 41):
            for x in range(42, 54):
                dx = abs(x - 47.5); yy = y - 32
                if yy > 5 and dx > (8.5 - yy) * 1.4: continue
                if dx > 5.6: continue
                edge = dx > 4.4 or yy == 0 or (yy > 5 and dx > (8.5 - yy) * 1.4 - 1.3)
                c = G[3] if edge and yy < 3 else (G[2] if edge else (G[0] if yy > 3 else G[1]))
                put(a, x, y, c, 0.004)
        for (x, y) in [(47, 35), (48, 35), (46, 36), (49, 36), (47, 36), (48, 36), (47, 37), (48, 37)]:
            put(a, x, y, G[3], 0)
        # oculos: 2 lentes quadradas claras, armacao laranja escura
        for x in range(4, 47):
            for y in (76, 77, 78): put(a, x, y, GR[0] if y == 78 else GR[1], 0.006)
        for cx in (17, 33):
            for y in range(73, 83):
                for x in range(cx - 7, cx + 7):
                    dx, dy = x - (cx - 0.5), y - 77.5
                    if abs(dx) > 6.6 or abs(dy) > 4.8 or (abs(dx) > 5.6 and abs(dy) > 3.8): continue
                    if abs(dx) > 5.4 or abs(dy) > 3.6: put(a, x, y, O[0] if dy > 0 else O[1], 0.006)
                    else: put(a, x, y, mix(mix(W[3], LB, 0.15), W[1], (dy + 4) / 9), 0.004)
            put(a, cx - 4, 75, W[3], 0); put(a, cx - 3, 75, W[3], 0); put(a, cx - 4, 76, W[3], 0)
        for x in (24, 25):
            for y in (76, 77): put(a, x, y, O[1], 0)
    return a

def ciano_final():
    a = r2.touca(2)       # touca listrada
    b = r2.touca(1)       # oculos azuis do 2.1
    a[64:96, 0:64] = b[64:96, 0:64]
    return a

if __name__ == '__main__':
    body = np.array(Image.open(f'{REPO}/proximas/1.21.6/assets/minecraft/textures/entity/ghast/happy_ghast.png').convert('RGBA')).astype(float)
    pecas = {'red': gorro(), 'orange_1': resgate(1), 'orange_2': resgate(2), 'cyan': ciano_final()}
    for n, a in pecas.items(): Image.fromarray(a.astype(np.uint8), 'RGBA').save(f'{OUT}/{n}.png')
    b = prancha(body, [('vermelho: gorro ajustado', pecas['red']), ('1  laranja: resgate de montanha', pecas['orange_1']),
                       ('2  laranja: bombeiro (aba comprida atrás)', pecas['orange_2'])], _f(26), S=6)
    b.save(f'{OUT}/prancha3.png'); print(b.size)
    prancha(body, [('ciano', pecas['cyan'])], _f(26), S=6).save(f'{OUT}/ciano.png')
