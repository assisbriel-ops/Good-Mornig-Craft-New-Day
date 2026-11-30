from kit import *
import math

# rodada 11: 4x4 com conceitos fora de bicho/planta/paisagem (interior, maquina, cartaz grafico)
ESC = '#2F2F2F'
MAD = ['#A87D49', '#946E40', '#7F6035', '#715431', '#5E482C', '#4E3A22']
VELA = ['#EEE9E6', '#E0D8C8', '#D3CBBC', '#CEC6B6', '#C0B8A9', '#B3AC9D']        # block/candle
COBRE = ['#E3A494', '#D68770', '#D07257', '#CA5E46', '#B7593E', '#B14D34']       # block/copper_block
OXI = ['#77B99D', '#6FB095', '#6AAB90', '#5B9F83', '#508C72', '#437962']         # block/oxidized_copper
SCULK = ['#252525', '#303030', '#767D44', '#7F8945', '#CEC8BB', '#E0DBCC']       # block/sculk
PURPUR = ['#8A7083', '#806679', '#755C6F', '#655060', '#3E303B']                 # block/purpur_block
CHORUS = ['#C0BBC5', '#A28BB5', '#65576F', '#594B63', '#463B50']                 # block/chorus_flower
ENDS = ['#F5E9D7', '#E4DACB', '#DBD1C2', '#CFC5B7', '#988C7B']                   # block/end_stone
LUZ = ['#FEE98A', '#FED05A', '#FEBF44', '#FEAF2B']                               # block/glowstone
RED = ['#DB6A64', '#D03E37', '#BC1810']                                          # block/redstone_block


def ret(t, x0, y0, x1, y1): return t.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])


def sorriso(t, x, y, w, cor):
    for dx in range(-w, w + 1):
        dy = int(round((1 - (dx / w) ** 2) * (w * .45)))
        t.lab[y + dy, x + dx] = H(cor)


def olho(t, x, y, r=1.6):
    t.pintar(t.elip(x, y, r, r * 1.1), H(ESC)); t.lab[int(y - 1), int(x - 1)] = H('#FAFBFD')


# ---------------- 1. mesa do alquimista (natureza-morta) ----------------
def alquimista(seed=111):
    t = Tela(128, 128, seed)
    t.lab[:] = t.rampa_campo(VELA[:4], t.yy / 84)
    # luz da vela na parede
    t.brilho(t.elip(92, 62, 6, 6), '#FEE98A', 22, .22)
    # prateleira com frascos
    t.pintar(ret(t, 10, 40, 118, 44), t.rampa_campo(MAD, (t.yy - 40) / 4))
    for x in (20, 108):
        t.pintar(t.poly([(x - 2, 44), (x + 2, 44), (x, 50)]), H('#5E482C'))
    frascos = [(22, 8, 12, RED), (38, 6, 16, OXI), (54, 9, 10, LUZ), (70, 5, 18, CHORUS[1:]), (86, 7, 13, ['#8BC6E8', '#5972A7', '#44689B']), (102, 6, 11, COBRE[1:])]
    for (x, r, h, cor) in frascos:
        corpo = t.elip(x, 40 - r, r, r) if h < 14 else ret(t, x - r, 40 - h, x + r, 40)
        t.pintar(corpo, H('#CDDFEB'), .55)
        liq = corpo & (t.yy >= 40 - (r * 1.3 if h < 14 else h * .7))
        t.pintar(liq, t.rampa_campo(cor, (t.xx - x + r) / (2 * r)))
        topo = 40 - (2 * r if h < 14 else h)
        t.pintar(ret(t, x - 2, topo - 4, x + 2, topo), H('#CDDFEB'), .6)
        t.pintar(ret(t, x - 2, topo - 6, x + 2, topo - 4), H('#9F7846'))
        t.pintar(t.linha([(x - r + 2, topo + 3), (x - r + 2, 36)], 1), H('#FAFBFD'), .6)
    # mesa
    t.pintar(t.yy >= 86, t.rampa_campo(MAD, (t.yy - 86) / 42))
    t.pintar(t.yy == 86, H('#A87D49'))
    for y in (96, 108, 120): t.pintar(t.linha([(0, y), (128, y)], 1), H('#5E482C'), .45)
    # livro aberto
    bx, by = 34, 84
    t.pintar(t.poly([(bx - 26, by - 2), (bx, by + 2), (bx + 26, by - 2), (bx + 26, by + 4), (bx, by + 8), (bx - 26, by + 4)]), H('#7E5E37'))
    for s in (-1, 1):
        pg = t.poly([(bx, by + 1), (bx + s * 24, by - 3), (bx + s * 24, by - 20), (bx, by - 16)])
        t.pintar(pg, t.rampa_campo(['#EEE9E6', '#E0D8C8', '#CEC6B6'], (s * (t.xx - bx)) / 24))
        for k in range(4):
            y0 = by - 13 + k * 3
            t.pintar(t.linha([(bx + s * 4, y0), (bx + s * 20, y0 - 3)], 1), H('#B3AC9D'), .8)
    t.pintar(t.linha([(bx, by - 16), (bx, by + 1)], 1), H('#9F7846'))
    t.pintar(t.elip(bx + 13, by - 8, 3, 2.4), H('#A28BB5'), .7)  # desenho de estrela na pagina
    # vela acesa
    vx = 92
    t.pintar(t.elip(vx, 86, 10, 2.6), t.rampa_campo(['#C0B8A9', '#B3AC9D'], (t.yy - 84) / 4))  # pires
    t.pintar(ret(t, vx - 4, 66, vx + 4, 85), t.rampa_campo(VELA, (t.xx - vx + 4) / 8))
    t.pintar(t.elip(vx - 3, 68, 1.2, 3), H('#EEE9E6'))  # cera escorrendo
    t.pintar(t.linha([(vx, 66), (vx, 63)], 1), H(ESC))
    chama = t.poly([(vx, 54), (vx + 3, 60), (vx, 64), (vx - 3, 60)])
    t.brilho(chama, '#FEE98A', 4, .5); t.pintar(chama, t.rampa_campo(LUZ, (t.yy - 54) / 10))
    # frasco redondo com carinha na mesa (personagem)
    fx, fy = 66, 76
    t.pintar(t.elip(fx, fy, 11, 10), H('#CDDFEB'), .55)
    t.pintar(t.elip(fx, fy, 11, 10) & (t.yy >= fy - 3), t.rampa_campo(['#D381DD', '#B45ABC', '#9D48A4'], (t.yy - fy + 3) / 13))
    t.pintar(ret(t, fx - 3, fy - 15, fx + 3, fy - 9), H('#CDDFEB'), .6)
    t.pintar(ret(t, fx - 3, fy - 17, fx + 3, fy - 15), H('#9F7846'))
    olho(t, fx - 4, fy + 1); olho(t, fx + 4, fy + 1); sorriso(t, fx, fy + 4, 2, ESC)
    t.pintar(t.elip(fx - 7, fy + 4, 1.6, 1), H('#F5B6B6'), .6); t.pintar(t.elip(fx + 7, fy + 4, 1.6, 1), H('#F5B6B6'), .6)
    t.pintar(t.linha([(fx - 7, fy - 6), (fx - 7, fy - 2)], 1), H('#FAFBFD'), .7)
    for (x, y, r) in [(fx + 3, fy - 20, 1.6), (fx - 1, fy - 25, 1.2), (fx + 2, fy - 29, 1)]:  # bolhinhas
        t.pintar(t.elip(x, y, r, r), H('#D381DD'), .6)
    # pena e tinteiro
    t.pintar(t.elip(112, 84, 5, 4), t.rampa_campo(['#3E303B', '#282828'], (t.yy - 80) / 8))
    t.pintar(t.linha([(112, 80), (120, 60)], 1), H('#E0D8C8'))
    t.pintar(t.poly([(119, 62), (124, 54), (121, 66)]), H('#EEE9E6'))
    t.grao(0.009); t.moldura()
    return t.img()


# ---------------- 2. sala de controle (retrofuturo de cobre) ----------------
def controle(seed=113):
    t = Tela(128, 128, seed)
    t.lab[:] = t.rampa_campo(OXI, t.yy / 90)
    for x in range(0, 128, 16): t.pintar(t.linha([(x, 0), (x, 90)], 1), H('#508C72'), .5)  # placas
    for (x, y) in [(x, y) for x in range(4, 128, 16) for y in (6, 46)]: t.lab[y, x] = H('#437962')
    # escotilha com o espaco
    ex, ey = 96, 30
    t.pintar(t.elip(ex, ey, 20, 20), t.rampa_campo(COBRE, np.hypot(t.xx - ex + 8, t.yy - ey + 8) / 34))
    jan = t.elip(ex, ey, 15, 15)
    t.pintar(jan, t.rampa_campo(['#2C498C', '#213A71', '#272E31'], (t.yy - ey + 15) / 30))
    for (x, y) in [(88, 22), (104, 20), (99, 38), (90, 36), (106, 32)]: t.lab[y, x] = H('#FAFBFD')
    t.pintar(t.elip(101, 26, 5, 5) & jan, t.rampa_campo(['#ADBACB', '#E5ECF6'], (t.xx - 96) / 10))  # luazinha de sea lantern
    for a in range(0, 360, 45):
        x = ex + 17.5 * math.cos(math.radians(a)); y = ey + 17.5 * math.sin(math.radians(a))
        t.pintar(t.elip(x, y, 1.1, 1.1), H('#B14D34'))
    # painel com telas
    t.pintar(ret(t, 4, 56, 124, 92), t.rampa_campo(COBRE, (t.yy - 56) / 36))
    t.pintar(t.linha([(4, 56), (124, 56)], 1), H('#E3A494'))
    def tela_radar(x0, y0, w, h):
        t.pintar(ret(t, x0 - 1, y0 - 1, x0 + w + 1, y0 + h + 1), H('#B14D34'))
        t.pintar(ret(t, x0, y0, x0 + w, y0 + h), t.rampa_campo(SCULK[:2], (t.yy - y0) / h))
    tela_radar(10, 62, 24, 22)
    for r in (4, 8, 11):
        anel = t.elip(22, 73, r, r) & ~t.elip(22, 73, r - 1, r - 1)
        t.pintar(anel, H('#767D44'), .8)
    t.pintar(t.linha([(22, 73), (31, 67)], 1), H('#CEC8BB'))
    t.pintar(t.elip(16, 69, 1.2, 1.2), H(RED[0]))
    tela_radar(40, 62, 28, 22)  # grafico de onda
    pts = [(40 + i, 73 - 6 * math.sin(i / 3.2)) for i in range(0, 29)]
    t.pintar(t.linha(pts, 1), H('#7F8945'))
    # botoes e alavancas
    for k, c in enumerate([RED[1], LUZ[1], OXI[0], RED[1], LUZ[1]]):
        t.pintar(t.elip(80 + k * 8, 66, 2.6, 2.6), H(c)); t.lab[65, 79 + k * 8] = H('#FAFBFD')
    for k in range(3):
        x = 84 + k * 12
        t.pintar(ret(t, x - 3, 76, x + 3, 86), H('#B14D34'))
        t.pintar(t.linha([(x, 81), (x + (k - 1) * 3, 72)], 1), H('#A3A3A3')); t.pintar(t.elip(x + (k - 1) * 3, 71, 1.8, 1.8), H(ESC))
    # chao
    t.pintar(t.yy >= 92, t.rampa_campo(['#696969', '#525252', '#464646'], (t.yy - 92) / 36))
    for x in range(0, 128, 12): t.pintar(t.linha([(x, 92), (x - 6, 128)], 1), H('#383838'), .5)
    # robozinho de cobre de costas virado de lado, mexendo no painel
    rx, ry = 52, 104
    t.pintar(t.elip(rx, 127, 14, 2), H('#383838'), .5)
    t.pintar(ret(t, rx - 9, ry - 4, rx + 9, ry + 16), t.rampa_campo(COBRE, (t.xx - rx + 9) / 18))
    t.pintar(ret(t, rx - 6, ry + 1, rx + 6, ry + 8), H('#B14D34'))
    for k in range(3): t.pintar(t.elip(rx - 3 + k * 3, ry + 4, .9, .9), H([RED[0], LUZ[0], OXI[0]][k]))
    for dx in (-5, 5): t.pintar(ret(t, rx + dx - 2, ry + 16, rx + dx + 2, ry + 22), H('#B7593E'))
    t.pintar(t.linha([(rx + 9, ry), (rx + 16, ry - 8), (rx + 19, ry - 14)], 3), H('#CA5E46'))  # braco no painel
    cab = t.elip(rx, ry - 13, 11, 9)
    t.pintar(cab, t.rampa_campo(COBRE, np.hypot(t.xx - rx + 5, t.yy - ry + 18) / 18))
    t.pintar(t.elip(rx + 1, ry - 12, 8, 5.5), H('#303030'))  # visor
    for dx in (-3, 4):
        t.pintar(t.elip(rx + dx, ry - 13, 1.6, 2), H('#77B99D')); t.lab[ry - 14, rx + dx] = H('#E5ECF6')
    sorriso(t, rx + 1, ry - 10, 2, '#77B99D')
    t.pintar(t.linha([(rx - 2, ry - 22), (rx - 4, ry - 28)], 1), H('#A3A3A3'))
    t.brilho(t.elip(rx - 4, ry - 29, 1.6, 1.6), RED[0], 2, .5); t.pintar(t.elip(rx - 4, ry - 29, 1.8, 1.8), H(RED[0]))
    # canequinha de cafe no painel
    t.pintar(ret(t, 114, 48, 121, 56), t.rampa_campo(VELA[:3], (t.xx - 114) / 7))
    t.pintar(t.elip(122, 52, 1.8, 2) & ~t.elip(122, 52, .7, .9), H('#D3CBBC'))
    t.pintar(t.linha([(116, 46), (115, 43), (117, 40)], 1), H('#E0D8C8'), .5)
    t.grao(0.009); t.moldura()
    return t.img()


# ---------------- 3. cartaz art deco: viagem ao End ----------------
def cartaz(seed=117):
    t = Tela(128, 128, seed)
    t.lab[:] = t.rampa_campo(ENDS[:3], t.yy / 128)
    cx, cy = 64, 78
    # raios alternados
    ang = np.degrees(np.arctan2(t.yy - cy, t.xx - cx))
    raio = ((ang // 12) % 2 == 0) & (t.yy < cy)
    t.pintar(raio, t.rampa_campo([CHORUS[0], CHORUS[1]], (cy - t.yy) / 70), .55)
    # sol grande em faixas
    sol = t.elip(cx, cy, 34, 34) & (t.yy < cy)
    t.pintar(sol, t.rampa_campo(['#FEE98A', '#FED05A', '#FEBF44'], (cy - t.yy) / 34))
    for y in range(cy - 10, cy, 4): t.pintar(sol & (t.yy == y), H(ENDS[0]), .9)
    # ilhas flutuantes simetricas com torres de purpur
    def ilha(x, y, w):
        t.pintar(t.poly([(x - w, y), (x + w, y), (x + w * .5, y + w * .5), (x, y + w * .9), (x - w * .5, y + w * .5)]), t.rampa_campo(ENDS[2:], (t.yy - y) / w))
        t.pintar(t.linha([(x - w, y), (x + w, y)], 1), H(ENDS[0]))
    ilha(64, 70, 16)
    t.pintar(ret(t, 58, 40, 70, 70), t.rampa_campo(PURPUR, (t.xx - 58) / 12))
    t.pintar(t.poly([(56, 40), (72, 40), (64, 31)]), t.rampa_campo(PURPUR[2:], (t.xx - 56) / 16))
    for y in (46, 54, 62): t.pintar(ret(t, 62, y, 66, y + 4), H('#FEE98A'))
    for s in (-1, 1):
        x = 64 + s * 40
        ilha(x, 92, 10)
        t.pintar(ret(t, x - 4, 76, x + 4, 92), t.rampa_campo(PURPUR, (t.xx - x + 4) / 8))
        t.pintar(t.poly([(x - 6, 76), (x + 6, 76), (x, 68)]), H(PURPUR[3]))
        t.pintar(ret(t, x - 1, 81, x + 1, 85), H('#FEE98A'))
    # dirigivel com carinha
    dx, dy = 64, 15
    t.pintar(t.elip(dx, dy, 18, 7), t.rampa_campo(['#D381DD', '#B45ABC', '#9D48A4'], (t.yy - dy + 7) / 14))
    for k in (-8, 0, 8): t.pintar(t.linha([(dx + k, dy - 6), (dx + k, dy + 6)], 1), H('#9D48A4'), .5)
    t.pintar(t.poly([(dx + 16, dy), (dx + 23, dy - 6), (dx + 23, dy + 6)]), H('#9D48A4'))
    t.pintar(ret(t, dx - 5, dy + 8, dx + 5, dy + 11), H(PURPUR[2]))
    olho(t, dx - 9, dy - 1, 1.4); olho(t, dx - 3, dy - 1, 1.4); sorriso(t, dx - 6, dy + 2, 2, ESC)
    t.pintar(t.elip(dx - 12, dy + 2, 1.4, .9), H('#F5B6B6'), .7)
    # faixa de baixo em obsidiana com chevrons dourados
    t.pintar(t.yy >= 104, t.rampa_campo(['#372B40', '#2F2437', '#281E2F'], (t.yy - 104) / 24))
    for x in range(6, 128, 12):
        t.pintar(t.linha([(x - 4, 120), (x, 114), (x + 4, 120)], 1), H(LUZ[2]), .9)
    t.pintar(t.linha([(4, 106), (124, 106)], 1) | t.linha([(4, 124), (124, 124)], 1), H(LUZ[1]))
    # filete deco interno
    filete = (ret(t, 6, 6, 122, 104) & ~ret(t, 7, 7, 121, 104))
    t.pintar(filete, H(LUZ[2]), .9)
    for (x, y) in [(8, 8), (120, 8)]:
        t.pintar(t.poly([(x - 2, y), (x, y - 2), (x + 2, y), (x, y + 2)]), H(LUZ[1]))
    t.grao(0.008); t.moldura()
    return t.img()


if __name__ == '__main__':
    for n, f in [('alquimista', alquimista), ('controle', controle), ('cartaz', cartaz)]:
        Image.fromarray(f().astype(np.uint8)).save(f'r11_{n}.png')
