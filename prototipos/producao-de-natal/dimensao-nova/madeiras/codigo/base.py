"""Ferramentas curtas para as madeiras da dimensao nova (usa tools/gm_tools.py do repo)."""
import sys, os, glob
R = os.environ.get('GM_REPO', '/home/user/good-mornig-craft-new-day')
sys.path.insert(0, R + '/tools')
from gm_tools import *
AQUI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = AQUI + '/texturas'

def gm(n):
    """Textura da GM, do pacote ou de proximas/."""
    for b in [TEX] + sorted(glob.glob(R + '/proximas/*/assets/minecraft/textures')):
        p = f'{b}/{n}.png'
        if os.path.exists(p): return abrir(p)
    raise FileNotFoundError(n)

def grao(seed, amp=.01, vert=True, n=16):
    """Grao em tracos de 2 px, ladrilhavel."""
    r = np.random.default_rng(seed); g = r.normal(0, 1, (n, n))
    g = g + np.roll(g, 1, 0 if vert else 1)
    return g / g.std() * amp

def pinta(L, rmp, mask=None):
    """Mapa de claridade -> cor da rampa (RGBA)."""
    rl = oklab(np.asarray(rmp, float)); rl = rl[np.argsort(rl[:, 0])]
    Lc = np.clip(L, rl[0, 0], rl[-1, 0])
    lab = np.stack([Lc, np.interp(Lc, rl[:, 0], rl[:, 1]), np.interp(Lc, rl[:, 0], rl[:, 2])], -1)
    out = np.zeros(L.shape + (4,)); out[..., :3] = rgb(lab)
    out[..., 3] = 255 if mask is None else np.where(mask, 255, 0)
    out[out[..., 3] == 0] = 0
    return out

def sobre(a, b):
    o = a.copy(); m = opaco(b); o[m] = b[m]; return o

def grade(txt):
    return np.array([list(l) for l in txt.strip('\n').split('\n')])

def metal(nome):
    """So as pecas de ferro (dobradica e macaneta) de uma porta da GM."""
    a = gm(nome); L, C, _ = lch(a); o = a.copy(); o[~((C < .02) & (L > .5) & opaco(a))] = 0; return o
