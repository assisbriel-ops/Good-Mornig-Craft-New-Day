from kit import *
import math

ESC = '#2F2F2F'
MAD = ['#A87D49', '#946E40', '#7F6035', '#715431', '#5E482C', '#4E3A22']
LA_V = ['#C84848', '#B53131', '#A12525', '#841A1A']
LA_B = ['#F0F0F0', '#DDDDDD', '#C3C3C3', '#B8B8B8']
PORCO = ['#F5D8C9', '#F4D0BF', '#EECAB9', '#E8BCA7', '#DAA992']
CEU = ['#B3CDDC', '#BAD4E3', '#CDDFEB']
GRAMA = ['#759F33', '#719B2F', '#6E982C', '#628627']

def nuvens(t, lista):
    for (cx, cy, rx, ry) in lista:
        m = t.suave(t.elip(cx, cy, rx, ry), 1.0)
        t.pintar(m, t.rampa_campo(['#FAFBFD', '#EEF4F9', '#CDDFEB'], (t.yy - (cy - ry)) / (2 * ry)))

def rosto_porco(t, x, y):
    t.pintar(t.poly([(x - 7, y - 3), (x - 5, y - 9), (x - 2, y - 5)]), H('#E8BCA7'))
    t.pintar(t.poly([(x + 7, y - 3), (x + 5, y - 9), (x + 2, y - 5)]), H('#E8BCA7'))
    t.pintar(t.elip(x + .5, y, 7, 6), t.rampa_campo(PORCO, np.hypot(t.xx - x + 3, t.yy - y + 3) / 11))
    for ex in (x - 3, x + 3):
        t.lab[y - 2:y, ex] = H(ESC)
    t.pintar(t.elip(x + .5, y + 2.5, 3, 2), H('#DAA992'))
    t.lab[y + 2, x - 1] = H('#8C6A51'); t.lab[y + 2, x + 1] = H('#8C6A51')
    t.pintar(t.elip(x - 4.5, y + 2, 1.5, 1), H('#CE6550'), .45)
    t.pintar(t.elip(x + 5.5, y + 2, 1.5, 1), H('#CE6550'), .45)

# ---------------- 1. farol ----------------
def farol(seed=21):
    t = Tela(96, 128, seed)
    hz = 92
    t.lab[:] = t.rampa_campo(CEU, t.yy / hz)
    nuvens(t, [(18, 20, 13, 4), (26, 16, 8, 5), (78, 40, 12, 4), (86, 36, 7, 4)])
    mar = t.yy >= hz
    t.pintar(mar, t.rampa_campo(['#8EC9EB', '#4BABE8', '#349FE7', '#2B96DE'], (t.yy - hz) / 36))
    for row in range(hz + 3, 128, 4):
        x = t.rng.integers(-5, 5)
        while x < 96:
            L = int(3 + 4 * (row - hz) / 36 + t.rng.integers(0, 3))
            t.pintar(t.linha([(x, row), (x + L, row)], 1), H('#8EC9EB'), .5); x += L + int(6 + t.rng.integers(0, 7))
    # rochedo
    pedra = ['#AAAAAA', '#A0A0A0', '#969696', '#8A8A8A', '#717171', '#525252']
    roc = t.poly([(14, 128), (20, 104), (30, 96), (44, 92), (62, 94), (72, 100), (80, 112), (84, 128)])
    t.pintar(t.suave(roc, 1.2), H('#FAFBFD'), .6)
    t.pintar(roc, t.rampa_campo(pedra, (t.xx - 20) / 80 + (t.yy - 92) / 60))
    for pts in [[(30, 104), (38, 110), (36, 118)], [(56, 102), (64, 108)], [(66, 114), (72, 122)]]:
        t.pintar(t.linha(pts, 1), H('#525252'), .6)
    t.pintar(t.poly([(28, 98), (44, 93), (62, 95), (66, 99), (46, 98)]), t.rampa_campo(GRAMA, (t.yy - 93) / 6))
    # farol (listras de la vermelha e branca)
    fx, ftop, fbase = 46, 34, 96
    def larg(y): return 6 + 5 * (y - ftop) / (fbase - ftop)
    torre = t.poly([(fx - larg(ftop), ftop), (fx + larg(ftop), ftop), (fx + larg(fbase), fbase), (fx - larg(fbase), fbase)])
    faixa = (((t.yy - ftop) // 10) % 2 == 0)
    luz = np.clip((t.xx - (fx - 11)) / 22, 0, 1)
    t.pintar(torre & faixa, t.rampa_campo(LA_V, luz))
    t.pintar(torre & ~faixa, t.rampa_campo(LA_B, luz))
    # portinha e janelinhas
    t.pintar(t.poly([(fx - 3, 88), (fx + 3, 88), (fx + 3, 96), (fx - 3, 96)]), t.rampa_campo(MAD[2:], (t.xx - fx + 3) / 6))
    for y in (56, 74): t.pintar(t.elip(fx + .5, y, 1.5, 2.2), H('#33393D'))
    # varanda + lanterna + cupula
    t.pintar(t.poly([(fx - 9, 32), (fx + 9, 32), (fx + 9, 35), (fx - 9, 35)]), H('#33393D'))
    for x in range(fx - 8, fx + 9, 3): t.lab[30:32, x] = H('#33393D')
    t.pintar(t.linha([(fx - 9, 29), (fx + 9, 29)], 1), H('#33393D'))
    lant = t.poly([(fx - 5, 20), (fx + 5, 20), (fx + 5, 30), (fx - 5, 30)])
    t.pintar(lant, H('#FFFFCC'))
    t.pintar(t.linha([(fx, 20), (fx, 30)], 1), H('#EBB354'))
    t.pintar(t.poly([(fx - 7, 20), (fx + 7, 20), (fx, 11)]), t.rampa_campo(LA_V, (t.xx - fx + 7) / 14))
    t.lab[10, fx] = H('#33393D'); t.lab[9, fx] = H('#33393D')
    # facho de luz
    t.pintar(t.suave(t.poly([(fx + 5, 22), (96, 8), (96, 38), (fx + 5, 28)]), 2), H('#FFFFCC'), .35)
    t.pintar(t.suave(t.poly([(fx - 5, 22), (0, 12), (0, 30), (fx - 5, 28)]), 2), H('#FFFFCC'), .2)
    t.brilho(lant, '#FFFFCC', 5, .4)
    # gaivota de olhinho
    for (gx, gy) in [(20, 52), (74, 62)]:
        t.pintar(t.linha([(gx - 4, gy - 2), (gx - 1, gy), (gx, gy), (gx + 3, gy - 2)], 1), H('#33393D'), .8)
    # barquinho
    t.pintar(t.poly([(4, 104), (14, 104), (12, 106), (6, 106)]), H('#715431'))
    t.pintar(t.poly([(9, 95), (9, 103), (13, 103)]), H('#EEF4F9'))
    t.grao(0.010); t.moldura()
    return t.img()

# ---------------- 2. balao do porquinho ----------------
def balao(seed=23):
    t = Tela(96, 128, seed)
    t.lab[:] = t.rampa_campo(['#A9C3D2', '#B3CDDC', '#BAD4E3', '#CDDFEB'], t.yy / 128)
    nuvens(t, [(14, 30, 11, 4), (82, 18, 12, 4), (88, 14, 7, 4), (20, 80, 14, 4), (12, 76, 8, 4), (80, 92, 13, 4)])
    # vila la embaixo (morros)
    m1 = t.yy > 110 - 5 * np.cos((t.xx - 20) / 18)
    t.pintar(m1, t.rampa_campo(['#A7B56D', '#9FAD66'], (t.yy - 104) / 20))
    m2 = t.yy > 118 - 4 * np.sin((t.xx + 30) / 20)
    t.pintar(m2, t.rampa_campo(GRAMA, (t.yy - 112) / 16))
    for (hx, hy) in [(62, 110), (72, 112)]:
        t.pintar(t.poly([(hx - 3, hy), (hx + 3, hy), (hx + 3, hy + 4), (hx - 3, hy + 4)]), H('#DDDDDD'))
        t.pintar(t.poly([(hx - 4, hy), (hx + 4, hy), (hx, hy - 3)]), H('#A03C3C'))
    # balao
    bx, by, r = 48, 40, 25
    bal = t.elip(bx, by, r, r * 1.05) | t.poly([(bx - 22, by + 12), (bx + 22, by + 12), (bx + 8, by + 36), (bx - 8, by + 36)])
    ang = np.arctan2(t.xx + .5 - bx, 30)
    gom = (np.floor((t.xx + .5 - bx) / (r * 2) * 7 * (1.2 - .2 * np.clip((t.yy - by) / 36, 0, 1)) + 3.5) % 2 == 0)
    luz = np.clip(np.hypot(t.xx - bx + 10, t.yy - by + 14) / 44, 0, 1)
    t.pintar(bal & gom, t.rampa_campo(LA_V, luz))
    t.pintar(bal & ~gom, t.rampa_campo(['#FED05E', '#E9BC36', '#E1AD4C', '#CA9635'], luz))
    t.pintar(t.elip(bx - 9, by - 12, 4, 6), H('#FAFBFD'), .25)
    t.pintar(t.poly([(bx - 8, by + 36), (bx + 8, by + 36), (bx + 7, by + 38), (bx - 7, by + 38)]), H('#715431'))
    # cordas
    for (x0, x1) in [(bx - 7, bx - 7), (bx + 7, bx + 6)]:
        t.pintar(t.linha([(x0, by + 38), (x1, by + 50)], 1), H('#5E482C'))
    # porquinho no cesto
    rosto_porco(t, bx, by + 46)
    # cesto
    ces = t.poly([(bx - 9, by + 50), (bx + 9, by + 50), (bx + 8, by + 62), (bx - 8, by + 62)])
    t.pintar(ces, t.rampa_campo(MAD, (t.xx - bx + 9) / 18 * .6 + (t.yy - by - 50) / 30))
    for y in (by + 54, by + 58):
        t.pintar(t.linha([(bx - 9, y), (bx + 9, y)], 1) & ces, H('#5E482C'), .6)
    t.pintar(t.linha([(bx - 9, by + 50), (bx + 9, by + 50)], 1), H('#A87D49'))
    # patinha acenando
    t.pintar(t.linha([(bx + 7, by + 51), (bx + 12, by + 44)], 2), H('#EECAB9'))
    t.pintar(t.elip(bx + 12.5, by + 43.5, 1.8, 1.8), H('#F4D0BF'))
    # bandeirinha
    t.pintar(t.linha([(bx - 9, by + 50), (bx - 13, by + 42)], 1), H('#5E482C'))
    t.pintar(t.poly([(bx - 13, by + 42), (bx - 19, by + 43), (bx - 13, by + 45)]), H('#E9BC36'))
    # passarinhos
    for (x, y) in [(80, 54), (86, 50)]:
        t.pintar(t.linha([(x - 2, y - 1), (x, y), (x + 2, y - 1)], 1), H('#33393D'), .8)
    t.grao(0.010); t.moldura()
    return t.img()

# ---------------- 3. casa na arvore ----------------
def arvore(seed=29):
    t = Tela(96, 128, seed)
    t.lab[:] = t.rampa_campo(CEU, t.yy / 110)
    nuvens(t, [(78, 16, 12, 4), (86, 12, 7, 4)])
    chao = t.yy > 112 - 3 * np.cos((t.xx - 50) / 20)
    t.pintar(chao, t.rampa_campo(GRAMA, (t.yy - 106) / 22))
    # tronco
    tx = 46
    tr = t.poly([(tx - 6, 118), (tx + 7, 118), (tx + 5, 60), (tx - 4, 60)]) | t.poly([(tx - 12, 120), (tx - 4, 112), (tx + 5, 112), (tx + 13, 120)])
    t.pintar(tr, t.rampa_campo(['#9B6A38', '#82582E', '#6F4A25', '#5E3D1B', '#4D2E14'], (t.xx - tx + 8) / 16))
    for y in range(66, 116, 7):
        t.pintar(t.linha([(tx - 2, y), (tx - 1, y + 3)], 1), H('#4D2E14'), .6)
    # galhos
    for pts in [[(tx, 70), (tx - 18, 58)], [(tx + 2, 66), (tx + 22, 54)]]:
        t.pintar(t.linha(pts, 3), H('#6F4A25'))
    # copa (folhas = grama da casa, mais funda)
    copa = ['#8BB043', '#759F33', '#6E982C', '#628627', '#557522']
    for (cx, cy, rx, ry) in [(46, 30, 34, 22), (22, 44, 18, 13), (72, 42, 19, 13), (46, 52, 26, 10)]:
        m = t.elip(cx, cy, rx, ry)
        t.pintar(m, t.rampa_campo(copa, np.hypot(t.xx - cx + rx * .4, t.yy - cy + ry * .6) / (rx * 1.6)))
    for i in range(45):  # tufinhos de folha
        x, y = int(t.rng.integers(14, 84)), int(t.rng.integers(12, 60))
        if t.lab[y, x, 0] < .7: t.lab[y, x, 0] -= .04
    # macas
    for (x, y) in [(24, 40), (66, 30), (78, 46), (36, 24), (58, 52)]:
        t.pintar(t.elip(x, y, 1.8, 1.8), t.rampa_campo(['#C84848', '#A12525'], (t.yy - y + 2) / 4))
        t.lab[y - 1, x - 1] = H('#F0F0F0') if False else t.lab[y - 1, x - 1]
    # casinha
    hx, hy = 46, 68
    t.pintar(t.poly([(hx - 18, hy + 12), (hx + 18, hy + 12), (hx + 18, hy + 14), (hx - 18, hy + 14)]), H('#5E482C'))
    pare = t.poly([(hx - 13, hy - 6), (hx + 13, hy - 6), (hx + 13, hy + 12), (hx - 13, hy + 12)])
    t.pintar(pare, t.rampa_campo(MAD[:4], (t.xx - hx + 13) / 26))
    for x in range(hx - 13, hx + 13, 4):
        t.pintar(t.linha([(x, hy - 6), (x, hy + 12)], 1) & pare, H('#715431'), .5)
    t.pintar(t.poly([(hx - 16, hy - 5), (hx + 16, hy - 5), (hx, hy - 17)]), t.rampa_campo(['#A64242', '#A03C3C', '#7E3434'], (t.xx - hx + 16) / 32))
    # janela redonda com gatinho
    t.pintar(t.elip(hx - 5, hy + 2, 5, 5), H('#4E3A22'))
    t.pintar(t.elip(hx - 5, hy + 2, 4, 4), H('#22292D'))
    gat = t.elip(hx - 5, hy + 4, 3, 2.6)
    t.pintar(gat, H('#E89E31'))
    t.pintar(t.poly([(hx - 8, hy + 3), (hx - 8, hy), (hx - 6, hy + 2)]) | t.poly([(hx - 2, hy + 3), (hx - 2, hy), (hx - 4, hy + 2)]), H('#E89E31'))
    t.lab[hy + 3, hx - 7] = H(ESC); t.lab[hy + 3, hx - 4] = H(ESC); t.lab[hy + 5, hx - 6] = H('#CE6550')
    # porta
    t.pintar(t.poly([(hx + 4, hy), (hx + 10, hy), (hx + 10, hy + 12), (hx + 4, hy + 12)]), t.rampa_campo(MAD[3:], (t.yy - hy) / 12))
    t.lab[hy + 6, hx + 9] = H('#EBBF3A')
    # escada de corda
    for s_ in (0, 6):
        t.pintar(t.linha([(hx + 4 + s_, hy + 14), (hx + 5 + s_, 116)], 1), H('#946E40'))
    for y in range(hy + 18, 116, 5):
        t.pintar(t.linha([(hx + 4, y), (hx + 11, y)], 1), H('#7F6035'))
    # balanço
    t.pintar(t.linha([(tx - 16, 59), (tx - 16, 92)], 1) | t.linha([(tx - 24, 55), (tx - 24, 92)], 1), H('#CEC6B6'))
    t.pintar(t.poly([(tx - 26, 92), (tx - 14, 92), (tx - 14, 94), (tx - 26, 94)]), H('#7F6035'))
    # flores no chao
    for (x, y, c) in [(14, 118, '#E9BC36'), (22, 121, '#FAFBFD'), (76, 117, '#C84848'), (84, 121, '#E9BC36')]:
        t.lab[y, x] = H(c)
    t.grao(0.010); t.moldura()
    return t.img()

if __name__ == '__main__':
    for n, f in [('farol', farol), ('balao', balao), ('arvore', arvore)]:
        Image.fromarray(f().astype(np.uint8)).save(f'r3_{n}.png')
