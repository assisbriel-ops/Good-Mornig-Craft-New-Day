from kit import *
import math

ESC = '#2F2F2F'
MAD = ['#A87D49', '#946E40', '#7F6035', '#715431', '#5E482C', '#4E3A22']
LA_V = ['#C84848', '#B53131', '#A12525', '#841A1A']
LA_B = ['#F0F0F0', '#DDDDDD', '#C3C3C3', '#B8B8B8']
ABOB = ['#FE9C3A', '#EA8C32', '#D5812F', '#C87829', '#B56E24', '#9F601D']
CEU = ['#B3CDDC', '#BAD4E3', '#CDDFEB']
GRAMA = ['#759F33', '#719B2F', '#6E982C', '#628627']

def sorriso(t, x, y, w, cor):
    for dx in range(-w, w + 1):
        dy = int(round((1 - (dx / w) ** 2) * (w * .45)))
        t.lab[y + dy, x + dx] = H(cor)

# ---------------- 1. abóboras e fantasminha ----------------
def aboboras(seed=31):
    t = Tela(128, 128, seed)
    t.lab[:] = t.rampa_campo(['#1D2227', '#22292D', '#272E31', '#33393D'], t.yy / 90)
    lx, ly = 98, 26
    t.brilho(t.elip(lx, ly, 12, 12), '#5D6A69', 7, .55)
    t.pintar(t.elip(lx, ly, 12, 12), t.rampa_campo(['#D7D7D7', '#C8C8C8', '#AEB5B5'], np.hypot(t.xx - lx + 5, t.yy - ly + 5) / 20))
    for (x, y, r) in [(94, 22, 2.5), (103, 30, 2), (100, 20, 1.3)]:
        t.pintar(t.elip(x, y, r, r), H('#AEB5B5'), .7)
    for (x, y) in [(14, 12), (40, 22), (60, 8), (24, 40), (70, 34), (120, 56), (8, 60)]:
        t.lab[y, x] = H('#8D9898')
    # morros escuros
    m1 = t.yy > 86 - 6 * np.cos((t.xx - 30) / 26)
    t.pintar(m1, t.rampa_campo(['#33393D', '#2B3236'], (t.yy - 80) / 30))
    chao = t.yy > 96 - 4 * np.sin((t.xx + 20) / 24)
    t.pintar(chao, t.rampa_campo(GRAMA, (t.yy - 92) / 36) * .45 + H('#22292D') * .55)
    # cerca torta
    for x in range(6, 52, 7):
        t.pintar(t.linha([(x, 82 + (x % 3)), (x + (x % 2), 94)], 2), H('#4E3A22'))
    t.pintar(t.linha([(4, 86), (54, 88)], 1), H('#5E482C'))
    # vinha
    t.pintar(t.linha([(10, 112), (30, 106), (54, 112), (80, 104), (110, 110)], 1), H('#628627'), .7)
    # aboboras-lanterna sorridentes
    def abobora(cx, cy, rx, ry, acesa=True):
        if acesa: t.brilho(t.elip(cx, cy, rx, ry), '#E19431', 6, .35)
        for k, dx in enumerate((-rx * .45, rx * .45, 0)):
            m = t.elip(cx + dx, cy, rx * .62, ry)
            t.pintar(m, t.rampa_campo(ABOB, np.hypot(t.xx - cx + rx * .5, t.yy - cy + ry * .6) / (rx * 1.8) + (.15 if k == 2 else 0) * 0))
        t.pintar(t.linha([(cx - rx * .2, cy - ry + 1), (cx - rx * .2, cy + ry - 1)], 1), H('#B56E24'), .7)
        t.pintar(t.linha([(cx + rx * .25, cy - ry + 1), (cx + rx * .25, cy + ry - 1)], 1), H('#B56E24'), .7)
        t.pintar(t.poly([(cx - 1, cy - ry), (cx + 2, cy - ry), (cx + 3, cy - ry - 4), (cx, cy - ry - 4)]), H('#628627'))
        luz = '#FFEF6B' if acesa else '#57320E'
        ex = int(rx * .4)
        for s_ in (-1, 1):
            t.pintar(t.poly([(cx + s_ * ex - 2, cy - 1), (cx + s_ * ex + 2, cy - 1), (cx + s_ * ex, cy - 4)]), H(luz))
        boca = t.poly([(cx - rx * .55, cy + 2), (cx + rx * .55, cy + 2), (cx + rx * .3, cy + ry * .55), (cx - rx * .3, cy + ry * .55)])
        t.pintar(boca, H(luz))
        t.pintar(t.poly([(cx - 1, cy + 2), (cx + 1, cy + 2), (cx + 1, cy + 4), (cx - 1, cy + 4)]), H(ABOB[2]))
    abobora(30, 104, 13, 9)
    abobora(86, 112, 16, 11)
    abobora(62, 100, 8, 6, acesa=False)
    abobora(114, 98, 8, 5.5)
    # fantasminha com lanterninha
    gx, gy = 66, 60
    corpo = t.elip(gx, gy, 12, 12) | t.poly([(gx - 12, gy), (gx + 12, gy), (gx + 12, gy + 14), (gx - 12, gy + 14)])
    for k in range(4):
        corpo &= ~t.elip(gx - 9 + k * 6, gy + 16, 3, 3)
    t.brilho(corpo, '#AEB5B5', 6, .3)
    t.pintar(corpo, t.rampa_campo(['#F0F0F0', '#E8E8E8', '#DDDDDD', '#C3C3C3'], np.hypot(t.xx - gx + 6, t.yy - gy + 8) / 26), .92)
    for ex in (gx - 4, gx + 4):
        t.pintar(t.elip(ex + .5, gy - 1, 1.6, 2.2), H(ESC))
        t.lab[gy - 2, ex] = H('#FAFBFD')
    t.pintar(t.elip(gx - 7, gy + 3, 1.8, 1), H('#CE6550'), .5)
    t.pintar(t.elip(gx + 8, gy + 3, 1.8, 1), H('#CE6550'), .5)
    sorriso(t, gx, gy + 3, 2, ESC)
    # bracinho + lanterna
    t.pintar(t.elip(gx + 14, gy + 4, 2.4, 2), H('#E8E8E8'))
    t.pintar(t.linha([(gx + 15, gy + 5), (gx + 15, gy + 9)], 1), H('#5E482C'))
    lan = t.poly([(gx + 12, gy + 9), (gx + 18, gy + 9), (gx + 18, gy + 16), (gx + 12, gy + 16)])
    t.brilho(lan, '#FFEF6B', 7, .45)
    t.pintar(lan, H('#FFEF6B'))
    t.pintar(t.linha([(gx + 12, gy + 9), (gx + 18, gy + 9)], 1) | t.linha([(gx + 12, gy + 16), (gx + 18, gy + 16)], 1), H('#4E3A22'))
    # morcego fofo
    bx, by = 30, 34
    t.pintar(t.elip(bx, by, 3, 2.5), H('#33393D') * 0 + H('#4E3A22'))
    for s_ in (-1, 1):
        t.pintar(t.poly([(bx + s_ * 2, by - 1), (bx + s_ * 9, by - 4), (bx + s_ * 7, by + 1), (bx + s_ * 4, by + 2)]), H('#4E3A22'))
    t.lab[by - 1, bx - 1] = H('#FFEF6B'); t.lab[by - 1, bx + 1] = H('#FFEF6B')
    t.grao(0.009); t.moldura()
    return t.img()

# ---------------- 2. fundo do mar ----------------
def mar(seed=37):
    t = Tela(128, 128, seed)
    t.lab[:] = t.rampa_campo(['#7FB8E0', '#5687B8', '#4D79AC', '#4871A4', '#44689B', '#395686'], t.yy / 128)
    # raios de luz
    for x0 in (20, 52, 90):
        t.pintar(t.suave(t.poly([(x0, 0), (x0 + 10, 0), (x0 + 30, 110), (x0 + 14, 110)]), 3), H('#7FB8E0'), .28)
    # areia
    ar = t.yy > 108 - 4 * np.sin((t.xx + 10) / 18)
    t.pintar(ar, t.rampa_campo(['#E4D6A6', '#E4D4A4', '#CCB691'], (t.yy - 102) / 26) * .8 + H('#4871A4') * .2)
    # algas
    for (x0, h, cor) in [(12, 46, '#628627'), (20, 34, '#6E982C'), (108, 52, '#628627'), (116, 38, '#719B2F')]:
        pts = [(x0 + 3 * math.sin(i * .5), 118 - i * h / 12) for i in range(13)]
        t.pintar(t.linha(pts, 3), H(cor))
    # corais (pedra rosada da porca + abóbora)
    for (x, y, c) in [(36, 112, ABOB), (92, 114, ['#F4D0BF', '#E8BCA7', '#DAA992'])]:
        for k in range(-2, 3):
            a = math.radians(-90 + k * 22)
            t.pintar(t.linha([(x, y), (x + 9 * math.cos(a), y + 12 * math.sin(a))], 3), t.rampa_campo(c, np.full(t.yy.shape, abs(k) / 3)))
            t.pintar(t.elip(x + 9 * math.cos(a), y + 12 * math.sin(a), 2, 2), H(c[0]))
    # concha
    t.pintar(t.elip(62, 116, 5, 3.5) & (t.yy < 117), t.rampa_campo(['#F4D0BF', '#E8BCA7'], (t.yy - 112) / 5))
    for dx in (-2, 0, 2): t.pintar(t.linha([(62, 117), (62 + dx * 2, 113)], 1), H('#DAA992'))
    # peixinhos sorridentes
    def peixe(cx, cy, s, ramp, dir_=1):
        corpo = t.elip(cx, cy, 8 * s, 5.5 * s)
        cauda = t.poly([(cx - dir_ * 7 * s, cy), (cx - dir_ * 13 * s, cy - 5 * s), (cx - dir_ * 13 * s, cy + 5 * s)])
        t.pintar(cauda, H(ramp[3]))
        t.pintar(corpo, t.rampa_campo(ramp, np.hypot(t.xx - cx + 3 * s, t.yy - cy + 3 * s) / (12 * s)))
        t.pintar(t.linha([(cx - dir_ * 2 * s, cy - 5 * s), (cx - dir_ * 2 * s, cy + 5 * s)], 1) & corpo, H('#F0F0F0'), .8)
        ex = int(cx + dir_ * 4 * s); ey = int(cy - 1)
        t.lab[ey, ex] = H(ESC); t.lab[ey - 1, ex] = H(ESC)
        t.lab[ey + 3, ex + dir_ * 2] = H(ESC); t.lab[ey + 3, ex + dir_ * 1] = H(ESC)
        t.pintar(t.elip(ex - dir_ * 1.5, ey + 2.5, 1.2, .8), H('#CE6550'), .5)
    peixe(78, 50, 1.6, ABOB, -1)
    peixe(40, 70, 1.0, ['#FED05E', '#E9BC36', '#E1AD4C', '#CA9635'], 1)
    peixe(100, 82, .9, ['#C84848', '#B53131', '#A12525', '#841A1A'], -1)
    # aguaviva cor de porquinho
    jx, jy = 30, 32
    t.brilho(t.elip(jx, jy, 8, 6), '#F4D0BF', 4, .3)
    cab = t.elip(jx, jy, 9, 7) & (t.yy <= jy + 2)
    t.pintar(cab, t.rampa_campo(['#F5D8C9', '#EECAB9', '#E8BCA7'], (t.yy - jy + 7) / 10), .85)
    for k in range(4):
        x = jx - 6 + k * 4
        pts = [(x + math.sin(i * .9 + k) * 1.5, jy + 3 + i * 2) for i in range(7)]
        t.pintar(t.linha(pts, 1), H('#E8BCA7'), .7)
    t.lab[jy - 1, jx - 3] = H(ESC); t.lab[jy - 1, jx + 3] = H(ESC)
    sorriso(t, jx, jy + 1, 1, ESC)
    # bolhinhas
    for (x, y, r) in [(88, 38, 1.6), (91, 30, 1.2), (86, 22, 2), (48, 60, 1.2), (50, 52, 1.6), (106, 70, 1)]:
        anel = t.elip(x, y, r + .7, r + .7) & ~t.elip(x, y, r, r)
        t.pintar(anel, H('#7FB8E0'), .8)
        t.lab[int(y - r), int(x - r * .5)] = H('#FAFBFD')
    t.grao(0.009); t.moldura()
    return t.img()

# ---------------- 3. piquenique ----------------
def piquenique(seed=41):
    t = Tela(128, 128, seed)
    t.lab[:] = t.rampa_campo(CEU, t.yy / 70)
    for (cx, cy, rx, ry) in [(20, 18, 14, 5), (30, 14, 9, 6), (100, 26, 15, 5), (110, 22, 8, 5)]:
        m = t.suave(t.elip(cx, cy, rx, ry), 1.0)
        t.pintar(m, t.rampa_campo(['#FAFBFD', '#EEF4F9', '#CDDFEB'], (t.yy - (cy - ry)) / (2 * ry)))
    tras = t.yy > 62 - 5 * np.cos((t.xx - 90) / 26)
    t.pintar(tras, t.rampa_campo(['#A7B56D', '#9FAD66'], (t.yy - 56) / 20))
    frente = t.yy > 70 - 4 * np.sin((t.xx + 30) / 30)
    t.pintar(frente, t.rampa_campo(GRAMA, (t.yy - 66) / 62))
    # arvore ao fundo
    t.pintar(t.linha([(110, 70), (110, 54)], 3), H('#6F4A25'))
    t.pintar(t.elip(110, 48, 10, 8), t.rampa_campo(['#759F33', '#628627'], (t.yy - 40) / 16))
    # toalha xadrez em perspectiva
    tl = t.poly([(26, 82), (102, 82), (122, 120), (6, 120)])
    sc = .55 + np.clip(t.yy - 82, 0, 60) / 75
    u = (t.xx - 64) / sc
    v = np.sqrt(np.clip(t.yy - 82, 0, 60)) * 6
    cel = ((np.floor(u / 5 + .5) + np.floor(v / 5)) % 2 == 0)
    sombra = np.clip((t.yy - 82) / 60, 0, 1)
    t.pintar(tl & cel, t.rampa_campo(LA_V, sombra) * .7 + H('#F0F0F0') * .3)
    t.pintar(tl & ~cel, t.rampa_campo(LA_B, sombra))
    # cesta
    cx, cy = 40, 84
    t.pintar(t.elip(cx, cy - 8, 9, 7) & ~t.elip(cx, cy - 8, 7, 5.5) & (t.yy < cy - 2), H('#7F6035'))
    ces = t.poly([(cx - 11, cy - 4), (cx + 11, cy - 4), (cx + 9, cy + 8), (cx - 9, cy + 8)])
    t.pintar(ces, t.rampa_campo(['#AE8450', '#9F7846', '#916D3F', '#84633A'], (t.xx - cx + 11) / 22))
    for y in (cy - 1, cy + 3):
        t.pintar(t.linha([(cx - 11, y), (cx + 11, y)], 1) & ces, H('#715431'), .6)
    for x in range(cx - 9, cx + 10, 3):
        t.pintar(t.linha([(x, cy - 4), (x, cy + 8)], 1) & ces, H('#715431'), .25)
    t.pintar(t.poly([(cx - 8, cy - 6), (cx - 1, cy - 5), (cx - 3, cy - 2), (cx - 9, cy - 3)]), H('#F0F0F0'))
    # bolo com cereja
    kx, ky = 74, 92
    t.pintar(t.suave(t.elip(kx + 2, ky + 9, 13, 3), 1), H('#4E3A22'), .35)
    t.pintar(t.elip(kx, ky + 8, 12, 3), H('#DDDDDD'))
    lado = t.poly([(kx - 9, ky - 2), (kx + 9, ky - 2), (kx + 9, ky + 7), (kx - 9, ky + 7)])
    t.pintar(lado, t.rampa_campo(['#E9E3D7', '#D7CDB9', '#C2B49A', '#B18B58'], (t.xx - kx + 9) / 18))
    t.pintar(t.linha([(kx - 9, ky + 2), (kx + 9, ky + 2)], 1), H('#C84848'), .8)
    t.pintar(t.elip(kx, ky - 2, 9, 2.5), t.rampa_campo(['#F1EEE7', '#E4DED1'], (t.xx - kx + 9) / 18))
    for x in (kx - 7, kx - 3, kx + 1, kx + 5, kx + 8):
        t.lab[ky - 1:ky + 1 + (x % 2), x] = H('#F1EEE7')
    t.pintar(t.elip(kx, ky - 5, 2, 2), H('#B53131'))
    t.lab[ky - 6, kx - 1] = H('#F0F0F0')
    t.pintar(t.linha([(kx, ky - 7), (kx + 2, ky - 10)], 1), H('#628627'))
    # biscoitos
    for (x, y) in [(56, 106), (64, 110)]:
        t.pintar(t.elip(x, y, 3.5, 2.2), t.rampa_campo(['#B78457', '#9A6E47', '#7D5635'], (t.yy - y + 2) / 4))
        t.lab[y, x - 1] = H('#392717'); t.lab[y - 1, x + 1] = H('#392717')
    # ovelhinha de piquenique
    ox, oy = 100, 100
    t.pintar(t.elip(ox, oy, 10, 8), t.rampa_campo(LA_B, np.hypot(t.xx - ox + 4, t.yy - oy + 5) / 16))
    for (dx, dy) in [(-7, -5), (-2, -7), (4, -7), (8, -3), (-9, 1)]:
        t.pintar(t.elip(ox + dx, oy + dy, 3.5, 3), t.rampa_campo(LA_B, np.full(t.yy.shape, .1)))
    hx, hy = ox - 9, oy - 4
    t.pintar(t.elip(hx, hy, 4.5, 4), H('#5D6A69'))
    t.pintar(t.elip(hx - 1, hy - 5, 3.5, 2.5), H('#F0F0F0'))
    t.lab[hy - 1, hx - 2] = H('#FAFBFD'); t.lab[hy - 1, hx + 1] = H('#FAFBFD')
    t.lab[hy - 1, hx - 2] = H(ESC); t.lab[hy - 1, hx + 1] = H(ESC)
    t.lab[hy + 2, hx - 1:hx + 1] = H('#3C4545') if False else t.lab[hy + 2, hx - 1:hx + 1]
    t.pintar(t.elip(hx - 3, hy + 1, 1.2, .8), H('#CE6550'), .5)
    t.pintar(t.elip(hx + 3, hy + 1, 1.2, .8), H('#CE6550'), .5)
    for lx in (ox - 4, ox + 4): t.pintar(t.linha([(lx, oy + 7), (lx, oy + 10)], 2), H('#5D6A69'))
    # fatia de bolo na patinha
    t.pintar(t.poly([(hx + 2, hy + 5), (hx + 8, hy + 5), (hx + 8, hy + 9)]), H('#E9E3D7'))
    t.pintar(t.linha([(hx + 2, hy + 5), (hx + 8, hy + 5)], 1), H('#C84848'))
    # borboletas
    for (x, y, c) in [(60, 40, '#E9BC36'), (78, 52, '#F4D0BF')]:
        t.pintar(t.elip(x - 1.5, y, 1.6, 2), H(c)); t.pintar(t.elip(x + 1.5, y, 1.6, 2), H(c))
        t.lab[y - 1:y + 2, x] = H('#33393D')
    t.grao(0.010); t.moldura()
    return t.img()

if __name__ == '__main__':
    for n, f in [('aboboras', aboboras), ('mar', mar), ('piquenique', piquenique)]:
        Image.fromarray(f().astype(np.uint8)).save(f'r4_{n}.png')
