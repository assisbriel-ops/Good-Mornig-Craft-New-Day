from kit import *
import sys
# rodada 26: retratos de skins. Skin legada 64x32 (sem alfa: preto puro na camada de cima = vazio).
# Pixels da skin intactos, ampliados em blocos; luz suave do alto a esquerda (+-4% L), sombra no fundo, grao GM.
# Fundos medios/escuros para a camisa clara destacar (referencia_quadros_gm).


def ler_skin(p):
    a = np.array(Image.open(p).convert('RGBA')).astype(float)
    if a.shape[0] == 32:  # legado: preto puro na camada de cima = transparente
        cima = np.zeros_like(a, bool)[..., 0]; cima[0:16, 32:64] = True
        vazio = cima & (a[..., :3].sum(-1) == 0); a[vazio, 3] = 0
    return a


def partes(s):
    def r(x, y, w, h): return s[y:y + h, x:x + w].copy()
    def sob(base, top):
        m = top[..., 3:4] / 255.; base[..., :3] = base[..., :3] * (1 - m) + top[..., :3] * m; return base
    cabeca = sob(r(8, 8, 8, 8), r(40, 8, 8, 8))
    corpo = r(20, 20, 8, 12)
    braco_d = r(44, 20, 4, 12); braco_e = braco_d[:, ::-1].copy()
    return cabeca, corpo, braco_d, braco_e


def colar(t, px, x, y, k, alvo):
    """cola pixels da skin (rgba) ampliados k vezes em (x,y) na tela; marca 'alvo' (mascara da figura)."""
    lab = oklab(px[..., :3])
    for j in range(px.shape[0]):
        for i in range(px.shape[1]):
            if px[j, i, 3] < 128: continue
            y0, x0 = y + j * k, x + i * k
            if y0 >= t.h or x0 >= t.w: continue
            t.lab[max(y0, 0):y0 + k, max(x0, 0):x0 + k] = lab[j, i]
            alvo[max(y0, 0):y0 + k, max(x0, 0):x0 + k] = True


def retrato(skin, W, H, k, cab_xy, fundo, seed=261, mostrar_bracos=True):
    cab, corpo, bd, be = partes(skin)
    t = Tela(W, H, seed)
    t.lab[:] = t.rampa_campo(fundo, t.yy / H)
    fig = np.zeros((H, W), bool)
    cx, cy = cab_xy
    by = cy + 8 * k
    colar(t, corpo, cx, by, k, fig)
    if mostrar_bracos:
        colar(t, bd, cx - 4 * k, by, k, fig); colar(t, be, cx + 8 * k, by, k, fig)
    colar(t, cab, cx, cy, k, fig)
    # sombra da figura no fundo (desloca para baixo-direita, suave)
    som = np.roll(np.roll(fig, k, 0), k, 1) & ~fig
    lab = t.lab.copy(); lab[..., 0] -= .06 * t.suave(som, k * .6) * (~fig); t.lab = lab
    # luz do alto a esquerda so na figura
    luz = ((W - t.xx) / W * .5 + (H - t.yy) / H * .5 - .5) * .08
    t.lab[..., 0] += luz * fig
    t.grao(0.012, (~fig).astype(float)); t.grao(0.004, fig.astype(float))
    t.moldura(); return t.img()


CEU = ['#99CCEB', '#90C5E4', '#8BB3CD']          # ceu do polvo na praia
MADEIRA = ['#695539', '#634831', '#553C2C']      # parede do bicho da praia
GRAMA = ['#8EA637', '#759F33', '#6E982C']        # casa no morro / floresta clara

if __name__ == '__main__':
    s = ler_skin(sys.argv[1]); out = sys.argv[2]
    ops = {'1_busto_1x1': retrato(s, 32, 32, 2, (8, 4), CEU),
           '2_busto_2x2': retrato(s, 64, 64, 3, (20, 9), MADEIRA),
           '3_rosto_2x2': retrato(s, 64, 64, 6, (8, 6), GRAMA, mostrar_bracos=False)}
    for n, a in ops.items():
        Image.fromarray(a.astype(np.uint8)).save(f'{out}/retrato_{n}.png')
