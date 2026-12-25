"""Maquete isometrica com as texturas da GM: blocos, bichos (modelos do Bedrock), itens na mao, agua e sombra no chao.
Mundo em blocos: x para a direita/frente, y para cima, z para a esquerda/frente. Precisa do bedrock-samples em /tmp (modelos)."""
import sys, os
import numpy as np
from PIL import Image
sys.path.insert(0, '/mnt/project-files/interface-bedrock/mobs/gerador')
from render3d import Modelos, giro
from uv import faces
REPO = os.environ.get('GM_REPO', '/home/user/good-mornig-craft-new-day')
T = REPO + '/bedrock/pacote/textures/'
SKIN = REPO + '/assets/minecraft/textures/entity/player/'
M = None
def modelos():
    global M
    if M is None: M = Modelos('/tmp/bedrock-samples/resource_pack')
    return M
_c = {}
def tex(n, tinta=None):
    k = (n, tinta)
    if k not in _c:
        a = np.array(Image.open(n if n[0] == '/' else T + n + '.png').convert('RGBA'))
        if n.startswith('blocks/'): a = a[:a.shape[1]]
        if tinta: a = a.copy(); a[..., :3] = (a[..., :3] * (np.array(tinta) / 255.)).clip(0, 255)
        _c[k] = a
    return _c[k]
FACES = dict(cima=((0, 1, 0), (1, 1, 0), (0, 1, 1)), s=((0, 1, 1), (1, 1, 1), (0, 0, 1)), e=((1, 1, 1), (1, 1, 0), (1, 0, 1)),
             n=((1, 1, 0), (0, 1, 0), (1, 0, 0)), o=((0, 1, 0), (0, 1, 1), (0, 0, 0)), baixo=((0, 0, 1), (1, 0, 1), (0, 0, 0)))
class Cena:
    def __init__(s): s.q = []; s.ocup = {}
    def quad(s, P, t, r=None, alfa=1.0, luz=None, dupla=False):
        s.q.append((np.array(P, float), t, r or (0, 0, t.shape[1], t.shape[0]), alfa, luz))
    def caixa(s, a, b, ts, uv='mundo', alfa=1.0, so=None, luz=None):
        """caixa de a ate b (em blocos); ts = textura ou dict cima/lado/s/e. uv acompanha a posicao dentro do bloco"""
        a, b = np.array(a, float), np.array(b, float); d = b - a
        for f, pts in FACES.items():
            if so and f not in so: continue
            t = ts if not isinstance(ts, dict) else ts.get(f, ts.get('lado' if f in 'seno' else 'cima'))
            if t is None: continue
            P = [a + np.array(p) * d for p in pts]; k = t.shape[1]
            w = d[0] if f in ('cima', 's', 'n', 'baixo') else d[2]; h = d[1] if f in 'seno' else d[2]
            if uv == 'cheio': r = (0, 0, k, t.shape[0])
            else:
                fr = lambda v: v - np.floor(v)
                u0 = fr({'cima': a[0], 'baixo': a[0], 's': a[0], 'n': 1 - b[0], 'e': 1 - b[2], 'o': a[2]}[f]); v0 = fr(1 - b[1]) if f in 'seno' else fr(a[2])
                r = (u0 * k, v0 * k, w * k, h * k)
            s.quad(P, t, r, alfa, luz)
    def bloco(s, x, y, z, ts): s.ocup[(x, y, z)] = ts
    def fechar(s):
        """so as faces expostas dos blocos cheios"""
        V = dict(cima=(0, 1, 0), s=(0, 0, 1), e=(1, 0, 0), n=(0, 0, -1), o=(-1, 0, 0), baixo=(0, -1, 0))
        for (x, y, z), ts in s.ocup.items():
            s.caixa((x, y, z), (x + 1, y + 1, z + 1), ts, so=[f for f, v in V.items() if (x + v[0], y + v[1], z + v[2]) not in s.ocup])
        s.ocup = {}
    def planta(s, x, y, z, t, esc=1.0, luz=1.0):
        c, r = .5, .5 * esc
        for (ax, az), (bx, bz) in (((c - r * .9, c - r * .9), (c + r * .9, c + r * .9)), ((c - r * .9, c + r * .9), (c + r * .9, c - r * .9))):
            s.quad([(x + ax, y + esc, z + az), (x + bx, y + esc, z + bz), (x + ax, y, z + az)], t, luz=luz)
    def bicho(s, geo, t, pos, yaw=0, pose={}, some=(), esc=1.0, luz=None):
        """yaw 0 = olha para -z; 180 = para +z (esquerda da tela); 90 = +x (direita). devolve o encaixe de um osso"""
        B, (tw, th) = modelos().ossos(geo); k0 = t.shape[1] / tw; ry = np.radians(yaw)
        R = np.array([[np.cos(ry), 0, -np.sin(ry)], [0, 1, 0], [np.sin(ry), 0, np.cos(ry)]]); pos = np.array(pos, float)
        def trans(P, n, k=0):
            b = B.get(n)
            if b is None or k > 12: return P
            if k and n not in pose and (b.get('bind_pose_rotation') or max(map(abs, b.get('rotation') or [0])) > 80): return trans(P, b.get('parent'), k + 1)
            r = pose[n] if n in pose else b.get('rotation') or b.get('bind_pose_rotation')
            if r and any(r): pv = np.array(b.get('pivot', [0, 0, 0]), float); P = (P - pv) @ giro(r).T + pv
            return trans(P, b.get('parent'), k + 1)
        mundo = lambda P, n: trans(np.array(P, float), n) @ R.T * esc / 16 + pos
        for n, b in B.items():
            if n in some or b.get('neverRender'): continue
            for c in b.get('cubes', []):
                i = c.get('inflate', b.get('inflate', 0)) or 0; o = np.array(c['origin'], float) - i; z = np.array(c['size'], float); q = o + z + 2 * i
                u = c.get('uv', [0, 0]); mir = c.get('mirror', b.get('mirror', False)); x0, y0, z0 = o; x1, y1, z1 = q
                cant = dict(frente=((x0, y1, z0), (x1, y1, z0), (x0, y0, z0)), tras=((x1, y1, z1), (x0, y1, z1), (x1, y0, z1)), dir=((x0, y1, z1), (x0, y1, z0), (x0, y0, z1)),
                            esq=((x1, y1, z0), (x1, y1, z1), (x1, y0, z0)), cima=((x0, y1, z1), (x1, y1, z1), (x0, y1, z0)), baixo=((x0, y0, z1), (x1, y0, z1), (x0, y0, z0)))
                if isinstance(u, dict):
                    nm = dict(north='frente', south='tras', east='dir', west='esq', up='cima', down='baixo')
                    fs = {nm[k]: (*v['uv'], *(v.get('uv_size') or (z[0] if k in ('north', 'south', 'up', 'down') else z[2], z[1] if k not in ('up', 'down') else z[2]))) for k, v in u.items()}
                else: fs = faces(*u, *np.maximum(np.floor(z), 0))
                for k, r in fs.items():
                    kk = dict(dir='esq', esq='dir').get(k, k) if mir else k; P = np.array(cant[kk])
                    if mir: d = P[1] - P[0]; P = np.array([P[1], P[0], P[2] + d])
                    s.quad(mundo(P, n), t, tuple(v * k0 for v in r), luz=luz)
        return mundo
    def item(s, t, f):
        """desenho com 1 px de espessura; f leva (x,y,z) em pixels do desenho (y para cima) ao mundo"""
        h, w = t.shape[:2]; op = t[..., 3] > 127
        g = lambda P: f(np.array(P, float))
        s.quad(g([(0, h, .5), (w, h, .5), (0, 0, .5)]), t); s.quad(g([(0, h, -.5), (w, h, -.5), (0, 0, -.5)]), t)
        for y in range(h):
            for x in range(w):
                if not op[y, x]: continue
                Y = h - y; r = (x + .01, y + .01, .98, .98)
                if y == 0 or not op[y - 1, x]: s.quad(g([(x, Y, -.5), (x + 1, Y, -.5), (x, Y, .5)]), t, r)
                if y == h - 1 or not op[y + 1, x]: s.quad(g([(x, Y - 1, -.5), (x + 1, Y - 1, -.5), (x, Y - 1, .5)]), t, r)
                if x == 0 or not op[y, x - 1]: s.quad(g([(x, Y, -.5), (x, Y, .5), (x, Y - 1, -.5)]), t, r)
                if x == w - 1 or not op[y, x + 1]: s.quad(g([(x + 1, Y, -.5), (x + 1, Y, .5), (x + 1, Y - 1, -.5)]), t, r)
SOL = np.array([-.42, .80, .50]); SOL /= np.linalg.norm(SOL)
def _raster(q, V, esc, off, W, H, cor=True):
    Z = np.full((H, W), 1e9, np.float32); C = np.zeros((H, W, 3), np.float32) if cor else None; N = np.zeros((H, W), np.float32) if cor else None; F = np.zeros((H, W, 3), np.float32) if cor else None
    veu = []
    for i, (P, t, r, alfa, luz) in enumerate(q):
        if alfa < 1 and not cor: continue
        p = P @ V.T; p[:, :2] = p[:, :2] * esc + off; a, U, w = p[0], p[1] - p[0], p[2] - p[0]; det = U[0] * w[1] - U[1] * w[0]
        if abs(det) < 1e-3: continue
        c4 = np.array([a, a + U, a + w, a + U + w]); xa, ya = np.maximum(np.floor(c4[:, :2].min(0)), 0).astype(int); xb, yb = np.minimum(np.ceil(c4[:, :2].max(0)) + 1, (W, H)).astype(int)
        if xa >= xb or ya >= yb: continue
        gx = np.arange(xa, xb) + .5 - a[0]; gy = (np.arange(ya, yb) + .5 - a[1])[:, None]
        u = (gx * w[1] - gy * w[0]) / det; v = (gy * U[0] - gx * U[1]) / det; ok = (u >= 0) & (u < 1) & (v >= 0) & (v < 1)
        tx = np.floor(r[0] + u * r[2]).astype(int); ty = np.floor(r[1] + v * r[3]).astype(int)
        if t.shape[0] == t.shape[1] and t.shape[0] <= 32: tx %= t.shape[1]; ty %= t.shape[0]
        else: tx = tx.clip(0, t.shape[1] - 1); ty = ty.clip(0, t.shape[0] - 1)
        z = a[2] + u * U[2] + v * w[2]; s = (slice(ya, yb), slice(xa, xb)); ok &= t[ty, tx, 3] > 100
        if cor:
            n = np.cross(P[2] - P[0], P[1] - P[0]); n /= np.linalg.norm(n) + 1e-9; n = n if n @ V[2] < 0 else -n
            l = luz if luz else .74 + .38 * max(0, n @ SOL)
            if luz is None and abs(n[1]) < .5: l = min(l, .98 if n[2] > n[0] else .84)
        if alfa < 1: veu.append((s, ok, z, t[ty, tx, :3] * l, alfa)); continue
        ok &= z < Z[s] - 1e-4; Z[s][ok] = z[ok]
        if cor: C[s][ok] = t[ty, tx, :3][ok] * l; N[s][ok] = n @ SOL if luz is None else 1
    return Z, C, N, veu
def render(c, W, H, bloco, centro, chao=None, ss=2, forca=.74, yaw=45, pitch=30, tom=(1, 1, 1)):
    """bloco = largura em px de meio bloco*raiz2; centro = ponto do mundo no meio da imagem. devolve RGBA float (sombra no chao com alfa)"""
    c.fechar(); W2, H2 = W * ss, H * ss; y, p = np.radians(yaw), np.radians(pitch)
    cy, sy, cp, sp = np.cos(y), np.sin(y), np.cos(p), np.sin(p)
    V = np.array([[cy, 0, -sy], [sp * sy, -cp, sp * cy], [-cp * sy, -sp, -cp * cy]]); e = bloco * ss
    off = np.array([W2 / 2, H2 / 2]) - (V @ np.array(centro, float))[:2] * e
    Z, C, N, veu = _raster(c.q, V, e, off, W2, H2)
    # sombra: a mesma cena vista do sol
    a = np.cross((0, 1, 0), SOL); a /= np.linalg.norm(a); L = np.array([a, np.cross(a, SOL), -SOL]); n = 2048
    todos = np.concatenate([q[0] for q in c.q]) @ L.T; mn, mx = todos.min(0) - 1.5, todos.max(0) + 1.5; k = n / max(mx[:2] - mn[:2]); o2 = -mn[:2] * k
    S = _raster(c.q, L, k, o2, n, n, False)[0]
    X, Y = np.meshgrid(np.arange(W2) + .5, np.arange(H2) + .5); A = np.stack([(X - off[0]) / e, (Y - off[1]) / e], -1)
    def sombra(mundo, vies=.05):
        q = mundo @ L.T; sx, sy_ = q[..., 0] * k + o2[0], q[..., 1] * k + o2[1]; r = 0; esp = 2.2
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                ix = (sx + dx * esp).astype(int).clip(0, n - 1); iy = (sy_ + dy * esp).astype(int).clip(0, n - 1); r = r + (S[iy, ix] < q[..., 2] - vies)
        return r / 9.
    ok = Z < 1e8; out = np.zeros((H2, W2, 4), np.float32)
    P = np.concatenate([A, Z[..., None]], -1)[ok] @ V            # V e ortonormal
    sh = sombra(P); sh = np.where(N[ok] < .05, 0, sh)
    out[ok, :3] = C[ok] * (1 - sh[:, None] * (1 - forca * np.array(tom))); out[ok, 3] = 255
    if chao is not None:
        z = (chao - (A[..., 0] * V[0, 1] + A[..., 1] * V[1, 1])) / V[2, 1]; g = np.concatenate([A, z[..., None]], -1)[~ok] @ V
        out[~ok] = np.column_stack([np.tile((70, 44, 36), (g.shape[0], 1)), sombra(g) * 255 * .34])
    for s, m, z, cor, al in sorted(veu, key=lambda v: -v[2].mean()):
        m = m & (z < Z[s]); b = out[s]; aa = b[..., 3:4] / 255.; novo = b.copy()
        novo[..., 3:4] = (al + aa * (1 - al)) * 255; novo[..., :3] = (cor * al + b[..., :3] * aa * (1 - al)) / np.maximum(novo[..., 3:4] / 255., 1e-6); b[m] = novo[m]
    out[..., :3] *= out[..., 3:4] / 255.
    out = out.reshape(H, ss, W, ss, 4).mean((1, 3)); out[..., :3] /= np.maximum(out[..., 3:4] / 255., 1e-4)
    return Image.fromarray(out.clip(0, 255).round().astype(np.uint8), 'RGBA')
