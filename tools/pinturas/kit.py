import sys, numpy as np
import os
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..'))
from gm_tools import oklab, rgb, de_hex
from PIL import Image, ImageDraw, ImageFilter

# quadros originais da GM (casa no morro, castelo, polvo...): fonte das cores e da moldura
REF = np.array(Image.open(os.path.join(AQUI, 'referencia_quadros_gm.png'))).astype(float)
# sequencia da moldura (linha de cima da casa, 64 px) -> madeira da moldura GM
FRAME_SEQ = REF[130, 0:64, :3].copy()


def H(h): return oklab(de_hex([h])[0])


class Tela:
    def __init__(s, w, h, seed=1):
        s.w, s.h = w, h
        s.lab = np.zeros((h, w, 3))
        s.rng = np.random.default_rng(seed)
        s.yy, s.xx = np.mgrid[0:h, 0:w].astype(float)

    # ---- mascaras ----
    def poly(s, pts):
        im = Image.new('L', (s.w, s.h), 0); ImageDraw.Draw(im).polygon([tuple(p) for p in pts], fill=255)
        return np.array(im) > 127

    def elip(s, cx, cy, rx, ry):
        return ((s.xx + .5 - cx) / rx) ** 2 + ((s.yy + .5 - cy) / ry) ** 2 <= 1

    def linha(s, pts, w=1):
        im = Image.new('L', (s.w, s.h), 0); ImageDraw.Draw(im).line([tuple(p) for p in pts], fill=255, width=w)
        return np.array(im) > 127

    # ---- tinta ----
    def pintar(s, m, cor, alpha=1.0):
        c = cor if np.ndim(cor) == 3 else np.broadcast_to(cor, s.lab.shape)
        a = (m.astype(float) if m.dtype == bool else m) * alpha
        s.lab = s.lab * (1 - a[..., None]) + c * a[..., None]

    def rampa_campo(s, cores, t):
        """cores: lista hex (t=0 -> primeira). t: campo 0..1 -> lab interpolado."""
        L = np.array([H(c) for c in cores]); t = np.clip(t, 0, 1) * (len(L) - 1)
        i = np.clip(np.floor(t).astype(int), 0, len(L) - 2); f = (t - i)[..., None]
        return L[i] * (1 - f) + L[i + 1] * f

    def brilho(s, m, cor, raio, forca):
        im = Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(raio))
        g = np.array(im) / 255. * forca
        s.pintar(np.clip(g, 0, 1), H(cor))

    def suave(s, m, raio):
        im = Image.fromarray((m.astype(float) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(raio))
        return np.array(im) / 255.

    def grao(s, amp=0.012, m=None):
        """grao em tracos de 2 px horizontais (L em OKLab)"""
        n = s.rng.normal(0, amp, (s.h, (s.w + 1) // 2 + 1))
        off = s.rng.integers(0, 2, s.h)
        g = np.zeros((s.h, s.w))
        for y in range(s.h):
            g[y] = np.repeat(n[y], 2)[off[y]:off[y] + s.w]
        g += s.rng.normal(0, amp * .35, (s.h, s.w))
        if m is not None: g *= m
        s.lab[..., 0] += g

    def moldura(s):
        """anel de 1 px de madeira (sequencia da GM) + sombra interna como nas referencias"""
        w, h = s.w, s.h
        seq = oklab(FRAME_SEQ)
        def faixa(n, k):
            idx = (np.arange(n) + k) % len(seq); return seq[idx]
        inner = s.lab.copy()
        fr = H('#8F6C47')
        # anel 1 (sombra): metade conteudo, metade madeira, -6%
        for (ys, xs) in [((1,), slice(1, w-1)), ((h-2,), slice(1, w-1)), (slice(1, h-1), (1,)), (slice(1, h-1), (w-2,))]:
            v = inner[ys, xs] * .5 + fr * .5; v[..., 0] -= 0.06; s.lab[ys, xs] = v
        # anel 2: -4%
        for (ys, xs) in [((2,), slice(2, w-2)), ((h-3,), slice(2, w-2)), (slice(2, h-2), (2,)), (slice(2, h-2), (w-3,))]:
            s.lab[ys, xs] = s.lab[ys, xs] - np.array([0.035, 0, 0])
        s.lab[0, :] = faixa(w, 0); s.lab[h-1, :] = faixa(w, 40)[::-1]
        s.lab[:, 0] = faixa(h, 17); s.lab[:, w-1] = faixa(h, 29)[::-1]

    def img(s):
        out = np.concatenate([rgb(s.lab), np.full((s.h, s.w, 1), 255.)], -1)
        return out


def grade15(mapa, pal, fundo='', seed=3, grao_fundo=.012, grao_motivo=.004):
    """Quadro 1x1 (32x32): mapa de 15 linhas x 15 letras, cada letra = celula de 2x2 px dentro da moldura.
    pal = {letra: hex da GM}. Letras em `fundo` levam o grao normal; o motivo so um grao bem leve."""
    g = [r.replace(' ', '') for r in mapa]
    assert len(g) == 15 and all(len(r) == 15 for r in g), [len(r) for r in g]
    t = Tela(32, 32, seed); bg = np.zeros((32, 32), bool)
    for y, row in enumerate(g):
        for x, ch in enumerate(row):
            t.lab[1+2*y:3+2*y, 1+2*x:3+2*x] = H(pal[ch])
            if ch in fundo: bg[1+2*y:3+2*y, 1+2*x:3+2*x] = True
    t.grao(grao_fundo, bg.astype(float)); t.grao(grao_motivo, (~bg).astype(float))
    t.moldura(); return t.img()


def grade(mapa, pal, fundo='', seed=3, grao_fundo=.012, grao_motivo=.004):
    """Qualquer tamanho (1x1, 2x1, 1x2...): mapa de L linhas x C letras, celula de 2x2 px, moldura de 1 px.
    1x1 = 15x15 celulas, 2x1 = 31x15, 1x2 = 15x31."""
    g = [r.replace(' ', '') for r in mapa]; h = len(g); w = len(g[0])
    assert all(len(r) == w for r in g), [len(r) for r in g]
    t = Tela(2*w+2, 2*h+2, seed); bg = np.zeros((2*h+2, 2*w+2), bool)
    for y, row in enumerate(g):
        for x, ch in enumerate(row):
            t.lab[1+2*y:3+2*y, 1+2*x:3+2*x] = H(pal[ch])
            if ch in fundo: bg[1+2*y:3+2*y, 1+2*x:3+2*x] = True
    t.grao(grao_fundo, bg.astype(float)); t.grao(grao_motivo, (~bg).astype(float))
    t.moldura(); return t.img()
