from kit import *
import math

LIMAO = ['#FED05E', '#E9BC36', '#E1AD4C', '#CA9635']
FOLHA = ['#99A132', '#87942A', '#778323']
MAD = ['#A87D49', '#946E40', '#7F6035', '#715431', '#5E482C', '#4E3A22']

def limao(t, cx, cy, rx, ry, folha=None):
    m = t.elip(cx, cy, rx, ry)
    d = np.hypot((t.xx + .5 - (cx - rx * .35)) / rx, (t.yy + .5 - (cy - ry * .4)) / ry) / 1.6
    t.pintar(m, t.rampa_campo(LIMAO, d))
    # biquinhos
    t.pintar(t.elip(cx - rx - .3, cy, 1.2, 1), H('#E1AD4C'))
    t.pintar(t.elip(cx + rx + .3, cy, 1.2, 1), H('#CA9635'))
    t.pintar(t.elip(cx - rx * .35, cy - ry * .45, rx * .3, ry * .22), H('#FED05E'), .6)
    if folha:
        fx, fy, s = folha
        pts = [(fx, fy), (fx + 4 * s, fy - 3), (fx + 7 * s, fy - 2), (fx + 3 * s, fy + 1)]
        t.pintar(t.poly(pts), t.rampa_campo(FOLHA, (t.yy - fy + 3) / 5))

def coruja(seed=7):
    W = 96; t = Tela(W, W, seed)
    # parede creme (areia GM) com luz vindo da esquerda
    luz = np.hypot(t.xx - 20, t.yy - 15) / 110
    t.lab[:] = t.rampa_campo(['#E7DAAF', '#E4D6A6', '#E4D4A4', '#CCB691'], luz)
    # janelinha de luz na parede
    t.pintar(t.suave(t.poly([(8, 8), (30, 8), (30, 30), (8, 30)]), 2) * .35, H('#FAFBFD'))
    # mesa
    mesa = t.yy >= 80
    t.pintar(mesa, t.rampa_campo(MAD[1:], (t.yy - 80) / 16))
    t.pintar(t.yy == 80, H('#A87D49'))
    # sombra do caixote na mesa
    t.pintar(t.suave(t.poly([(16, 80), (82, 80), (88, 86), (20, 86)]), 1.5) * .45, H('#4E3A22'))
    # ---- coruja (atras da frente do caixote) ----
    ox, oy = 48, 40
    pena = ['#C7BEBA', '#B5A8A2', '#A2938B', '#938178']
    corpo = t.elip(ox, oy + 6, 17, 17)
    orelhas = t.poly([(ox - 15, oy - 18), (ox - 8, oy - 10), (ox - 15, oy - 7)]) | t.poly([(ox + 15, oy - 18), (ox + 8, oy - 10), (ox + 15, oy - 7)])
    cab = t.elip(ox, oy - 3, 16, 13)
    m = corpo | cab | orelhas
    d = np.hypot(t.xx - (ox - 8), t.yy - (oy - 10)) / 34
    t.pintar(m, t.rampa_campo(pena, d))
    # peito com escamas de pena (v's leves)
    for (x, y) in [(ox - 6, oy + 12), (ox, oy + 11), (ox + 6, oy + 12), (ox - 3, oy + 15), (ox + 3, oy + 15)]:
        for dx, dy in [(-1, 0), (0, 1), (1, 0)]:
            t.lab[y + dy, x + dx, 0] -= .05
    # disco facial
    for ex in (ox - 7, ox + 7):
        t.pintar(t.elip(ex, oy - 2, 8, 7.5), t.rampa_campo(['#DED9D7', '#C7BEBA'], (t.yy - (oy - 9)) / 15))
    # olhos grandes
    for ex in (ox - 7, ox + 7):
        t.pintar(t.elip(ex, oy - 2, 5.2, 5.2), t.rampa_campo(['#FED05E', '#E9BC36', '#CA9635'], (t.yy - (oy - 7)) / 10))
        t.pintar(t.elip(ex, oy - 1.5, 3, 3.2), H('#2F2F2F'))
        t.lab[oy - 4, int(ex) - 2] = H('#FAFBFD'); t.lab[oy - 4, int(ex) - 1] = H('#FAFBFD'); t.lab[oy - 3, int(ex) - 2] = H('#FAFBFD')
    # sobrancelhas de pena (expressao curiosa)
    t.pintar(t.linha([(ox - 12, oy - 10), (ox - 3, oy - 8)], 1), H('#938178'))
    t.pintar(t.linha([(ox + 12, oy - 11), (ox + 3, oy - 8)], 1), H('#938178'))
    # bico (laranja do polvo)
    t.pintar(t.poly([(ox - 2, oy + 3), (ox + 2, oy + 3), (ox, oy + 7)]), t.rampa_campo(['#EBB354', '#E89E31', '#B37F33'], (t.yy - oy - 3) / 4))
    # ---- limoes dentro do caixote (na frente da coruja) ----
    for (cx, cy, rx, ry, f) in [(26, 55, 6, 5, (23, 50, -1)), (37, 57, 6.5, 5, None), (61, 57, 6.5, 5, None), (72, 55, 6, 5, (73, 50, 1))]:
        limao(t, cx, cy, rx, ry, f)
    # asinhas segurando um limao
    limao(t, ox, 53, 7, 5.5, (ox + 1, 48, 1))
    for s_ in (-1, 1):
        asa = t.elip(ox + s_ * 7, 54, 4, 3)
        t.pintar(asa, t.rampa_campo(pena[1:], (t.yy - 51) / 6))
    # ---- frente do caixote ----
    x0, x1, y0, y1 = 16, 80, 58, 82
    for i, (ya, yb) in enumerate([(58, 64), (66, 72), (74, 81)]):
        r = t.poly([(x0, ya), (x1, ya), (x1, yb), (x0, yb)])
        t.pintar(r, t.rampa_campo(MAD[:5], (t.yy - ya) / (yb - ya) * .7 + i * .12 + (t.xx - x0) / 300))
        t.pintar(t.yy == ya, H('#A87D49'), r.astype(float) * .8)
    # frestas
    for yb in (64, 72):
        t.pintar(t.poly([(x0, yb), (x1, yb), (x1, yb + 2), (x0, yb + 2)]), H('#4E3A22'))
    # ripas verticais das pontas
    for xa in (x0, x1 - 5):
        r = t.poly([(xa, 57), (xa + 5, 57), (xa + 5, 82), (xa, 82)])
        t.pintar(r, t.rampa_campo(MAD[:4], (t.xx - xa) / 6 + (t.yy - 57) / 60))
        for yy in (60, 78):
            t.lab[yy, xa + 2] = H('#4E3A22')
    # carimbo de limao na ripa do meio
    t.pintar(t.elip(48, 68.5, 4, 2.6), H('#715431'), .5)
    # limao na mesa
    limao(t, 86, 84, 5, 4, (84, 80, -1))
    t.grao(0.011)
    t.moldura()
    return t.img()

if __name__ == '__main__':
    a = coruja()
    Image.fromarray(a.astype(np.uint8)).save('op3.png')
    Image.fromarray(a.astype(np.uint8)).resize((576, 576), Image.NEAREST).save('op3_z.png')
