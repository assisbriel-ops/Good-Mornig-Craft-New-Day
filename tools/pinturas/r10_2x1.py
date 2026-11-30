from kit import *
import math

# rodada 10: 2x1 (64x32). Legibilidade antes do conceito: 1 personagem grande, fundo de 2 a 3 faixas.
ESC = '#2F2F2F'


def olho(t, x, y):
    t.pintar(t.elip(x, y, 1.1, 1.4), H(ESC)); t.lab[int(y - 1), int(x)] = H('#FAFBFD')


def fechado(t, x, y, w=1):
    for dx in range(-w, w + 1): t.lab[y + (1 if abs(dx) < w else 0), x + dx] = H(ESC)


# ---------------- 1. gato se espreguicando ----------------
def gato(seed=101):
    t = Tela(64, 32, seed)
    t.lab[:] = t.rampa_campo(['#5D6A69', '#3C4545'], t.yy / 22)
    t.pintar(t.yy >= 23, t.rampa_campo(['#A87D49', '#946E40', '#7F6035'], (t.yy - 23) / 8))
    t.pintar(t.yy == 23, H('#FFF2DB'))
    # sol da janela no chao
    t.brilho(t.elip(30, 14, 14, 6), '#FFDE9F', 6, .18)
    pel = ['#F1EEE7', '#E9E3D7', '#E0D8C8', '#D7CDB9']
    # traseiro empinado + corpo inclinado
    corpo = t.poly([(18, 13), (40, 17), (42, 22), (16, 21)]) | t.elip(42, 15, 6, 6)
    t.pintar(corpo, t.rampa_campo(pel, (t.yy - 10) / 13))
    t.pintar(t.linha([(46, 11), (50, 6), (52, 4)], 2), H('#E0D8C8'))  # rabo pra cima
    t.pintar(t.elip(53, 4, 1.4, 1.4), H('#CCB691'))
    for (x, y) in [(40, 18), (45, 18)]:  # patas de tras
        t.pintar(t.poly([(x - 1.5, y), (x + 1.5, y), (x + 1.5, 23), (x - 1.5, 23)]), H('#E9E3D7'))
    # patas da frente esticadas
    t.pintar(t.poly([(6, 20), (20, 19), (20, 23), (5, 23)]), t.rampa_campo(pel, (t.yy - 19) / 4))
    t.pintar(t.elip(6, 22, 2.4, 1.3), H('#F1EEE7'))
    # cabeca baixa
    hx, hy = 15, 17
    for s in (-1, 1):
        t.pintar(t.poly([(hx + s * 1, hy - 3), (hx + s * 5, hy - 8), (hx + s * 6, hy - 1)]), H('#E9E3D7'))
    t.pintar(t.elip(hx, hy, 6, 4.6), t.rampa_campo(pel, (t.yy - hy + 4) / 9))
    fechado(t, hx - 3, hy - 1); fechado(t, hx + 3, hy - 1)
    t.pintar(t.elip(hx, hy + 1.5, .9, .6), H('#E87B7B'))
    t.pintar(t.linha([(hx - 1, hy + 3), (hx + 1, hy + 3)], 1), H('#CCB691'))
    # manchas laranja
    t.pintar(t.elip(32, 16, 4, 2.6) & corpo, H('#FFA837'), .8)
    t.pintar(t.elip(hx + 3, hy - 3, 2.4, 1.6), H('#FFA837'), .8)
    t.grao(0.009); t.moldura()
    return t.img()


# ---------------- 2. caracol na folha ----------------
def caracol(seed=103):
    t = Tela(64, 32, seed)
    t.lab[:] = t.rampa_campo(['#E4D6A6', '#EAD182', '#E1AD4C'], t.yy / 30)
    # folha grande deitada
    fol = t.poly([(2, 26), (16, 19), (40, 18), (60, 22), (62, 26), (40, 30), (14, 30)])
    t.pintar(fol, t.rampa_campo(['#99B235', '#8BA521', '#7C9215', '#687A13'], (t.yy - 18) / 12))
    t.pintar(t.linha([(4, 26), (30, 24), (60, 24)], 1), H('#A1B739'))
    for x in (14, 26, 38, 50): t.pintar(t.linha([(x, 24), (x + 4, 20)], 1) | t.linha([(x, 25), (x + 4, 28)], 1), H('#A1B739'), .7)
    # gota
    t.pintar(t.elip(52, 21, 2, 1.6), H('#BAD4E3'), .8); t.lab[20, 52] = H('#FAFBFD')
    # caracol
    cx, cy = 30, 20
    corpo = t.poly([(14, 23), (36, 23), (40, 21), (40, 24), (14, 25)]) | t.elip(16, 19, 3.4, 4.6)
    t.pintar(corpo, t.rampa_campo(['#F5D8C9', '#EECAB9', '#DAA992'], (t.yy - 15) / 10))
    for dx in (-1, 2):  # antenas
        t.pintar(t.linha([(16 + dx, 15), (14 + dx * 2, 9)], 1), H('#DAA992'))
        t.pintar(t.elip(14 + dx * 2 + .5, 8.5, 1.3, 1.3), H('#2F2F2F'))
        t.lab[8, 14 + dx * 2] = H('#FAFBFD')
    t.pintar(t.linha([(14, 21), (16, 22), (18, 21)], 1), H('#97442D'))
    t.pintar(t.elip(19, 20, 1.2, .8), H('#ECA0A0'), .7)
    # concha em espiral
    conc = t.elip(cx, cy - 3, 9, 8.5)
    ang = np.arctan2(t.yy + .5 - (cy - 3), t.xx + .5 - cx); r = np.hypot(t.xx + .5 - cx, t.yy + .5 - (cy - 3))
    esp = ((r - 1.4 * ((ang + math.pi) % (2 * math.pi))) % 3.2) < 1.1
    t.pintar(conc, t.rampa_campo(['#E59052', '#D57A36', '#BC6320'], (t.yy - cy + 11) / 17))
    t.pintar(conc & esp & (r > 1.2), H('#97442D'), .75)
    t.pintar(t.elip(cx - 3, cy - 8, 2.4, 1.4) & conc, H('#FFC57E'), .7)
    t.grao(0.009); t.moldura()
    return t.img()


# ---------------- 3. sapo na vitoria-regia ----------------
def sapo(seed=107):
    t = Tela(64, 32, seed)
    t.lab[:] = t.rampa_campo(['#6484C7', '#8A6BD8', '#B45ABC'], t.yy / 20)
    lua = t.elip(52, 8, 4, 4); t.brilho(lua, '#FFFFCC', 3, .35); t.pintar(lua, H('#FFFFCC'))
    for (x, y) in [(8, 5), (18, 9), (30, 4), (42, 12), (60, 15)]: t.lab[y, x] = H('#FFFFCC')
    t.pintar(t.yy >= 20, t.rampa_campo(['#486DBB', '#3159AA', '#2C498C'], (t.yy - 20) / 11))
    for (x, y) in [(6, 24), (50, 27), (58, 22)]: t.pintar(t.linha([(x, y), (x + 4, y)], 1), H('#8A6BD8'), .6)
    # vitoria-regia
    t.pintar(t.elip(30, 24, 18, 4) & ~t.poly([(30, 24), (36, 20), (40, 20)]), t.rampa_campo(['#8BB043', '#739D31', '#557522'], (t.yy - 20) / 8))
    t.pintar(t.elip(30, 24.5, 15, 2.6) & ~t.elip(30, 23.5, 14, 2.4), H('#557522'), .5)
    # sapo grande
    sx, sy = 28, 16
    verde = ['#A1B739', '#8BB043', '#739D31', '#628627']
    t.pintar(t.elip(sx, sy + 3, 9, 6), t.rampa_campo(verde, (t.yy - sy + 3) / 12))
    for s in (-1, 1):
        t.pintar(t.elip(sx + s * 5, sy - 3, 3.4, 3.4), t.rampa_campo(verde, (t.yy - sy + 6) / 8))
        t.pintar(t.elip(sx + s * 5, sy - 3, 2, 2.2), H('#FAFBFD'))
        t.pintar(t.elip(sx + s * 5 + .3, sy - 2.6, 1.1, 1.4), H(ESC))
        t.pintar(t.elip(sx + s * 8, sy + 8, 3.4, 1.5), H('#739D31'))  # patas
    t.pintar(t.elip(sx, sy + 5, 5.5, 3.4), H('#E4D6A6'))  # barriga
    for dx in range(-4, 5):  # sorrisao
        t.lab[sy + 1 + int(round((1 - (dx / 4) ** 2) * 1.6)), sx + dx] = H('#4D2E14')
    t.pintar(t.elip(sx - 6, sy + 2, 1.4, .9) | t.elip(sx + 6, sy + 2, 1.4, .9), H('#ECA0A0'), .6)
    # vaga-lume
    t.brilho(t.elip(44, 10, 1, 1), '#FFEF6B', 2, .8); t.lab[10, 44] = H('#FFFFCC')
    t.grao(0.009); t.moldura()
    return t.img()


if __name__ == '__main__':
    for n, f in [('gato', gato), ('caracol', caracol), ('sapo', sapo)]:
        Image.fromarray(f().astype(np.uint8)).save(f'r10_{n}.png')
