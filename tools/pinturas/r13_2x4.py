from kit import *
import math

# rodada 13: 2x4 (vertical alto, 64x128; so via datapack). Pontos de vista: de baixo, escadaria em perspectiva, de dentro do poco
MUSGO = ['#95A23C', '#919D3B', '#8A9638', '#7D8834', '#747E2F']      # block/moss_block
SAMAMB = ['#A4B050', '#97A43D', '#899538', '#7F8A35', '#6E772D']     # block/fern
TIJ_PED = ['#CACECD', '#BCBFBF', '#A0A7A7', '#929B9A', '#7F8887', '#5A6766']  # block/stone_bricks
TIJ_MUS = ['#8E922D', '#848A25', '#747A1D']                          # block/mossy_stone_bricks
TUFO = ['#7A7A7A', '#767676', '#717171', '#6D6D6D', '#585858']       # block/tuff
FUNDA = ['#545454', '#4D4D4D', '#4A4A4A', '#434343', '#393939']      # block/deepslate
AGUA = ['#8BC6E8', '#7FB8E0', '#6CA0E0', '#5687B8', '#4D79AC']       # agua GM
CALC = ['#F9F9F9', '#F5F5F5', '#E9E9E9', '#E3E3E3', '#DADADA']       # block/calcite
TIJOLO = ['#C58B50', '#B66950', '#9F5E49', '#7F4739']                # block/bricks
TERRA_B = ['#EEE8DD', '#EDE7DC', '#EBE5DA', '#E9E3D8']               # block/white_terracotta
TERRA = ['#A08979', '#9E8878', '#9D8777', '#988273', '#968072']      # block/terracotta
TORA = ['#9B6A38', '#82582E', '#6F4A25', '#5E3D1B', '#4D2E14']       # block/oak_log
LANT = ['#FFDE9F', '#FFA837']                                        # block/lantern
LA_AZ = ['#78ABE9', '#5C95DB', '#4381CE']                            # block/light_blue_wool
LA_AM = ['#E4B937', '#D9AD29', '#D49104']                            # block/yellow_wool
LA_BR = ['#F0F0F0', '#DDDDDD', '#C3C3C3']                            # block/white_wool
VINHA = ['#626936', '#565E27', '#505824', '#3F451D']                 # block/vine
LIQUEN = ['#FFC000', '#F2B100', '#DC9E00']                           # block/glow_lichen


def ret(t, x0, y0, x1, y1): return t.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])


# ---------------- 1. cachoeira na fenda (vista de baixo, alta) ----------------
def cachoeira(seed=131):
    t = Tela(64, 128, seed)
    t.lab[:] = t.rampa_campo(['#BAD4E3', '#CDDFEB', '#E9E3D7'], t.yy / 40)
    # paredes de rocha em camadas, mais perto = mais escuro
    for k, (x0, amp, cor) in enumerate([(19, 3, TUFO[:3]), (12, 4, TUFO[1:4]), (5, 5, TUFO[2:])]):
        e = t.xx < x0 + amp * np.sin(t.yy / (9 + k * 4) + k) + t.yy * .05
        d = t.xx > 64 - x0 - amp * np.sin(t.yy / (8 + k * 3) + 2 * k) - t.yy * .05
        t.pintar(e | d, t.rampa_campo(cor, t.yy / 128))
        borda = (e & ~np.roll(e, -2, 1)) | (d & ~np.roll(d, 2, 1))
        t.pintar(borda, H(MUSGO[1 + k % 3]), .8)
    # tufos de samambaia pendurados
    for (x, y, s) in [(10, 30, 1), (52, 46, -1), (14, 70, 1), (50, 88, -1), (8, 104, 1)]:
        for a in (-.6, 0, .6):
            t.pintar(t.linha([(x, y), (x + s * 5 * math.cos(a), y + 5 * math.sin(a) + 3)], 1), H(SAMAMB[1]))
    # queda d'agua
    cx = 32
    q = (np.abs(t.xx - cx - 1.5 * np.sin(t.yy / 20)) < 5 + t.yy * .035) & (t.yy > 6)
    t.pintar(q, t.rampa_campo(AGUA[:3] + ['#EEF4F9'], ((t.xx * 3 + t.yy * .2) % 9) / 9 * .6 + t.yy / 300))
    for x in range(cx - 7, cx + 8, 2):
        t.pintar(t.linha([(x, 8), (x + (x - cx) * .4, 104)], 1) & q, H('#EEF4F9'), .45)
    # nevoa e poco embaixo
    poco = t.elip(cx, 116, 30, 10)
    t.pintar(poco, t.rampa_campo(AGUA[1:], (t.yy - 106) / 20))
    t.pintar(t.suave(t.elip(cx, 106, 18, 6), 2), H('#F5F5F5'), .85)
    for (x, y) in [(18, 116), (44, 120), (30, 124)]:
        t.pintar(t.elip(x, y, 4, 1) & ~t.elip(x, y, 3, .5), H('#BAD4E3'), .7)
    # pedras no primeiro plano
    for (x, y, rx) in [(6, 122, 10), (58, 118, 9)]:
        p = t.elip(x, y, rx, 7)
        t.pintar(p, t.rampa_campo(FUNDA[:4], (t.yy - y + 7) / 14))
        t.pintar(p & (t.yy < y - 3), H(MUSGO[2]), .9)
    t.grao(0.009); t.moldura()
    return t.img()


# ---------------- 2. escadaria do vilarejo (perspectiva subindo) ----------------
def escadaria(seed=137):
    t = Tela(64, 128, seed)
    t.lab[:] = t.rampa_campo(['#FFC57E', '#F5D8C9', '#F4D0BF'], t.yy / 40)
    vx = 34
    # casas dos dois lados (fachadas em perspectiva, de baixo para cima afinando)
    larg = lambda y: 8 + (128 - y) * .02
    esq = t.xx < 6 + (t.yy) * .1
    dir_ = t.xx > 58 - (t.yy) * .1
    esq = t.poly([(0, 4), (14, 16), (22, 128), (0, 128)])
    dir_ = t.poly([(64, 0), (50, 12), (44, 128), (64, 128)])
    t.pintar(esq, t.rampa_campo(TERRA_B + TERRA[:2], t.yy / 128))
    t.pintar(dir_, t.rampa_campo(TERRA[:3] + TIJOLO[2:], t.yy / 128))
    t.pintar(t.poly([(0, 2), (16, 15), (16, 18), (0, 7)]), H(TIJOLO[2]))  # beiral
    t.pintar(t.poly([(64, -2), (48, 11), (48, 14), (64, 3)]), H(TIJOLO[3]))
    # janelinhas com luz quente (diminuindo para cima)
    for (x0, y0, w, h) in [(4, 30, 6, 7), (6, 60, 7, 9), (4, 92, 9, 11)]:
        t.brilho(ret(t, x0, y0, x0 + w, y0 + h), LANT[0], 3, .35)
        t.pintar(ret(t, x0, y0, x0 + w, y0 + h), t.rampa_campo(LANT, (t.yy - y0) / h))
        t.pintar(t.linha([(x0 + w // 2, y0), (x0 + w // 2, y0 + h)], 1), H(TORA[3]))
        t.pintar(ret(t, x0 - 1, y0 + h, x0 + w + 1, y0 + h + 2), H(TORA[1]))
        t.pintar(ret(t, x0, y0 + h + 2, x0 + w, y0 + h + 4), H(SAMAMB[2]))  # floreira
    for (x0, y0, w, h) in [(54, 26, 5, 7), (52, 62, 7, 10)]:
        t.pintar(ret(t, x0, y0, x0 + w, y0 + h), H('#44689B'))
        t.pintar(ret(t, x0, y0, x0 + w, y0 + h) & (t.yy < y0 + 3), H('#6484C7'), .6)
    # escadaria de pedra subindo ate o ponto de fuga
    deg = t.poly([(16, 20), (48, 16), (44, 128), (22, 128)]) & ~esq & ~dir_
    t.pintar(deg, t.rampa_campo(TIJ_PED[2:5], t.yy / 128))
    for k in range(18):
        z = (k / 17) ** 1.6
        y0 = 22 + z * 106; h = 1.5 + z * 6
        m = deg & (t.yy >= y0) & (t.yy < y0 + h)
        t.pintar(m, t.rampa_campo(TIJ_PED[:4], (t.yy - y0) / h))
        t.pintar(deg & (t.yy >= y0 + h - max(1, h * .3)) & (t.yy < y0 + h), H(TIJ_PED[4]), .8)
    # varal entre as casas com roupas
    for (y, n) in [(40, 3), (70, 4)]:
        xa, xb = (15 if y < 50 else 18), (50 if y < 50 else 47)
        corda = t.linha([(xa, y), ((xa + xb) / 2, y + 3), (xb, y)], 1)
        t.pintar(corda, H('#5E3D1B'), .8)
        cores = [LA_AZ, LA_AM, LA_BR, LA_AZ]
        for i in range(n):
            x = xa + 5 + i * (xb - xa - 8) / max(1, n - 1) * .9
            yy = y + 3 * (1 - abs((x - (xa + xb) / 2) / ((xb - xa) / 2)) ** 2)
            tam = 3 + (y > 50) * 1.5
            t.pintar(ret(t, x - tam, yy, x + tam, yy + tam * 1.7), t.rampa_campo(cores[i], (t.xx - x + tam) / (2 * tam)))
    # lampiao na parede
    t.brilho(t.elip(41, 86, 2, 2), LANT[0], 6, .4)
    t.pintar(t.linha([(46, 82), (41, 82)], 1), H('#525252'))
    t.pintar(ret(t, 39, 83, 43, 89), H('#696969')); t.pintar(ret(t, 40, 84, 42, 88), H(LANT[0]))
    # vaso de planta no degrau
    t.pintar(t.poly([(24, 112), (30, 112), (29, 120), (25, 120)]), t.rampa_campo(['#CE7055', '#C3553D'], (t.xx - 24) / 6))
    for a in (-1, 0, 1): t.pintar(t.elip(27 + a * 3, 109 - abs(a), 2.4, 2), H(SAMAMB[1 + abs(a)]))
    t.grao(0.009); t.moldura()
    return t.img()


# ---------------- 3. de dentro do poco, olhando para cima ----------------
def poco(seed=139):
    t = Tela(64, 128, seed)
    cx, cy = 32, 26
    # paredes de pedra em aneis concentricos (perspectiva para o ceu)
    d = np.hypot((t.xx - cx) / 1.0, (t.yy - cy) / 1.25)
    t.lab[:] = t.rampa_campo(TIJ_PED[1:] + FUNDA[1:], np.clip((d - 14) / 70, 0, 1))
    # juntas dos tijolos: aneis + raios alternados
    anel = np.log(np.maximum(d, 1)) * 9
    junta_a = (anel % 1) < .16
    ang = np.arctan2(t.yy - cy, t.xx - cx)
    fila = np.floor(anel).astype(int)
    junta_r = (((ang / (2 * math.pi) * 22 + (fila % 2) * .5) % 1) < .08)
    parede = d > 14
    t.pintar(parede & (junta_a | junta_r), H(TIJ_PED[5]), .55)
    # musgo e liquen brilhante pelas paredes
    for (x, y, r) in [(10, 60, 4), (52, 76, 3), (18, 98, 5), (46, 40, 3), (8, 30, 3)]:
        t.pintar(t.suave(t.elip(x, y, r, r * .8), .8) * parede, H(TIJ_MUS[1]), .85)
    for (x, y) in [(14, 84), (50, 104), (40, 116), (6, 110), (56, 56)]:
        t.brilho(t.elip(x, y, .9, .9), LIQUEN[0], 1.8, .55); t.lab[y, x] = H(LIQUEN[0])
    # ceu na boca do poco com nuvem e folhas
    boca = d <= 14
    t.pintar(boca, t.rampa_campo(['#CDDFEB', '#8EC9EB', '#4BABE8'], (d) / 14))
    t.pintar(t.suave(t.elip(cx + 3, cy - 3, 7, 2.6), .8) * boca, H('#FAFBFD'), .95)
    for (x, y) in [(22, 18), (25, 15), (40, 34), (43, 36), (20, 33)]:
        t.pintar(t.elip(x, y, 3, 2.4) & boca, t.rampa_campo(VINHA, (t.yy - y + 2) / 4))
    t.pintar(boca & ~t.elip(cx, cy, 13, 13 * 1.25), H(TIJ_PED[0]), .7)  # beiral iluminado
    # corda e balde pendurados vindo da luz
    t.pintar(t.linha([(cx, cy - 6), (cx + 1, 78)], 1), H(TORA[1]))
    bx, by = cx + 1, 86
    t.brilho(ret(t, bx - 6, by - 5, bx + 6, by + 6), '#FAFBFD', 2, .2)
    t.pintar(t.poly([(bx - 7, by - 6), (bx + 7, by - 6), (bx + 5, by + 7), (bx - 5, by + 7)]), t.rampa_campo(['#DDDDDD', '#B2B2B2', '#8D8D8D', '#696969'], (t.xx - bx + 7) / 14))
    t.pintar(t.elip(bx, by - 6, 7, 1.6), H('#525252'))
    t.pintar(t.elip(bx, by - 6, 6, 1), H('#5687B8'))  # agua no balde
    t.pintar(t.linha([(bx - 7, by - 6), (bx, by - 12), (bx + 7, by - 6)], 1), H('#8D8D8D'))
    for y in (by - 2, by + 3): t.pintar(t.linha([(bx - 6, y), (bx + 6, y)], 1), H('#7E7E7E'), .7)
    # gota caindo do balde
    t.pintar(t.elip(bx + 2, by + 13, .9, 1.3), H('#8BC6E8'))
    # agua escura la embaixo, com reflexo do ceu
    t.grao(0.009); t.moldura()
    return t.img()


if __name__ == '__main__':
    for n, f in [('cachoeira', cachoeira), ('escadaria', escadaria), ('poco', poco)]:
        Image.fromarray(f().astype(np.uint8)).save(f'r13_{n}.png')
