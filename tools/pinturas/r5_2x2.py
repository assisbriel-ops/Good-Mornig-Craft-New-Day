from kit import *
import math

ESC = '#2F2F2F'
MAD = ['#A87D49', '#946E40', '#7F6035', '#715431', '#5E482C', '#4E3A22']
LA_V = ['#C84848', '#B53131', '#A12525', '#841A1A']
LA_B = ['#F0F0F0', '#DDDDDD', '#C3C3C3', '#B8B8B8']
CEU = ['#B3CDDC', '#BAD4E3', '#CDDFEB']
GRAMA = ['#759F33', '#719B2F', '#6E982C', '#628627']
VIDRO = ['#8EC9EB', '#4BABE8', '#2B96DE']

def base(t, hz, nuv):
    t.lab[:] = t.rampa_campo(CEU, t.yy / hz)
    for (cx, cy, rx, ry) in nuv:
        m = t.suave(t.elip(cx, cy, rx, ry), .8)
        t.pintar(m, t.rampa_campo(['#FAFBFD', '#EEF4F9', '#CDDFEB'], (t.yy - (cy - ry)) / (2 * ry)))

# ---------------- 1. foguete na grama ----------------
def foguete(seed=51):
    t = Tela(64, 64, seed)
    base(t, 46, [(12, 10, 8, 3), (17, 8, 5, 3), (54, 16, 7, 2.5)])
    tras = t.yy > 44 - 2 * np.cos((t.xx - 50) / 10)
    t.pintar(tras, t.rampa_campo(['#A7B56D', '#9FAD66'], (t.yy - 40) / 10))
    chao = t.yy > 48 - 1.5 * np.sin((t.xx + 5) / 12)
    t.pintar(chao, t.rampa_campo(GRAMA, (t.yy - 46) / 18))
    # foguete
    fx = 40
    corpo = t.poly([(fx - 6, 46), (fx + 6, 46), (fx + 6, 22), (fx + 4, 16), (fx - 4, 16), (fx - 6, 22)])
    t.pintar(corpo, t.rampa_campo(LA_B, (t.xx - fx + 6) / 12))
    nariz = t.poly([(fx - 4, 16), (fx + 4, 16), (fx, 6)])
    t.pintar(nariz, t.rampa_campo(LA_V, (t.xx - fx + 4) / 8))
    t.pintar(t.linha([(fx - 6, 33), (fx + 6, 33)], 2), H('#B53131'))
    for s_ in (-1, 1):
        t.pintar(t.poly([(fx + s_ * 6, 36), (fx + s_ * 11, 44), (fx + s_ * 11, 48), (fx + s_ * 6, 46)]), t.rampa_campo(LA_V, np.full(t.yy.shape, .2 if s_ < 0 else .7)))
    # janelinha com tripulante (porquinho de capacete)
    t.pintar(t.elip(fx, 24, 3.8, 3.8), H('#A49C9A'))
    t.pintar(t.elip(fx, 24, 2.9, 2.9), t.rampa_campo(VIDRO, (t.yy - 21) / 6))
    t.pintar(t.elip(fx, 25, 2, 1.6), H('#F4D0BF'))
    t.lab[24, fx - 1] = H(ESC); t.lab[24, fx + 1] = H(ESC)
    t.lab[22, fx - 2] = H('#FAFBFD')
    # porta aberta + rampa
    t.pintar(t.poly([(fx - 3, 37), (fx + 3, 37), (fx + 3, 45), (fx - 3, 45)]), H('#33393D'))
    t.pintar(t.brilho if False else t.poly([(fx - 2, 38), (fx + 2, 38), (fx + 2, 45), (fx - 2, 45)]), H('#E1AD4C'), .35)
    t.pintar(t.linha([(fx - 3, 45), (fx - 15, 52)], 2), H('#A49C9A'))
    # astronauta subindo a rampa
    def astro(x, y, s=1.0, tchau=False):
        t.pintar(t.elip(x, y + 4 * s, 2.6 * s, 3 * s), t.rampa_campo(LA_B, (t.xx - x + 3) / 6))
        t.pintar(t.elip(x, y, 2.8 * s, 2.8 * s), t.rampa_campo(LA_B, (t.xx - x + 3) / 6))
        t.pintar(t.elip(x + .6, y + .2, 1.8 * s, 1.4 * s), t.rampa_campo(VIDRO, (t.yy - y + 1) / 3))
        t.lab[int(y - 1), int(x)] = H('#FAFBFD')
        t.pintar(t.linha([(x - 1, y + 6 * s), (x - 1, y + 8 * s)], 1) | t.linha([(x + 1, y + 6 * s), (x + 2, y + 8 * s)], 1), H('#C3C3C3'))
        t.pintar(t.elip(x - 2.6 * s, y + 4 * s, 1, 1.6), H('#B53131'))  # mochilinha de ar
        if tchau:
            t.pintar(t.linha([(x + 2, y + 3), (x + 4, y)], 1), H('#DDDDDD'))
    astro(27, 38, 1.3)
    astro(15, 43, 1.3, tchau=True)
    # bandeirinha
    t.pintar(t.linha([(8, 53), (8, 42)], 1), H('#5E482C'))
    t.pintar(t.poly([(8, 42), (13, 43.5), (8, 45)]), H('#E9BC36'))
    t.grao(0.010); t.moldura()
    return t.img()

# ---------------- 2. viajante de mochila ----------------
def viajante(seed=53):
    t = Tela(64, 64, seed)
    base(t, 34, [(48, 9, 9, 3), (54, 7, 5, 2.5)])
    m1 = t.yy > 30 - 3 * np.cos((t.xx - 46) / 9)
    t.pintar(m1, t.rampa_campo(['#A7B56D', '#9FAD66'], (t.yy - 26) / 10))
    m2 = t.yy > 36 - 3 * np.sin((t.xx + 4) / 10)
    t.pintar(m2, t.rampa_campo(GRAMA, (t.yy - 33) / 30))
    # estradinha sumindo no horizonte
    est = t.poly([(20, 64), (44, 64), (40, 52), (36, 44), (40, 38), (44, 34), (46, 33), (42, 34), (34, 38), (28, 44), (26, 52)])
    t.pintar(est, t.rampa_campo(['#E4D6A6', '#E4D4A4', '#CCB691'], (64 - t.yy) / 34))
    # casinha la longe
    t.pintar(t.poly([(52, 28), (56, 28), (56, 31), (52, 31)]), H('#DDDDDD'))
    t.pintar(t.poly([(51, 28), (57, 28), (54, 25)]), H('#A03C3C'))
    # arvorezinha
    t.pintar(t.linha([(10, 36), (10, 30)], 2), H('#6F4A25'))
    t.pintar(t.elip(10, 27, 5, 4), t.rampa_campo(['#759F33', '#628627'], (t.yy - 23) / 8))
    # viajante de costas em 3/4 (virado para a direita, indo embora)
    px, py = 31, 22
    # pernas e botas
    t.pintar(t.linha([(px - 3, 44), (px - 4, 54)], 3), H('#5E482C'))
    t.pintar(t.linha([(px + 3, 44), (px + 5, 53)], 3), H('#4E3A22'))
    t.pintar(t.elip(px - 4, 55, 2.6, 1.4), H('#33393D')); t.pintar(t.elip(px + 5.5, 54, 2.6, 1.4), H('#33393D'))
    # tronco (camisa) com lado direito visivel
    tronco = t.poly([(px - 7, 30), (px + 8, 30), (px + 9, 45), (px - 6, 45)])
    t.pintar(tronco, t.rampa_campo(['#4BABE8', '#349FE7', '#2B96DE'], (t.xx - px + 7) / 16))
    # braco direito balancando + mao
    t.pintar(t.linha([(px + 8, 32), (px + 11, 40)], 3), H('#2B96DE'))
    t.pintar(t.elip(px + 11.5, 41.5, 1.6, 1.6), H('#F4D0BF'))
    t.pintar(t.linha([(px + 12, 35), (px + 13, 56)], 1), H('#7F6035'))  # cajado
    # cabeca: nuca + perfil da bochecha e orelha a direita
    t.pintar(t.elip(px + 1.5, py + 2, 6.5, 6.5), t.rampa_campo(['#F4D0BF', '#EECAB9', '#E8BCA7'], (t.xx - px + 4) / 12))
    t.pintar(t.elip(px, py + 1, 6.4, 6) & (t.xx < px + 4), t.rampa_campo(['#7F6035', '#715431', '#5E482C'], (t.xx - px + 6) / 12))
    t.pintar(t.elip(px + 5, py + 2.5, 1.2, 1.6), H('#E8BCA7'))
    t.pintar(t.elip(px + 6.5, py + 5, 1.2, .8), H('#CE6550'), .5)
    t.lab[py + 2, px + 7] = H(ESC)  # cantinho do olho
    # chapeu de aba larga
    t.pintar(t.elip(px + 1, py - 3, 9, 2), t.rampa_campo(LA_V, (t.xx - px + 8) / 18))
    t.pintar(t.elip(px + .5, py - 5, 5, 3.6) & (t.yy < py - 3), t.rampa_campo(LA_V, (t.xx - px + 4) / 10))
    t.pintar(t.linha([(px - 4, py - 4), (px + 5, py - 4)], 1), H('#E9BC36'))
    # mochila nas costas, deslocada para a esquerda, com lateral a direita
    mx0, my0 = px - 9, 30
    lado = t.poly([(mx0 + 10, my0 + 1), (mx0 + 13, my0 + 2), (mx0 + 13, my0 + 13), (mx0 + 10, my0 + 15)])
    t.pintar(lado, t.rampa_campo(MAD[3:], (t.yy - my0) / 14))
    frente = t.poly([(mx0, my0), (mx0 + 10, my0 + 1), (mx0 + 10, my0 + 15), (mx0, my0 + 14)])
    t.pintar(frente, t.rampa_campo(['#A87D49', '#946E40', '#7F6035'], (t.xx - mx0) / 12 + (t.yy - my0) / 40))
    t.pintar(t.poly([(mx0 + 1, my0 + 8), (mx0 + 9, my0 + 8), (mx0 + 9, my0 + 13), (mx0 + 1, my0 + 13)]), H('#715431'))
    t.lab[my0 + 8, mx0 + 5] = H('#EBBF3A')
    t.pintar(t.linha([(mx0 + 1, my0 + 4), (mx0 + 9, my0 + 4)], 1), H('#5E482C'), .7)
    t.pintar(t.linha([(mx0 + 10, my0 + 2), (mx0 + 13, my0 + 1)], 1), H('#5E482C'))  # alca
    # saco de dormir enrolado em cima
    t.pintar(t.elip(mx0 + 6, my0 - 1.5, 7.5, 2.6), t.rampa_campo(['#C84848', '#B53131', '#841A1A'], (t.yy - my0 + 4) / 5))
    t.pintar(t.elip(mx0 + 13, my0 - 1.5, 1.8, 2.5), H('#A12525'))
    t.lab[my0 - 2, mx0 + 13] = H('#841A1A')
    t.pintar(t.elip(mx0 - .5, my0 + 11, 1.6, 1.6), H('#A49C9A'))  # caneca
    t.grao(0.010); t.moldura()
    return t.img()

# ---------------- 3. casa de passarinhos ----------------
def passarinhos(seed=57):
    t = Tela(64, 64, seed)
    base(t, 64, [(52, 10, 8, 3), (58, 8, 4, 2.5)])
    # galho de arvore cruzando
    t.pintar(t.linha([(0, 14), (20, 18), (40, 16), (64, 22)], 3), H('#6F4A25'))
    for (cx, cy) in [(6, 10), (30, 12), (52, 16), (60, 20)]:
        t.pintar(t.elip(cx, cy, 6, 4), t.rampa_campo(['#759F33', '#628627'], (t.yy - cy + 4) / 8))
    # poste
    t.pintar(t.poly([(30, 44), (34, 44), (34, 64), (30, 64)]), t.rampa_campo(MAD[1:], (t.xx - 30) / 5))
    # gramado com flores
    chao = t.yy > 56 - 1.5 * np.sin(t.xx / 9)
    t.pintar(chao, t.rampa_campo(GRAMA, (t.yy - 54) / 10))
    for (x, y, c) in [(8, 59, '#E9BC36'), (14, 61, '#FAFBFD'), (46, 58, '#C84848'), (54, 61, '#E9BC36'), (22, 62, '#F4D0BF')]:
        t.lab[y, x] = H(c)
    # casinha
    hx, hy = 32, 34
    pare = t.poly([(hx - 9, hy - 4), (hx + 9, hy - 4), (hx + 9, hy + 10), (hx - 9, hy + 10)])
    t.pintar(pare, t.rampa_campo(['#E7DAAF', '#E4D6A6', '#CCB691'], (t.xx - hx + 9) / 18))
    t.pintar(t.poly([(hx - 12, hy - 3), (hx + 12, hy - 3), (hx, hy - 15)]), t.rampa_campo(['#A64242', '#A03C3C', '#7E3434'], (t.xx - hx + 12) / 24))
    t.pintar(t.linha([(hx - 12, hy - 3), (hx + 12, hy - 3)], 1), H('#7E3434'))
    t.pintar(t.poly([(hx - 10, hy + 10), (hx + 10, hy + 10), (hx + 10, hy + 12), (hx - 10, hy + 12)]), H('#715431'))
    # buraquinho com filhote espiando
    t.pintar(t.elip(hx, hy + 2, 4, 4), H('#4E3A22'))
    t.pintar(t.elip(hx, hy + 3, 2.8, 2.6), t.rampa_campo(['#FED05E', '#E9BC36'], (t.yy - hy) / 5))
    t.lab[hy + 2, hx - 1] = H(ESC); t.lab[hy + 2, hx + 1] = H(ESC)
    t.lab[hy + 4, hx] = H('#E89E31')
    # poleiro
    t.pintar(t.linha([(hx, hy + 8), (hx, hy + 9)], 1), H('#5E482C'))
    t.pintar(t.linha([(hx - 1, hy + 9), (hx + 1, hy + 9)], 1), H('#5E482C'))
    # passarinhos
    def ave(x, y, ramp, dir_=1, voando=False):
        t.pintar(t.elip(x, y, 3.6, 3), t.rampa_campo(ramp, (t.yy - y + 3) / 6))
        t.pintar(t.elip(x + dir_ * 2.5, y - 2, 2.4, 2.2), H(ramp[0]))
        t.pintar(t.poly([(x - dir_ * 3, y), (x - dir_ * 6, y - 2), (x - dir_ * 6, y + 1)]), H(ramp[2]))
        t.lab[y - 3, x + dir_ * 3] = H(ESC)
        t.lab[y - 2, x + dir_ * 5] = H('#E89E31')
        t.pintar(t.elip(x + dir_ * 2, y - 1, 1, .6), H('#CE6550'), .5)
        if voando:
            t.pintar(t.poly([(x - 1, y - 1), (x + 2, y - 1), (x - 2, y - 6)]), H(ramp[1]))
        else:
            t.pintar(t.elip(x - dir_ * .5, y + .5, 2, 1.4), H(ramp[2]))
    ave(hx + 7, hy - 9, ['#4BABE8', '#349FE7', '#2B96DE'], 1)   # no telhado
    ave(hx + 13, hy + 8, ['#C84848', '#B53131', '#A12525'], -1)  # no poleiro lateral
    t.pintar(t.linha([(hx + 9, hy + 11), (hx + 16, hy + 11)], 1), H('#5E482C'))
    ave(12, 32, ['#FED05E', '#E9BC36', '#E1AD4C'], 1, voando=True)
    t.grao(0.010); t.moldura()
    return t.img()

if __name__ == '__main__':
    for n, f in [('foguete', foguete), ('viajante', viajante), ('passarinhos', passarinhos)]:
        Image.fromarray(f().astype(np.uint8)).save(f'r5_{n}.png')
