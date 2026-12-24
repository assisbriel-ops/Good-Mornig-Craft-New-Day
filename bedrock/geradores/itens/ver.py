import sys;sys.path.insert(0,'/tmp/w/itens');sys.path.insert(0,'/tmp/w')
from arte import *;from sheet import sheet
I=lambda a:Image.fromarray(np.clip(a,0,255).astype(np.uint8),'RGBA')
L=[(k,I(v)) for k,v in inventor().items()]+[('cavalo',I(cavalo_cobre())),('nug',I(repinta(gm('item/iron_nugget'),COBRE[2:])))]
for md in('pale_oak','poplar'):L+=[(n+md[:3],I(de_madeira(n,md))) for n in('boat','chest_boat','sign','hanging_sign')]
D=decoracoes();L+=[(k,I(v)) for k,v in D.items()]+[('m'+k,I(mapa_com(v))) for k,v in D.items()]+[('mvila',I(mapa_com(gm('map/decorations/plains_village')))),('papel',I(papel())),('tranc',I(mapa_trancado())),('alv',I(padrao(ALVEN))),('borda',I(padrao(BORDA)))]
L+=[(c,I(cama(c))) for c in CORES]+[('palha',I(cama_palha()))]+[('h'+c,I(arreio_pronto(c))) for c in CORES]
L+=[('l1',I(lousa(8,6,3))),('l2',I(lousa(13,7,3))),('l3',I(lousa(14,11,2))),('port',I(portfolio())),('alj',I(aljava())),('rubi',I(rubi())),('luz0',I(luz(0))),('luz12',I(luz(12))),('flores',I(flores_do_campo()))]
sheet(L,'/tmp/w/n.png',cols=12,c=112)
