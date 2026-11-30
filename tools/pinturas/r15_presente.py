from kit import *
import math

# rodada 15 (3x3): presente azul com fita vermelha subindo preso a um balao amarelo.
# Mesmo tema, mesmas cores; as 3 opcoes sao 3 tentativas de execucao (angulo/montagem), nao de estilo.
# A caixa e um solido 3D de verdade projetado: faces, luz por normal, fita cruzando as faces no lugar certo.
AZUL = ['#213A71', '#2B4789', '#30549F', '#3E64B5', '#4E71BA', '#587AC1', '#6484C7']   # block/blue_wool
VERM = ['#691616', '#7B1B1B', '#932121', '#AC2929', '#BA3535', '#C43F3F', '#C84848']   # block/red_wool
AMAR = ['#CB8000', '#D38E00', '#D79800', '#D7A50F', '#D8A816', '#DCAF28', '#E4B937']   # block/yellow_wool
BRILHO_AM = ['#FED05E', '#FFEF6B', '#FFF2DB']                                           # rodadas anteriores (limao/vaga-lume/osso)
CEU = ['#FFEED8', '#F5D8C9', '#F4D0BF']                                                 # ceu de pessego (r2/r9)
NUVEM = ['#FEFDF3', '#F1EEE7']
LINHA = '#C9C9C9'                                                                        # block/white_wool
LUZ = np.array([-.4, -.45, .8]); LUZ = LUZ / np.linalg.norm(LUZ)


def rot(yaw, pitch, roll):
    y, p, r = map(math.radians, (yaw, pitch, roll))
    Rz = np.array([[math.cos(y), -math.sin(y), 0], [math.sin(y), math.cos(y), 0], [0, 0, 1]])
    Rx = np.array([[1, 0, 0], [0, math.cos(p), -math.sin(p)], [0, math.sin(p), math.cos(p)]])
    Ry = np.array([[math.cos(r), 0, math.sin(r)], [0, 1, 0], [-math.sin(r), 0, math.cos(r)]])
    return Rx @ Ry @ Rz


def tom(rampa, k):
    """k 0..1 -> cor da rampa (interpolada em OKLab)"""
    L = np.array([H(c) for c in rampa]); k = np.clip(k, 0, 1) * (len(L) - 1)
    i = np.clip(np.floor(k).astype(int), 0, len(L) - 2); f = (k - i)[..., None]
    return L[i] * (1 - f) + L[i + 1] * f


def caixa(t, cx, cy, esc, R, tam=(1, 1, .8), fita=.15):
    """desenha a caixa; devolve o ponto 2D do topo (laco) e a direcao 2D 'para cima' da caixa"""
    sx, sy, sz = tam
    def proj(v):
        w = R @ v; return np.array([cx + w[0] * esc, cy - w[2] * esc]), w[1]
    faces = []
    for eixo in range(3):
        for s in (-1, 1):
            n = np.zeros(3); n[eixo] = s
            u = np.zeros(3); v = np.zeros(3); a, b = [e for e in range(3) if e != eixo]
            u[a] = 1; v[b] = 1
            meio = n * np.array([sx, sy, sz])
            O = meio - u * [sx, sy, sz][a] - v * [sx, sy, sz][b]
            E1 = u * 2 * [sx, sy, sz][a]; E2 = v * 2 * [sx, sy, sz][b]
            faces.append((n, O, E1, E2))
    for (n, O, E1, E2) in faces:
        nr = R @ n
        if nr[1] >= -0.02: continue  # de costas para quem olha
        o, _ = proj(O); e1 = proj(O + E1)[0] - o; e2 = proj(O + E2)[0] - o
        M = np.array([[e1[0], e2[0]], [e1[1], e2[1]]])
        if abs(np.linalg.det(M)) < 1e-6: continue
        Mi = np.linalg.inv(M)
        px = t.xx + .5 - o[0]; py = t.yy + .5 - o[1]
        s = Mi[0, 0] * px + Mi[0, 1] * py; u2 = Mi[1, 0] * px + Mi[1, 1] * py
        dentro = (s >= 0) & (s <= 1) & (u2 >= 0) & (u2 <= 1)
        P = O[None, None, :] + s[..., None] * E1 + u2[..., None] * E2   # ponto 3D na caixa (antes de girar)
        luz = float(np.clip(nr @ LUZ, -1, 1)) * .5 + .5
        k = np.clip((luz - .25) / .65, 0, 1) * .9 + .05 - (u2 * .1 if n[2] == 0 else 0)          # leve degrade de cima para baixo nas laterais
        fx = np.abs(P[..., 0]) < fita * sx * 1.0
        fy = np.abs(P[..., 1]) < fita * sy * 1.0
        fit = (fx & (n[0] == 0)) | (fy & (n[1] == 0))
        t.pintar(dentro & ~fit, tom(AZUL, k))
        t.pintar(dentro & fit, tom(VERM, k + .08))
        # quina viva clara na aresta de cima de cada face lateral (sem contorno escuro)
        borda = dentro & ((s < .5 / max(np.linalg.norm(e1), 1)) | (s > 1 - .5 / max(np.linalg.norm(e1), 1)) |
                          (u2 < .5 / max(np.linalg.norm(e2), 1)) | (u2 > 1 - .5 / max(np.linalg.norm(e2), 1)))
        t.pintar(borda, H(AZUL[6]) if not n[2] < 0 else H(AZUL[1]), .25)
    topo, _ = proj(np.array([0, 0, sz]))
    cima = proj(np.array([0, 0, sz + 1]))[0] - topo
    ex = proj(np.array([sx, 0, sz]))[0] - topo; ey = proj(np.array([0, sy, sz]))[0] - topo
    return topo, cima / np.linalg.norm(cima), ex, ey


def laco(t, p, cima, ex, ey, esc):
    """laco de fita: 2 alcas seguindo o eixo da fita no topo + 2 pontas caidas"""
    lado = ex / max(np.linalg.norm(ex), 1e-6)
    perp = np.array([-cima[1], cima[0]])
    for s in (-1, 1):
        c = p + lado * s * esc * .32 + cima * esc * .18
        ang = math.degrees(math.atan2(lado[1], lado[0]))
        m = Image.new('L', (t.w, t.h), 0); d = ImageDraw.Draw(m)
        rx, ry = esc * .32, esc * .19
        d.ellipse([c[0] - rx, c[1] - ry, c[0] + rx, c[1] + ry], fill=255)
        m = m.rotate(-ang, center=tuple(c), resample=Image.NEAREST)
        alca = np.array(m) > 127
        furo = np.zeros_like(alca)
        m2 = Image.new('L', (t.w, t.h), 0); ImageDraw.Draw(m2).ellipse([c[0] - rx * .45, c[1] - ry * .3, c[0] + rx * .45, c[1] + ry * .3], fill=255)
        furo = np.array(m2.rotate(-ang, center=tuple(c), resample=Image.NEAREST)) > 127
        t.pintar(alca, tom(VERM, .55 + .3 * ((t.yy - c[1]) < 0)))
        t.pintar(furo, H(VERM[1]))
        # ponta caida
        q0 = p + lado * s * esc * .1; q1 = p + lado * s * esc * .38 - cima * esc * .45 + perp * s * esc * .05
        t.pintar(t.poly([tuple(q0 - perp * esc * .06), tuple(q0 + perp * esc * .06), tuple(q1 + lado * s * esc * .08), tuple(q1 - lado * s * esc * .02)]), H(VERM[4]))
        t.pintar(t.poly([tuple(q1), tuple(q1 + lado * s * esc * .1), tuple(q1 + lado * s * esc * .02 + cima * esc * .08)]), H(VERM[2]))
    t.pintar(t.elip(p[0] + cima[0] * esc * .22, p[1] + cima[1] * esc * .18, esc * .12, esc * .11), tom(VERM, .75))  # no


def balao(t, bx, by, rx, ry, incl=0):
    """bexiga: corpo levemente em gota, luz de cima-esquerda, reflexo, luz de borda embaixo-direita, nozinho"""
    a = math.radians(incl)
    dx = (t.xx + .5 - bx); dy = (t.yy + .5 - by)
    u = dx * math.cos(a) + dy * math.sin(a); v = -dx * math.sin(a) + dy * math.cos(a)
    rxv = rx * (1 - .12 * np.clip(v / ry, 0, 1))                       # afina embaixo (gota)
    corpo = (u / rxv) ** 2 + (v / ry) ** 2 <= 1
    hl = np.hypot((u + rx * .38) / rx, (v + ry * .42) / ry)
    t.pintar(corpo, tom(AMAR, 1.05 - hl * .62))
    rim = corpo & (np.hypot((u - rx * .55) / rx, (v - ry * .55) / ry) < .55)
    t.pintar(t.suave(rim, 1.2) * corpo, H(AMAR[4]), .5)                # luz rebatida
    hx = bx - rx * .42 * math.cos(a) + ry * .42 * math.sin(a); hy = by - ry * .42 * math.cos(a) - rx * .42 * math.sin(a)
    t.pintar(t.suave(t.elip(hx, hy, rx * .22, ry * .3), .6) * corpo, H(BRILHO_AM[1]), .8)
    t.pintar(t.elip(hx - .5, hy - 1, rx * .08 + .4, ry * .1 + .4) & corpo, H(BRILHO_AM[2]), .9)
    kx = bx - (ry + 1) * math.sin(a); ky = by + (ry + 1) * math.cos(a)
    t.pintar(t.poly([(kx - 2, ky + 1.5), (kx + 2, ky + 1.5), (kx, ky - 1)]), H(AMAR[1]))
    return np.array([kx, ky + 1.5])


def barbante(t, a, b, curva):
    """linha de a ate b em curva suave (bezier quadratica), 1 px"""
    c = (a + b) / 2 + np.array([curva, 0])
    pts = [tuple((1 - s) ** 2 * a + 2 * (1 - s) * s * c + s ** 2 * b) for s in np.linspace(0, 1, 40)]
    t.pintar(t.linha(pts, 1), H(LINHA))


def fundo(t):
    t.lab[:] = t.rampa_campo(CEU, t.yy / 96)
    for (cx, cy, rx) in [(18, 70, 12), (28, 66, 8), (80, 82, 13), (72, 20, 9)]:
        t.pintar(t.suave(t.elip(cx, cy, rx, rx * .32), .8), t.rampa_campo(NUVEM, (t.yy - cy + 3) / 6), .95)


def montar(seed, bal, cx_c, cy_c, esc, R, curva, tam=(1, 1, .8)):
    t = Tela(96, 96, seed); fundo(t)
    bx, by, rx, ry, incl = bal
    no = balao(t, bx, by, rx, ry, incl)
    # caixa por cima do barbante? desenha barbante depois, para ele chegar no laco
    topo_visivel = (R @ np.array([0, 0, 1]))[1] < 0
    if topo_visivel:
        p, cima, ex, ey = caixa(t, cx_c, cy_c, esc, R, tam)
        barbante(t, no, p + cima * esc * .18, curva)
        laco(t, p, cima, ex, ey, esc)
    else:  # vista de baixo: o laco fica atras da borda de cima, a caixa cobre a metade de baixo dele
        tmp = Tela(96, 96); p, cima, ex, ey = caixa(tmp, cx_c, cy_c, esc, R, tam)
        p = p + cima * esc * .3  # laco em pe, aparecendo acima da borda
        barbante(t, no, p + cima * esc * .18, curva)
        laco(t, p, cima, ex, ey, esc)
        caixa(t, cx_c, cy_c, esc, R, tam)
    # sombra suave da caixa no ar? nao ha chao; so uma leve sombra do balao no barbante: nada.
    t.grao(0.008); t.moldura()
    return t.img()


# tentativa 1: caixa em 3/4 vista um pouco de cima, reta, balao acima a direita
def op1(): return montar(151, (60, 24, 13, 15, 8), 40, 64, 15, rot(35, 32, 0), 6)
# tentativa 2: caixa pendendo inclinada (o laco puxado pelo barbante), vista de baixo, balao alto
def op2(): return montar(153, (50, 22, 14, 16, -4), 46, 66, 14, rot(-28, -14, -14), -5)
# tentativa 3: caixa maior e mais perto, quase de lado, balao entrando do alto a esquerda
def op3(): return montar(157, (30, 20, 12, 14, -10), 54, 64, 16.5, rot(22, 38, 10), 8, tam=(1.05, .9, .75))


if __name__ == '__main__':
    for n, f in [('1', op1), ('2', op2), ('3', op3)]:
        Image.fromarray(f().astype(np.uint8)).save(f'r15_presente_{n}.png')


# ---------------- versao 2x1 (64x32), vista frontal classica da GM ----------------
def frontal(seed=159):
    t = Tela(64, 32, seed); t.lab[:] = t.rampa_campo(CEU, t.yy / 32)
    for (cx, cy, rx) in [(10, 24, 7), (56, 26, 6)]:
        t.pintar(t.suave(t.elip(cx, cy, rx, 1.8), .6), t.rampa_campo(NUVEM, (t.yy - cy + 2) / 4), .95)
    # caixa: corpo + tampa um pouco mais larga
    x0, x1, yt, yb = 13, 29, 13, 24
    def r(a, b, c, d): return t.poly([(a, b), (c, b), (c, d), (a, d)])
    corpo = r(x0, yt + 3, x1, yb)
    t.pintar(corpo, tom(AZUL, .75 - (t.xx - x0) / (x1 - x0) * .45 - (t.yy - yt) / 40))
    tampa = r(x0 - 1, yt, x1 + 1, yt + 3)
    t.pintar(tampa, tom(AZUL, 1 - (t.xx - x0) / (x1 - x0) * .4))
    t.pintar(r(x0 - 1, yt + 3, x1 + 1, yt + 4), H(AZUL[1]), .5)  # sombra da tampa
    meio = (x0 + x1) // 2
    t.pintar(r(meio - 1, yt, meio + 2, yb), tom(VERM, .85 - (t.yy - yt) / 30))   # fita vertical
    t.pintar(r(x0, 19, x1, 21) & ~r(meio - 1, yt, meio + 2, yb), tom(VERM, .7 - (t.xx - x0) / 60))  # fita horizontal
    # laco
    for s in (-1, 1):
        a = t.elip(meio + .5 + s * 3.2, yt - 2, 3, 2)
        t.pintar(a, tom(VERM, .9 - .3 * (s > 0))); t.pintar(t.elip(meio + .5 + s * 3.2, yt - 2, 1.2, .7), H(VERM[1]))
    t.pintar(t.elip(meio + .5, yt - 1.5, 1.4, 1.4), H(VERM[5]))
    # balao
    no = balao(t, 46, 10, 6, 7, 0)
    barbante(t, no, np.array([meio + 1.5, yt - 2.5]), 2)
    t.grao(0.008); t.moldura()
    return t.img()


if __name__ == '__main__':
    Image.fromarray(frontal().astype(np.uint8)).save('r15_presente_2x1.png')


# ---------------- versao em pe (32x64), vista frontal: balao em cima, presente pendurado ----------------
def em_pe(seed=163):
    t = Tela(32, 64, seed); t.lab[:] = t.rampa_campo(CEU, t.yy / 64)
    for (cx, cy, rx) in [(7, 34, 6), (26, 54, 5)]:
        t.pintar(t.suave(t.elip(cx, cy, rx, 1.8), .6), t.rampa_campo(NUVEM, (t.yy - cy + 2) / 4), .95)
    no = balao(t, 17, 14, 7, 8.5, 0)
    def r(a, b, c, d): return t.poly([(a, b), (c, b), (c, d), (a, d)])
    x0, x1, yt, yb = 8, 24, 41, 53
    meio = (x0 + x1) // 2
    barbante(t, no, np.array([meio + .5, yt - 3]), -2)
    corpo = r(x0, yt + 3, x1, yb)
    t.pintar(corpo, tom(AZUL, .75 - (t.xx - x0) / (x1 - x0) * .45 - (t.yy - yt) / 40))
    t.pintar(r(x0 - 1, yt, x1 + 1, yt + 3), tom(AZUL, 1 - (t.xx - x0) / (x1 - x0) * .4))
    t.pintar(r(x0 - 1, yt + 3, x1 + 1, yt + 4), H(AZUL[1]), .5)
    t.pintar(r(meio - 1, yt, meio + 2, yb), tom(VERM, .85 - (t.yy - yt) / 30))
    t.pintar(r(x0, 47, x1, 49) & ~r(meio - 1, yt, meio + 2, yb), tom(VERM, .7 - (t.xx - x0) / 60))
    for s in (-1, 1):
        t.pintar(t.elip(meio + .5 + s * 3.2, yt - 2, 3, 2), tom(VERM, .9 - .3 * (s > 0)))
        t.pintar(t.elip(meio + .5 + s * 3.2, yt - 2, 1.2, .7), H(VERM[1]))
    t.pintar(t.elip(meio + .5, yt - 1.5, 1.4, 1.4), H(VERM[5]))
    t.grao(0.008); t.moldura()
    return t.img()


if __name__ == '__main__':
    Image.fromarray(em_pe().astype(np.uint8)).save('r15_presente_em_pe.png')
