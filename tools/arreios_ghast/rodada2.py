import math, numpy as np
from PIL import Image, ImageDraw
from arreios import *
from gm_tools import _f

R = [C(h) for h in ['#691616', '#841A1A', '#A12525', '#B53131', '#C13C3C', '#C84848']]   # la vermelha GM
FUR = [C(h) for h in ['#D1C9B6', '#DDD6C3', '#E6DFCD']]                                  # la da ovelha GM
CY = [C(h) for h in ['#1D5C3F', '#287D56', '#37966A', '#45AE7E', '#50B989', '#58C392']]  # la ciano GM

def pelo(a, x, y, i):
    put(a, x, y, FUR[i], 0.01)

def gorro(var):
    a = novo()
    # topo vermelho: dobras indo para o canto de tras-direita (u=31, v=0)
    for v in range(32):
        for u in range(32):
            d = math.hypot(u - 31, v - 0) / 44
            f = 0.5 + 0.5 * math.sin((math.atan2(v, 31 - u)) * 9)
            c = mix(R[5], R[2], 0.55 * d + 0.25 * f * (1 - d))
            put(a, 32 + u, v, c, 0.008)
    # copa vermelha nos lados (32..33) acima do pelo? pelo cobre 32..40
    for (x0, x1) in SIDES:
        for x in range(x0, x1):
            for y in range(32, 41):
                # pelo: cachos com borda de baixo picotada
                i = 2 if y < 35 else (1 if y < 38 else 0)
                if (x + y) % 5 == 0 and 33 < y < 39: i = max(0, i - 1)
                pelo(a, x, y, i)
            if (x * 7) % 3 != 0: pelo(a, x, 41, 0)
    # ponta caida na lateral direita (x64..96, perto de tras) + pompom
    for y in range(41, 52):
        w = max(2, 8 - (y - 41) // 2)
        cxp = 88
        for x in range(cxp - w, cxp + w):
            put(a, x, y, R[3] if x < cxp else R[1], 0.008)
    for y in range(47, 62):
        for x in range(81, 96):
            r = math.hypot(x - 88, y - 54)
            if r > 6.6: continue
            if r > 5.6 and (x + y) % 2: continue
            i = 2 if (x - 88) + (y - 54) < -3 else (1 if r < 5 else 0)
            pelo(a, x, y, i)
    # oculos redondos de aro dourado (o do 2.1), com ou sem lente
    lens = mix(W[3], LB, 0.12)
    for cx in (17, 33):
        for y in range(72, 84):
            for x in range(cx - 7, cx + 7):
                dx, dy = x - (cx - 0.5), y - 77.5
                r = math.hypot(dx, dy)
                if r > 5.9: continue
                if r > 4.9:
                    put(a, x, y, G[3] if dy < -1 else (G[2] if dy < 2 else G[0]), 0.005)
                elif var == 1:
                    put(a, x, y, mix(lens, W[1], max(0, dy + 2) / 10), 0.004)
        if var == 1:
            put(a, cx - 3, 75, W[3], 0); put(a, cx - 2, 75, W[3], 0); put(a, cx - 3, 76, W[3], 0)
    for x in range(23, 28): put(a, x, 76, G[2], 0.004)
    for x in list(range(4, 11)) + list(range(40, 47)):
        put(a, x, 76, G[2], 0.004); put(a, x, 77, G[0], 0.004)
    return a

def touca(var):
    a = novo()
    for v in range(32):
        for u in range(32):
            d = min(1, math.hypot((u - 15.5) / 16, (v - 17) / 16))
            put(a, 32 + u, v, mix(CY[5], CY[2], d ** 1.5), 0.006)
    for (x0, x1) in SIDES:
        for x in range(x0, x1):
            for y in range(32, 42):
                put(a, x, y, mix(CY[3], CY[1], (y - 32) / 9), 0.006)
            put(a, x, 42, CY[0], 0.006)
    if var == 2:   # duas listras brancas de frente para tras
        for u0 in (9, 21):
            for v in range(32):
                put(a, 32 + u0, v, W[3], 0.004); put(a, 33 + u0, v, W[1], 0.004)
            for y in range(32, 42):   # descem na frente e nas costas
                for xx in (32 + u0, 127 - u0):
                    put(a, xx, y, W[2], 0.004); put(a, xx + (1 if xx < 64 else -1), y, W[1], 0.004)
    # oculos de natacao: alca de borracha + 2 lentes ovais espelhadas
    for x in range(4, 47):
        for y in (77, 78): put(a, x, y, GR[1] if y == 78 else GR[2], 0.006)
    for cx in (17, 33):
        for y in range(73, 83):
            for x in range(cx - 7, cx + 7):
                dx, dy = x - (cx - 0.5), y - 77.5
                e = (dx / 6.4) ** 2 + (dy / 4.6) ** 2
                if e > 1: continue
                if e > 0.6: put(a, x, y, GR[1] if dy > 0 else GR[2], 0.006)
                else:
                    c = mix(mix(LB, W[3], 0.35), C('#346EBB'), (dy + 3) / 6) if var == 1 else mix(CIT[3], CIT[0], (dy + 3) / 6)
                    put(a, x, y, c, 0.004)
        put(a, cx - 3, 75, W[3], 0); put(a, cx - 2, 75, W[3], 0)
    for x in range(23, 28): put(a, x, 77, GR[1], 0.004)
    return a

if __name__ == '__main__':
    body = np.array(Image.open(f'{REPO}/proximas/1.21.6/assets/minecraft/textures/entity/ghast/happy_ghast.png').convert('RGBA')).astype(float)
    pecas = [('1.1 gorro com lente', gorro(1)), ('1.2 gorro sem lente', gorro(2)),
             ('2.1 touca lisa', touca(1)), ('2.2 touca listrada', touca(2))]
    names = ['red_1.1', 'red_1.2', 'cyan_2.1', 'cyan_2.2']
    for nm, (n, a) in zip(names, pecas): Image.fromarray(a.astype(np.uint8), 'RGBA').save(f'{OUT}/{nm}.png')
    S = 5; tiles = [(n, render(body, a, 'dir', S), render(body, a, 'esq', S)) for n, a in pecas]
    tw = max(t[1].width + t[2].width for t in tiles) + 30; th = max(t[1].height for t in tiles) + 50
    board = Image.new('RGB', (tw * 2, th * 2), (150, 190, 230)); d = ImageDraw.Draw(board)
    for i, (n, r1, r2) in enumerate(tiles):
        x = (i % 2) * tw + 10; y = (i // 2) * th
        board.paste(r1, (x, y + 40), r1); board.paste(r2, (x + r1.width - 10, y + 40), r2)
        d.text((x, y + 4), n, fill=(30, 30, 40), font=_f(30))
    board.save(f'{OUT}/prancha2.png'); print(board.size)
