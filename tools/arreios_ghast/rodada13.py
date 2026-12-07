"""Rodada 13: ajustes (rosa coracao, azul-claro oculos prata) + do zero: azul (aviador antigo, piloto de caca) e branco (chef, astronauta)."""
import math, numpy as np
from PIL import Image, ImageDraw
from arreios import *
from gm_tools import _f
from cubo import prancha, render
import rodada2 as r2, rodada4 as r4, rodada6 as r6, rodada7 as r7, rodada12 as r12

BK, MG = r4.BK, r7.MG
RD = r2.R                                                                               # la vermelha GM
FUR = r2.FUR                                                                            # la da ovelha GM
AZ = [C(h) for h in ['#1D3159', '#2A4D96', '#3559AF', '#3D66BA', '#587AC1', '#6584CC']]  # la azul GM
GRY = [C(h) for h in ['#3F3F3F', '#4F4F4F', '#5D5D5D', '#6D6D6D', '#7E7E7E']]            # la cinza GM
LG = [C(h) for h in ['#909090', '#A8A8A8', '#B3B3B3']]                                  # la cinza-clara GM
MASK = r7.MASK                                                                          # recorte do aviador (orelheiras)
croma = r12.croma

def apaga_oculos(a): a[64:92, :] = 0

# ======================= AJUSTES =======================
def rosa_final():
    a = r12.rosa(1); apaga_oculos(a)
    base = croma(dl(P[0], -0.05), 1.15)             # rosa da bandana, mais fundo e um pouco mais saturado
    luz, esc = P[2], mix(base, RD[0], 0.55)         # luz rosa / contorno vinho (la vermelha GM)
    lente = mix(RD[0], BK[1], 0.55)                 # lente escura puxada para o vinho do aro
    for cx in (17, 33):
        for y in range(72, 84):
            for x in range(cx - 8, cx + 8):
                X = (x - (cx - 0.5)) / 5.6; Y = -(y - 78.4) / 5.6
                if (X * X + Y * Y - 1) ** 3 - X * X * Y ** 3 > 0: continue
                X2, Y2 = X * 1.55, (Y + 0.16) * 1.55
                dentro = (X2 * X2 + Y2 * Y2 - 1) ** 3 - X2 * X2 * Y2 ** 3 <= 0
                X3, Y3 = X * 1.22, (Y + 0.07) * 1.22
                meio = (X3 * X3 + Y3 * Y3 - 1) ** 3 - X3 * X3 * Y3 ** 3 <= 0
                if dentro: c = mix(lente, mix(base, BK[1], 0.4), max(0, y - 76) / 9)
                elif meio: c = luz if (y < 77 and x < cx) else base
                else: c = esc
                put(a, x, y, c, 0.004)
        put(a, cx - 3, 77, mix(P[4], lente, 0.3), 0); put(a, cx - 2, 77, mix(P[4], lente, 0.5), 0)
    for x in range(24, 27): put(a, x, 76, base, 0.004); put(a, x, 77, esc, 0.004)
    for x in list(range(4, 10)) + list(range(41, 47)): put(a, x, 76, base, 0.004); put(a, x, 77, esc, 0.004)
    return a

def hippie_final():
    a = r12.psicodelico(2); apaga_oculos(a)
    for cx in (17, 33):                              # Lennon maior, aro prata escuro, sem lente
        for y in range(71, 85):
            for x in range(cx - 8, cx + 8):
                r = math.hypot(x - (cx - 0.5), y - 77.5)
                if r > 6.1 or r <= 4.7: continue
                c = LG[0] if (y < 76 and x < cx) else (GRY[3] if y < 79 else GRY[1])
                if r > 5.6: c = GRY[0]
                put(a, x, y, c, 0.004)
    for x in range(23, 28): put(a, x, 75, GRY[3], 0.004); put(a, x, 76, GRY[0], 0.004)
    for x in list(range(4, 11)) + list(range(39, 47)): put(a, x, 76, GRY[2], 0.004); put(a, x, 77, GRY[0], 0.004)
    return a

# ======================= AZUL =======================
def aviador_antigo():
    """touca de couro azul em gomos (valor alterna, sem linha), pelego da ovelha, oculos levantados na testa."""
    a = novo()
    for v in range(32):
        for u in range(32):
            d = min(1, math.hypot((u - 15.5) / 16, (v - 16) / 16))
            gomo = (u // 8) % 2
            c = mix(AZ[5], AZ[2], d ** 1.4); c = dl(c, -0.035 if gomo else 0.0)
            put(a, 32 + u, v, c, 0.007)
    for (x0, x1) in SIDES:
        for x in range(x0, x1):
            gomo = ((x - x0) // 8) % 2
            for y in range(32, 41): put(a, x, y, dl(mix(AZ[4], AZ[2], (y - 32) / 9), -0.035 if gomo else 0), 0.007)
    for y in range(41, 56):                          # orelheiras no recorte do aviador
        for x in range(128):
            if MASK[y, x] and y > 40: put(a, x, y, mix(AZ[3], AZ[1], (y - 41) / 14), 0.007)
    for x in range(128):                             # pelego na borda (2 px) e em volta das orelheiras
        for y in range(40, 58):
            if a[y, x, 3] == 0: continue
            baixo = y + 1 >= 64 or a[y + 1, x, 3] == 0
            if y in (40, 41) or baixo or (y + 2 < 64 and a[y + 2, x, 3] == 0):
                put(a, x, y, FUR[(x + y) % 3], 0.01)
    for cx in (16, 80):                              # fivelinha das orelheiras
        for y in range(56, 60): put(a, cx, y, AZ[1], 0.004); put(a, cx + 1, y, AZ[0], 0.004)
        for (x, y) in ((cx - 1, 59), (cx + 2, 59), (cx - 1, 60), (cx + 2, 60), (cx, 61), (cx + 1, 61)): put(a, x, y, LG[1], 0.004)
    # oculos levantados na testa: tira de couro em volta da cabeca + 2 lentes ambar com aro de latao
    for (x0, x1) in SIDES:
        for x in range(x0, x1): put(a, x, 35, AZ[0], 0.004); put(a, x, 36, mix(AZ[0], BK[1], 0.4), 0.004)
    for cx in (41, 54):
        for y in range(31, 41):
            for x in range(cx - 5, cx + 5):
                r = math.hypot(x - (cx - 0.5), y - 35.5)
                if r > 4.6 or y < 32: continue
                if r > 3.5: c = G[2] if y < 35 else G[0]
                else: c = mix(CIT[3], CIT[0], (y - 33) / 5)
                put(a, x, y, c, 0.004)
        put(a, cx - 2, 34, mix(W[3], CIT[3], 0.3), 0)
    for x in range(46, 50): put(a, x, 35, G[1], 0.004)
    return a

def piloto_caca():
    """capacete de piloto de caca: casco azul liso, caixa da viseira, abafadores laterais, viseira fume abaixada."""
    a = novo()
    for v in range(32):
        for u in range(32):
            d = min(1, math.hypot((u - 15.5) / 16, (v - 18) / 16))
            put(a, 32 + u, v, mix(AZ[5], AZ[2], d ** 1.6), 0.005)
    for (x0, x1) in SIDES:
        for x in range(x0, x1):
            for y in range(32, 46): put(a, x, y, mix(AZ[4], AZ[1], (y - 32) / 13), 0.005)
            put(a, x, 46, AZ[0], 0.004)
    # faixa amarela larga em diagonal nas laterais (la amarela GM, croma -25%)
    YL = [croma(Y[1], 0.75), croma(Y[4], 0.75)]
    for (x0, x1, s) in ((0, 32, 1), (64, 96, -1)):
        for x in range(x0, x1):
            u = x - x0 if s == 1 else 31 - (x - x0)
            for y in range(32, 46):
                k = (u - 8) - (y - 32) * 0.9
                if 0 <= k < 4: put(a, x, y, YL[1] if k < 2 else YL[0], 0.004)
    # caixa da viseira na frente (linhas 32-38), mais escura, borda amarela
    for x in range(34, 62):
        for y in range(32, 39): put(a, x, y, mix(AZ[1], AZ[0], (y - 32) / 6), 0.004)
        put(a, x, 39, YL[0], 0.004)
    for x in range(44, 52): put(a, x, 33, AZ[3], 0.004)                  # puxador
    # abafadores redondos nas laterais
    for cx in (16, 80):
        for y in range(36, 50):
            for x in range(cx - 7, cx + 7):
                r = math.hypot(x - (cx - 0.5), y - 42.5)
                if r > 5.8: continue
                put(a, x, y, GRY[0] if r > 4.8 else mix(GRY[3], GRY[1], (y - 38) / 9), 0.004)
    # viseira fume abaixada (lente unica grande)
    for y in range(71, 85):
        for x in range(6, 45):
            dx = (x - 25) / 19; dy = (y - 78) / 6.6
            if dx * dx + dy ** 4 > 1: continue
            if 23 <= x <= 27 and y >= 83: continue
            borda = dx * dx + dy ** 4 > 0.82
            c = AZ[0] if borda else mix(mix(AZ[2], BK[2], 0.55), BK[1], (y - 72) / 11)
            put(a, x, y, c, 0.004)
    for (x, y) in [(12, 74), (13, 74), (14, 74), (13, 75), (32, 74), (33, 74)]: put(a, x, y, mix(LG[2], AZ[4], 0.4), 0)
    return a

# ======================= BRANCO =======================
CR = [mix(LG[1], FUR[0], 0.5), FUR[0], FUR[1], FUR[2], W[2]]   # branco cremoso: la da ovelha GM + la branca GM

def chef():
    """touca de chef: topo estufado em gomos, faixa reta com pregas, oculos meia-lua dourados."""
    a = novo()
    for v in range(32):
        for u in range(32):
            th = math.atan2(v - 16, u - 15.5); r = math.hypot(u - 15.5, v - 16) / 16
            prega = 0.5 + 0.5 * math.cos(th * 8)
            c = mix(CR[4], CR[1], min(1, r) ** 1.3); c = mix(c, CR[0], 0.45 * (1 - prega) * min(1, r * 1.6))
            put(a, 32 + u, v, c, 0.005)
    for (x0, x1) in SIDES:
        for x in range(x0, x1):
            prega = (x - x0) % 4
            for y in range(32, 37):                 # estufado caindo por cima da faixa
                c = mix(CR[3], CR[1], (y - 32) / 4)
                if prega == 3: c = mix(c, CR[0], 0.6)
                if prega == 0: c = mix(c, CR[4], 0.4)
                put(a, x, y, c, 0.005)
            put(a, x, 37, CR[0], 0.004)
            for y in range(38, 44): put(a, x, y, mix(CR[3], CR[1], (y - 38) / 5), 0.005)
            put(a, x, 44, CR[0], 0.004)
    # meia-lua dourada (so a metade de baixo do aro)
    for cx in (17, 33):
        for y in range(76, 84):
            for x in range(cx - 7, cx + 7):
                r = math.hypot(x - (cx - 0.5), (y - 76.5) * 1.15)
                if r > 6.0 or y < 77: continue
                if y == 77: c = G[2]
                elif r > 4.9: c = G[0] if y > 80 else G[1]
                else: c = mix(W[3], LB, 0.12)
                put(a, x, y, c, 0.004)
    for x in range(23, 28): put(a, x, 77, G[1], 0.004)
    for x in list(range(4, 11)) + list(range(40, 47)): put(a, x, 77, G[1], 0.004)
    return a

def astronauta():
    """capacete de astronauta: casco branco em placas, luzes laterais, viseira dourada espelhada."""
    a = novo()
    for v in range(32):
        for u in range(32):
            d = min(1, math.hypot((u - 15.5) / 16, (v - 16) / 16))
            c = mix(W[3], LG[2], d ** 1.6)
            if abs(u - 15.5) > 9 and abs(u - 15.5) < 10.5: c = dl(c, -0.05)   # junta das placas (macia)
            put(a, 32 + u, v, c, 0.005)
    for (x0, x1) in SIDES:
        for x in range(x0, x1):
            for y in range(32, 47): put(a, x, y, mix(W[2], LG[1], (y - 32) / 14), 0.005)
            put(a, x, 47, LG[0], 0.004); put(a, x, 48, GRY[3], 0.004)
    for cx in (16, 80):                                   # caixinha de luz nas laterais
        for y in range(34, 40):
            for x in range(cx - 4, cx + 4):
                put(a, x, y, GRY[2] if y in (34, 39) or x in (cx - 4, cx + 3) else mix(Y[5], W[3], 0.4), 0.004)
    for y in range(37, 43):                               # remendo da missao nas costas (la azul + vermelha GM)
        for x in range(108, 116):
            c = AZ[2] if y < 39 else (W[2] if y < 41 else RD[2])
            if x in (108, 115) or y in (37, 42): c = GRY[2]
            put(a, x, y, c, 0.004)
    # moldura da viseira na frente (cinza) + viseira dourada espelhada
    for x in range(33, 63):
        for y in range(39, 47): put(a, x, y, LG[1] if y == 39 else LG[0], 0.004)
    GV = [croma(G[0], 0.8), croma(G[1], 0.8), croma(G[3], 0.8)]
    for y in range(71, 85):
        for x in range(5, 46):
            dx = (x - 25) / 20; dy = (y - 78) / 6.8
            if dx * dx + dy ** 4 > 1: continue
            if dx * dx + dy ** 4 > 0.84: put(a, x, y, LG[0], 0.004); continue
            t = (y - 72) / 11 + 0.15 * math.sin(x / 3)
            put(a, x, y, mix(GV[2], GV[0], min(1, max(0, t))), 0.004)
    for (x, y) in [(11, 74), (12, 74), (13, 74), (14, 74), (11, 75), (34, 75), (35, 75)]: put(a, x, y, W[3], 0)
    return a

def prancha_frente(pecas, fonte):
    tiles = [(n, render(r6.BODY, a, 0, 8, 7)) for n, a in pecas]
    w, h = tiles[0][1].size
    b = Image.new('RGB', (w * len(tiles) + 20, h + 44), (150, 190, 230)); d = ImageDraw.Draw(b)
    for i, (n, r) in enumerate(tiles):
        d.text((14 + i * w, 6), n, fill=(30, 30, 40), font=fonte); b.paste(r, (10 + i * w, 34), r)
    return b

if __name__ == '__main__':
    aj = {'pink_final': rosa_final(), 'light_blue_final': hippie_final()}
    nv = {'blue_1': aviador_antigo(), 'blue_2': piloto_caca(), 'white_1': chef(), 'white_2': astronauta()}
    for n, a in {**aj, **nv}.items(): Image.fromarray(a.astype(np.uint8), 'RGBA').save(f'{OUT}/{n}.png')
    prancha_frente([('rosa: coracao ajustado', aj['pink_final']), ('azul-claro: Lennon prata', aj['light_blue_final'])], _f(26)).save(f'{OUT}/prancha13_ajustes.png')
    prancha(r6.BODY, [('1.1  azul: aviador antigo', nv['blue_1']), ('1.2  azul: piloto de caca', nv['blue_2']),
                      ('2.1  branco: chef', nv['white_1']), ('2.2  branco: astronauta', nv['white_2'])],
            _f(26), S=6).save(f'{OUT}/prancha13.png')
