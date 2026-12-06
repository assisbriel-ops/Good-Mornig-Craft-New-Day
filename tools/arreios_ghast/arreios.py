import sys, os, math
import numpy as np
from PIL import Image, ImageDraw
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
sys.path.insert(0, os.path.join(REPO, 'tools'))
from gm_tools import oklab, rgb, de_hex, _f

OUT = os.path.join(os.getcwd(), 'out'); os.makedirs(OUT, exist_ok=True)
rng = np.random.default_rng(7)

def C(h): return de_hex([h])[0]
def mix(a, b, t):
    la, lb = oklab(np.array([a])), oklab(np.array([b]))
    return rgb(la * (1 - t) + lb * t)[0]
def dl(c, d):
    l = oklab(np.array([c])); l[0, 0] += d; return rgb(l)[0]

# ---- cores GM ----
Y = [C(h) for h in ['#CB8000', '#D49104', '#DA9C00', '#D8A816', '#D9AD29', '#E4B937']]   # la amarela GM
P = [C(h) for h in ['#E16A6A', '#E87B7B', '#ED8B8B', '#ECA0A0', '#F0ACAC', '#F5B6B6']]   # la rosa GM
G = [C(h) for h in ['#BE8300', '#EBA800', '#EBBF3A', '#EAD182']]                        # barrinha de ouro GM
GR = [C(h) for h in ['#3F3F3F', '#4F4F4F', '#5D5D5D', '#6D6D6D', '#7E7E7E']]            # la cinza GM
LG = [C(h) for h in ['#909090', '#A8A8A8', '#B3B3B3']]                                  # la cinza-clara GM
W = [C(h) for h in ['#CFCFCF', '#DDDDDD', '#E8E8E8', '#F0F0F0']]                        # la branca GM
LB = C('#78ABE9')                                                                        # la azul-clara GM
CIT = [C(h) for h in ['#E59F2A', '#FEA413', '#F5C368', '#FAD079']]                      # citrino GM

def novo(): return np.zeros((128, 128, 4), float)
def put(a, x, y, c, grain=0.008):
    if 0 <= x < 128 and 0 <= y < 128:
        c = dl(c, rng.normal(0, grain)) if grain else c
        a[y, x, :3] = np.clip(c, 0, 255); a[y, x, 3] = 255

SIDES = [(0, 32), (32, 64), (64, 96), (96, 128)]   # dir, frente, esq, costas (faixa y 32..63)

# ================= CAPACETE DE OBRA =================
def capacete(var):
    a = novo()
    # topo (32..64, 0..32): domo, claro no meio
    for v in range(32):
        for u in range(32):
            d = math.hypot((u - 15.5) / 16, (v - 17) / 16)
            t = min(d, 1.0)
            c = mix(Y[5], Y[2], t ** 1.6)
            put(a, 32 + u, v, c, 0.006)
    # nervura central (frente-tras): col 46..49 no topo
    for v in range(32):
        put(a, 46, v, dl(a[v, 46, :3], 0.025), 0)
        put(a, 47, v, mix(Y[5], W[3], 0.25), 0.004)
        put(a, 48, v, Y[5], 0.004)
        put(a, 49, v, dl(a[v, 49, :3], -0.05), 0)
    # copa nas 4 laterais (linhas 32..39)
    for (x0, x1) in SIDES:
        for x in range(x0, x1):
            for y in range(32, 40):
                t = (y - 32) / 7
                put(a, x, y, mix(Y[3], Y[2], t), 0.006)
    # nervura descendo na frente (46..49) e nas costas (110..113)
    for cx in (46, 110):
        for y in range(32, 40):
            put(a, cx, y, dl(a[y, cx, :3], 0.025), 0)
            put(a, cx + 1, y, mix(Y[5], W[3], 0.2), 0.004)
            put(a, cx + 2, y, Y[4], 0.004)
            put(a, cx + 3, y, dl(a[y, cx + 3, :3], -0.05), 0)
    # aba: linha 40 luz, 41-42 corpo, 43 borda escura
    for (x0, x1) in SIDES:
        for x in range(x0, x1):
            put(a, x, 40, Y[5], 0.004)
            put(a, x, 41, Y[3], 0.006)
            put(a, x, 42, Y[1], 0.006)
            put(a, x, 43, Y[0], 0.006)
    # pala da frente: mais funda no meio (ate 45)
    for x in range(32, 64):
        k = abs(x - 47.5)
        if k < 13:
            put(a, x, 43, Y[1], 0.006); put(a, x, 44, Y[0], 0.006)
        if k < 9:
            put(a, x, 44, Y[1], 0.006); put(a, x, 45, dl(Y[0], -0.04), 0.006)
    if var == 2:
        # faixa refletiva na copa (linhas 35-36), interrompida pela nervura
        for (x0, x1) in SIDES:
            for x in range(x0, x1):
                if 46 <= x <= 49 or 110 <= x <= 113: continue
                put(a, x, 35, W[3], 0.006); put(a, x, 36, LG[2], 0.006)
        # lanterna na frente, sobre a nervura (44..51, 33..39)
        for y in range(33, 40):
            for x in range(44, 52):
                if (x in (44, 51)) and (y in (33, 39)): continue
                put(a, x, y, GR[2] if y > 35 else GR[3], 0.006)
        for y in range(34, 39):
            for x in range(45, 51):
                if (x in (45, 50)) and (y in (34, 38)): continue
                put(a, x, y, mix(G[3], W[3], 0.5) if (x - 47.5) ** 2 + (y - 36) ** 2 < 3 else G[3], 0.004)
        put(a, 46, 35, W[3], 0)
    # oculos
    if var == 1:   # visor unico claro, armacao cinza
        for x in range(4, 47):
            for y in (76, 77, 78, 79): put(a, x, y, GR[1] if y == 79 else GR[2], 0.006)
        lens = mix(W[3], LB, 0.22)
        for y in range(73, 83):
            for x in range(9, 42):
                nose = (y >= 80 and 23 <= x <= 27) or (y >= 81 and 22 <= x <= 28)
                if nose: continue
                if y == 73 and (x < 11 or x > 39): continue
                if y == 82 and (x < 11 or x > 39): continue
                edge = y in (73, 82) or x in (9, 41) or (y >= 80 and x in (22, 28)) or (y == 79 and 23 <= x <= 27)
                if edge: put(a, x, y, GR[3] if y < 78 else GR[2], 0.006)
                else:
                    put(a, x, y, mix(lens, W[1], (y - 74) / 14), 0.004)
        for (x, y) in [(12, 75), (13, 75), (12, 76), (30, 75), (31, 75), (30, 76)]: put(a, x, y, W[3], 0)
    else:          # oculos ambar (citrino), armacao cinza-escura, alca cinza
        for x in range(4, 47):
            for y in (76, 77, 78, 79): put(a, x, y, GR[1] if y == 79 else GR[2], 0.006)
        for cx in (17, 33):
            for y in range(73, 83):
                for x in range(cx - 7, cx + 7):
                    dx, dy = x - (cx - 0.5), y - 77.5
                    if abs(dx) > 6.6 or abs(dy) > 4.8: continue
                    if abs(dx) > 5.6 and abs(dy) > 3.8: continue
                    edge = abs(dx) > 5.4 or abs(dy) > 3.6
                    if edge: put(a, x, y, GR[0] if dy > 0 else GR[1], 0.006)
                    else: put(a, x, y, mix(CIT[3], CIT[0], (dy + 4) / 8), 0.004)
            put(a, cx - 4, 75, W[3], 0); put(a, cx - 3, 75, CIT[3], 0); put(a, cx - 4, 76, CIT[3], 0)
        for x in (24, 25): put(a, x, 76, GR[1], 0); put(a, x, 77, GR[1], 0)
    return a

# ================= LACO ROSA =================
RIB = [P[5], P[3], P[2], P[1], P[0], dl(P[0], -0.06)]   # fita: luz no alto, escura embaixo
def fita(a):
    for (x0, x1) in SIDES:
        for x in range(x0, x1):
            for i, y in enumerate(range(32, 38)):
                put(a, x, y, RIB[i], 0.007)

def laco(a, cx, cy, horiz=True, top=False):
    """laco 2D: alcas para os lados, no no meio, pontas para baixo (u,v locais ja somados)."""
    dark = dl(P[0], -0.07)
    for dx in range(-12, 13):
        ad = abs(dx)
        if ad < 2: continue
        h = 1.5 + 4.2 * math.sin(math.pi * min(ad - 1, 11) / 12) ** 0.8
        if ad >= 11: h = min(h, 2.8 if ad == 11 else 1.8)
        for dy in range(-6, 7):
            if abs(dy + 0.0) > h: continue
            x, y = cx + dx, cy + dy
            r = (ad - 2) / 10
            c = mix(P[1], P[5], r * 0.8 + (0.2 if dy < 0 else 0))
            if dy < -h + 1.2: c = P[5] if ad > 4 else P[3]
            if dy > h - 1.2: c = P[0]
            # dobra (vinco) no meio da alca
            if dy == 0 and 3 <= ad <= 8: c = dl(P[0], -0.02)
            if dy == 1 and 3 <= ad <= 6: c = P[1]
            if ad <= 3: c = mix(c, dark, 0.45)
            put(a, x, y, c, 0.007)
    # pontas (caudas)
    for side in (-1, 1):
        for k in range(0, 10):
            px = cx + side * (1 + k // 2)
            py = cy + 2 + k
            for w in range(3):
                x = px + side * w
                if k == 9 and w == 1: continue   # corte em V
                c = [P[2], P[1], P[0]][w] if side > 0 else [P[2], P[3], P[1]][w]
                put(a, x, py, mix(c, dark, 0.25) if k < 2 else c, 0.007)
    # no
    for dy in range(-3, 4):
        for dx in range(-2, 2):
            c = P[2] if dy < 0 else P[1]
            if dy == -3: c = P[4]
            if dy == 3: c = dark
            if dx == -2 or dx == 1: c = mix(c, dark, 0.35)
            put(a, cx + dx, cy + dy, c, 0.006)

def oculos_ouro(a, gatinho=False):
    lens = mix(P[5], W[3], 0.6)
    for cx in (17, 33):
        for y in range(72, 84):
            for x in range(cx - 7, cx + 7):
                dx, dy = x - (cx - 0.5), y - 77.5
                if not gatinho:
                    r = math.hypot(dx, dy)
                    if r > 5.9: continue
                    edge = r > 4.9
                else:
                    out = (x < cx) if cx == 17 else (x >= cx)
                    rx, ry = 6.4, 4.4
                    e = (dx / rx) ** 2 + (dy / ry) ** 2
                    wing = out and dy < -2 and abs(dx) > 3.5 and dy > -5.6 and abs(dx) < 7
                    if e > 1 and not wing: continue
                    edge = e > 0.62 or wing
                if edge:
                    c = G[3] if dy < -1 else (G[2] if dy < 2 else G[0])
                    put(a, x, y, c, 0.005)
                else:
                    put(a, x, y, mix(lens, P[4], max(0, dy + 2) / 12), 0.004)
        put(a, cx - 3, 75, W[3], 0); put(a, cx - 2, 75, W[3], 0); put(a, cx - 3, 76, W[3], 0)
    for x in range(23, 28): put(a, x, 76, G[2], 0.004)
    for x in list(range(4, 11)) + list(range(40, 47)):
        put(a, x, 76, G[2], 0.004); put(a, x, 77, G[0], 0.004)

def rosa(var):
    a = novo(); fita(a)
    if var == 1:
        laco(a, 32 + 16, 22)           # no topo, perto da frente
        oculos_ouro(a, False)
    else:
        laco(a, 64 + 12, 39)           # na lateral, colado na frente
        oculos_ouro(a, True)
    return a

# ================= previa 3D =================
def face(tex, x0, y0): return tex[y0:y0 + 32, x0:x0 + 32]
def over(b, t):
    o = b.copy(); m = t[..., 3:4] / 255; o[..., :3] = b[..., :3] * (1 - m) + t[..., :3] * m; o[..., 3] = np.maximum(b[..., 3], t[..., 3]); return o

def render(body, harn, lado='dir', S=6):
    comp = over(body, harn)
    fr = face(comp, 32, 32); top = face(comp, 32, 0)
    sd = face(comp, 64, 32) if lado == 'dir' else face(comp, 0, 32)
    D = (0.55, -0.40)
    Wd = int(32 * S + 32 * S * D[0] + 60 * S / 4) + 40; Hd = int(32 * S + 32 * S * abs(D[1])) + 60
    im = np.zeros((Hd, Wd, 4))
    ox = 20 + (0 if lado == 'dir' else int(32 * S * D[0])); oy = 20 + int(32 * S * abs(D[1]))
    sgn = 1 if lado == 'dir' else -1
    def draw(tx, f, P0, U, V, luz):
        for py in range(Hd):
            pass
    # rasteriza por amostragem inversa
    yy, xx = np.mgrid[0:Hd, 0:Wd].astype(float)
    def quad(tx, P0, U, V, luz):
        M = np.array([[U[0], V[0]], [U[1], V[1]]]); Mi = np.linalg.inv(M)
        dx, dy = xx - P0[0], yy - P0[1]
        u = Mi[0, 0] * dx + Mi[0, 1] * dy; v = Mi[1, 0] * dx + Mi[1, 1] * dy
        ok = (u >= 0) & (u < 1) & (v >= 0) & (v < 1)
        ui = np.clip((u * 32).astype(int), 0, 31); vi = np.clip((v * 32).astype(int), 0, 31)
        px = tx[vi, ui]; m = ok & (px[..., 3] > 127)
        im[m, :3] = px[m, :3] * luz; im[m, 3] = 255
    L = 32 * S; d = (D[0] * L * sgn, D[1] * L)
    # lado
    if lado == 'dir': quad(sd, (ox + L, oy), d, (0, L), 0.80)
    else: quad(sd[:, ::-1], (ox, oy), d, (0, L), 0.80)
    # topo: v=31 encosta na frente
    quad(top[::-1], (ox, oy), (L, 0), d, 1.0) if False else None
    tp = top  # u esq->dir, v tras->frente
    M0 = (ox + d[0], oy + d[1])
    quad(tp, M0, (L, 0), (-d[0], -d[1]), 1.0)
    quad(fr, (ox, oy), (L, 0), (0, L), 0.92)
    # oculos: plano na frente (x4..48, y72..84) -> u=x-9, v=y-64
    g = harn[72:84, 4:48]
    gx0 = ox + (4 - 9) * S + d[0] * 0.08; gy0 = oy + (72 - 64) * S + d[1] * 0.08
    gi = Image.fromarray(np.clip(g, 0, 255).astype(np.uint8), 'RGBA').resize((44 * S, 12 * S), Image.NEAREST)
    base = Image.fromarray(np.clip(im, 0, 255).astype(np.uint8), 'RGBA')
    sh = Image.new('RGBA', base.size); sh.paste(gi, (int(gx0), int(gy0)), gi)
    return Image.alpha_composite(base, sh)

if __name__ == '__main__':
    body = np.array(Image.open(f'{REPO}/proximas/1.21.6/assets/minecraft/textures/entity/ghast/happy_ghast.png').convert('RGBA')).astype(float)
    van = lambda n: np.array(Image.open(f'{REPO}/vanilla/1.21.6/textures/entity/equipment/happy_ghast_body/{n}_harness.png').convert('RGBA')).astype(float)
    pecas = [('atual (vanilla)', van('yellow')), ('1.1', capacete(1)), ('1.2', capacete(2)),
             ('atual (vanilla)', van('pink')), ('2.1', rosa(1)), ('2.2', rosa(2))]
    for n, a in pecas[1:3]: Image.fromarray(a.astype(np.uint8), 'RGBA').save(f'{OUT}/yellow_{n}.png')
    for n, a in pecas[4:]: Image.fromarray(a.astype(np.uint8), 'RGBA').save(f'{OUT}/pink_{n}.png')
    S = 5
    tiles = []
    for n, a in pecas:
        lado = 'esq' if n == '2.2' else 'dir'
        r1 = render(body, a, 'dir', S)
        r2 = render(body, a, 'esq', S)
        tiles.append((n, r1, r2))
    tw = max(t[1].width + t[2].width for t in tiles) + 30; th = max(t[1].height for t in tiles) + 50
    board = Image.new('RGB', (tw * 3, th * 2), (150, 190, 230)); d = ImageDraw.Draw(board)
    for i, (n, r1, r2) in enumerate(tiles):
        x = (i % 3) * tw + 10; y = (i // 3) * th
        board.paste(r1, (x, y + 40), r1); board.paste(r2, (x + r1.width - 10, y + 40), r2)
        d.text((x, y + 4), n, fill=(30, 30, 40), font=_f(30))
    board.save(f'{OUT}/prancha.png'); print(board.size)
