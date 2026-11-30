from kit import *
import math

ESC = '#2F2F2F'
MAD = ['#A87D49', '#946E40', '#7F6035', '#715431', '#5E482C', '#4E3A22']
NOITE = ['#213A71', '#2C498C', '#3159AA', '#44689B']
ABOB = ['#FE9C3A', '#EA8C32', '#D5812F', '#C87829', '#B56E24', '#9F601D']
PATO = ['#FFEF6B', '#FED05E', '#E9BC36', '#CA9635']
NEVE = ['#FAFBFD', '#EEF4F9', '#CDDFEB', '#BAD4E3', '#A9C3D2']
PINHO = ['#557522', '#4D2E14']


def sorriso(t, x, y, w, cor):
    for dx in range(-w, w + 1):
        dy = int(round((1 - (dx / w) ** 2) * (w * .45)))
        t.lab[y + dy, x + dx] = H(cor)


def olho(t, x, y, r=1.6):
    t.pintar(t.elip(x, y, r, r * 1.1), H(ESC)); t.lab[int(y - 1), int(x - 1)] = H('#FAFBFD')


# ---------------- 1. raposinha e os vaga-lumes ----------------
def vagalumes(seed=81):
    t = Tela(128, 64, seed)
    t.lab[:] = t.rampa_campo(NOITE, t.yy / 46)
    # lua com halo
    lua = t.elip(100, 16, 8, 8)
    t.brilho(lua, '#FFFFCC', 6, .35); t.pintar(lua, t.rampa_campo(['#FFFFCC', '#E4D6A6'], (t.xx - 92) / 16))
    t.pintar(t.elip(97, 14, 1.6, 1.6) | t.elip(103, 19, 1.2, 1.2), H('#E4D4A4'), .8)
    for (x, y) in [(10, 8), (24, 15), (40, 6), (58, 12), (72, 5), (118, 30), (84, 9), (30, 26), (6, 22)]:
        t.lab[y, x] = H('#FFFFCC')
    # morros escuros (verde da noite)
    m1 = t.yy > 40 - 5 * np.cos((t.xx - 30) / 18)
    t.pintar(m1, t.rampa_campo(['#3C4545', '#2B3236'], (t.yy - 34) / 20))
    m2 = t.yy > 48 - 3 * np.cos((t.xx - 96) / 15)
    t.pintar(m2, t.rampa_campo(['#557522', '#3C4545', '#2B3236'], (t.yy - 44) / 20))
    for x in range(4, 128, 6):  # capim
        b = int(48 - 3 * math.cos((x - 96) / 15))
        t.pintar(t.linha([(x, b + 1), (x + 1, b - 2)], 1), H('#698D2E'), .6)
    # tronquinho
    t.pintar(t.poly([(16, 46), (34, 46), (34, 52), (16, 52)]), t.rampa_campo(MAD[1:], (t.yy - 46) / 6))
    t.pintar(t.elip(16, 49, 2.2, 3), H('#CCB691')); t.pintar(t.elip(16, 49, 1, 1.5), H('#B18B58'))
    # raposinha sentada
    fx, fy = 64, 44
    pelo = t.rampa_campo(ABOB, np.hypot(t.xx - fx + 4, t.yy - fy + 8) / 18)
    cauda = t.elip(fx + 10, fy + 5, 8, 4)
    t.pintar(cauda, pelo); t.pintar(t.elip(fx + 16, fy + 5, 3, 3) & cauda, H('#FEFDF3'))
    corpo = t.elip(fx, fy + 3, 7, 8)
    t.pintar(corpo, pelo)
    t.pintar(t.elip(fx, fy + 5, 4, 5.5), H('#FFF2DB'))
    for x in (fx - 3, fx + 3): t.pintar(t.elip(x, fy + 10, 2, 1.3), H('#5E3D1B'))
    cab = t.elip(fx, fy - 8, 7, 6)
    for s in (-1, 1):  # orelhas
        o = t.poly([(fx + s * 2, fy - 12), (fx + s * 7, fy - 19), (fx + s * 7, fy - 10)])
        t.pintar(o, H('#D5812F')); t.pintar(t.poly([(fx + s * 4, fy - 12), (fx + s * 6, fy - 16), (fx + s * 6, fy - 11)]), H('#5E3D1B'))
    t.pintar(cab, pelo)
    t.pintar(t.elip(fx, fy - 5, 4.5, 3), H('#FFF2DB'))
    t.pintar(t.elip(fx, fy - 6, 1.3, 1), H('#242424'))
    olho(t, fx - 3, fy - 9); olho(t, fx + 3, fy - 9)
    t.pintar(t.elip(fx - 5, fy - 6, 1.5, 1), H('#ECA0A0'), .6); t.pintar(t.elip(fx + 5, fy - 6, 1.5, 1), H('#ECA0A0'), .6)
    sorriso(t, fx, fy - 5, 2, '#5E3D1B')
    # pote de vidro nas patinhas
    pote = t.poly([(fx - 4, fy - 1), (fx + 4, fy - 1), (fx + 4, fy + 7), (fx - 4, fy + 7)])
    t.pintar(pote, t.rampa_campo(['#8EC9EB', '#4BABE8'], (t.xx - fx + 4) / 8), .45)
    t.pintar(t.linha([(fx - 4, fy - 2), (fx + 4, fy - 2)], 1), H('#A3A3A3'))
    t.pintar(t.linha([(fx - 3, fy), (fx - 3, fy + 5)], 1), H('#EEF4F9'), .7)
    for (x, y) in [(fx + 1, fy + 2), (fx - 1, fy + 5)]:
        t.brilho(t.elip(x, y, .8, .8), '#FFEF6B', 1.6, .7); t.lab[y, x] = H('#FFFFCC')
    # vaga-lumes no ar
    for (x, y) in [(44, 32), (52, 22), (78, 28), (88, 38), (36, 40), (104, 44), (26, 30), (116, 50), (8, 40), (70, 18)]:
        t.brilho(t.elip(x, y, 1.2, 1.2), '#FFEF6B', 2.2, .9); t.lab[y, x] = H('#FFFFCC')
    t.grao(0.009); t.moldura()
    return t.img()


# ---------------- 2. patinhos na ponte ----------------
def patinhos(seed=83):
    t = Tela(128, 64, seed)
    t.lab[:] = t.rampa_campo(['#FFEED8', '#F5D8C9', '#F5B6B6', '#ECA0A0'], t.yy / 40)
    sol = t.elip(22, 30, 9, 9); t.brilho(sol, '#FFD6A7', 6, .35); t.pintar(sol, H('#FFD6A7'))
    for (cx, cy, rx) in [(54, 10, 10), (64, 8, 6), (108, 14, 8)]:
        t.pintar(t.suave(t.elip(cx, cy, rx, 2.6), .7), H('#FEFDF3'), .9)
    # margens com salgueirinhos lilas
    t.pintar(t.yy > 38 + 2 * np.sin(t.xx / 9), t.rampa_campo(['#A7B56D', '#9FAD66', '#87942A'], (t.yy - 36) / 10))
    for (x, r) in [(8, 9), (118, 10)]:
        t.pintar(t.elip(x, 32, r, r * .9), t.rampa_campo(['#D381DD', '#B45ABC', '#9D48A4'], (t.yy - 24) / 18))
        t.pintar(t.linha([(x, 38), (x, 44)], 2), H('#5E3D1B'))
    # rio
    rio = t.yy >= 46
    t.pintar(rio, t.rampa_campo(['#8BC6E8', '#6CA0E0', '#5687B8', '#4D79AC'], (t.yy - 46) / 18))
    for (x, y) in [(10, 52), (30, 58), (98, 54), (116, 60), (66, 61)]:
        t.pintar(t.linha([(x, y), (x + 5, y)], 1), H('#F5B6B6'), .7)
    # ponte em arco
    def arco(y0, a): return y0 - a * np.sin(np.clip((t.xx - 24) / 80, 0, 1) * math.pi)
    tab = (t.yy >= arco(42, 12)) & (t.yy <= arco(46, 12)) & (t.xx >= 22) & (t.xx <= 106)
    t.pintar(tab, t.rampa_campo(MAD, (t.yy - arco(42, 12)) / 4))
    for x in range(26, 104, 6):
        t.pintar(tab & (t.xx == x), H('#5E482C'), .7)
    vao = (t.yy > arco(46, 12)) & (t.yy <= arco(56, 9)) & (t.xx >= 30) & (t.xx <= 98) & (t.yy > arco(47, 12))
    t.pintar(vao & (t.yy > arco(47, 12)) & (t.yy < arco(49, 11)), H('#715431'))
    for x in (24, 104):  # pilares
        t.pintar(t.poly([(x - 3, arco(44, 12)[0, x]), (x + 3, arco(44, 12)[0, x]), (x + 3, 56), (x - 3, 56)]), t.rampa_campo(MAD[2:], (t.xx - x + 3) / 6))
    # corrimao
    for x in range(26, 104, 10):
        y = int(arco(42, 12)[0, x]); t.pintar(t.linha([(x, y), (x, y - 5)], 1), H('#7F6035'))
    t.pintar(t.linha([(x, int(arco(37, 12)[0, x])) for x in range(22, 107, 2)], 1), H('#A87D49'))
    # pata mae + 3 patinhos andando na ponte
    def pato(x, esc, mae=False):
        y = arco(42, 12)[0, int(x)]
        cy = y - 4 * esc
        corpo = t.elip(x, cy, 5 * esc, 3.6 * esc)
        cor = ['#F0F0F0', '#DDDDDD', '#C3C3C3'] if mae else PATO
        t.pintar(corpo, t.rampa_campo(cor, (t.yy - cy + 4 * esc) / (8 * esc)))
        t.pintar(t.poly([(x - 5 * esc, cy - 1), (x - 8 * esc, cy - 3 * esc), (x - 4 * esc, cy + 1)]), H(cor[1]))  # rabinho
        hx, hy = x + 3.5 * esc, cy - 4.5 * esc
        t.pintar(t.elip(hx, hy, 2.8 * esc, 2.6 * esc), H(cor[0]))
        t.pintar(t.elip(hx + 3 * esc, hy + .6, 1.8 * esc, 1 * esc), H('#FE9C3A'))
        t.pintar(t.elip(hx + 1.2 * esc, hy - .4, .9 * esc + .3, 1.1 * esc + .3), H(ESC))
        t.pintar(t.elip(hx + .2, hy + 1.6 * esc, 1.2, .8), H('#ECA0A0'), .6)
        t.pintar(t.elip(x - 1 * esc, cy - .5, 2.4 * esc, 1.4 * esc), H(cor[2]), .6)  # asa
        for dx in (-1, 2):
            t.pintar(t.linha([(x + dx * esc, cy + 3 * esc), (x + dx * esc, y)], 1), H('#EA8C32'))
        if False:
            t.pintar(t.poly([(hx - 3, hy + 2), (hx - 6, hy), (hx - 6, hy + 4)]) | t.poly([(hx - 3, hy + 2), (hx, hy), (hx, hy + 4)]), H('#4381CE'))
    pato(74, 1.25, mae=True)
    for x in (60, 48, 36): pato(x, .9)
    # notinhas de quack
    t.grao(0.009); t.moldura()
    return t.img()


# ---------------- 3. pinguim patinador ----------------
def pinguim(seed=89):
    t = Tela(128, 64, seed)
    t.lab[:] = t.rampa_campo(['#A9C3D2', '#BAD4E3', '#CDDFEB'], t.yy / 36)
    # montes de neve e pinheiros
    m = t.yy > 34 - 6 * np.cos((t.xx - 100) / 16)
    t.pintar(m, t.rampa_campo(NEVE[1:], (t.yy - 28) / 14))
    for (x, h) in [(8, 22), (18, 16), (104, 20), (116, 26), (92, 14)]:
        b = 40
        tri = t.poly([(x, b - h), (x - h * .38, b), (x + h * .38, b)])
        t.pintar(tri, t.rampa_campo(['#698D2E', '#557522'], (t.xx - x + 6) / 12))
        for k in (0.35, 0.65):  # neve nos galhos
            y = b - h + h * k
            t.pintar(t.linha([(x - h * .38 * k, y), (x + h * .38 * k, y)], 1), H('#FAFBFD'), .9)
        t.pintar(t.poly([(x - 1, b), (x + 1, b), (x + 1, b + 2), (x - 1, b + 2)]), H('#5E3D1B'))
    t.pintar(t.yy >= 40, t.rampa_campo(['#FAFBFD', '#EEF4F9'], (t.yy - 40) / 6))
    # lago congelado
    lago = t.elip(64, 54, 58, 9)
    t.pintar(lago, t.rampa_campo(['#8BC6E8', '#7FB8E0', '#6CA0E0'], (t.yy - 46) / 16))
    for (x, y, w) in [(30, 52, 8), (80, 57, 10), (46, 59, 6)]:
        t.pintar(t.linha([(x, y), (x + w, y - 1)], 1), H('#EEF4F9'), .8)
    # rastro do patins
    t.pintar(t.linha([(20, 58), (34, 55), (46, 56), (56, 53)], 1), H('#FAFBFD'), .8)
    # pinguim
    px, py = 66, 42
    t.pintar(t.elip(px, py + 2, 8, 10), t.rampa_campo(['#3C3C3C', '#2C2C2C', '#242424'], (t.xx - px + 8) / 16))
    t.pintar(t.elip(px + 1, py + 4, 5, 7.5), t.rampa_campo(['#FAFBFD', '#EEF4F9', '#DDDDDD'], (t.yy - py) / 12))
    t.pintar(t.elip(px - 7, py + 2, 2.4, 5), H('#2C2C2C'))  # asinha
    t.pintar(t.poly([(px + 7, py), (px + 13, py - 4), (px + 12, py - 1), (px + 8, py + 3)]), H('#2C2C2C'))  # asa aberta
    t.pintar(t.elip(px, py - 9, 6.5, 6), t.rampa_campo(['#3C3C3C', '#242424'], (t.xx - px + 6) / 12))
    t.pintar(t.elip(px + .5, py - 7, 4.6, 3.6), H('#FAFBFD'))
    t.pintar(t.elip(px - 1.5, py - 8, .9, 1.2) | t.elip(px + 2.5, py - 8, .9, 1.2), H(ESC))
    t.pintar(t.poly([(px, py - 6), (px + 2, py - 6), (px + 1, py - 5)]), H('#FE9C3A'))
    t.pintar(t.elip(px - 4, py - 5, 1.3, .8) | t.elip(px + 5, py - 5, 1.3, .8), H('#ECA0A0'), .6)
    # gorro de la vermelho com pompom
    gor = t.elip(px, py - 11, 6.5, 4) & (t.yy <= py - 11)
    t.pintar(gor, t.rampa_campo(['#C84848', '#B53131', '#A12525'], (t.xx - px + 6) / 12))
    t.pintar(t.linha([(px - 6, py - 11), (px + 6, py - 11)], 1), H('#F0F0F0'))
    t.pintar(t.elip(px + 4, py - 15, 1.8, 1.8), H('#F0F0F0'))
    # cachecol
    cach = t.poly([(px - 5, py - 3), (px + 6, py - 3), (px + 6, py - 2), (px - 5, py - 2)])
    t.pintar(cach, H('#E59052'))
    t.pintar(t.poly([(px - 4, py - 2), (px - 2, py - 2), (px - 3, py + 3), (px - 5, py + 3)]), H('#D57A36'))
    # patins
    for dx in (-3, 3):
        t.pintar(t.elip(px + dx, py + 12, 2.4, 1.2), H('#FE9C3A'))
        t.pintar(t.linha([(px + dx - 3, py + 14), (px + dx + 3, py + 14)], 1), H('#A3A3A3'))
    # flocos
    for (x, y) in [(10, 6), (26, 14), (40, 4), (52, 20), (84, 6), (96, 18), (112, 8), (120, 30), (34, 30), (76, 26)]:
        t.lab[y, x] = H('#FAFBFD')
        for (a, b) in [(0, 1), (0, -1), (1, 0), (-1, 0)]: t.pintar(t.elip(x + a + .5, y + b + .5, .6, .6), H('#FAFBFD'), .5)
    t.grao(0.009); t.moldura()
    return t.img()


if __name__ == '__main__':
    for n, f in [('vagalumes', vagalumes), ('patinhos', patinhos), ('pinguim', pinguim)]:
        Image.fromarray(f().astype(np.uint8)).save(f'r8_{n}.png')
