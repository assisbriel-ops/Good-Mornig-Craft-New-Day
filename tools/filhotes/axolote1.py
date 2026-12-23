import sys; sys.path.insert(0,'/mnt/project-files/filhotes/floresta'); sys.dont_write_bytecode=True
from pintor import *
OUT='/mnt/project-files/filhotes/agua/axolote/'; A='assets/minecraft/textures/entity/axolotl/axolotl_'; Pi=np.pi/2
AXOLOTE=arvore([('corpo',None,(0,19.5,5),(0,0,0),[((0,11),(-4,-2,-9),(8,4,10))]),('nadadeira','corpo',(0,0,0),(0,0,0),[((2,17),(0,-3,-8),(0,5,9))]),
 ('cabeca','corpo',(0,0,-9),(0,0,0),[((0,1),(-4,-3,-5),(8,5,5))]),('g1','cabeca',(0,-3,-1),(0,0,0),[((3,37),(-4,-3,0),(8,3,0))]),('g2','cabeca',(-4,0,-1),(0,0,0),[((0,40),(-3,-5,0),(3,7,0))]),('g3','cabeca',(4,0,-1),(0,0,0),[((11,40),(0,-5,0),(3,7,0))]),
 ('rabo','corpo',(0,0,1),(0,0,0),[((2,19),(0,-3,0),(0,5,12))])]+[('p','corpo',(x,1,z),(-Pi/2*1.1,0,s*Pi*.6),[((2,13),(-1 if x>0 else -2,0,0),(3,5,0))]) for x,s in((-3.5,1),(3.5,-1)) for z in(-1,-8)])
FILHO=arvore([('raiz',None,(0,24,0),(0,0,0),[]),('corpo','raiz',(0,-1.25,1.75),(0,0,0),[((0,0),(-2,-.75,-2.75),(4,2,6))]),('nadadeira','corpo',(0,0,0),(0,0,0),[((0,12),(0,-1.75,-2.75),(0,3,5))]),
 ('pata1','corpo',(-2,.25,-1.25),(0,0,0),[((20,16),(-3,0,-.5),(3,0,1))]),('p0','corpo',(-2,.25,1.75),(0,Pi,Pi),[]),('pata3','p0',(0,0,0),(-Pi,0,Pi),[((20,14),(0,0,-.5),(3,0,1))]),
 ('pata2','corpo',(2,.25,-1.25),(0,0,0),[((20,13),(0,0,-.5),(3,0,1))]),('pata3','corpo',(2,.25,1.75),(0,0,0),[((20,14),(0,0,-.5),(3,0,1))]),
 ('rabo','corpo',(0,-.25,3.25),(0,0,0),[((10,9),(0,-1.5,-1),(0,3,8))]),('cabeca','corpo',(0,.25,-2.75),(0,0,0),[((0,8),(-3,-2,-4),(6,3,4))]),
 ('ge','cabeca',(3,-.5,-2),(0,0,0),[((20,8),(0,-3.5,0),(3,5,0))]),('gd','cabeca',(-3,-.5,-2),(0,0,0),[((20,3),(-3,-3.5,0),(3,5,0))]),('gt','cabeca',(0,-2,-2),(0,0,0),[((20,0),(-3,-3,0),(6,3,0))])])
def fam(r):                                             # so cores do axolote adulto da mesma cor
    v=abrir(A+r+'.png'); u=lambda x0,x1,y0,y1:v[y0:y1,x0:x1][opaco(v[y0:y1,x0:x1])][:,:3]; lab=lambda p:oklab(p)[:,0]; m=lambda p:float(np.median(lab(p)))
    c=np.r_[u(10,18,11,21),u(5,13,1,6),u(0,36,21,25),u(0,5,6,11)]; b=u(18,26,11,21); f=u(2,14,26,36); g=u(0,14,37,47)
    return dict(B=(c,m(u(10,18,11,21))),U=(b,m(b)),F=(f,m(f)),G=(g,m(g)+.01),g=(g,m(g)-.045),E=(H_(v),.25))
H_=lambda v:np.array([v[8,6,:3],v[8,11,:3]])
ES=lambda m:[s[::-1] for s in m]
S=(-.005,-.03,-.05); pl=lambda k,w,h:[k*w]*h
def axo(topo,lado_g,rabo,nad):
    p=dict(cima=['BFF'],baixo=['...']); pe=dict(cima=['FFB'],baixo=['...'])
    return dict(corpo=dict(cima=pl('B',4,6),baixo=pl('U',4,6),frente=pl('B',4,2),tras=(pl('B',4,2),S),dir=(pl('B',6,2),S)),
      cabeca=dict(cima=pl('B',6,4),baixo=pl('U',6,4),frente=(['BBBBBB','EBBBBE','BBBBBB'],S),dir=(pl('B',4,3),S),tras=(pl('B',6,3),S)),
      nadadeira=dict(dir=nad,esq=nad),rabo=dict(dir=rabo,esq=rabo),pata1=pe,pata2=p,pata3=p,
      gt=dict(frente=topo,tras=topo),ge=dict(frente=lado_g,tras=ES(lado_g)),gd=dict(frente=ES(lado_g),tras=lado_g))
igual=axo(['G....G','GG..GG','.G..G.'],['..G','GG.','...','..G','GG.'],['FFFFFF..','FFFFFFF.','FFFFFFFF'],['.FFFF','FFFFF','FFFFF'])
cheio=axo(['G.GG.G','GG..GG','.gGGg.'],['.GG','gG.','gGG','gG.','.GG'],['FFFFFF..','FFFFFFFF','FFFFFFF.'],['.FFFF','FFFFF','FFFFF'])
def faz(r,k):
    f=fam(r); t=pintar(FILHO,igual if k=='a' else cheio,f)
    if k=='b':                                          # bochecha e ponta do rabo na cor das guelras
        t=mescla(t,FILHO,dict(cabeca=dict(frente=['000000','000000','500005'],dir=['0000','0000','4000']),rabo=dict(dir=['00001300','00002467','00001350'],esq=['00001300','00002467','00001350'])),f['G'][0])
    return t
def lote(ops,linhas,nome):
    im={}
    for n,(r,k,tx) in ops.items(): salvar(faz(r,k),f'{OUT}{r}-{n}.png'); im[n]=(Image.open(f'{OUT}{r}-{n}.png'),tx)
    prancha(im,linhas,OUT+nome,lambda r:Image.open(A+r+'.png'),AXOLOTE,FILHO,ea=11,ef=23,fundo=((92,140,150),(80,124,138)))
if __name__=='__main__': lote({34:('lucy','a','igual ao adulto'),35:('lucy','b','guelras cheias, bochecha rosada'),36:('blue','a','igual ao adulto'),37:('blue','b','guelras cheias, bochecha azul')},[('lucy',34,35),('blue',36,37)],'axolote-rodada9.png')
