from kit import *
import os
from PIL import Image
# rodada 16 (1x1, grade 15x15 desenhada celula por celula): bolo de cenoura brasileiro (cobertura de chocolate).
PAL = {
 'e':'#97501B','d':'#AE5E23','a':'#C96D29','b':'#D87F3D','c':'#E59052',     # massa: block/orange_wool
 'k':'#403221','m':'#55432B','n':'#785E3B','o':'#806643',                  # cobertura: item/cocoa_beans
 'w':'#B78457',                                                            # brilho da cobertura: item/cookie
 's':'#BFB097','q':'#CCC1AC','p':'#E3DDD1',                                # prato: block/cake_side
 'z':'#5E482C','y':'#715431',                                              # mesa: block/oak_planks
 '4':'#8BC6E8','5':'#7FB8E0',                                              # parede: agua GM
}
CLOSE = ["444444444444444",
         "455555555555554",
         "5ooooooooooooo5",
         "ooowwoooooooooo",
         "ooooooooooooooo",
         "nnnnnnnnnnnnnnn",
         "mmamnbnnbnmammd",
         "mdamnbccbnmamdd",
         "ddambbccbnmaadd",
         "ddaabbccbnaaadd",
         "ddaabbccbbaaadd",
         "eeddaabbaadddee",
         "sssssssssssssss",
         "ppppppppppppppp",
         "qqqqqqqqqqqqqqq"]
DE_CIMA = ["yyyyyqqqqqyyyyy",
           "yyyqqpppppqqyyy",
           "yyqppnooonppqyy",
           "yqppoooooonppqy",
           "zqpooonnnnnmpqz",
           "qpoonnnnnnnmmpq",
           "qpoonnnknnnmmsq",
           "qponnnkqonmmmsq",
           "qponnnnonbbbbsq",
           "qponnnnndsspppq",
           "zqpnnnnmdspppqz",
           "yqppnnnmdspppqy",
           "yyqppnmmdsppqyy",
           "yyyqqpssssqqyyy",
           "yyyyyqqqqqyyyyy"]
if __name__ == '__main__':
    for nome, mapa, fundo in [('1x1_bolo_de_cenoura_close', CLOSE, '45'), ('1x1_bolo_de_cenoura_de_cima', DE_CIMA, 'yz')]:
        Image.fromarray(np.clip(np.rint(grade15(mapa, PAL, fundo)), 0, 255).astype(np.uint8), 'RGBA').save(nome + '.png')
