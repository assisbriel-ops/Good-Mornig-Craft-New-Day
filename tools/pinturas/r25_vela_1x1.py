from kit import *
# rodada 25 (1x1): vela enviada pelo Gabriel (prancha_livre_r1, opcao 1), ja em 32x32 com moldura GM.
# Ajustes propostos: halo de luz na parede (cor = pixel mais claro da propria parede, #9B7446) e cera escorrendo
# (cores do topo da propria vela, #F0EBE8 / #DFD7C7 = block/candle GM).
import sys


def carregar(p):
    return np.array(Image.open(p).convert('RGBA')).astype(float)


def halo(a, forca=.6, raio=8.0):
    b = a.copy(); yy, xx = np.mgrid[0:32, 0:32]
    parede = np.ones((32, 32), bool)
    parede[:, :2] = parede[:, 30:] = False; parede[:1] = False; parede[27:] = False
    parede[13:27, 11:21] = False; parede[1:13, 13:19] &= a[1:13, 13:19, 0] < 200
    d = np.hypot(xx - 15.5, yy - 7)
    w = forca * np.exp(-(d / raio) ** 2) * parede
    alvo = oklab(de_hex(['#9B7446'])[0]); lab = oklab(b[..., :3])
    lab = lab * (1 - w[..., None]) + alvo * w[..., None]
    b[..., :3] = rgb(lab); return b


def gotas(a):
    b = a.copy()
    for (x, ys, fim) in [(12, range(14, 18), 18), (18, range(14, 16), 16)]:
        for y in ys: b[y, x, :3] = de_hex(['#F0EBE8'])[0]
        b[fim, x, :3] = de_hex(['#DFD7C7'])[0]
    return b


if __name__ == '__main__':
    a = carregar(sys.argv[1]); out = sys.argv[2]
    for nome, img in [('atual', a), ('1_halo', halo(a)), ('2_gotas', gotas(a)), ('3_halo_gotas', gotas(halo(a)))]:
        Image.fromarray(img.astype(np.uint8)).save(f'{out}/vela_{nome}.png')
