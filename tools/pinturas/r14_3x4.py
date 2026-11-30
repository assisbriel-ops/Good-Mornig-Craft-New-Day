from kit import *
import math
from r13_2x4 import MUSGO, SAMAMB, TIJ_PED, TIJ_MUS, TUFO, FUNDA, AGUA, CALC, TIJOLO, TERRA_B, TERRA, TORA, LANT, VINHA, LIQUEN, ret

# rodada 14: os 3 da rodada 13 (2x4) adaptados ao 3x4 do jogo (96x128) + ajustes pedidos
# 16 las da GM (claro, medio) -> varal colorido
LAS = {'white': ['#F0F0F0', '#D8D8D8'], 'orange': ['#E59052', '#C96D29'], 'magenta': ['#E096E9', '#D476DA'],
       'light_blue': ['#78ABE9', '#528DD7'], 'yellow': ['#E4B937', '#D7A50F'], 'lime': ['#A1B739', '#88A11F'],
       'pink': ['#F5B6B6', '#EE9696'], 'gray': ['#7E7E7E', '#646464'], 'light_gray': ['#B3B3B3', '#969696'],
       'cyan': ['#58C392', '#3FA878'], 'purple': ['#9875DF', '#7E55D2'], 'blue': ['#6484C7', '#3E64B5'],
       'brown': ['#A67238', '#8D571C'], 'green': ['#669735', '#497A1A'], 'red': ['#C84848', '#AC2929'],
       'black': ['#525252', '#333333']}


# ---------------- 1. cachoeira: agora com o planalto e o rio de onde ela vem ----------------
def cachoeira(seed=141):
    t = Tela(96, 128, seed)
    t.lab[:] = t.rampa_campo(['#BAD4E3', '#CDDFEB', '#E9E3D7'], t.yy / 36)
    # morros distantes atras
    t.pintar(t.yy > 22 - 4 * np.sin(t.xx / 13), t.rampa_campo(['#A2A8A8', '#8D9898'], (t.yy - 16) / 14))
    # planalto com arvores (de onde o rio vem)
    lip = 38
    pl = t.yy > 30 - 2 * np.sin(t.xx / 7)
    t.pintar(pl, t.rampa_campo(MUSGO[1:], (t.yy - 28) / 10))
    for (x, y, r) in [(10, 28, 6), (20, 26, 5), (30, 29, 4), (66, 29, 4), (76, 26, 6), (88, 28, 5)]:
        t.pintar(t.linha([(x, y + r - 1), (x, y + r + 4)], 2), H(TORA[3]))
        t.pintar(t.elip(x, y, r, r * .9), t.rampa_campo(MUSGO, np.hypot(t.xx - x + 2, t.yy - y + 2) / (r * 1.6)))
    # rio no planalto chegando na borda
    rio = t.poly([(44, 30), (52, 30), (60, lip), (36, lip)])
    t.pintar(rio, t.rampa_campo(AGUA[:3], (t.yy - 30) / 8))
    t.pintar(t.linha([(46, 33), (50, 33)], 1) | t.linha([(43, 36), (49, 36)], 1), H('#EEF4F9'), .6)
    # borda de pedra (o "labio" da queda)
    t.pintar(t.poly([(0, lip - 1), (96, lip - 1), (96, lip + 3), (0, lip + 3)]), t.rampa_campo(TUFO[:3], (t.yy - lip + 1) / 4))
    t.pintar(t.linha([(0, lip - 1), (96, lip - 1)], 1), H(MUSGO[1]))
    # parede do fundo da fenda, atras da queda
    t.pintar(t.yy >= lip + 3, t.rampa_campo(['#8A8A8A', '#7A7A7A', '#6D6D6D'], (t.yy - lip) / 70))
    for y in range(lip + 10, 110, 9): t.pintar(t.linha([(30, y), (66, y + 2)], 1), H('#6D6D6D'), .5)
    # paredes da fenda em camadas (longe -> perto, mais escura)
    for k, (x0, amp, cor) in enumerate([(30, 3, TUFO[:3]), (20, 4, TUFO[1:4]), (9, 5, TUFO[2:])]):
        y0 = lip + 1
        e = (t.xx < x0 + amp * np.sin(t.yy / (9 + k * 4) + k) + (t.yy - y0) * .06) & (t.yy >= y0 - k * 6)
        d = (t.xx > 96 - x0 - amp * np.sin(t.yy / (8 + k * 3) + 2 * k) - (t.yy - y0) * .06) & (t.yy >= y0 - k * 6)
        t.pintar(e | d, t.rampa_campo(cor, t.yy / 128))
        borda = (e & ~np.roll(e, -2, 1)) | (d & ~np.roll(d, 2, 1))
        t.pintar(borda, H(MUSGO[1 + k % 3]), .8)
        for (xx, yy) in [(4, 50 + k * 20), (90, 64 + k * 16)]:
            if (e | d)[min(yy, 127), xx]: t.pintar(t.elip(xx, yy, 3, 1.4), H(MUSGO[2]), .7)
    for (x, y, s) in [(16, 52, 1), (80, 62, -1), (20, 84, 1), (76, 96, -1), (12, 108, 1)]:
        for a in (-.6, 0, .6):
            t.pintar(t.linha([(x, y), (x + s * 6 * math.cos(a), y + 6 * math.sin(a) + 3)], 1), H(SAMAMB[1]))
    # queda d'agua saindo do labio
    cx = 48
    q = (np.abs(t.xx - cx - 1.5 * np.sin(t.yy / 20)) < 11 + (t.yy - lip) * .045) & (t.yy >= lip)
    t.pintar(q, t.rampa_campo(AGUA[:3] + ['#EEF4F9'], ((t.xx * 3 + t.yy * .2) % 9) / 9 * .6 + t.yy / 300))
    for x in range(cx - 11, cx + 12, 2):
        t.pintar(t.linha([(x, lip), (x + (x - cx) * .4, 106)], 1) & q, H('#EEF4F9'), .45)
    t.pintar(t.linha([(cx - 11, lip), (cx + 11, lip)], 1), H('#EEF4F9'), .9)  # curva da agua na borda
    # poco e nevoa
    poco = t.elip(cx, 118, 46, 12)
    t.pintar(poco, t.rampa_campo(AGUA[1:], (t.yy - 106) / 22))
    t.pintar(t.suave(t.elip(cx, 106, 26, 7), 2), H('#F5F5F5'), .85)
    for (x, y) in [(24, 116), (70, 120), (46, 124)]:
        t.pintar(t.elip(x, y, 5, 1) & ~t.elip(x, y, 4, .5), H('#BAD4E3'), .7)
    for (x, y, rx) in [(8, 122, 14), (88, 118, 13)]:
        p = t.elip(x, y, rx, 8)
        t.pintar(p, t.rampa_campo(FUNDA[:4], (t.yy - y + 8) / 16))
        t.pintar(p & (t.yy < y - 4), H(MUSGO[2]), .9)
    t.grao(0.009); t.moldura()
    return t.img()


# ---------------- 2. escadaria com varais de todas as cores ----------------
def escadaria(seed=147):
    t = Tela(96, 128, seed)
    t.lab[:] = t.rampa_campo(['#FFC57E', '#F5D8C9', '#F4D0BF'], t.yy / 40)
    esq = t.poly([(0, 4), (24, 16), (32, 128), (0, 128)])
    dir_ = t.poly([(96, 0), (72, 12), (66, 128), (96, 128)])
    t.pintar(esq, t.rampa_campo(TERRA_B + TERRA[:2], t.yy / 128))
    t.pintar(dir_, t.rampa_campo(TERRA[:3] + TIJOLO[2:], t.yy / 128))
    t.pintar(t.poly([(0, 2), (26, 15), (26, 18), (0, 7)]), H(TIJOLO[2]))
    t.pintar(t.poly([(96, -2), (70, 11), (70, 14), (96, 3)]), H(TIJOLO[3]))
    for (x0, y0, w, h) in [(6, 30, 8, 7), (8, 64, 10, 9), (6, 98, 13, 11)]:
        t.brilho(ret(t, x0, y0, x0 + w, y0 + h), LANT[0], 3, .35)
        t.pintar(ret(t, x0, y0, x0 + w, y0 + h), t.rampa_campo(LANT, (t.yy - y0) / h))
        t.pintar(t.linha([(x0 + w // 2, y0), (x0 + w // 2, y0 + h)], 1), H(TORA[3]))
        t.pintar(ret(t, x0 - 1, y0 + h, x0 + w + 1, y0 + h + 2), H(TORA[1]))
        t.pintar(ret(t, x0, y0 + h + 2, x0 + w, y0 + h + 4), H(SAMAMB[2]))
    for (x0, y0, w, h) in [(80, 26, 7, 7), (78, 62, 10, 10), (76, 100, 12, 12)]:
        t.pintar(ret(t, x0, y0, x0 + w, y0 + h), H('#44689B'))
        t.pintar(ret(t, x0, y0, x0 + w, y0 + h) & (t.yy < y0 + 3), H('#6484C7'), .6)
    deg = t.poly([(26, 20), (70, 16), (66, 128), (32, 128)]) & ~esq & ~dir_
    t.pintar(deg, t.rampa_campo(TIJ_PED[2:5], t.yy / 128))
    for k in range(18):
        z = (k / 17) ** 1.6
        y0 = 22 + z * 106; h = 1.5 + z * 6
        m = deg & (t.yy >= y0) & (t.yy < y0 + h)
        t.pintar(m, t.rampa_campo(TIJ_PED[:4], (t.yy - y0) / h))
        t.pintar(deg & (t.yy >= y0 + h - max(1, h * .3)) & (t.yy < y0 + h), H(TIJ_PED[4]), .8)
    # 3 varais, cada vez mais perto (maior), roupas de todas as 16 cores
    ordem = ['red', 'yellow', 'light_blue', 'pink', 'lime', 'purple', 'orange', 'cyan', 'white', 'magenta',
             'blue', 'green', 'brown', 'light_gray', 'black', 'gray', 'yellow', 'red', 'cyan', 'pink', 'orange', 'purple']
    rng = np.random.default_rng(5); ic = 0
    for (y, xa, xb, esc, n) in [(34, 24, 72, 1.0, 7), (60, 26, 70, 1.3, 7), (88, 29, 68, 1.7, 6)]:
        meio = (xa + xb) / 2; flecha = 3 * esc
        def yc(x): return y + flecha * (1 - ((x - meio) / ((xb - xa) / 2)) ** 2)
        t.pintar(t.linha([(x, yc(x)) for x in np.linspace(xa, xb, 12)], 1), H('#5E3D1B'), .8)
        passo = (xb - xa - 4) / n
        for i in range(n):
            x = xa + 3 + passo * (i + .5); y1 = yc(x); c = LAS[ordem[ic % len(ordem)]]; ic += 1
            tipo = (i + int(y)) % 3; w = 2.2 * esc
            cor = t.rampa_campo(c, (t.xx - x + w) / (2 * w))
            if tipo == 0:   # camiseta
                p = t.poly([(x - w - 1.2 * esc, y1), (x + w + 1.2 * esc, y1), (x + w + 1.2 * esc, y1 + 1.6 * esc),
                            (x + w, y1 + 1.6 * esc), (x + w, y1 + 4.6 * esc), (x - w, y1 + 4.6 * esc), (x - w, y1 + 1.6 * esc), (x - w - 1.2 * esc, y1 + 1.6 * esc)])
            elif tipo == 1:  # toalha comprida
                p = ret(t, x - w * .8, y1, x + w * .8, y1 + 5.5 * esc)
            else:            # par de meias
                p = ret(t, x - w, y1, x - w * .2, y1 + 3.4 * esc) | ret(t, x + w * .2, y1, x + w, y1 + 3.4 * esc) | \
                    ret(t, x - w - esc, y1 + 2.4 * esc, x - w * .2, y1 + 3.4 * esc) | ret(t, x + w * .2, y1 + 2.4 * esc, x + w + esc, y1 + 3.4 * esc)
            t.pintar(p, cor)
            if tipo == 1:
                t.pintar(p & (np.abs(t.yy - y1 - 4.2 * esc) < .6 * esc), H(LAS[ordem[(ic + 3) % len(ordem)]][0]))  # listra
            t.pintar(ret(t, x - .5, y1 - 1, x + .5, y1), H(TORA[2]))  # prendedor
    t.brilho(t.elip(61, 104, 2, 2), LANT[0], 6, .4)
    t.pintar(t.linha([(68, 100), (61, 100)], 1), H('#525252'))
    t.pintar(ret(t, 59, 101, 63, 107), H('#696969')); t.pintar(ret(t, 60, 102, 62, 106), H(LANT[0]))
    t.pintar(t.poly([(36, 114), (44, 114), (43, 123), (37, 123)]), t.rampa_campo(['#CE7055', '#C3553D'], (t.xx - 36) / 8))
    for a in (-1, 0, 1): t.pintar(t.elip(40 + a * 3.5, 111 - abs(a), 2.8, 2.2), H(SAMAMB[1 + abs(a)]))
    t.grao(0.009); t.moldura()
    return t.img()


# ---------------- 3. dentro do poco: corda descendo da roldana na trave ----------------
def poco(seed=149):
    t = Tela(96, 128, seed)
    cx, cy = 48, 28
    d = np.hypot((t.xx - cx), (t.yy - cy) / 1.2)
    R = 20
    t.lab[:] = t.rampa_campo(TIJ_PED[1:] + FUNDA[1:], np.clip((d - R) / 80, 0, 1))
    anel = np.log(np.maximum(d, 1)) * 9
    junta_a = (anel % 1) < .16
    ang = np.arctan2(t.yy - cy, t.xx - cx)
    fila = np.floor(anel).astype(int)
    junta_r = (((ang / (2 * math.pi) * 26 + (fila % 2) * .5) % 1) < .08)
    parede = d > R
    t.pintar(parede & (junta_a | junta_r), H(TIJ_PED[5]), .55)
    for (x, y, r) in [(14, 66, 5), (80, 84, 4), (24, 104, 6), (72, 46, 4), (10, 34, 3), (60, 116, 4)]:
        t.pintar(t.suave(t.elip(x, y, r, r * .8), .8) * parede, H(TIJ_MUS[1]), .85)
    for (x, y) in [(20, 90), (76, 110), (60, 122), (8, 114), (86, 60), (34, 120)]:
        t.brilho(t.elip(x, y, .9, .9), LIQUEN[0], 1.8, .55); t.lab[y, x] = H(LIQUEN[0])
    boca = d <= R
    t.pintar(boca, t.rampa_campo(['#CDDFEB', '#8EC9EB', '#4BABE8'], d / R))
    t.pintar(t.suave(t.elip(cx + 6, cy - 6, 9, 3), .8) * boca, H('#FAFBFD'), .95)
    for (x, y) in [(32, 18), (36, 14), (60, 40), (64, 42), (30, 38)]:
        t.pintar(t.elip(x, y, 3.4, 2.6) & boca, t.rampa_campo(VINHA, (t.yy - y + 2) / 4))
    t.pintar(boca & ~t.elip(cx, cy, R - 1, (R - 1) * 1.2), H(TIJ_PED[0]), .7)
    # trave de madeira atravessando a boca, vista de baixo, com a roldana
    trave = t.poly([(cx - R - 6, cy - 3), (cx + R + 6, cy - 6), (cx + R + 6, cy - 1), (cx - R - 6, cy + 2)])
    t.pintar(trave, t.rampa_campo(TORA, (t.yy - cy + 6) / 8))
    for x in (cx - R - 2, cx + R + 2):  # apoios nas bordas
        t.pintar(ret(t, x - 2, cy - 5, x + 2, cy + 4), H(TORA[3]))
    rx, ry = cx, cy + 1
    t.pintar(t.elip(rx, ry + 3, 4.5, 4.5), t.rampa_campo(['#8D8D8D', '#696969', '#525252'], (t.yy - ry) / 8))  # roldana
    t.pintar(t.elip(rx, ry + 3, 1.6, 1.6), H('#383838'))
    t.pintar(ret(t, rx - 1, ry - 2, rx + 1, ry + 1), H('#525252'))  # suporte
    # corda: sai pela lateral da roldana e desce ate o balde
    t.pintar(t.linha([(rx + 4, ry + 3), (rx + 4, 80)], 1), H(TORA[1]))
    t.pintar(t.linha([(rx - 4, ry + 3), (rx - 7, 54), (rx - 12, 70)], 1), H(TORA[1]), .7)  # ponta solta balancando
    bx, by = rx + 4, 90
    t.brilho(ret(t, bx - 7, by - 6, bx + 7, by + 7), '#FAFBFD', 2, .2)
    t.pintar(t.poly([(bx - 9, by - 7), (bx + 9, by - 7), (bx + 6, by + 9), (bx - 6, by + 9)]), t.rampa_campo(['#DDDDDD', '#B2B2B2', '#8D8D8D', '#696969'], (t.xx - bx + 9) / 18))
    t.pintar(t.elip(bx, by - 7, 9, 2), H('#525252'))
    t.pintar(t.elip(bx, by - 7, 8, 1.3), H('#5687B8'))
    t.pintar(t.linha([(bx - 9, by - 7), (bx, by - 14), (bx + 9, by - 7)], 1), H('#8D8D8D'))
    for y in (by - 2, by + 4): t.pintar(t.linha([(bx - 8, y), (bx + 8, y)], 1), H('#7E7E7E'), .7)
    t.pintar(t.elip(bx + 3, by + 16, 1, 1.5), H('#8BC6E8'))
    t.grao(0.009); t.moldura()
    return t.img()


if __name__ == '__main__':
    for n, f in [('cachoeira', cachoeira), ('escadaria', escadaria), ('poco', poco)]:
        Image.fromarray(f().astype(np.uint8)).save(f'r14_{n}.png')
