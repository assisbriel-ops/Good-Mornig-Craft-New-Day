from kit import *
import math

OSSO = ['#E8E4E3', '#DCD7D6', '#CDC7C6', '#B5ADAC', '#A49C9A']
LA_V = ['#C84848', '#B53131', '#A12525', '#841A1A', '#691616']
MAD = ['#A87D49', '#946E40', '#7F6035', '#715431', '#5E482C', '#4E3A22']
ESC = '#2F2F2F'

def glow(t, x, y, r, cor, f):
    t.brilho(t.elip(x + .5, y + .5, 1.2, 1.2), cor, r, f)

# ---------------- 1. esqueleto leitor ----------------
def esqueleto(seed=11):
    t = Tela(128, 96, seed)
    t.lab[:] = t.rampa_campo(['#33393D', '#272E31', '#22292D'], t.yy / 80)
    # papel de parede: listras verticais leves
    for x in range(4, 128, 8):
        t.pintar(t.linha([(x, 0), (x, 80)], 2), H('#33393D'), .45)
    # janela com lua
    jw = t.poly([(10, 12), (34, 12), (34, 44), (10, 44)])
    t.pintar(jw, H('#5E482C'))
    vid = t.poly([(12, 14), (32, 14), (32, 42), (12, 42)])
    t.pintar(vid, t.rampa_campo(['#1D2227', '#22292D'], (t.yy - 14) / 28))
    lua = t.elip(25, 22, 4.5, 4.5) & ~t.elip(27.5, 20.5, 4, 4)
    t.pintar(lua, H('#D7D7D7'))
    for (x, y) in [(16, 18), (19, 34), (28, 37)]: t.lab[y, x] = H('#8D9898')
    t.pintar(t.linha([(22, 14), (22, 42)], 1) | t.linha([(12, 28), (32, 28)], 1), H('#5E482C'))
    # luz quente da vela
    vx, vy = 109, 50
    t.brilho(t.elip(vx, vy, 3, 3), '#E1AD4C', 26, .55)
    t.brilho(t.elip(vx, vy, 3, 3), '#FFFFCC', 10, .45)
    # chao de tabuas
    piso = t.yy >= 80
    t.pintar(piso, t.rampa_campo(MAD[2:], (t.yy - 80) / 16))
    for y in (84, 89, 94): t.pintar(t.linha([(0, y), (128, y)], 1), H('#4E3A22'), .6)
    t.pintar(t.yy == 80, H('#946E40'))
    # tapete (la vermelha)
    t.pintar(t.elip(66, 88, 36, 4.5), t.rampa_campo(LA_V[2:], (t.yy - 83) / 10), .6)
    # poltrona
    enc = t.poly([(42, 26), (90, 26), (93, 32), (93, 72), (39, 72), (39, 32)])
    t.pintar(enc, t.rampa_campo(LA_V, np.hypot(t.xx - 50, t.yy - 28) / 60))
    for x in (52, 66, 80):  # botoes
        t.lab[36, x] = H('#841A1A'); t.lab[46, x] = H('#841A1A')
    t.pintar(t.poly([(36, 72), (96, 72), (96, 80), (36, 80)]), t.rampa_campo(LA_V[2:], (t.yy - 72) / 8))
    for x in (40, 92): t.pintar(t.poly([(x - 1, 80), (x + 2, 80), (x + 2, 83), (x - 1, 83)]), H('#4E3A22'))
    # esqueleto: cranio
    sx, sy = 66, 34
    cr = t.elip(sx, sy, 8, 7.5) | t.poly([(sx - 5, sy + 3), (sx + 5, sy + 3), (sx + 4, sy + 10), (sx - 4, sy + 10)])
    t.pintar(cr, t.rampa_campo(OSSO, np.hypot(t.xx - sx + 4, t.yy - sy + 5) / 16))
    for ex in (sx - 4, sx + 3):
        t.pintar(t.elip(ex + .5, sy + 1.5, 2.2, 2.4), H('#5D6A69'))
        t.lab[sy + 1, ex] = H('#D7D7D7')
    # oculos de leitura
    for ex in (sx - 4, sx + 3):
        anel = t.elip(ex + .5, sy + 1.5, 3.4, 3.2) & ~t.elip(ex + .5, sy + 1.5, 2.5, 2.3)
        t.pintar(anel, H('#BE8300'))
    t.lab[sy + 1, sx - 1:sx + 1] = H('#BE8300')
    t.lab[sy + 5, sx] = H('#A49C9A')
    for dx in range(-3, 4): t.lab[sy + 8, sx + dx] = H('#A49C9A') if dx % 2 else H('#CDC7C6')
    # pescoco + costelas
    t.pintar(t.poly([(sx - 1, sy + 10), (sx + 1, sy + 10), (sx + 1, sy + 14), (sx - 1, sy + 14)]), H('#CDC7C6'))
    tor = t.elip(sx, sy + 22, 9, 9)
    t.pintar(tor, H('#4E2A2A') if False else t.rampa_campo(LA_V[2:], (t.yy - sy) / 30), 1)
    for k in range(4):
        y = sy + 16 + k * 3
        w = 8 - abs(k - 1)
        t.pintar(t.linha([(sx - w, y + 1), (sx, y), (sx + w, y + 1)], 1), t.rampa_campo(OSSO[1:], np.full(t.yy.shape, k / 4)))
    t.pintar(t.linha([(sx, sy + 14), (sx, sy + 28)], 2), H('#CDC7C6'))
    # pernas cruzadas
    t.pintar(t.linha([(sx - 3, sy + 32), (sx + 12, sy + 36), (sx + 6, sy + 46)], 3), H('#CDC7C6'))
    t.pintar(t.linha([(sx + 3, sy + 32), (sx - 4, sy + 38), (sx - 4, sy + 47)], 3), H('#B5ADAC'))
    # pantufas
    t.pintar(t.elip(sx + 7, sy + 47, 4, 2), t.rampa_campo(['#C84848', '#A12525'], (t.yy - sy - 45) / 4))
    t.pintar(t.elip(sx - 5, sy + 48, 4, 2), t.rampa_campo(['#C84848', '#A12525'], (t.yy - sy - 46) / 4))
    # livro aberto + bracos
    bx, by = sx, sy + 26
    t.pintar(t.poly([(bx - 12, by - 2), (bx + 12, by - 2), (bx + 13, by + 7), (bx - 13, by + 7)]), t.rampa_campo(['#965E39', '#8B532E', '#6F4326'], (t.yy - by) / 9))
    t.pintar(t.poly([(bx - 11, by - 4), (bx, by - 2), (bx, by + 5), (bx - 11, by + 4)]), H('#FEFDF3'))
    t.pintar(t.poly([(bx + 11, by - 4), (bx, by - 2), (bx, by + 5), (bx + 11, by + 4)]), H('#E0D8C8'))
    for k in range(3):
        t.pintar(t.linha([(bx - 9, by - 1 + 2 * k), (bx - 2, by + 2 * k)], 1), H('#B3AC9D'), .7)
        t.pintar(t.linha([(bx + 2, by + 2 * k), (bx + 9, by - 1 + 2 * k)], 1), H('#B3AC9D'), .5)
    for s_ in (-1, 1):
        t.pintar(t.linha([(sx + s_ * 8, sy + 16), (sx + s_ * 12, sy + 24), (bx + s_ * 12, by + 1)], 2), H('#CDC7C6'))
        t.pintar(t.elip(bx + s_ * 12.5, by + 1.5, 1.8, 1.8), H('#DCD7D6'))
    # mesinha + vela
    t.pintar(t.poly([(98, 56), (120, 56), (120, 59), (98, 59)]), H('#946E40'))
    t.pintar(t.poly([(107, 59), (111, 59), (111, 80), (107, 80)]), t.rampa_campo(MAD[2:], (t.xx - 107) / 4))
    t.pintar(t.poly([(101, 78), (117, 78), (117, 80), (101, 80)]), H('#715431'))
    t.pintar(t.poly([(106, 47), (112, 47), (112, 56), (106, 56)]), t.rampa_campo(['#EEE9E6', '#CEC6B6', '#B3AC9D'], (t.xx - 106) / 6))
    t.pintar(t.elip(109, 43, 2.2, 3.6), t.rampa_campo(['#FFFFCC', '#EBB354', '#E89E31'], (t.yy - 39) / 7))
    t.lab[46, 109] = H(ESC)
    # xicara
    t.pintar(t.poly([(114, 52), (119, 52), (118, 56), (115, 56)]), H('#DDDDDD'))
    # luz quente da vela por cima de tudo
    t.brilho(t.elip(vx, 43, 3, 3), '#E1AD4C', 22, .32)
    t.brilho(t.elip(vx, 43, 2, 2), '#FFFFCC', 5, .5)
    t.grao(0.009)
    t.moldura()
    return t.img()

# ---------------- 2. ilha do tesouro ----------------
def ilha(seed=13):
    t = Tela(128, 96, seed)
    hz = 50
    t.lab[:] = t.rampa_campo(['#B3CDDC', '#BAD4E3', '#CDDFEB'], t.yy / hz)
    for (cx, cy, rx, ry) in [(24, 16, 14, 5), (34, 12, 9, 6), (100, 22, 15, 5), (110, 18, 9, 5)]:
        m = t.suave(t.elip(cx, cy, rx, ry), 1.0)
        t.pintar(m, t.rampa_campo(['#FAFBFD', '#EEF4F9', '#CDDFEB'], (t.yy - (cy - ry)) / (2 * ry)))
    mar = t.yy >= hz
    t.pintar(mar, t.rampa_campo(['#8EC9EB', '#4BABE8', '#349FE7', '#2B96DE'], (t.yy - hz) / 46))
    for row in range(hz + 3, 96, 4):
        x = t.rng.integers(-5, 5)
        while x < 128:
            L = int(3 + 5 * (row - hz) / 46 + t.rng.integers(0, 3))
            t.pintar(t.linha([(x, row), (x + L, row)], 1), H('#8EC9EB'), .5)
            x += L + int(6 + t.rng.integers(0, 8))
    # ilha
    ix, iy = 62, 76
    t.pintar(t.suave(t.elip(ix, iy + 1, 46, 13), 1), H('#FAFBFD'), .7)  # espuma
    il = t.elip(ix, iy, 42, 11)
    t.pintar(il, t.rampa_campo(['#E7DAAF', '#E4D6A6', '#E4D4A4', '#CCB691'], (t.yy - (iy - 11)) / 22))
    # coqueiro
    tronco = [(46, iy - 4), (44, 60), (45, 46), (50, 34), (56, 27)]
    t.pintar(t.linha(tronco, 5), H('#78572F'))
    t.pintar(t.linha([(p[0] - 1, p[1]) for p in tronco], 2), H('#8D693A'))
    for (x, y) in [(45, 66), (44, 60), (44, 54), (46, 47), (48, 41), (51, 35)]:
        t.pintar(t.linha([(x - 2, y), (x + 2, y + 1)], 1), H('#5F4726'))
    topo = (56, 26)
    for ang, L in [(-160, 22), (-130, 18), (-60, 20), (-20, 22), (20, 18), (160, 18), (120, 16)]:
        a = math.radians(ang)
        pts = []
        for i in range(9):
            f = i / 8
            x = topo[0] + math.cos(a) * L * f
            y = topo[1] + math.sin(a) * L * f + 10 * f * f
            pts.append((x, y))
        for i in range(8):
            w = 4 - 3 * i / 8
            t.pintar(t.linha([pts[i], pts[i + 1]], max(1, int(w + 1))), H('#739D31' if i < 4 else '#698D2E'))
        t.pintar(t.linha(pts, 1), H('#628627'), .6)
    for (x, y) in [(54, 29), (58, 29), (56, 31)]:
        t.pintar(t.elip(x, y, 2, 2), t.rampa_campo(['#715431', '#4E3A22'], (t.yy - y + 2) / 4))
    # bau do tesouro (aberto)
    cx0, cy0 = 70, 70
    t.pintar(t.poly([(cx0, cy0), (cx0 + 18, cy0), (cx0 + 18, cy0 + 9), (cx0, cy0 + 9)]), t.rampa_campo(MAD, (t.yy - cy0) / 9))
    t.pintar(t.poly([(cx0 + 1, cy0 - 9), (cx0 + 17, cy0 - 9), (cx0 + 18, cy0 - 2), (cx0, cy0 - 2)]), t.rampa_campo(MAD[1:], (t.yy - cy0 + 9) / 9))
    t.pintar(t.poly([(cx0, cy0 - 2), (cx0 + 18, cy0 - 2), (cx0 + 18, cy0), (cx0, cy0)]), H('#4E3A22'))
    t.pintar(t.elip(cx0 + 9, cy0 - 1, 8, 2.2), t.rampa_campo(['#EAD182', '#EBBF3A', '#EBA800'], (t.xx - cx0) / 18))
    for x in (cx0 + 3, cx0 + 15):
        t.pintar(t.linha([(x, cy0 - 9), (x, cy0 + 9)], 1), H('#BE8300'))
    t.lab[cy0 + 3, cx0 + 9] = H('#EBBF3A'); t.lab[cy0 + 4, cx0 + 9] = H('#BE8300')
    glow(t, cx0 + 9, cy0 - 3, 4, '#EAD182', .35)
    for (x, y) in [(cx0 + 5, cy0 - 4), (cx0 + 13, cy0 - 5)]:
        t.lab[y, x] = H('#FEFDF3')
    t.pintar(t.elip(cx0 + 23, cy0 + 7, 2, 1), H('#EBBF3A'))
    # siri
    kx, ky = 30, 77
    t.pintar(t.elip(kx, ky, 5, 3.4), t.rampa_campo(['#CE6550', '#C43232', '#9A3336'], (t.yy - ky + 3) / 7))
    for s_ in (-1, 1):
        t.pintar(t.elip(kx + s_ * 7, ky - 3, 2, 1.8), H('#C43232'))
        t.pintar(t.linha([(kx + s_ * 4, ky - 1), (kx + s_ * 6, ky - 2)], 1), H('#C43232'))
        t.pintar(t.linha([(kx + s_ * 4, ky + 2), (kx + s_ * 6, ky + 4)], 1), H('#9A3336'))
        t.lab[ky - 5, kx + s_ * 2] = H('#FAFBFD'); t.lab[ky - 4, kx + s_ * 2] = H('#9A3336')
        t.lab[ky - 5, kx + s_ * 2 + (1 if s_ < 0 else 0) - (0 if s_ < 0 else 0)] = H('#FAFBFD')
    t.lab[ky - 5, kx - 2] = H(ESC); t.lab[ky - 5, kx + 2] = H(ESC)
    t.lab[ky + 1, kx - 1] = H('#9A3336'); t.lab[ky + 1, kx] = H('#9A3336'); t.lab[ky, kx + 1] = H('#9A3336'); t.lab[ky, kx - 2] = H('#9A3336')
    # barquinho ao longe
    t.pintar(t.poly([(104, 56), (114, 56), (112, 58), (106, 58)]), H('#715431'))
    t.pintar(t.poly([(109, 47), (109, 55), (114, 55)]), H('#EEF4F9'))
    t.grao(0.010)
    t.moldura()
    return t.img()

# ---------------- 3. moinho no entardecer ----------------
def moinho(seed=17):
    t = Tela(128, 96, seed)
    t.lab[:] = t.rampa_campo(['#8D9898', '#AEB5B5', '#CE6550', '#E89E31', '#EBB354'], t.yy / 64)
    sol = t.elip(88, 60, 11, 11)
    t.brilho(sol, '#FFFFCC', 9, .5)
    t.pintar(sol, H('#FFFFCC'), .9)
    for (cx, cy, rx, ry) in [(22, 22, 16, 3), (40, 30, 12, 2.5), (104, 26, 14, 2.5)]:
        t.pintar(t.suave(t.elip(cx, cy, rx, ry), .8), H('#CE6550'), .75)
        t.pintar(t.suave(t.elip(cx - 2, cy - 1, rx * .8, ry * .5), .6), H('#EBB354'), .5)
    # morros
    tras = t.yy > 60 - 5 * np.cos((t.xx - 30) / 22)
    base_t = t.rampa_campo(['#A7B56D', '#9FAD66'], t.yy * 0)
    t.pintar(tras, base_t * .5 + H('#CE6550') * .5)
    frente = t.yy > 70 - 8 * np.cos((t.xx - 44) / 30)
    t.pintar(frente, t.rampa_campo(['#759F33', '#698D2E', '#628627'], (t.yy - 62) / 34) * .78 + H('#E89E31') * .22)
    t.pintar(frente & (t.yy < 66 - 8 * np.cos((t.xx - 44) / 30) + 6), H('#EBB354'), .18)
    # moinho
    mx, my = 44, 62
    torre = t.poly([(mx - 9, my + 4), (mx + 9, my + 4), (mx + 6, my - 22), (mx - 6, my - 22)])
    t.pintar(torre, t.rampa_campo(['#DDDDDD', '#C3C3C3', '#A49C9A'], (t.xx - (mx - 9)) / 18 * .9 + (t.yy - my) / 80))
    t.pintar(torre & (t.xx > mx + 3), H('#E89E31'), .15)
    tel = t.poly([(mx - 8, my - 21), (mx + 8, my - 21), (mx, my - 33)])
    t.pintar(tel, t.rampa_campo(['#A64242', '#A03C3C', '#7E3434'], (t.xx - (mx - 8)) / 16))
    t.pintar(t.poly([(mx - 2, my - 3), (mx + 2, my - 3), (mx + 2, my + 4), (mx - 2, my + 4)]), H('#714A21'))
    t.pintar(t.elip(mx + .5, my - 12, 1.6, 2), H('#FFFFCC'))
    glow(t, mx, my - 12, 3, '#FFFFCC', .3)
    # pas (gira 20 graus)
    hx, hy = mx, my - 20
    for k in range(4):
        a = math.radians(20 + 90 * k)
        ex, ey = hx + 24 * math.cos(a), hy + 24 * math.sin(a)
        t.pintar(t.linha([(hx, hy), (ex, ey)], 1), H('#5E482C'))
        nx, ny = -math.sin(a), math.cos(a)
        p1 = (hx + 6 * math.cos(a), hy + 6 * math.sin(a)); p2 = (ex, ey)
        q = [p1, p2, (p2[0] + 5 * nx, p2[1] + 5 * ny), (p1[0] + 5 * nx, p1[1] + 5 * ny)]
        vela = t.poly(q)
        t.pintar(vela, H('#EEE9E6'), .85)
        for f in (.4, .7):
            a1 = (p1[0] + (p2[0] - p1[0]) * f, p1[1] + (p2[1] - p1[1]) * f)
            t.pintar(t.linha([a1, (a1[0] + 5 * nx, a1[1] + 5 * ny)], 1), H('#946E40'), .8)
    t.pintar(t.elip(hx + .5, hy + .5, 1.8, 1.8), H('#4E3A22'))
    # ovelhinhas
    for (ox, oy, s_) in [(82, 78, 1), (96, 82, -1)]:
        t.pintar(t.elip(ox, oy, 5, 3.6), t.rampa_campo(['#F0F0F0', '#DDDDDD', '#C3C3C3'], (t.yy - oy + 3) / 7))
        t.pintar(t.elip(ox, oy, 5, 3.6) & (t.xx > ox + 1), H('#E89E31'), .15)
        hx2 = ox + s_ * 5
        t.pintar(t.elip(hx2, oy - 1, 2, 1.7), H('#5D6A69'))
        t.lab[oy - 2, int(hx2 + s_)] = H('#D7D7D7') if False else t.lab[oy - 2, int(hx2 + s_)]
        for lx in (ox - 2, ox + 2): t.pintar(t.linha([(lx, oy + 3), (lx, oy + 5)], 1), H('#5D6A69'))
    # cerquinha
    for x in range(8, 30, 5):
        t.pintar(t.linha([(x, 80), (x, 86)], 1), H('#5E482C'))
    t.pintar(t.linha([(6, 82), (30, 81)], 1), H('#715431'))
    # passarinhos
    for (x, y) in [(64, 20), (70, 16)]:
        t.pintar(t.linha([(x - 2, y - 1), (x, y), (x + 2, y - 1)], 1), H('#33393D'), .8)
    t.grao(0.010)
    t.moldura()
    return t.img()

if __name__ == '__main__':
    for n, f in [('esqueleto', esqueleto), ('ilha', ilha), ('moinho', moinho)]:
        a = f(); Image.fromarray(a.astype(np.uint8)).save(f'r2_{n}.png')
