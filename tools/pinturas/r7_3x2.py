from kit import *
import math

ESC = '#2F2F2F'
MAD = ['#A87D49', '#946E40', '#7F6035', '#715431', '#5E482C', '#4E3A22']

# ---------------- 1. baleia sorridente ----------------
def baleia(seed=71):
    t = Tela(96, 64, seed)
    t.lab[:] = t.rampa_campo(['#8EC9EB', '#B3CDDC', '#CDDFEB'], t.yy / 34)
    for (cx, cy, rx, ry) in [(16, 12, 9, 3), (22, 9, 6, 3), (82, 14, 8, 2.5)]:
        t.pintar(t.suave(t.elip(cx, cy, rx, ry), .7), t.rampa_campo(['#FAFBFD', '#EEF4F9'], (t.yy - cy + ry) / (2 * ry)))
    hz = 34
    t.pintar(t.yy >= hz, t.rampa_campo(['#5C95DB', '#4381CE', '#346EBB', '#265BA4'], (t.yy - hz) / 30))
    # baleia azul grande
    bx, by = 48, 40
    corpo = t.elip(bx, by, 26, 12) | t.poly([(bx + 18, by - 4), (bx + 34, by - 2), (bx + 30, by + 6), (bx + 18, by + 8)])
    cauda = t.poly([(bx + 32, by - 1), (bx + 42, by - 10), (bx + 44, by - 6), (bx + 38, by + 1), (bx + 44, by + 4), (bx + 41, by + 6)])
    t.pintar(corpo | cauda, t.rampa_campo(['#A3A3A3', '#8D8D8D', '#7E7E7E', '#696969'], np.hypot(t.xx - bx + 10, t.yy - by + 10) / 34))
    barriga = t.elip(bx - 4, by + 8, 20, 6) & corpo
    t.pintar(barriga, t.rampa_campo(['#F0F0F0', '#DDDDDD'], (t.yy - by - 4) / 8))
    for x in range(bx - 18, bx + 12, 4):  # gomos da barriga
        t.pintar(t.linha([(x, by + 5), (x + 1, by + 12)], 1) & barriga, H('#C3C3C3'), .7)
    # agua cobrindo a parte de baixo
    agua = t.yy >= by + 6
    t.pintar(agua & (corpo | cauda), H('#346EBB'), .55)
    t.pintar(t.linha([(bx - 28, by + 6), (bx + 44, by + 6)], 1), H('#78ABE9'), .9)
    # olho e sorriso
    t.pintar(t.elip(bx - 14, by - 2, 2, 2.2), H(ESC)); t.lab[by - 3, bx - 15] = H('#FAFBFD')
    for dx in range(-10, 1):
        dy = int(round(2 - ((dx + 5) / 5) ** 2 * 2))
        t.lab[by + 3 + dy, bx - 18 - dx // 2 + dx] = H('#213A71') if False else t.lab[by + 3 + dy, bx - 18 - dx // 2 + dx]
    t.pintar(t.linha([(bx - 24, by + 2), (bx - 19, by + 4), (bx - 13, by + 4), (bx - 9, by + 2)], 1), H('#383838'))
    t.pintar(t.elip(bx - 10, by + 1, 2, 1.2), H('#ECA0A0'), .6)
    # jato de agua
    for (x1, y1) in [(bx - 10, 8), (bx - 4, 6), (bx + 2, 9)]:
        t.pintar(t.linha([(bx - 4, by - 11), ((bx - 4 + x1) / 2, 18), (x1, y1)], 2), H('#EEF4F9'), .85)
    for (x, y) in [(bx - 12, 8), (bx - 4, 5), (bx + 4, 8), (bx - 8, 4)]:
        t.pintar(t.elip(x, y, 1.6, 1.6), H('#FAFBFD'))
    # ondinhas
    for (x, y) in [(10, 40), (20, 52), (84, 50), (72, 58), (8, 58)]:
        t.pintar(t.linha([(x, y), (x + 2, y - 1), (x + 4, y)], 1), H('#78ABE9'), .9)
    t.grao(0.009); t.moldura()
    return t.img()

# ---------------- 2. trenzinho a vapor ----------------
def trem(seed=73):
    t = Tela(96, 64, seed)
    t.lab[:] = t.rampa_campo(['#FFC57E', '#FEB969', '#E59052'], t.yy / 44)
    sol = t.elip(76, 18, 8, 8); t.brilho(sol, '#FFDE9F', 5, .4); t.pintar(sol, H('#FFDE9F'))
    m1 = t.yy > 36 - 6 * np.cos((t.xx - 20) / 14)
    t.pintar(m1, t.rampa_campo(['#DA8341', '#BC6320'], (t.yy - 30) / 16))
    m2 = t.yy > 44 - 3 * np.cos((t.xx - 70) / 16)
    t.pintar(m2, t.rampa_campo(['#A1B739', '#8BA521', '#7C9215', '#687A13'], (t.yy - 40) / 24))
    # trilho
    ty = 50
    t.pintar(t.linha([(0, ty + 4), (96, ty + 4)], 1), H('#5E482C'))
    for x in range(2, 96, 5): t.pintar(t.linha([(x, ty + 3), (x + 2, ty + 5)], 1), H('#715431'))
    # vagoes
    def vagao(x0, w, cor):
        t.pintar(t.poly([(x0, ty - 12), (x0 + w, ty - 12), (x0 + w, ty), (x0, ty)]), t.rampa_campo(cor, (t.yy - ty + 12) / 12))
        t.pintar(t.linha([(x0, ty - 12), (x0 + w, ty - 12)], 1), H(cor[0]))
        t.pintar(t.poly([(x0 + 2, ty - 10), (x0 + w - 2, ty - 10), (x0 + w - 2, ty - 6), (x0 + 2, ty - 6)]), H('#FFDE9F'))
        for k in range(1, 3): t.pintar(t.linha([(x0 + k * w // 3, ty - 10), (x0 + k * w // 3, ty - 6)], 1), H(cor[2]))
        for x in (x0 + 3, x0 + w - 3):
            t.pintar(t.elip(x, ty + 1.5, 2.4, 2.4), H('#242424')); t.lab[ty + 1, x] = H('#A3A3A3')
    vagao(6, 16, ['#5C95DB', '#4381CE', '#346EBB'])
    vagao(25, 16, ['#E59052', '#D57A36', '#BC6320'])
    t.pintar(t.linha([(22, ty - 2), (25, ty - 2)], 1) | t.linha([(41, ty - 2), (44, ty - 2)], 1), H('#383838'))
    # locomotiva vermelha
    lx = 44
    t.pintar(t.poly([(lx, ty - 18), (lx + 12, ty - 18), (lx + 12, ty), (lx, ty)]), t.rampa_campo(['#C84848', '#B53131', '#A12525'], (t.xx - lx) / 12))
    t.pintar(t.poly([(lx - 1, ty - 20), (lx + 13, ty - 20), (lx + 13, ty - 18), (lx - 1, ty - 18)]), H('#2C2C2C'))
    t.pintar(t.poly([(lx + 3, ty - 15), (lx + 9, ty - 15), (lx + 9, ty - 10), (lx + 3, ty - 10)]), H('#FFDE9F'))
    caldeira = t.poly([(lx + 12, ty - 11), (lx + 26, ty - 11), (lx + 26, ty), (lx + 12, ty)])
    t.pintar(caldeira, t.rampa_campo(['#525252', '#464646', '#383838', '#2C2C2C'], (t.yy - ty + 11) / 11))
    t.pintar(t.elip(lx + 26, ty - 5.5, 2, 5.5), H('#C84848'))
    t.pintar(t.linha([(lx + 18, ty - 11), (lx + 18, ty)], 1), H('#BE8300'))
    t.pintar(t.poly([(lx + 20, ty - 18), (lx + 24, ty - 18), (lx + 23, ty - 11), (lx + 21, ty - 11)]), H('#2C2C2C'))
    t.pintar(t.poly([(lx + 19, ty - 19), (lx + 25, ty - 19), (lx + 25, ty - 17), (lx + 19, ty - 17)]), H('#383838'))
    t.pintar(t.poly([(lx + 26, ty - 2), (lx + 31, ty + 3), (lx + 26, ty + 3)]), H('#B53131'))  # limpa-trilho
    for x in (lx + 4, lx + 14, lx + 22):
        r = 3.5 if x == lx + 4 else 2.6
        t.pintar(t.elip(x, ty + 1, r, r), H('#242424')); t.pintar(t.elip(x, ty + 1, r - 1.5, r - 1.5), H('#C84848'))
    # rostinho na frente da caldeira
    t.lab[ty - 7, lx + 26] = H(ESC); t.lab[ty - 4, lx + 26] = H('#FFDE9F')
    # fumaca
    for k, (x, y, r) in enumerate([(lx + 22, ty - 23, 3), (lx + 18, ty - 28, 4), (lx + 11, ty - 33, 5), (lx + 2, ty - 36, 5.5), (lx - 8, ty - 38, 5)]):
        t.pintar(t.suave(t.elip(x, y, r, r * .8), .6), t.rampa_campo(['#FAFBFD', '#EEF4F9', '#DDDDDD'], (t.yy - y + r) / (2 * r)), .95 - k * .1)
    t.grao(0.009); t.moldura()
    return t.img()

# ---------------- 3. salsicha de cachecol ----------------
def salsicha(seed=79):
    t = Tela(96, 64, seed)
    t.lab[:] = t.rampa_campo(['#F5B6B6', '#F0ACAC', '#ECA0A0'], t.yy / 44)
    for x in range(4, 96, 8): t.pintar(t.linha([(x, 0), (x, 44)], 2), H('#FFF2DB'), .35)
    piso = t.yy >= 44
    t.pintar(piso, t.rampa_campo(MAD, (t.yy - 44) / 20))
    for y in (48, 53, 58): t.pintar(t.linha([(0, y), (96, y)], 1), H('#5E482C'), .5)
    t.pintar(t.yy == 44, H('#FFF2DB'))
    # tapete roxo
    t.pintar(t.elip(48, 54, 40, 5), t.rampa_campo(['#8A6BD8', '#734AC6', '#6039B1'], (t.yy - 49) / 10))
    # quadrinho na parede de osso
    t.pintar(t.poly([(70, 10), (86, 10), (86, 24), (70, 24)]), H('#7F6035'))
    t.pintar(t.poly([(71, 11), (85, 11), (85, 23), (71, 23)]), H('#FFF2DB'))
    t.pintar(t.linha([(74, 17), (82, 17)], 2), H('#CDC7C6'))
    for (x, y) in [(74, 16), (74, 18), (82, 16), (82, 18)]: t.pintar(t.elip(x, y, 1.3, 1.3), H('#CDC7C6'))
    # cachorro salsicha comprido
    dy = 44
    marrom = ['#AA6A31', '#9A6E47', '#8A5425', '#7D4215', '#5E3D1B']
    corpo = t.elip(46, dy, 28, 6.5)
    t.pintar(corpo, t.rampa_campo(marrom, (t.yy - dy + 6) / 13))
    for x in (24, 32, 60, 68):  # perninhas curtas
        t.pintar(t.poly([(x - 2, dy + 3), (x + 2, dy + 3), (x + 2, dy + 9), (x - 2, dy + 9)]), t.rampa_campo(marrom[1:], (t.xx - x + 2) / 4))
        t.pintar(t.elip(x + .5, dy + 9, 2.6, 1), H('#5E3D1B'))
    t.pintar(t.linha([(18, dy - 3), (12, dy - 9), (10, dy - 8)], 2), H('#8A5425'))  # rabo abanando
    # cabeca
    hx, hy = 78, dy - 7
    t.pintar(t.elip(hx, hy, 7, 6), t.rampa_campo(marrom, np.hypot(t.xx - hx + 3, t.yy - hy + 3) / 11))
    t.pintar(t.elip(hx + 7, hy + 2, 5, 3), t.rampa_campo(['#AA6A31', '#9A6E47'], (t.yy - hy) / 5))  # focinho
    t.pintar(t.elip(hx + 11.5, hy + 1, 1.6, 1.4), H('#242424'))
    t.pintar(t.elip(hx - 3, hy + 3, 3, 6), t.rampa_campo(['#7D4215', '#5E3D1B'], (t.yy - hy) / 8))  # orelha
    t.pintar(t.elip(hx + 2, hy - 1, 1.3, 1.6), H(ESC)); t.lab[hy - 2, hx + 2] = H('#FAFBFD')
    t.pintar(t.linha([(hx + 6, hy + 4), (hx + 9, hy + 5), (hx + 11, hy + 3)], 1), H('#5E3D1B'))
    t.pintar(t.elip(hx + 8, hy + 6, 1.4, 1.4), H('#E87B7B'))  # linguinha
    # cachecol listrado comprido
    cach = t.poly([(hx - 7, hy + 3), (hx + 1, hy + 5), (hx + 1, hy + 9), (hx - 7, hy + 7)])
    lis = ((t.xx // 2) % 2 == 0)
    t.pintar(cach & lis, H('#58C392')); t.pintar(cach & ~lis, H('#F0F0F0'))
    ponta = t.poly([(hx - 6, hy + 6), (hx - 3, hy + 7), (hx - 6, hy + 17), (hx - 9, hy + 16)])
    lis2 = ((t.yy // 2) % 2 == 0)
    t.pintar(ponta & lis2, H('#45AE7E')); t.pintar(ponta & ~lis2, H('#DDDDDD'))
    # bolinha de la
    t.pintar(t.elip(14, 52, 4, 3.6), t.rampa_campo(['#FEB969', '#ED9507', '#D68100'], (t.yy - 48) / 8))
    t.pintar(t.linha([(14, 50), (16, 54)], 1) | t.linha([(11, 52), (17, 51)], 1), H('#D68100'))
    t.grao(0.009); t.moldura()
    return t.img()

if __name__ == '__main__':
    for n, f in [('baleia', baleia), ('trem', trem), ('salsicha', salsicha)]:
        Image.fromarray(f().astype(np.uint8)).save(f'r7_{n}.png')
