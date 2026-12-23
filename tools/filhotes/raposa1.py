import sys; sys.path.insert(0,'/mnt/project-files/filhotes/floresta'); sys.dont_write_bytecode=True
from pintor import *
OUT='/mnt/project-files/filhotes/floresta/raposa/'; A='assets/minecraft/textures/entity/fox/'
def fam(r):                                             # so cores do adulto
    v=abrir(A+r+'.png'); p=v[opaco(v)][:,:3]; l=oklab(p); L=l[:,0]; C=np.hypot(l[:,1],l[:,2]); reg=lambda y0,y1,x0,x1:v[y0:y1,x0:x1,:3].reshape(-1,3)
    f=dict(W=(p[(L>.83)&(C<.03)],.875),E=(np.array([[48,48,48],[51,51,51],[52,52,52.]]),.32))
    if r=='fox': f.update(O=(p[(C>.122)&(L>.60)],.665),L=(p[(C>.09)&(L>.50)&(L<.60)],.565),T=(reg(21,32,29,30),.70),K=(p[(L<.38)&(C>.03)],.33))
    else: f.update(O=(p[(L>.60)&(L<.72)&(C<.045)],.655),L=(p[(L>.50)&(L<.60)],.555),T=(np.r_[reg(18,22,9,13)[:12],reg(30,32,4,12)],.76),K=(p[L<.36],.325))
    return f
S=(.012,0,-.015,-.03,-.045)                             # luz do lado: clara em cima
pl=lambda k,w,h:[k*w]*h
def raposa(testa,frente,lado,nuca,queixo,foc,lombo,flanco,peito,anca,barriga,pata,rabo,ore):
    o=dict(frente=ore[0],tras=ore[1],dir=[ore[1][0][0],ore[1][1][0]],cima=[ore[0][0]],baixo=['OO'])
    p=dict(zip(('frente','tras'),(pata,pata)),dir=pata,cima=pl('O',2,2),baixo=[pata[1]]*2)
    return dict(cabeca=dict(cima=(testa,(.012,)),frente=(frente,S),dir=(lado,S),tras=(nuca,S),baixo=(queixo,(-.03,))),
     focinho=dict(cima=foc[0],frente=foc[1],dir=foc[2],tras=['WW']*2,baixo=(['WW']*2,(-.03,))),orelha1=o,orelha2=o,perna1=p,perna2=p,
     corpo=dict(cima=(lombo,(.012,)),dir=(flanco,S),frente=(peito,S),tras=(anca,S),baixo=(barriga,(-.02,))),
     rabo=dict(cima=(rabo[0],(.012,)),dir=(rabo[1],S),baixo=(rabo[2],(-.03,)),frente=pl('O',3,3),tras=(rabo[3],S)))
R=('OOO','WWW')
um=raposa(pl('O',6,5),['OOOOOO','OOOOOO','OEOOEO','WOOOOW','WWWWWW'],['OOOOO']*3+['WOOOO','WWWOO'],pl('O',6,5),['OOOOOO','WWWWWW','WWWWWW','WWWWWW','WWWWWW'],
 (pl('O',2,2),['EE','WW'],['OO','WW']),pl('O',5,6),pl('O',6,4),['OOOOO','OWWWO','WWWWW','WWWWW'],pl('O',5,4),['OTWTO']+['TWWWT']*5,['LL','KK'],
 (['WWW','WOW']+['OOO']*4,['OOOOWW','OOOOOW','OOOOWW'],['WWW','WWW','OWO']+['OOO']*3,pl('W',3,3)),(['KK','WW'],['KK','OO']))
dois=raposa(pl('O',6,5),['OOOOOO','OOOOOO','OEOOEO','WWOOWW','WWWWWW'],['OOOOL','OOOOL','OOOLL','WWOLL','WWWWL'],pl('L',6,5),['LLLLLL']+['WWWWWW']*4,
 (pl('O',2,2),['EE','WW'],['OO','WW']),pl('L',5,6),['LLLLLL']*2+['WLLLLL','WWLLLL'],['LWWWL','WWWWW','WWWWW','WWWWW'],pl('L',5,4),['LTWTL']+['TWWWT']*5,['LL','KK'],
 (['WWW','WWW','WLW']+['LLL']*3,['LLLLWW','LLLWWW','LLLLWW'],['WWW','WWW','WWW','LWL','LLL','LLL'],pl('W',3,3)),(['KK','WW'],['KK','OO']))
tres=raposa(pl('O',6,5),['OOOOOO','OOOOOO','OEOOEO','WOTTOW','WWWWWW'],['OOOOO']*3+['WOOOO','WWWOO'],pl('O',6,5),um['cabeca']['baixo'][0],
 (pl('T',2,2),['EE','WW'],['TT','WW']),pl('O',5,6),pl('O',6,4),['OOOOO','OWWWO','WWWWW','WWWWW'],pl('O',5,4),['OTWTO']+['TWWWT']*5,['OO','TT'],
 (['KKK','KKK']+['OOO']*4,['OOOOKK','OOOOKK','OOOKKK'],['KKK','KKK','KKK']+['OOO']*3,pl('K',3,3)),(['KK','WW'],['KK','TT']))
quatro=raposa(['OOLLOO','OOLLOO','OOOOOO','OOOOOO','OOOOOO'],['OOOOOO','OTOOTO','TETTET','WWTTWW','WWWWWW'],['OOOOO','TOOOO','TTOOO','WWTOO','WWWTO'],['OOLLOO']*3+['OOOOOO']*2,um['cabeca']['baixo'][0],
 (pl('T',2,2),['EE','WW'],['TT','WW']),['OLLLO','OLLLO','OLLLO','OOLLO','OOLLO','OOLLO'],['OOOOOO','OOOOOO','TOOOOO','WTTTTT'],['OTWTO','TWWWT','WWWWW','WWWWW'],['OLLLO','OLLLO','OOOOO','TTTTT'],['TTWTT']+['TWWWT']*5,['TT','TT'],
 (['KKK','KKK','LKL','LLL','LLL','LLL'],['LLLLKK','OOOOKK','TTTOKK'],['KKK','KKK','OKO','TTT','TTT','TTT'],pl('K',3,3)),(['KK','WW'],['KK','TT']))
OPS={1:('fox',um,'igual ao adulto'),2:('fox',dois,'pelo de neném, mais escuro'),3:('snow_fox',tres,'igual ao adulto'),4:('snow_fox',quatro,'risca no lombo, carinha creme')}
if __name__=='__main__':
    im={}
    for n,(r,a,tx) in OPS.items(): salvar(pintar(RAPOSINHA,a,fam(r)),f'{OUT}{r}-{n}.png'); im[n]=(Image.open(f'{OUT}{r}-{n}.png'),tx)
    prancha(im,[('fox',1,2),('snow_fox',3,4)],OUT+'raposa-rodada1.png',lambda r:Image.open(A+r+'.png'),RAPOSA,RAPOSINHA)
