from kit import *
import math

def mare(seed=5):
    W = 96; t = Tela(W, W, seed)
    # ceu da noite (castelo GM), um pouco mais claro perto do horizonte
    t.lab[:] = t.rampa_campo(['#1D2227', '#22292D', '#272E31', '#33393D'], t.yy / 62)
    # lua crescente + brilho (castelo GM)
    lx, ly = 70, 20
    lua = t.elip(lx, ly, 9, 9) & ~t.elip(lx + 4.5, ly - 3, 8, 8)
    t.brilho(t.elip(lx, ly, 9, 9), '#5D6A69', 5, .55)
    t.pintar(lua, t.rampa_campo(['#D7D7D7', '#AEB5B5', '#8D9898'], (t.xx - (lx - 9)) / 14))
    # estrelas
    for (x, y, b) in [(12, 10, 1), (30, 22, 0), (46, 8, 1), (88, 44, 0), (20, 38, 0), (55, 30, 0), (84, 8, 0)]:
        t.lab[y, x] = H('#D7D7D7') if b else H('#8D9898')
        if b: t.brilho(t.elip(x + .5, y + .5, 1, 1), '#5D6A69', 1.5, .6)
    # mar: azul do mar do polvo, escurecido pela noite
    hz = 60
    mar = t.yy >= hz
    base = t.rampa_campo(['#2B96DE', '#2B96DE'], t.yy * 0)
    noite = H('#1D2227')
    prof = np.clip((t.yy - hz) / 36, 0, 1)
    k = .72 + .18 * prof           # quanto da noite
    t.pintar(mar, base * (1 - k[..., None]) + noite * k[..., None])
    # ondas: cristas em fileiras, mais curtas no fundo
    rng = t.rng
    for row in range(hz + 3, 96, 4):
        persp = (row - hz) / 36
        x = rng.integers(-6, 4)
        while x < 96:
            L = int(4 + 8 * persp + rng.integers(0, 4))
            m = t.linha([(x, row), (x + L, row)], 1)
            t.pintar(m, H('#4BABE8'), .22 + .1 * persp)
            m2 = t.linha([(x + 1, row + 1), (x + L - 1, row + 1)], 1)
            t.pintar(m2, H('#1D2227'), .35)
            x += L + int(5 + 6 * (1 - persp) + rng.integers(0, 5))
    # reflexo da lua (faixa de tracinhos)
    for row in range(hz + 1, 94, 2):
        w = 2 + (row - hz) // 6
        off = rng.integers(-2, 3)
        m = t.linha([(lx - w + off, row), (lx + w + off, row)], 1)
        t.pintar(m, H('#AEB5B5'), .55 - .3 * (row - hz) / 36)
    # navio pirata
    sx, sy = 34, 66
    casco = t.poly([(sx - 17, sy - 4), (sx + 18, sy - 4), (sx + 13, sy + 6), (sx - 12, sy + 6)])
    popa = t.poly([(sx - 18, sy - 9), (sx - 9, sy - 9), (sx - 9, sy - 3), (sx - 17, sy - 3)])
    madeira = ['#946E40', '#7F6035', '#715431', '#5E482C', '#4E3A22']
    t.pintar(casco | popa, t.rampa_campo(madeira, (t.yy - (sy - 9)) / 16))
    for yy in (sy - 1, sy + 2):
        t.pintar(t.linha([(sx - 15, yy), (sx + 15, yy)], 1) & casco, H('#4E3A22'), .7)
    t.pintar(t.linha([(sx - 18, sy - 4), (sx + 18, sy - 4)], 1), H('#A87D49'))
    # escotilhas com luz
    for x in (sx - 6, sx + 1, sx + 8):
        t.lab[sy, x] = H('#FFFFCC')
        t.brilho(t.elip(x + .5, sy + .5, .8, .8), '#FFFFCC', 1.5, .35)
    # mastros
    for mx, top in [(sx - 2, sy - 34), (sx + 10, sy - 26)]:
        t.pintar(t.linha([(mx, sy - 4), (mx, top)], 1), H('#5E482C'))
    # velas (papel/lona clara, sombra da noite)
    for (mx, y0, y1, w) in [(sx - 2, sy - 31, sy - 8, 10), (sx + 10, sy - 23, sy - 9, 7)]:
        pts = [(mx - w, y0), (mx + w, y0)]
        n = 8
        for i in range(1, n + 1):
            f = i / n; pts.append((mx + w + 3 * math.sin(math.pi * f) - f, y0 + (y1 - y0) * f))
        for i in range(n, 0, -1):
            f = i / n; pts.append((mx - w + 2 * math.sin(math.pi * f) + f, y0 + (y1 - y0) * f))
        v = t.poly(pts)
        curva = ((t.xx - mx) / w) ** 2
        t.pintar(v, t.rampa_campo(['#AEB5B5', '#A3A8A8', '#8D9898', '#777E7E'], (t.xx - (mx - w)) / (2 * w) * .8 + curva * .3))
        t.pintar(t.linha([(mx - w, y0), (mx + w, y0)], 1), H('#5E482C'))
    # caveirinha na vela grande (fofa)
    cxs, cys = sx - 2, sy - 21
    t.pintar(t.elip(cxs + .5, cys, 3.5, 3), H('#5D6A69'))
    t.pintar(t.elip(cxs + .5, cys + 3, 2, 1.3), H('#5D6A69'))
    for x in (cxs - 1, cxs + 2):
        t.lab[cys, x] = H('#D7D7D7')
    t.lab[cys + 3, cxs] = H('#A3A8A8'); t.lab[cys + 3, cxs + 1] = H('#A3A8A8')
    # bandeira vermelha (bandana do polvo)
    t.pintar(t.poly([(sx - 1, sy - 34), (sx + 6, sy - 33), (sx - 1, sy - 30)]), t.rampa_campo(['#C73736', '#9A3336'], (t.xx - sx) / 7))
    # lanterna na popa
    t.lab[sy - 11, sx - 17] = H('#FFFFCC'); t.lab[sy - 10, sx - 17] = H('#FFFFCC')
    t.brilho(t.elip(sx - 16.5, sy - 10, 1, 1.4), '#FFFFCC', 3, .5)
    # espuma no casco
    for x0 in range(sx - 13, sx + 14, 3):
        t.lab[sy + 7, x0] = t.lab[sy + 7, x0] * .7 + H('#8BC6E8') * .3
    # reflexo da lanterna/escotilhas na agua
    for row in (sy + 9, sy + 12, sy + 15):
        t.pintar(t.linha([(sx - 5, row), (sx + 7, row)], 1), H('#FFFFCC'), .12)
    t.grao(0.008)
    t.moldura()
    return t.img()

if __name__ == '__main__':
    a = mare()
    Image.fromarray(a.astype(np.uint8)).save('op2.png')
    Image.fromarray(a.astype(np.uint8)).resize((576, 576), Image.NEAREST).save('op2_z.png')
