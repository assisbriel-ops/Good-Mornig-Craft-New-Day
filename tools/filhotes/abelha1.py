import sys; sys.path[:0]=['/mnt/project-files/filhotes/floresta','/mnt/project-files/filhotes/floresta/coelho']; sys.dont_write_bytecode=True
from pintor import *
OUT='/mnt/project-files/filhotes/floresta/abelha/'; A='assets/minecraft/textures/entity/bee/'
ABELHA=arvore([('b',None,(0,19,0),(0,0,0),[]),('corpo','b',(0,0,0),(0,0,0),[((0,0),(-3.5,-4,-5),(7,7,10))]),('ferrao','b',(0,0,0),(0,0,0),[((26,7),(0,-1,5),(0,1,2))]),
 ('ant1','b',(0,-2,-5),(0,0,0),[((2,0),(1.5,-2,-3),(1,2,3))]),('ant2','b',(0,-2,-5),(0,0,0),[((2,3),(-2.5,-2,-3),(1,2,3))]),
 ('asa1','b',(-1.5,-4,-3),(0,-.2618,0),[((0,18),(-9,0,0),(9,0,6))]),('asa2','b',(1.5,-4,-3),(0,.2618,0),[((0,18),(0,0,0),(9,0,6))])]+
 [('p%d'%i,'b',(1.5,3,z),(0,0,0),[((26,v),(-5,0,0),(7,2,0))]) for i,(z,v) in enumerate(((-2,1),(0,3),(2,5)))])
ABELHINHA=arvore([('b',None,(0,19.6667,-1.8567),(0,0,0),[]),('ant','b',(0,0,0),(0,0,0),[((6,12),(1,-1.6667,-2.1633),(1,2,2))]),('ant2','b',(0,0,0),(0,0,0),[((0,12),(-2,-1.6667,-2.1933),(1,2,2))]),
 ('corpo','b',(0,1.3333,2.3567),(0,0,0),[((0,0),(-2,-2,-2.5),(4,4,5))]),('ferrao','corpo',(0,.5,2.5),(0,0,0),[((13,2),(0,-.5,0),(0,1,1))]),
 ('asaD','b',(-1,-.6667,.8567),(.2182,.3491,0),[((3,9),(-3,0,0),(3,0,3))]),('asaE','b',(1,-.6667,.8567),(.2182,-.3491,0),[((-3,9),(0,0,0),(3,0,3))]),
 ]+[('p%d'%i,'b',(0,3.3333,1.8567+i),(0,0,0),[((13,i),(-1.5,0,0),(3,1,0))]) for i in range(3)])
for m in(ABELHA,ABELHINHA):
    for c in m:
        if c['n'][:3]=='ant': c['aberto']=True
        if c['n'] in('asa2','asaE'): c['esp']=1
def fam():                                              # so cores da abelha adulta (creme = polen dela)
    v=abrir(A+'bee.png'); n=abrir(A+'bee_nectar.png'); u=lambda t,a,b,c,d:t[a:b,c:d][opaco(t[a:b,c:d])][:,:3]; lab=lambda p:oklab(p)[:,0]
    c=u(v,0,17,0,34); C=np.hypot(*oklab(c)[:,1:].T); L=lab(c); y=c[C>.1]; w=u(v,18,30,0,24); p=u(n,0,17,0,34); lp=oklab(p); p=p[(lp[:,0]>.86)&(np.hypot(*lp[:,1:].T)>.04)]
    return dict(Y=(y,.79),O=(y,.655),M=(y,.70),K=(c[(C<.03)&(L<.46)],.36),E=(np.array([[48,48,48],[52,52,52.]]),.3),C=(p,.90),W=(w[lab(w)>.93],.96),w=(w[(lab(w)>.75)&(lab(w)<.9)],.83))
SA=(.0,-.035,-.075,-.115)
def abelha(cima,lado,frente,tras,baixo,ferrao):
    asa=dict(cima=['wWw','WWW','.wW'],baixo=['...']*3); an=dict(dir=['K.','.K'],tras=['.','K'],frente=['..'[:1]]*2,cima=['.']*2,baixo=['.']*2)
    p=dict(frente=['K.K'],tras=['K.K'])
    return dict(corpo=dict(cima=(cima,(0,)),dir=(lado,SA),frente=(frente,SA),tras=(tras,(0,-.02,-.045,-.07)),baixo=(baixo,(-.03,))),ferrao=dict(dir=[ferrao]),asaD=asa,asaE=asa,ant=an,ant2=an,p0=p,p1=p,p2=p)
igual=abelha(['KKKK','YYYY','KKKK','YYYY','YYYY'],['YYKYK']*4,['YYYY','YYYY','EYYE','YYYY'],['KKKK']*4,['KKKK','OOOO','KKKK','OOOO','OOOO'],'K')
fofa=abelha(['YYYY','KKKK','YYYY','YYYY','CCCC'],['CYYKY','CYYKY','CYYKY','YYYKY'],['CCCC','CYYC','EYYE','YYYY'],['YYYY']*4,['OOOO','KKKK']+['OOOO']*3,'K')
