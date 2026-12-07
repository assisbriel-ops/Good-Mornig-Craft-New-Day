"""Rodada 9: ciclista lima com faixa central larga (10 px, ~1/3 do topo) em cor que nao e branca."""
import math, numpy as np
from PIL import Image
from arreios import *
from gm_tools import _f
from cubo import prancha
import rodada6 as r6, rodada8 as r8

BK, LI = r8.BK, r8.LI
B0, B1 = 11, 20                       # faixa: colunas 11..20 do topo (10 px)
VENTS = (3, 8, 15, 22, 27)            # respiros redistribuidos, simetricos, 1 no centro da faixa

# rampas (escuro -> claro), todas de las GM
FAIXAS = {
    'grafite': [C(h) for h in ['#202020', '#2B2B2B', '#363636', '#414141']],    # la preta GM
    'laranja': [C(h) for h in ['#AC5E24', '#C76E2E', '#D67E3E', '#E69356']],    # la laranja GM
    'roxo':    [C(h) for h in ['#411C8C', '#5B3C9A', '#6B48B3', '#7A53CC']],    # la roxa GM (metade escura)
}

def ciclista_faixa(R):
    def topo(u, v, c, d):
        if B0 <= u <= B1: return mix(R[3], R[1], d ** 1.5)
        return c
    def lado(x0, x, y, c, f):
        if x0 in (32, 96):
            u = x - x0 if x0 == 32 else 31 - (x - x0)
            if B0 <= u <= B1: return mix(R[2], R[0], (y - 32) / max(1, f - 33))
        return c
    a = r8.casco(topo, lado)
    vent = BK[0] if R is FAIXAS['grafite'] else BK[1]
    for uc in VENTS:
        for v in range(3, 29):
            if uc in (3, 27) and (v < 8 or v > 23): continue
            put(a, 32 + uc, v, vent, 0.004); put(a, 32 + uc + 1, v, BK[2], 0.004)
            put(a, 32 + uc - 1, v, dl(a[v, 32 + uc - 1, :3], 0.04), 0.004)
            put(a, 32 + uc + 2, v, dl(a[v, 32 + uc + 2, :3], -0.06), 0.004)
        for y in range(32, 36):
            put(a, 32 + uc, y, vent, 0.004); put(a, 32 + uc + 1, y, BK[2], 0.004)
            put(a, 96 + (31 - uc - 1), y, vent, 0.004); put(a, 96 + (31 - uc), y, BK[2], 0.004)
    return r8.acessorios(a)

if __name__ == '__main__':
    atual = np.array(Image.open(f'{REPO}/proximas/1.21.6/assets/minecraft/textures/entity/equipment/happy_ghast_body/lime_harness.png')).astype(float)
    p = {f'lime_{i}': ciclista_faixa(FAIXAS[k]) for i, k in enumerate(FAIXAS, 1)}
    for n, a in p.items(): Image.fromarray(a.astype(np.uint8), 'RGBA').save(f'{OUT}/{n}.png')
    prancha(r6.BODY, [('atual', atual), ('1  grafite', p['lime_1']), ('2  laranja', p['lime_2']), ('3  roxo escuro', p['lime_3'])],
            _f(26), S=6).save(f'{OUT}/prancha9.png')
