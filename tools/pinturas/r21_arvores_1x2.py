from kit import *
from PIL import Image
# rodada 21 (1x2, grade 15x31 de 2 px): pinheiro na neve (neve solta, irregular) e casa-cogumelo.
# Fontes: ceu = agua GM; neve e paredes = block/snow; abeto = block/spruce_leaves; tronco, porta e chamine = block/mud_bricks;
# chapeu = block/bricks (+ rejunte); luz = block/lantern; grama = block/moss_block; caminho = block/oak_planks; flor = block/cherry_leaves.
PAL = {
    'h': '#8BC6E8',\n    'i': '#7FB8E0',\n    'j': '#6CA0E0',\n    'W': '#F5F5F5',\n    'w': '#E2E2E2',\n    'v': '#E9E9E9',\n    'a': '#6E894F',\n    'b': '#657E48',\n    'c': '#576D3F',\n    'd': '#475A36',\n    'P': '#F2B0B0',\n    'l': '#714F3F',\n    'm': '#553729',\n    'n': '#95A23C',\n    'o': '#8A9638',\n    'p': '#7D8834',\n    'x': '#7F6035',\n    'r': '#B66950',\n    's': '#9F5E49',\n    'F': '#C1C1C1',\n    'L': '#FFDE9F',\n    'O': '#FFA837',\n}\nPINHEIRO = [
    "hhhhhhhhhhhhhhh",
    "hhhhhhhWhhhhhhh",
    "hhhhhhWwdhhWhhh",
    "hhWhhhabdhhhhhh",
    "hhhhhabbddhhhhh",
    "hhhhhabbcdhhhhh",
    "hhhhaWWbdddhWhh",
    "hhhhhhabdhhhhhh",
    "hhhhhabbcdhhhhh",
    "hhhhaabbcddhhhh",
    "hhhhaaaWwddhhhh",
    "hhhWWbabdddwhWh",
    "iiiiiabbcdiiiii",
    "iiiiaabbcddiiii",
    "iWiiaWWwdddiiii",
    "iiiaaaabddwdiii",
    "iiWaaabbcddddii",
    "iiiiaabbcddiiii",
    "iiiaWbabwcddiWi",
    "iiaWaabbdddddii",
    "iWaaaabbcdddwdi",
    "iiiaabbbcdddiii",
    "jjaaaWwbccdddjj",
    "jaaabbbbccddddj",
    "WWaabbblmccddwd",
    "jjjjjjjlmjjjjjj",
    "WWWWWWvlWvvWWWW",
    "vvvvvvvvwwvvvvv",
    "vvvvvvvvvvvvvvv",
    "wwwwwwwwwwwwwww",
    "wwwwwwwwwwwwwww"]
CASA_COGUMELO = [
    "hhhhhhhhhhhhhhh",
    "hhhhhhhhhhhhWhh",
    "hhhhhhhhhhhWhhh",
    "hhhhWhhhhhhWhhh",
    "hhhWWWhhhhWhhhh",
    "hhhhhhhhhhhhhhh",
    "hhhhhhhhhsmhhhh",
    "hhhhhhhhhsmhhhh",
    "hhhhhhhhhsmhhhh",
    "hhhhhrrrrsmhhhh",
    "iiiirrrrrWWiiii",
    "iiirrrrrrswsiii",
    "iirrWWrrsssssii",
    "irrrrwrsssssssi",
    "irrrrrsWsssWssi",
    "irrWrsssssssssi",
    "irrrssssssssssi",
    "iiiFFFFFFFFFiii",
    "iiiivvvvwwwiiii",
    "iiiivvvvwLOiiii",
    "jjjjvvvvwLOjjjj",
    "jjjjvvlmwwwjjjj",
    "jjjjvvlmwwwjjjj",
    "jjjjvvlLwwwjjjj",
    "jjPjvvlmwwwjLjj",
    "jjnjvvlmwwwjnjj",
    "nnnnnnnnnnnnnon",
    "nnnnnnxnnnnnnnn",
    "oooooooxooooooo",
    "ooooooxoooooooo",
    "pppppppxppppppp"]

if __name__ == '__main__':
    for nome, mapa, fundo in [('1x2_pinheiro_na_neve', PINHEIRO, 'hijWvw'), ('1x2_casa_cogumelo', CASA_COGUMELO, 'hijnop')]:
        Image.fromarray(np.clip(np.rint(grade(mapa, PAL, fundo)), 0, 255).astype(np.uint8), 'RGBA').save(nome + '.png')
