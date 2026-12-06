"""Previa ortografica correta do ghast feliz com arreio (cubo de verdade, arestas paralelas)."""
import math, numpy as np
from PIL import Image, ImageDraw

def over(b, t):
    o = b.copy(); m = t[..., 3:4] / 255; o[..., :3] = b[..., :3] * (1 - m) + t[..., :3] * m
    o[..., 3] = np.maximum(b[..., 3], t[..., 3]); return o

# faces: (regiao x0,y0, origem 3D do texel (0,0), passo u, passo v, normal, luz)
FACES = {
    'frente': ((32, 32), (0, 32, 32), (1, 0, 0), (0, -1, 0), (0, 0, 1), 0.90),
    'dir':    ((64, 32), (32, 32, 32), (0, 0, -1), (0, -1, 0), (1, 0, 0), 0.78),
    'esq':    ((0, 32), (0, 32, 0), (0, 0, 1), (0, -1, 0), (-1, 0, 0), 0.78),
    'costas': ((96, 32), (32, 32, 0), (-1, 0, 0), (0, -1, 0), (0, 0, -1), 0.70),
    'topo':   ((32, 0), (0, 32, 0), (1, 0, 0), (0, 0, 1), (0, 1, 0), 1.00),
}

def render(body, harn, yaw=-35, pitch=28, S=7, pad=40, oculos=True):
    comp = over(body, harn)
    th, ph = math.radians(yaw), math.radians(pitch)
    def proj(p):
        X, Y, Z = p[0] - 16, p[1] - 16, p[2] - 16
        x1 = X * math.cos(th) + Z * math.sin(th); z1 = -X * math.sin(th) + Z * math.cos(th)
        return np.array([x1, -Y * math.cos(ph) + z1 * math.sin(ph)]) * S
    def vis(n):
        z1 = -n[0] * math.sin(th) + n[2] * math.cos(th)
        return z1 * math.cos(ph) + n[1] * math.sin(ph) > 1e-6
    R = int(36 * S); Wd = 2 * R + 2 * pad; im = np.zeros((Wd, Wd, 4)); c0 = np.array([Wd / 2, Wd / 2])
    yy, xx = np.mgrid[0:Wd, 0:Wd].astype(float)
    def quad(tex, O, U, V, w, h, luz):
        o = proj(O) + c0; u = proj(np.add(O, U)) + c0 - o; v = proj(np.add(O, V)) + c0 - o
        Mi = np.linalg.inv(np.array([[u[0], v[0]], [u[1], v[1]]]))
        dx, dy = xx - o[0], yy - o[1]
        a = Mi[0, 0] * dx + Mi[0, 1] * dy; b = Mi[1, 0] * dx + Mi[1, 1] * dy
        ok = (a >= 0) & (a < w) & (b >= 0) & (b < h)
        px = tex[np.clip(b.astype(int), 0, h - 1), np.clip(a.astype(int), 0, w - 1)]
        m = ok & (px[..., 3] > 127); im[m, :3] = px[m, :3] * luz; im[m, 3] = 255
    for nome, ((x0, y0), O, U, V, n, luz) in FACES.items():
        if vis(n): quad(comp[y0:y0 + 32, x0:x0 + 32], O, U, V, 32, 32, luz)
    # oculos: plano 44x12 na frente do rosto (x -6..38, linhas 8..20 do rosto), 1 px para fora
    if oculos and vis((0, 0, 1)):
        quad(harn[72:84, 4:48], (-6, 32 - 8, 33.5), (1, 0, 0), (0, -1, 0), 44, 12, 0.95)
    return Image.fromarray(np.clip(im, 0, 255).astype(np.uint8), 'RGBA')

def prancha(body, pecas, fonte, S=6):
    views = [(-35, True), (-35, False), (180 - 35, True)]
    tiles = [(n, [render(body, a, y, 28, S, oculos=o) for y, o in views]) for n, a in pecas]
    w = tiles[0][1][0].width; h = tiles[0][1][0].height
    board = Image.new('RGB', (w * 3 + 20, (h + 44) * len(tiles)), (150, 190, 230)); d = ImageDraw.Draw(board)
    for i, (n, rs) in enumerate(tiles):
        y = i * (h + 44)
        d.text((14, y + 6), n, fill=(30, 30, 40), font=fonte)
        for j, r in enumerate(rs): board.paste(r, (10 + j * w, y + 34), r)
    return board
