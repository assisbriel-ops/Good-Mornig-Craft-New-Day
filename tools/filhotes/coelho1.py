import sys; sys.path.insert(0,'/mnt/project-files/filhotes/floresta'); sys.dont_write_bytecode=True
from coelho_molde import *
OUT='/mnt/project-files/filhotes/floresta/coelho/'; A='assets/minecraft/textures/entity/rabbit/'
velho=lambda r:abrir(A+r+'.png',False)
def adulto(r):                                          # a GM no molde da 26.1
    v=velho(r); t=recorta(v,COELHO_VELHO,COELHO,dict(corpo='corpo',rabo='rabo',cabeca='cabeca',orelhaE='oE',orelhaD='oD',maoD='maoD',maoE='maoE',peD='peD',peE='peE'),(64,64))
    t[21:26,:20]=0; h=v[[5,5,6,7,8],32:52].copy(); h[0]=h[0][np.r_[1:20,0]]; t[21:26,:20]=h      # olho uma vez so
    t[23,7]=t[22,7]*.5+t[23,6]*.5; t[24,7]=v[10,33]                                    # focinho
    for x0,x1 in((0,16),(13,37)):                       # coxa, que antes era peca separada
        for j in range(4):
            for i in range(5):
                if (j,i if x0==0 else 4-i) not in((0,4),(0,0)): t[12+j,x0+i]=v[20+j,x1+i]
    return t
def filhote(r):
    v=velho(r); t=recorta(v,COELHO_VELHO,COELHINHO,dict(corpo='corpo',rabo='rabo',cabeca='cabeca',orelhaE='oE',orelhaD='oD',maoD='maoD',maoE='maoE',peD='peD',peE='peE'),(32,32))
    return nariz(t,r)
def nariz(t,r): t[6,6]=velho(r)[10,33]; t[5,6]=t[4,6]*.5+t[5,5]*.5; return t   # testa sem pixel solto
def claro(r,q0,q1):                                     # cores do proprio adulto entre dois niveis de luz
    v=velho(r); p=v[opaco(v)][:,:3]; l=oklab(p); L=l[:,0]; return np.unique(p[(L>q0)&(L<q1)&(np.hypot(l[:,1],l[:,2])<.09)],axis=0)
def patinhas(r):                                        # barriga, focinho e patas na cor do rabinho
    v=velho(r); W=np.unique(v[8:10,52:62,:3].reshape(-1,3),axis=0)
    return nariz(mescla(filhote(r),COELHINHO,dict(
      cabeca=dict(frente=['00000','00000','05950','59995'],dir=['0000','0000','0000','4000'],baixo=['00000','05950','59995','99999']),
      corpo=dict(baixo=['4884']+['5995']*5,frente=['0440','5995','5995'],dir=['000000','000000','530000']),mao=[0,4,9],pe=[9]),W),r)
def pontas(r):                                          # orelhas, focinho e patas escuros, corpo claro
    t=mescla(filhote(r),COELHINHO,dict(corpo=[7],cabeca=dict(tras=['55555']*4)),claro(r,.735,.79))
    o=dict(frente=['99','70','50','30'],tras=['99','88','55','22'],dir=['9','7','5','2'],cima=['99'],baixo=['00'])
    oe=dict(o,frente=[s[::-1] for s in o['frente']])
    return nariz(mescla(t,COELHINHO,dict(orelhaD=o,orelhaE=oe,cabeca=dict(frente=['00000','00000','04740','03630']),mao=[0,5,9],pe=dict(cima=['99','77','44'],frente=['99'],dir=['974'],tras=['44'],baixo=['99','99','99'])),claro(r,.55,.62)),r)
OPS={5:('brown',filhote,'igual ao adulto'),6:('brown',patinhas,'barriguinha e patas brancas'),7:('gold',filhote,'igual ao adulto'),8:('gold',pontas,'orelhas e patas cor de canela')}
def roda(OPS,linhas,nome):
    im={}
    for r in {o[0] for o in OPS.values()}: salvar(adulto(r),f'{OUT}{r}-adulto.png')
    for n,(r,f,tx) in OPS.items(): salvar(f(r),f'{OUT}{r}-{n}.png'); im[n]=(Image.open(f'{OUT}{r}-{n}.png'),tx)
    prancha(im,linhas,OUT+nome,lambda r:Image.open(f'{OUT}{r}-adulto.png'),COELHO,COELHINHO,ea=14,ef=22.5,antigo=(lambda r:Image.open(A+r+'.png'),COELHO_VELHO))
if __name__=='__main__': roda(OPS,[('brown',5,6),('gold',7,8)],'coelho-rodada2.png')
