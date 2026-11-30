from kit import *
from PIL import Image
# rodada 18 (1x1, grade 15x15): astronauta em busto com flor laranja.
# Fontes: traje = block/calcite + block/light_gray_wool; visor = block/black_wool + reflexo blue_wool/light_blue_wool;
# flor = block/orange_tulip (miolo block/torchflower); espaco = block/blue_wool.
PAL = {
    'A': '#213A71',
    'W': '#F9F9F9',
    'V': '#E9E9E9',
    't': '#B3B3B3',
    's': '#9C9C9C',
    'k': '#2C2C2C',
    'j': '#383838',
    'b': '#3159AA',
    'h': '#78ABE9',
    'O': '#E99643',
    'P': '#D78431',
    'Q': '#C6711C',
    'C': '#CE8601',
    'g': '#7A8626',
    'G': '#8C992F',
}
BUSTO = [
    "AAAAAAAAAAAAAWA",
    "AWAAAVVVVVAAAAA",
    "AAAVWWWWWWVtAAA",
    "AAVWWkkkkkjVtAA",
    "AVWWkhbjjjjjVtA",
    "AVWkhbjjjjjjjtA",
    "AVWkbjjjjjjjjtA",
    "AVVkjjjjjjjjbtA",
    "AAVVkjjjjjOPtsA",
    "AAAVVkkkkOCQPAA",
    "AAAtVVVVVPQPsAA",
    "AAtVVssssGgtVtA",
    "AtVVVVVVVVgVVtA",
    "tVVVVVVVVVVVVst",
    "VVVVVVVVVVVVsst"]
if __name__ == '__main__':
    Image.fromarray(np.clip(np.rint(grade15(BUSTO, PAL, 'AB')), 0, 255).astype(np.uint8), 'RGBA').save('1x1_astronauta_flor_laranja.png')
