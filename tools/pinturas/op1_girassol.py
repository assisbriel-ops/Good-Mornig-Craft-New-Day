from kit import *
import math

def petala(t, cx, cy, ang, dist, a, b):
    px, py = cx + dist * math.cos(ang), cy + dist * math.sin(ang)
    dx, dy = t.xx + .5 - px, t.yy + .5 - py
    u = dx * math.cos(ang) + dy * math.sin(ang); v = -dx * math.sin(ang) + dy * math.cos(ang)
    return (u / a) ** 2 + (v / b) ** 2 <= 1, u / a

def girassol(seed=3):
    W = 96; t = Tela(W, W, seed)
    # ceu (casa GM)
    t.lab[:] = t.rampa_campo(['#B3CDDC', '#BAD4E3', '#CDDFEB'], t.yy / 72)
    # nuvens
    for (cx, cy, rx, ry) in [(16, 20, 13, 5), (25, 16, 9, 6), (8, 23, 8, 4), (80, 30, 12, 4), (88, 26, 8, 5), (72, 33, 7, 3)]:
        m = t.suave(t.elip(cx, cy, rx, ry), 1.0)
        t.pintar(m, t.rampa_campo(['#FAFBFD', '#EEF4F9', '#CDDFEB'], (t.yy - (cy - ry)) / (2 * ry)))
    # morro de tras (grama clareada pelo ar)
    tras = t.yy > 70 - 6 * np.cos((t.xx - 70) / 30)
    t.pintar(tras, t.rampa_campo(['#A7B56D', '#9FAD66'], (t.yy - 62) / 20))
    # morro da frente (grama da casa GM)
    frente = t.yy > 78 - 7 * np.sin((t.xx + 10) / 28)
    t.pintar(frente, t.rampa_campo(['#759F33', '#719B2F', '#6E982C', '#628627'], (t.yy - 72) / 24))
    # caule
    caule = [(46, 96), (47, 86), (49, 74), (50, 62), (50, 50)]
    for w, cor in [(5, '#778323'), (3, '#87942A')]:
        m = t.linha(caule, w); t.pintar(m, H(cor))
    # folhas
    for pts, luz in [([(49, 74), (40, 66), (31, 66), (36, 72), (44, 76)], (36, 68)),
                     ([(50, 64), (59, 57), (68, 58), (63, 64), (54, 67)], (62, 59))]:
        m = t.poly(pts)
        d = np.hypot(t.xx - luz[0], t.yy - luz[1]) / 12
        t.pintar(m, t.rampa_campo(['#99A132', '#87942A', '#778323'], d))
        t.pintar(t.linha(pts[:2] + [pts[2]], 1) & m, H('#778323'), .6)
    cx, cy = 50, 36
    # sombra das petalas no ceu (leve)
    # petalas de tras
    for k in range(13):
        ang = 2 * math.pi * (k + .5) / 13 - .2
        m, u = petala(t, cx, cy, ang, 17, 8, 3.6)
        t.pintar(m, t.rampa_campo(['#B8862A', '#CA9635'], (u + 1) / 2))
    # petalas da frente
    for k in range(13):
        ang = 2 * math.pi * k / 13 - .2
        m, u = petala(t, cx, cy, ang, 16, 7.5, 3.4)
        luz = .5 - .5 * math.sin(ang + .8)  # topo-esquerda mais claro
        cor = t.rampa_campo(['#CA9635', '#E1AD4C', '#E9BC36', '#FED05E'], (u + 1) / 2 * (.65 + .35 * (1 - luz)))
        t.pintar(m, cor)
    # sombra do miolo sobre as petalas
    t.pintar(t.suave(t.elip(cx + 1, cy + 2, 12.5, 12.5), 1.2) * .5, H('#B8862A'))
    # miolo
    mi = t.elip(cx, cy, 11.5, 11.5)
    d = np.hypot(t.xx + .5 - (cx - 4), t.yy + .5 - (cy - 4)) / 17
    t.pintar(mi, t.rampa_campo(['#946E40', '#7F6035', '#715431', '#5E482C'], d))
    # sementes (pontinhos em espiral, bem leves)
    for i in range(70):
        r = 1.1 * math.sqrt(i) ; a = i * 2.39996
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        if r < 10.5:
            t.lab[int(y), int(x), 0] -= .03
    # rosto sonolento e feliz
    esc = H('#2F2F2F')
    for ex in (cx - 5, cx + 4):
        for dx, dy in [(-1, 0), (0, 1), (1, 1), (2, 0)]:
            t.lab[cy - 1 + dy, ex + dx] = esc
    for dx, dy in [(-3, 0), (-2, 1), (-1, 2), (0, 2), (1, 2), (2, 1), (3, 0)]:
        t.lab[cy + 4 + dy, cx + dx] = esc
    for ex in (cx - 7, cx + 6):
        t.pintar(t.suave(t.elip(ex + .5, cy + 3.5, 2, 1.3), .6) * .55, H('#CE6550'))
    # brilho no miolo
    t.pintar(t.suave(t.elip(cx - 5, cy - 6, 2.5, 1.5), .8) * .35, H('#B8862A'))
    # abelhinha
    bx, by = 76, 18
    t.pintar(t.elip(bx - 1, by - 3, 2.2, 1.6), H('#FAFBFD'), .85)
    t.pintar(t.elip(bx + 2, by - 3, 2.2, 1.6), H('#FAFBFD'), .85)
    corpo = t.elip(bx, by, 3.2, 2.4)
    t.pintar(corpo, H('#E9BC36'))
    for x in (bx - 1, bx + 1):
        t.lab[by - 1:by + 2, x] = H('#3C3C3C')
    t.lab[by - 1, bx - 3] = esc
    # rastro pontilhado
    for i, (x, y) in enumerate([(70, 22), (66, 24), (62, 23)]):
        t.lab[y, x] = t.lab[y, x] * .5 + H('#FAFBFD') * .5
    t.grao(0.011)
    t.moldura()
    return t.img()

if __name__ == '__main__':
    a = girassol()
    Image.fromarray(a.astype(np.uint8)).save('op1.png')
    Image.fromarray(a.astype(np.uint8)).resize((576, 576), Image.NEAREST).save('op1_z.png')
