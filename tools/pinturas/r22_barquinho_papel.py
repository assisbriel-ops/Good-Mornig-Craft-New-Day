from kit import *
from r21_2x2_melancolia import NEVOA, MAD
# rodada 22 (2x2): o lago com nevoa da r21 opcao 3, barco virou barquinho de papel.
# Rastro = branco da la GM. Papel = item/paper GM (#FFF2DB a #D0B496); lago e nevoa = referencia_quadros_gm (ponte, floresta clara).
PAPEL = ['#FFF2DB', '#F7E3CC', '#EAD2B8', '#D0B496']


def lago(seed):
    t = Tela(64, 64, seed)
    t.lab[:] = t.rampa_campo(['#E0EAED', '#CCDEE9', '#B9D3E2'], t.yy / 30)
    hz = 30
    for i, x in enumerate(range(-2, 66, 5)):
        h = 6 + (i * 7 % 5)
        t.pintar(t.poly([(x - 3, hz), (x, hz - h), (x + 3, hz)]), H(NEVOA[1]), .8)
    t.pintar(t.yy >= hz - 1, H(NEVOA[1]), .8)
    t.pintar(t.yy >= hz, t.rampa_campo(['#CCDEE9', '#B4D0D8', '#98BEC9'], (t.yy - hz) / 34))
    t.pintar(t.suave((t.yy > 26) & (t.yy < 33), 1.5), H('#E0EAED'), .6)
    return t


def barco_papel(t, x, y, s=1.0, incl=0.0):
    """x,y = meio da linha d'agua. s = escala. incl = inclinacao (px por px)."""
    def P(pts): return t.poly([(x + dx * s, y + dy * s + dx * s * incl) for dx, dy in pts])
    # reflexo
    t.pintar(P([(-6, 1), (6, 1), (4, 4), (-4, 4)]), H(PAPEL[3]), .3)
    t.pintar(P([(-1.5, 4), (1.5, 4), (0, 7)]), H(PAPEL[2]), .2)
    # casco: frente clara, borda de cima
    t.pintar(P([(-7, -3), (7, -3), (4.5, 1), (-4.5, 1)]), t.rampa_campo(PAPEL[1:], (t.yy - y + 3 * s) / (4 * s)))
    t.pintar(P([(-7, -3), (-4.5, -1), (4.5, -1), (7, -3), (4.5, -2), (-4.5, -2)]), H(PAPEL[0]))
    # vela: lado esquerdo claro, direito na sombra
    t.pintar(P([(-3.5, -2), (0, -9), (0, -2)]), H(PAPEL[0]))
    t.pintar(P([(0, -9), (3.5, -2), (0, -2)]), H(PAPEL[2]))
    t.pintar(P([(0, -8.5), (0, -2)]), H(PAPEL[3]), .0)
    # linha d'agua
    t.pintar(P([(-5, 1), (5, 1), (5, 1.6), (-5, 1.6)]), H('#E0EAED'), .5)


def ondinhas(t, lst):
    for (x, y, w) in lst:
        t.pintar(t.linha([(x, y), (x + w, y)], 1), H('#E0EAED'), .5)


def op1(seed=221):  # pequeno, no meio do lago
    t = lago(seed); ondinhas(t, [(8, 40, 7), (48, 54, 6), (14, 58, 5)])
    barco_papel(t, 33, 46, 1.0); t.grao(0.012); t.moldura(); return t.img()


def op2(seed=222):  # maior, perto, a esquerda
    t = lago(seed); ondinhas(t, [(44, 38, 8), (50, 48, 6), (36, 60, 6)])
    barco_papel(t, 22, 50, 1.6); t.grao(0.012); t.moldura(); return t.img()


def op3(seed=223):  # pequeno, inclinado, deixando rastro em V
    t = lago(seed)
    x, y = 40, 42
    for k in range(1, 6):
        t.pintar(t.linha([(x - 7 - k * 4, y + 1 + k * 1.5), (x - 4 - k * 4, y + 1 + k * 1.5)], 1), H('#F0F0F0'), .9 - k * .12)
        t.pintar(t.linha([(x - 7 - k * 4, y - 1 - k * .5), (x - 4 - k * 4, y - 1 - k * .5)], 1), H('#F0F0F0'), .7 - k * .1)
    ondinhas(t, [(10, 56, 6), (46, 58, 5)])
    barco_papel(t, x, y, .9, incl=.12); t.grao(0.012); t.moldura(); return t.img()


if __name__ == '__main__':
    for f in (op1, op2, op3):
        Image.fromarray(f().astype(np.uint8)).save(f'/tmp/papel_{f.__name__}.png')
