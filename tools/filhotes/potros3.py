from potros2 import *
def peso9(k,p,f,i,j):                                   # tordilho: pernas e cara clareando
    X,Y,Z=p
    if k=='corpo': return .5 if f==5 else 0 if f==4 else (0,0,0,.08,.18,.32,.46)[j]
    if k=='perna' and f<4 and Y>2: return float(np.interp(Y,(2.5,8.5),(.85,.5)))
    if k=='cabeca' and f!=3: return .85 if f==0 else float(np.interp(Z,(-12.5,-5),(.8,.15)))
    return 0
def peso7(k,p,f,i,j):                                   # mesmo degrade do creme, mais fraco: no castanho o contraste e maior
    s=peso(k,p,f,i,j); return s*(.68 if k=='cabeca' else .42)
if __name__=='__main__':
    cr=adulto('chestnut')[0]['M']; cr=cr[lum(cr)>np.median(lum(cr))]; br=adulto('white')[0]['O']; br=br[lum(br)>.80]
    ops={6:('chestnut',pinta('chestnut',base())),7:('chestnut',degrade(pinta('chestnut',base(),suave=.1),cr,cor='chestnut',peso=peso7)),
         8:('gray',pinta('gray',base())),9:('gray',degrade(pinta('gray',base(),suave=.1),br,cor='gray',peso=peso9))}
    for n,(c,t) in ops.items(): salvar(t,f'{OUT}potro-{c}-{n}.png')
    g=lambda n:f'{OUT}potro-{ops[n][0]}-{n}.png'
    prancha([(H+'horse_chestnut.png','castanho, adulto atual',[(6,g(6),'igual à mãe'),(7,g(7),'barriga e focinho clareando')]),
             (H+'horse_gray.png','cinza, adulto atual',[(8,g(8),'igual à mãe'),(9,g(9),'clareando')])],'potros-rodada3.png')
