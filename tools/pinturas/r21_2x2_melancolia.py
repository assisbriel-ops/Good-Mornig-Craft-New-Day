from kit import *
import math
# rodada 21 (2x2, 64x64): melancolia sutil no jeito dos quadros GM (bicho na praia, ponte, floresta vazia).
# Assunto pequeno, muito espaco vazio, luz clara. Cores medidas em referencia_quadros_gm.png:
# ceu = casa no morro; mar = polvo na praia; bicho = bicho da praia; grama e nevoa = floresta clara;
# madeira e agua calma = ponte; areia = polvo na praia.
CEU = ['#CCDEE9', '#B9D3E2', '#B5CFDE', '#A5BBC8']
MAR = ['#B4D0D8', '#98BEC9', '#8BC6E8', '#87C2E4']
MAD = ['#9C896E', '#927D63', '#8D7961', '#7E6A57']
BICHO = ['#BED0DB', '#8BABC0', '#8197A4']
GRAMA = ['#91A93A', '#8AA233', '#759F33', '#6E982C']
NEVOA = ['#CDDDC5', '#B3C7B5']


def nuvem(t, cx, cy, rx, cor='#E0EAED', a=.85):
    m = t.elip(cx, cy, rx, rx * .28) | t.elip(cx - rx * .3, cy - rx * .15, rx * .45, rx * .3) | t.elip(cx + rx * .25, cy - rx * .1, rx * .35, rx * .25)
    t.pintar(t.suave(m, .6), H(cor), a)


# ---------- 1. bichinho no fim do pier ----------
def pier(seed=211):
    t = Tela(64, 64, seed)
    t.lab[:] = t.rampa_campo(CEU, t.yy / 34)
    nuvem(t, 16, 12, 10); nuvem(t, 50, 20, 6, a=.6)
    hz = 34
    mar = t.yy >= hz
    t.pintar(mar, t.rampa_campo(MAR, (t.yy - hz) / 30))
    for (x, y, w) in [(6, 40, 6), (40, 44, 8), (20, 52, 5), (52, 56, 6), (10, 60, 7)]:
        t.pintar(t.linha([(x, y), (x + w, y)], 1), H('#CCDEE9'), .55)
    # pier saindo da esquerda, em leve perspectiva
    tab = t.poly([(0, 44), (34, 40), (34, 42), (0, 48)])
    t.pintar(tab, t.rampa_campo(MAD, (t.yy - 40) / 8))
    for x in range(3, 34, 5):
        y = 48 - (x / 34) * 6
        t.pintar(t.linha([(x, y), (x, y + 7 - x / 10)], 2), H(MAD[3]))
        t.pintar(t.linha([(x, y + 8 - x / 10), (x + 1, y + 8 - x / 10)], 1), H('#B4D0D8'), .5)
    # bichinho de costas, sentado na ponta, pernas pra fora
    bx, by = 30, 37
    cor = t.rampa_campo(['#8BABC0', '#8197A4', '#5B6F7C'], (t.xx - bx + 4) / 8)
    t.pintar(t.elip(bx, by, 3.6, 3.4), cor)
    t.pintar(t.elip(bx, by - 5.5, 3.2, 3), cor)
    for x in (bx - 2, bx + 2):
        t.pintar(t.linha([(x, by - 8), (x, by - 10)], 1), cor)
    t.pintar(t.linha([(bx - 1, by + 3), (bx - 1, by + 7)], 1), H('#8197A4'))
    t.pintar(t.linha([(bx + 2, by + 3), (bx + 2, by + 6)], 1), H('#8197A4'))
    # reflexo
    t.pintar(t.linha([(bx - 1, 46), (bx + 2, 46)], 1), H(BICHO[1]), .35)
    t.grao(0.012); t.moldura(); return t.img()


# ---------- 2. arvore sozinha com balanco vazio ----------
def balanco(seed=212):
    t = Tela(64, 64, seed)
    t.lab[:] = t.rampa_campo(CEU, t.yy / 40)
    nuvem(t, 14, 14, 9, a=.7)
    morro = t.yy > 40 - 10 * np.exp(-((t.xx - 42) / 22) ** 2)
    t.pintar(morro, t.rampa_campo(GRAMA, (t.yy - 30) / 30))
    longe = (t.yy > 44 + 2 * np.sin(t.xx / 10)) & ~morro
    # arvore
    tx = 44
    t.pintar(t.linha([(tx, 31), (tx, 18)], 2), H(MAD[2]))
    t.pintar(t.linha([(tx, 22), (tx - 10, 17)], 1), H(MAD[2]))  # galho do balanco
    copa = t.elip(tx + 2, 13, 11, 8) | t.elip(tx - 6, 15, 7, 5.5)
    t.pintar(copa, t.rampa_campo(['#8EA637', '#759F33', '#6E982C', '#6A803B'], (t.yy - 6) / 14))
    t.pintar(t.elip(tx + 4, 10, 4, 2.5), H('#91A93A'), .6)
    # balanco parado, vazio
    sx = 36
    for x in (sx - 2, sx + 2):
        t.pintar(t.linha([(x, 19), (x, 34)], 1), H('#CBC6B4'), .9)
    t.pintar(t.linha([(sx - 3, 35), (sx + 3, 35)], 1), H(MAD[1]))
    t.pintar(t.elip(sx, 38, 4, .8), H(GRAMA[3]), .5)  # sombra
    # florzinhas brancas raras
    for (x, y) in [(10, 52), (22, 58), (54, 50), (60, 57)]:
        t.lab[y, x] = H('#E0EAED')
    t.grao(0.012); t.moldura(); return t.img()


# ---------- 3. barquinho vazio no lago com nevoa ----------
def barquinho(seed=213):
    t = Tela(64, 64, seed)
    t.lab[:] = t.rampa_campo(['#E0EAED', '#CCDEE9', '#B9D3E2'], t.yy / 30)
    hz = 30
    # margem distante de arvores na nevoa
    for i, x in enumerate(range(-2, 66, 5)):
        h = 6 + (i * 7 % 5)
        t.pintar(t.poly([(x - 3, hz), (x, hz - h), (x + 3, hz)]), H(NEVOA[1]), .8)
    t.pintar(t.yy >= hz - 1, H(NEVOA[1]), .8)
    agua = t.yy >= hz
    t.pintar(agua, t.rampa_campo(['#CCDEE9', '#B4D0D8', '#98BEC9'], (t.yy - hz) / 34))
    # faixa de nevoa
    t.pintar(t.suave((t.yy > 26) & (t.yy < 33), 1.5), H('#E0EAED'), .6)
    # barco
    bx, by = 34, 46
    casco = t.poly([(bx - 9, by), (bx + 9, by), (bx + 6, by + 4), (bx - 6, by + 4)])
    t.pintar(casco, t.rampa_campo(MAD[1:] + ['#695539'], (t.yy - by) / 4))
    t.pintar(t.linha([(bx - 9, by), (bx + 9, by)], 1), H('#9C896E'))
    t.pintar(t.linha([(bx - 1, by - 1), (bx + 1, by - 1)], 1), H(MAD[3]))  # banco vazio
    t.pintar(t.linha([(bx + 3, by + 1), (bx + 13, by - 3)], 1), H(MAD[2]))  # remo solto
    # reflexo
    refl = t.poly([(bx - 6, by + 5), (bx + 6, by + 5), (bx + 4, by + 8), (bx - 4, by + 8)])
    t.pintar(refl, H(MAD[1]), .3)
    for (x, y, w) in [(8, 40, 7), (48, 54, 6), (14, 58, 5)]:
        t.pintar(t.linha([(x, y), (x + w, y)], 1), H('#E0EAED'), .5)
    t.grao(0.012); t.moldura(); return t.img()


if __name__ == '__main__':
    for f in (pier, balanco, barquinho):
        Image.fromarray(f().astype(np.uint8)).save(f'/tmp/2x2_{f.__name__}.png')
