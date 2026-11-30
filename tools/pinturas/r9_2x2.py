from kit import *
import math

# rodada 9: 2x2 para publico jovem adulto (clima, estetica, humor seco; personagem com carinha)
ESC = '#2F2F2F'
MAD = ['#A87D49', '#946E40', '#7F6035', '#715431', '#5E482C', '#4E3A22']


def olho_fechado(t, x, y, w=2, cor=ESC):
    for dx in range(-w, w + 1):
        t.lab[y + (1 if abs(dx) < w else 0), x + dx] = H(cor)


# ---------------- 1. noite de chuva na janela (lo-fi) ----------------
def chuva(seed=91):
    t = Tela(64, 64, seed)
    # parede do quarto
    t.lab[:] = t.rampa_campo(['#5D6A69', '#3C4545', '#2B3236'], t.xx / 64)
    # janela: cidade de noite
    jx0, jy0, jx1, jy1 = 8, 7, 50, 40
    jan = t.poly([(jx0, jy0), (jx1, jy0), (jx1, jy1), (jx0, jy1)])
    t.pintar(jan, t.rampa_campo(['#213A71', '#2C498C', '#44689B'], (t.yy - jy0) / 33))
    for (x, w, h) in [(9, 6, 10), (15, 5, 15), (20, 7, 8), (27, 5, 17), (32, 8, 11), (40, 5, 14), (45, 6, 9)]:
        p = t.poly([(x, jy1 - h), (x + w, jy1 - h), (x + w, jy1), (x, jy1)]) & jan
        t.pintar(p, H('#272E31'), .85)
    for (x, y) in [(11, 33), (17, 28), (17, 32), (29, 26), (29, 30), (35, 33), (42, 29), (47, 34), (22, 36)]:
        t.brilho(t.elip(x, y, .8, .8), '#E1AD4C', 1.4, .55); t.lab[y, x] = H('#FFDE9F')
    # gotas escorrendo
    for (x, y, l) in [(13, 10, 4), (24, 14, 6), (36, 9, 3), (44, 17, 5), (19, 22, 3), (31, 20, 4), (47, 10, 3)]:
        t.pintar(t.linha([(x, y), (x, y + l)], 1) & jan, H('#8BC6E8'), .55); t.pintar(t.elip(x + .5, y + l + .5, .8, .9) & jan, H('#BAD4E3'), .8)
    # caixilho de madeira
    cx = (t.xx == jx0) | (t.xx == jx1) | (t.xx == 29)
    cy = (t.yy == jy0) | (t.yy == 23)
    t.pintar(((cx & (t.yy >= jy0) & (t.yy <= jy1)) | (cy & (t.xx >= jx0) & (t.xx <= jx1))), H('#7F6035'))
    # luz quente do abajur
    t.brilho(t.elip(58, 30, 3, 3), '#E1AD4C', 9, .28)
    t.pintar(t.poly([(54, 24), (62, 24), (63, 31), (53, 31)]), t.rampa_campo(['#FFDE9F', '#E1AD4C'], (t.yy - 24) / 7))
    t.pintar(t.linha([(58, 31), (58, 41)], 1), H('#5E482C'))
    # peitoril
    t.pintar(t.poly([(4, 41), (64, 41), (64, 45), (4, 45)]), t.rampa_campo(MAD, (t.yy - 41) / 5))
    t.pintar(t.linha([(4, 41), (64, 41)], 1), H('#A87D49'))
    t.pintar(t.yy > 45, t.rampa_campo(['#3C4545', '#2B3236'], (t.yy - 45) / 18))
    # vasinho com planta
    t.pintar(t.poly([(42, 34), (48, 34), (47, 41), (43, 41)]), t.rampa_campo(['#CE7055', '#C3553D'], (t.xx - 42) / 6))
    for (a, b) in [((45, 34), (41, 27)), ((45, 34), (46, 25)), ((45, 34), (50, 28))]:
        t.pintar(t.linha([a, b], 1), H('#557522')); t.pintar(t.elip(b[0], b[1], 2, 1.4), t.rampa_campo(['#739D31', '#557522'], (t.yy - b[1] + 1) / 3))
    # gato cinza dormindo enrolado
    gx, gy = 24, 38
    gato = ['#FFA837', '#EA8C32', '#D5812F', '#C87829']
    t.pintar(t.elip(gx, gy, 10, 4), t.rampa_campo(gato, (t.yy - gy + 4) / 8))
    cab = t.elip(gx - 8, gy - 1, 4.5, 3.6)
    for s in (-1, 1):
        t.pintar(t.poly([(gx - 8 + s * 1, gy - 3), (gx - 8 + s * 4, gy - 7), (gx - 8 + s * 4, gy - 2)]), H('#D5812F'))
    t.pintar(cab, t.rampa_campo(gato, (t.yy - gy + 4) / 8))
    t.pintar(t.linha([(gx + 9, gy + 2), (gx + 2, gy + 3), (gx - 4, gy + 3)], 1), H('#B56E24'))  # rabo em volta
    olho_fechado(t, gx - 10, gy - 1, 1); olho_fechado(t, gx - 6, gy - 1, 1)
    t.pintar(t.elip(gx - 8, gy + 1, .8, .6), H('#ECA0A0'))
    t.brilho(t.elip(gx + 4, gy - 3, 5, 1), '#FFDE9F', 1.5, .18)  # luz do abajur no dorso
    # caneca fumegante
    t.pintar(t.poly([(6, 35), (12, 35), (12, 41), (6, 41)]), t.rampa_campo(['#F0F0F0', '#DDDDDD'], (t.xx - 6) / 6))
    t.pintar(t.elip(13, 38, 1.8, 2) & ~t.elip(13, 38, .7, .9), H('#DDDDDD'))
    t.pintar(t.linha([(6, 35), (12, 35)], 1), H('#6F4A25'))
    for x0 in (8, 10):
        t.pintar(t.linha([(x0, 33), (x0 - 1, 31), (x0, 29), (x0 - 1, 27)], 1), H('#CDDFEB'), .45)
    t.grao(0.009); t.moldura()
    return t.img()


# ---------------- 2. capivara no ofuro ----------------
def capivara(seed=93):
    t = Tela(64, 64, seed)
    t.lab[:] = t.rampa_campo(['#8A6BD8', '#B45ABC', '#E87B7B', '#FFC57E'], t.yy / 40)
    # cercado de bambu atras
    for x in range(4, 64, 5):
        t.pintar(t.poly([(x, 18), (x + 4, 18), (x + 4, 40), (x, 40)]), t.rampa_campo(['#99A132', '#87942A', '#778323'], (t.xx - x) / 4))
        t.pintar(t.linha([(x, 26), (x + 4, 26)], 1), H('#698D2E'))
    t.pintar(t.linha([(0, 18), (64, 18)], 1), H('#698D2E'))
    # pedras da borda
    for (x, y, r) in [(6, 42, 7), (18, 40, 6), (30, 41, 6), (42, 40, 6), (55, 42, 8)]:
        t.pintar(t.elip(x, y, r, 4), t.rampa_campo(['#A3A8A8', '#8D9898', '#777E7E'], (t.yy - y + 4) / 8))
    # agua quente
    agua = t.yy >= 44
    t.pintar(agua, t.rampa_campo(['#8BC6E8', '#7FB8E0', '#5687B8', '#4D79AC'], (t.yy - 44) / 20))
    # capivara
    cx, cy = 30, 40
    pel = ['#B18B58', '#9F7846', '#8C6A51', '#82582E']
    t.pintar(t.elip(cx, cy + 5, 13, 7), t.rampa_campo(pel, (t.yy - cy) / 12))
    cab = t.poly([(cx - 4, cy - 9), (cx + 10, cy - 8), (cx + 14, cy - 2), (cx + 13, cy + 3), (cx - 4, cy + 4), (cx - 7, cy - 3)])
    t.pintar(cab, t.rampa_campo(pel, (t.yy - cy + 9) / 13))
    t.pintar(t.elip(cx + 12, cy, 3, 3.4), t.rampa_campo(['#8C6A51', '#82582E'], (t.yy - cy + 3) / 6))  # focinho
    t.pintar(t.elip(cx + 13, cy - 1, .8, 1), H('#4D2E14'))
    t.pintar(t.elip(cx - 3, cy - 8, 2, 1.6), H('#82582E'))  # orelha
    olho_fechado(t, cx + 5, cy - 4, 2)  # cara de paz total
    t.pintar(t.elip(cx + 6, cy - 2, 1.6, 1), H('#E87B7B'), .4)
    # agua cobrindo + linha d'agua
    t.pintar(agua & t.elip(cx, cy + 5, 13, 7), H('#7FB8E0'), .6)
    t.pintar(t.linha([(cx - 14, 44), (cx + 14, 44)], 1), H('#BAD4E3'), .8)
    # yuzu na cabeca
    t.pintar(t.elip(cx + 2, cy - 11, 3.4, 3), t.rampa_campo(['#FFA837', '#FE9C3A', '#EA8C32'], (t.yy - cy + 14) / 6))
    t.pintar(t.elip(cx + 2, cy - 14, 1.6, .8), H('#739D31'))
    t.lab[cy - 12, cx + 1] = H('#FFD6A7')
    # toalhinha dobrada na pedra
    t.pintar(t.poly([(50, 35), (60, 35), (60, 39), (50, 39)]), t.rampa_campo(['#F0F0F0', '#DDDDDD'], (t.yy - 35) / 4))
    t.pintar(t.linha([(50, 37), (60, 37)], 1), H('#E87B7B'), .7)
    # vapor
    t.pintar(t.suave(t.elip(18, 28, 8, 3), 1.2), H('#EEF4F9'), .35); t.pintar(t.suave(t.elip(48, 24, 7, 2.6), 1.2), H('#EEF4F9'), .3)
    # outras 2 laranjas boiando
    for (x, y) in [(12, 51), (48, 58)]:
        t.pintar(t.elip(x, y, 2.2, 1.6), H('#FE9C3A')); t.lab[y - 1, x - 1] = H('#FFD6A7')
    t.grao(0.009); t.moldura()
    return t.img()


# ---------------- 3. van na estrada do deserto ----------------
def van(seed=97):
    t = Tela(64, 64, seed)
    t.lab[:] = t.rampa_campo(['#E89E31', '#E1AD4C', '#F4D0BF', '#F5D8C9'], t.yy / 34)
    sol = t.elip(46, 30, 7, 7); t.brilho(sol, '#FFEED8', 4, .4); t.pintar(sol, H('#FFEED8'))
    # mesetas terracota
    t.pintar(t.poly([(0, 26), (10, 26), (12, 24), (22, 24), (25, 34), (0, 34)]), t.rampa_campo(['#CE6550', '#C3553D', '#97442D'], (t.xx) / 26))
    t.pintar(t.poly([(52, 28), (60, 28), (62, 30), (64, 30), (64, 34), (48, 34)]), t.rampa_campo(['#CE7055', '#C3553D'], (t.xx - 48) / 16))
    t.pintar(t.linha([(0, 27), (11, 27)], 1) | t.linha([(12, 25), (22, 25)], 1), H('#D58472'))
    # chao de areia
    t.pintar(t.yy >= 34, t.rampa_campo(['#EAD2B8', '#E0D8C8', '#D0B496', '#C2B49A'], (t.yy - 34) / 30))
    # estrada em perspectiva
    est = t.poly([(29, 34), (35, 34), (60, 64), (4, 64)])
    t.pintar(est, t.rampa_campo(['#696969', '#525252', '#464646'], (t.yy - 34) / 30))
    for (y0, y1) in [(36, 38), (42, 45), (50, 55), (59, 64)]:
        t.pintar(t.poly([(31.6, y0), (32.4, y0), (32.6 + (y1 - 34) * .03, y1), (31.4 - (y1 - 34) * .03, y1)]), H('#FED05E'))
    # cacto com carinha (piscadela)
    cx, cy = 10, 44
    verde = ['#8BB043', '#739D31', '#628627']
    corpo = t.poly([(cx - 2, cy - 12), (cx + 2, cy - 12), (cx + 3, cy + 6), (cx - 3, cy + 6)]) | t.elip(cx, cy - 12, 2.4, 2)
    braco = t.linha([(cx + 2, cy - 2), (cx + 6, cy - 2), (cx + 6, cy - 8)], 2) | t.linha([(cx - 2, cy), (cx - 5, cy), (cx - 5, cy - 5)], 2)
    t.pintar(corpo | braco, t.rampa_campo(verde, (t.xx - cx + 4) / 9))
    t.lab[cy - 8, cx - 1] = H(ESC); t.lab[cy - 8, cx + 1] = H(ESC); t.lab[cy - 7, cx + 1] = H(ESC)
    t.lab[cy - 6, cx] = H('#557522')
    t.pintar(t.elip(cx, cy - 14, 1.3, 1), H('#E87B7B'))  # florzinha
    # van (frente) vindo pela estrada
    vx, vy = 36, 52
    t.pintar(t.elip(vx, vy + 8, 13, 2), H('#383838'), .5)
    t.pintar(t.poly([(vx - 11, vy - 4), (vx + 11, vy - 4), (vx + 11, vy + 7), (vx - 11, vy + 7)]), t.rampa_campo(['#58C392', '#45AE7E'], (t.xx - vx + 11) / 22))
    teto = t.poly([(vx - 10, vy - 13), (vx + 10, vy - 13), (vx + 11, vy - 4), (vx - 11, vy - 4)])
    t.pintar(teto, t.rampa_campo(['#F0F0F0', '#DDDDDD'], (t.yy - vy + 13) / 9))
    for s in (-1, 1):  # para-brisas
        t.pintar(t.poly([(vx + s * 1, vy - 11), (vx + s * 9, vy - 11), (vx + s * 9.5, vy - 5), (vx + s * 1, vy - 5)]), t.rampa_campo(['#BAD4E3', '#8EC9EB'], (t.yy - vy + 11) / 6))
    t.pintar(t.linha([(vx - 11, vy - 4), (vx + 11, vy - 4)], 1), H('#45AE7E'))
    for s in (-1, 1):  # farois = olhos
        t.pintar(t.elip(vx + s * 7, vy + 1, 2.2, 2.2), H('#FFEED8')); t.pintar(t.elip(vx + s * 7 + .4, vy + 1.3, 1, 1.1), H(ESC))
    t.pintar(t.linha([(vx - 3, vy + 4), (vx, vy + 5), (vx + 3, vy + 4)], 1), H('#383838'))  # sorriso de para-choque
    t.pintar(t.poly([(vx - 11, vy + 6), (vx + 11, vy + 6), (vx + 11, vy + 8), (vx - 11, vy + 8)]), H('#A3A3A3'))
    t.pintar(t.elip(vx, vy - 1, 2, 1.6), H('#F0F0F0')); t.pintar(t.elip(vx, vy - 1, 1, .8), H('#45AE7E'))
    # prancha no teto
    t.pintar(t.elip(vx, vy - 14.5, 12, 1.4), t.rampa_campo(['#FE9C3A', '#E89E31'], (t.xx - vx + 12) / 24))
    t.pintar(t.linha([(vx - 11, vy - 14), (vx + 11, vy - 14)], 1), H('#FFF2DB'), .7)
    t.grao(0.009); t.moldura()
    return t.img()


if __name__ == '__main__':
    for n, f in [('chuva', chuva), ('capivara', capivara), ('van', van)]:
        Image.fromarray(f().astype(np.uint8)).save(f'r9_{n}.png')
