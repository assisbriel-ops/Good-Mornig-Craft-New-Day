from kit import *
import math

ESC = '#2F2F2F'
MAD = ['#A87D49', '#946E40', '#7F6035', '#715431', '#5E482C', '#4E3A22']
ESC_MAD = ['#653D1D', '#553319', '#402715', '#332113']
VERDE = ['#A1B739', '#99B235', '#8BA521', '#7C9215', '#687A13']
PRETO = ['#525252', '#464646', '#383838', '#2C2C2C']
PAPEL = ['#FFF2DB', '#FFEED8', '#F7E3CC', '#F2DDC7', '#EAD2B8', '#D0B496']
GATO = ['#DA8941', '#D3823A', '#CF7E36', '#AA6A31', '#8A5425']
LUNETA = ['#D58472', '#CE7055', '#C3553D', '#97442D', '#752C2E']

def chapeu_pirata(t, x, y, w):
    t.pintar(t.elip(x, y, w, w * .32), t.rampa_campo(PRETO, (t.xx - x + w) / (2 * w)))
    t.pintar(t.elip(x, y - w * .3, w * .62, w * .5) & (t.yy < y), t.rampa_campo(PRETO, (t.xx - x + w) / (2 * w)))
    t.lab[int(y - w * .35), int(x)] = H('#F0F0F0')
    t.lab[int(y - w * .35) + 1, int(x) - 1] = H('#DDDDDD'); t.lab[int(y - w * .35) + 1, int(x) + 1] = H('#DDDDDD')

# ---------------- 1. papagaio pirata na cabine ----------------
def papagaio(seed=61):
    t = Tela(64, 64, seed)
    t.lab[:] = t.rampa_campo(ESC_MAD[::-1][::-1], np.full((64, 64), 0.) + (t.yy / 64) * .5 + .2)
    for x in range(0, 64, 9):  # tabuas da parede
        t.pintar(t.linha([(x, 0), (x, 64)], 1), H('#332113'), .7)
    # lanterna com luz quente
    lx, ly = 12, 18
    t.brilho(t.elip(lx, ly, 14, 14), '#FFA837', 9, .45)
    t.brilho(t.elip(lx, ly, 6, 6), '#FFDE9F', 4, .4)
    t.pintar(t.linha([(lx, 4), (lx, 12)], 1), H('#696969'))
    t.pintar(t.poly([(lx - 3, 12), (lx + 3, 12), (lx + 3, 22), (lx - 3, 22)]), H('#7E7E7E'))
    t.pintar(t.poly([(lx - 2, 13), (lx + 2, 13), (lx + 2, 21), (lx - 2, 21)]), t.rampa_campo(['#FFDE9F', '#FFA837'], (t.yy - 13) / 8))
    t.pintar(t.linha([(lx - 3, 12), (lx + 3, 12)], 1) | t.linha([(lx - 3, 22), (lx + 3, 22)], 1), H('#696969'))
    # escotilha com mar ao luar
    ex, ey = 49, 17
    t.pintar(t.elip(ex, ey, 9, 9), t.rampa_campo(['#CE7055', '#C3553D', '#97442D'], (t.xx - ex + 9) / 18))  # aro de cobre
    t.pintar(t.elip(ex, ey, 7, 7), t.rampa_campo(['#213A71', '#2C498C', '#3159AA'], (t.yy - ey + 7) / 14))
    t.pintar(t.elip(ex, ey, 7, 7) & (t.yy > ey + 2), H('#213A71'), .7)
    t.pintar(t.elip(ex + 3, ey - 3, 1.8, 1.8), H('#FFF2DB'))
    t.pintar(t.linha([(ex - 4, ey + 4), (ex + 5, ey + 4)], 1), H('#6484C7'), .6)
    t.pintar(t.linha([(ex - 5, ey - 5), (ex - 3, ey - 6)], 1), H('#FFFFFF'), .4)
    # mapinha pregado
    t.pintar(t.poly([(4, 36), (16, 35), (17, 46), (5, 47)]), t.rampa_campo(PAPEL, (t.yy - 35) / 12))
    t.pintar(t.elip(10, 41, 3, 2), H('#99B235'), .8)
    t.pintar(t.linha([(13, 38), (14, 40)], 1) | t.linha([(14, 38), (13, 40)], 1), H('#C43232'))
    t.lab[36, 10] = H('#7E7E7E')
    # poleiro
    t.pintar(t.linha([(18, 52), (58, 52)], 2), t.rampa_campo(MAD, np.full((64, 64), .3)))
    t.pintar(t.linha([(38, 53), (38, 64)], 2), H('#5E482C'))
    # papagaio
    px, py = 36, 37
    t.pintar(t.poly([(px - 2, py + 10), (px + 3, py + 10), (px + 1, py + 22), (px - 3, py + 20)]), t.rampa_campo(['#C43232', '#9A3336'], (t.yy - py - 10) / 12))  # cauda
    t.pintar(t.elip(px, py + 4, 6.5, 9), t.rampa_campo(VERDE, np.hypot(t.xx - px + 3, t.yy - py + 2) / 14))
    t.pintar(t.elip(px - 3, py + 6, 3.5, 6.5), t.rampa_campo(['#7C9215', '#687A13'], (t.yy - py) / 12))  # asa
    t.pintar(t.elip(px - 3, py + 11, 2.5, 2), H('#3159AA'))  # ponta azul
    t.pintar(t.elip(px - 3.5, py + 9, 2.6, 1.4), H('#C43232'))
    t.pintar(t.elip(px + 1, py - 5, 5.5, 5.5), t.rampa_campo(VERDE, np.hypot(t.xx - px, t.yy - py + 8) / 10))
    t.pintar(t.elip(px + 3, py - 4, 2.2, 2.2), H('#F0F0F0'))  # bochecha branca
    t.lab[py - 5, px + 3] = H(ESC)
    t.pintar(t.poly([(px + 5, py - 6), (px + 9, py - 4), (px + 6, py - 1), (px + 5, py - 3)]), t.rampa_campo(['#E59052', '#BC6320'], (t.yy - py + 6) / 5))
    t.pintar(t.linha([(px - 4, py - 8), (px + 6, py - 3)], 1), H('#1B1B1B'))  # fita do tapa-olho
    t.pintar(t.elip(px - 1, py - 4, 1.8, 1.8), H('#1B1B1B'))
    chapeu_pirata(t, px + 1, py - 9, 7)
    for fx in (px - 2, px + 2):
        t.pintar(t.linha([(fx, py + 12), (fx, py + 14)], 1), H('#969696'))
    t.grao(0.010); t.moldura()
    return t.img()

# ---------------- 2. mapa do tesouro ----------------
def mapa(seed=63):
    t = Tela(64, 64, seed)
    t.lab[:] = t.rampa_campo(ESC_MAD, (t.xx + t.yy) / 128)
    for y in range(0, 64, 10):
        t.pintar(t.linha([(0, y), (64, y + 2)], 1), H('#22150E'), .5)
    # mapa (pergaminho levemente torto) com sombra
    pts = [(9, 8), (55, 6), (57, 54), (8, 57)]
    t.pintar(t.suave(t.poly([(p[0] + 2, p[1] + 2) for p in pts]), 1.2), H('#150C09'), .55)
    mp = t.poly(pts)
    borda = np.minimum.reduce([t.xx - 9, 56 - t.xx, t.yy - 7, 55 - t.yy]) / 10
    t.pintar(mp, t.rampa_campo(PAPEL[1:][::-1], np.clip(borda, 0, 1)))
    # pontas enroladas
    t.pintar(t.elip(9, 9, 3, 3) & mp, H('#D0B496'))
    t.pintar(t.elip(56, 54, 3, 3) & mp, H('#D0B496'))
    # mar desenhado (tinta azul)
    for (x0, y0) in [(14, 14), (40, 46), (46, 16), (16, 46)]:
        for k in range(2):
            t.pintar(t.linha([(x0, y0 + k * 3), (x0 + 2, y0 - 1 + k * 3), (x0 + 4, y0 + k * 3)], 1), H('#486DBB'), .55)
    # ilha
    il = t.poly([(20, 26), (28, 20), (38, 21), (46, 27), (44, 38), (34, 42), (24, 40), (18, 33)])
    t.pintar(t.suave(il, 1.2), H('#6CA0E0'), .35)
    t.pintar(il, t.rampa_campo(['#A1B739', '#99B235', '#8BA521'], (t.yy - 20) / 22) * .75 + H('#F2DDC7') * .25)
    t.pintar(t.elip(36, 28, 4, 2.5), H('#7D4215'), .5)  # montanhinha
    t.pintar(t.poly([(33, 28), (36, 24), (39, 28)]), H('#99521E'), .7)
    # palmeirinha
    t.pintar(t.linha([(25, 33), (26, 29)], 1), H('#7D4215'))
    for d in (-1, 1): t.pintar(t.linha([(26, 29), (26 + d * 3, 30)], 1), H('#687A13'))
    # caminho tracejado ate o X
    trilha = [(14, 50), (20, 46), (24, 40), (27, 36), (31, 34), (36, 33), (40, 35)]
    for i in range(len(trilha) - 1):
        if i % 2 == 0: t.pintar(t.linha([trilha[i], trilha[i + 1]], 1), H('#97442D'), .85)
    # X vermelho
    t.pintar(t.linha([(39, 32), (43, 36)], 2) | t.linha([(43, 32), (39, 36)], 2), H('#C43232'))
    # rosa dos ventos
    rx, ry = 48, 47
    t.pintar(t.poly([(rx, ry - 5), (rx + 1, ry), (rx, ry + 5), (rx - 1, ry)]), H('#553319'))
    t.pintar(t.poly([(rx - 5, ry), (rx, ry - 1), (rx + 5, ry), (rx, ry + 1)]), H('#553319'))
    t.lab[ry - 5, rx] = H('#C43232')
    # moedinhas
    for (x, y) in [(5, 58), (58, 60), (60, 8)]:
        t.pintar(t.elip(x, y, 2.6, 2), t.rampa_campo(['#EAD182', '#EBBF3A', '#BE8300'], (t.yy - y + 2) / 4))
        t.lab[y - 1, x - 1] = H('#FEFDF3')
    # bussola sobre o mapa (canto)
    cx, cy = 15, 17
    t.pintar(t.suave(t.elip(cx + 1.5, cy + 1.5, 5.5, 5.5), 1), H('#553319'), .4)
    t.pintar(t.elip(cx, cy, 5.5, 5.5), t.rampa_campo(['#CE7055', '#C3553D', '#97442D'], (t.xx - cx + 5) / 11))
    t.pintar(t.elip(cx, cy, 4, 4), H('#FFEED8'))
    t.pintar(t.linha([(cx - 2, cy + 2), (cx + 2, cy - 2)], 1), H('#C43232'))
    t.lab[cy, cx] = H(ESC)
    t.grao(0.010); t.moldura()
    return t.img()

# ---------------- 3. gatinho na gavea ao por do sol ----------------
def gavea(seed=67):
    t = Tela(64, 64, seed)
    t.lab[:] = t.rampa_campo(['#6039B1', '#8261D5', '#B45ABC', '#E87B7B', '#E59052', '#FEB969'], t.yy / 50)
    sol = t.elip(44, 46, 8, 8)
    t.brilho(sol, '#FFC57E', 6, .5)
    t.pintar(sol, t.rampa_campo(['#FFDE9F', '#FFC57E'], (t.yy - 38) / 16))
    for (cx, cy, rx) in [(14, 16, 10), (52, 26, 9), (24, 34, 7)]:
        t.pintar(t.suave(t.elip(cx, cy, rx, 1.6), .6), H('#D381DD'), .7)
        t.pintar(t.suave(t.elip(cx - 1, cy + 1, rx * .8, 1), .5), H('#F0ACAC'), .5)
    # mar ao longe
    mar = t.yy >= 50
    t.pintar(mar, t.rampa_campo(['#9D48A4', '#734AC6', '#4E289D'], (t.yy - 50) / 14))
    for row in (52, 55, 58, 61):
        x = t.rng.integers(0, 8)
        while x < 64:
            L = int(2 + t.rng.integers(0, 3))
            t.pintar(t.linha([(x, row), (x + L, row)], 1), H('#FFC57E'), .35 if 36 < x < 52 else .15); x += L + int(4 + t.rng.integers(0, 6))
    # ilhota roxa
    t.pintar(t.poly([(4, 50), (10, 46), (16, 47), (20, 50)]), H('#4E289D'), .8)
    # mastro + vela em contraluz
    t.pintar(t.linha([(24, 64), (24, 20)], 2), H('#22150E'))
    # gavea (cesto)
    gx, gy = 30, 50
    ces = t.poly([(gx - 15, gy), (gx + 15, gy), (gx + 13, gy + 12), (gx - 13, gy + 12)])
    t.pintar(ces, t.rampa_campo(['#653D1D', '#553319', '#402715', '#332113'], (t.xx - gx + 15) / 30))
    for y in (gy + 4, gy + 8):
        t.pintar(t.linha([(gx - 15, y), (gx + 15, y)], 1) & ces, H('#22150E'), .7)
    t.pintar(t.linha([(gx - 15, gy), (gx + 15, gy)], 1), H('#E59052'))
    # gatinho laranja com bandana e luneta (maior)
    cx, cy = 29, 37
    t.pintar(t.elip(cx, cy + 9, 7, 5), t.rampa_campo(GATO, (t.xx - cx + 7) / 14))
    for s_ in (-1, 1):
        t.pintar(t.poly([(cx + s_ * 8, cy - 2), (cx + s_ * 7, cy - 11), (cx + s_ * 2, cy - 6)]), H('#D3823A'))
        t.pintar(t.poly([(cx + s_ * 7, cy - 4), (cx + s_ * 6.4, cy - 8), (cx + s_ * 4, cy - 6)]), H('#F5B6B6'), .8)
    t.pintar(t.elip(cx, cy, 8.5, 7), t.rampa_campo(['#ECECEC', '#DA8941', '#D3823A', '#CF7E36', '#AA6A31'], np.hypot(t.xx - cx + 3, t.yy - cy + 3) / 12 + .25))
    t.pintar(t.elip(cx, cy + 3.5, 4, 2.6), H('#ECECEC'), .85)  # focinho claro
    for k in range(3):  # listrinhas
        t.pintar(t.linha([(cx - 2 + k * 2, cy - 6), (cx - 2 + k * 2, cy - 4)], 1), H('#AA6A31'), .7)
    band = t.elip(cx, cy - 3, 8.7, 4.2) & (t.yy < cy - 2)
    t.pintar(band, t.rampa_campo(['#C84848', '#B53131', '#A12525'], (t.xx - cx + 8) / 16))
    for (x, y) in [(cx - 5, cy - 4), (cx, cy - 6), (cx + 4, cy - 4)]: t.lab[y, x] = H('#F0F0F0')
    t.pintar(t.poly([(cx - 8, cy - 3), (cx - 14, cy - 1), (cx - 12, cy + 2)]), H('#A12525'))
    # olho esquerdo aberto, o direito na luneta
    t.pintar(t.elip(cx - 3.5, cy + .5, 1.3, 1.6), H(ESC)); t.lab[cy - 1, cx - 4] = H('#FAFBFD')
    t.lab[cy + 3, cx] = H('#E16A6A')
    t.lab[cy + 4, cx - 1] = H('#8A5425'); t.lab[cy + 4, cx + 1] = H('#8A5425')
    t.pintar(t.elip(cx - 6, cy + 3, 1.4, .9), H('#E87B7B'), .5)
    lun = t.linha([(cx + 3, cy + 1), (cx + 17, cy - 4)], 4)
    t.pintar(lun, t.rampa_campo(LUNETA, (t.yy - cy + 6) / 8))
    t.pintar(t.linha([(cx + 9, cy - 3), (cx + 10, cy + 1)], 1), H('#BE8300'))
    t.pintar(t.elip(cx + 17.5, cy - 4, 1.6, 2.2), H('#FFD6A7'))
    t.pintar(t.elip(cx + 6, cy + 7, 2, 2), H('#DA8941'))  # patinha segurando
    # bandeirinha preta no topo
    t.pintar(t.linha([(24, 20), (24, 12)], 1), H('#22150E'))
    t.pintar(t.poly([(25, 12), (33, 13), (25, 17)]), H('#1B1B1B'))
    t.lab[14, 27] = H('#F0F0F0')
    # gaivota
    t.pintar(t.linha([(50, 12), (52, 13), (54, 12)], 1), H('#4E289D'), .8)
    t.grao(0.010); t.moldura()
    return t.img()

if __name__ == '__main__':
    for n, f in [('papagaio', papagaio), ('mapa', mapa), ('gavea', gavea)]:
        Image.fromarray(f().astype(np.uint8)).save(f'r6_{n}.png')
