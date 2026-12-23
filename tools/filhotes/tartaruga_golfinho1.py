import sys; sys.path.insert(0,'/mnt/project-files/filhotes/floresta'); sys.dont_write_bytecode=True
from pintor import *
OUT='/mnt/project-files/filhotes/agua/tartaruga_golfinho/'; E_='assets/minecraft/textures/entity/'; Pi=np.pi/2; Z=(0,0,0)
def T(n,pos,rot,uv,o,s,pai=None): return (n,pai,pos,rot,[(uv,o,s)])
TARTARUGA=arvore([T('cabeca',(0,19,-10),Z,(3,0),(-3,-1,-3),(6,5,6)),('corpo',None,(0,11,-10),(Pi,0,0),[((7,37),(-9.5,3,-10),(19,20,6)),((31,1),(-5.5,3,-13),(11,18,3))]),
 T('t1',(-3.5,22,11),Z,(1,23),(-2,0,0),(4,1,10)),T('t2',(3.5,22,11),Z,(1,12),(-2,0,0),(4,1,10)),T('f1',(-5,21,-4),Z,(27,30),(-13,0,-2),(13,1,5)),T('f2',(5,21,-4),Z,(27,24),(0,0,-2),(13,1,5))])
TARTARUGUINHA=arvore([T('corpo',(0,22.9,1),Z,(0,0),(-2,-1,-2),(4,2,4)),T('cabeca',(0,22.9,-1),Z,(0,6),(-1.5,-2,-3),(3,3,3)),
 T('t1',(-2,23.9,2.5),Z,(-1,0),(-2,0,-.5),(2,0,1)),T('t2',(2,23.9,2.5),Z,(-1,1),(0,0,-.5),(2,0,1)),T('f1',(-2,23.9,-.5),Z,(8,6),(-2,0,-.5),(2,0,1)),T('f2',(2,23.9,-.5),Z,(8,7),(0,0,-.5),(2,0,1))])
g=1.0471976
GOLFINHO=arvore([T('corpo',(0,22,-5),Z,(22,0),(-4,-7,0),(8,7,13)),T('dorso',Z,(g,0,0),(51,0),(-.5,0,8),(1,4,5),'corpo'),T('n1',(2,-2,4),(g,0,2*g),(48,20),(-.5,-4,0),(1,4,7),'corpo'),T('n2',(-2,-2,4),(g,0,-2*g),(48,20),(-.5,-4,0),(1,4,7),'corpo'),
 T('rabo',(0,-2.5,11),(-.1047,0,0),(0,19),(-2,-2.5,0),(4,5,11),'corpo'),T('leque',(0,0,9),Z,(19,20),(-5,-.5,0),(10,1,6),'rabo'),T('cabeca',(0,-4,-3),Z,(0,0),(-4,-3,-3),(8,7,6),'corpo'),T('bico',Z,Z,(0,13),(-1,2,-7),(2,2,4),'cabeca')])
GOLFINHO_F=arvore([T('corpo',(0,21.5,0),Z,(20,0),(-3,-2.5,-4),(6,5,8)),T('cabeca',(0,1,-4),Z,(0,0),(-3,-3.5,-4),(6,5,4),'corpo'),T('bico',(0,.5,-4),Z,(0,9),(-1,-1,-2),(2,2,2),'cabeca'),
 T('n1',(1.8,.85,-2.6),(.8727,0,1.7017),(34,18),(-.5,-1.5,-.5),(1,3,6),'corpo'),T('n2',(-1.8,.85,-2.6),(.8727,0,-1.7017),(48,18),(-.5,-1.5,-.5),(1,3,6),'corpo'),
 T('rabo',(0,1,4),Z,(0,13),(-2,-1.5,0),(4,3,7),'corpo'),T('leque',(0,0,6),Z,(22,13),(-4,-.5,-1),(8,1,4),'rabo'),T('dorso',(0,-1,-2.7),(.8727,0,0),(42,0),(-.5,-1,1),(1,3,4),'corpo')])
def cores(arq):
    v=abrir(E_+arq); u=lambda x0,x1,y0,y1:v[y0:y1,x0:x1][opaco(v[y0:y1,x0:x1])][:,:3]
    return v,u,lambda p,q=50:float(np.percentile(oklab(p)[:,0],q))
def tartaruga(k):                                       # so cores da tartaruga adulta da GM
    v,u,m=cores('turtle/big_sea_turtle.png'); c=u(38,57,42,62); h=u(9,15,0,6); s=u(3,27,7,11); s=s[oklab(s)[:,0]>.45]; b=u(31,59,1,22); p=u(33,45,24,29)
    f=dict(C=(c,m(c,55)),c=(c,m(c,8)),L=(c,m(c,97)),H=(np.r_[h,s],m(h)),h=(np.r_[h,s],m(s)),B=(b,m(b)),b=(b,m(b,15)),P=(p,m(p)),E=(np.array([v[7,6,:3],v[7,17,:3]]),.25))
    a=dict(cabeca=dict(cima=['HHH']*3,baixo=['BBB']*3,frente=['hhh','hhh','bBb'],dir=['hhh','hEh','bbb'],tras=['hhh','hhh','bbb']),
      corpo=dict(baixo=['BBBB']*4,frente=['CCCC','bbbb'],tras=['CCCC','bbbb'],dir=['CCCC','bbbb'],
        cima=['CLLC','cLLc','CLLC','cLLc'] if k=='a' else ['LLLL','LccL','LccL','LLLL']))
    if k=='b':                                          # aro claro em volta do casco
        for q in('frente','tras','dir'): a['corpo'][q]=['LLLL','BBBB']
    for q in('t1','t2','f1','f2'): a[q]=dict(cima=['PP'],baixo=['BB'])
    return pintar(TARTARUGUINHA,a,f,(16,16),ruido=.006)
def golfinho(k):                                        # so cores do golfinho adulto da GM
    v,u,m=cores('dolphin.png'); t=u(36,43,0,13); l=u(22,64,13,18); b=u(43,51,0,13); q=u(22,64,19,20)
    f=dict(T=(t,m(t)),R=(np.r_[l,t],m(l,70)),r=(l,m(l,35)),B=(b,m(b)),b=(np.r_[q,b],m(q)),E=(np.array([v[9,3,:3],v[9,16,:3]]),.25))
    pl=lambda c,w,h:[c*w]*h; S=(.012,0,-.012,-.02,0)
    lado=(['RRRRRRRR']*4+['bbbbbbbb'],S) if k=='a' else (['RRRRRRRR','RRRRRRRR','RRRRRRRR','bbbRRRRb','bbbbbbbb'],S)
    cab=(['RRRR','RRRR','RRRR','RRER','bbbb'],S) if k=='a' else (['RRRR','RRRR','RRRR','bbEb','bbbb'],S)
    fr=(pl('R',6,4)+['bbbbbb'],S) if k=='a' else (['RRRRRR','RRRRRR','RRRRRR','bbbbbb','bbbbbb'],S)
    al=lambda w,h,d:dict(cima=pl('R',w,d),baixo=pl('b',w,d) if w>1 else pl('R',w,d),frente=pl('R',w,h),tras=pl('R',w,h),dir=pl('R',d,h))
    a=dict(corpo=dict(cima=pl('T',6,8),baixo=pl('B',6,8),frente=pl('R',6,5),tras=(pl('R',6,4)+['bbbbbb'],S),dir=lado),
      cabeca=dict(cima=pl('T',6,4),baixo=pl('B',6,4),frente=fr,tras=pl('R',6,5),dir=cab),
      bico=dict(cima=pl('T',2,2),baixo=pl('B',2,2),frente=['RR','bb'],tras=['RR','bb'],dir=['RR','bb']),
      rabo=dict(cima=pl('T',4,7),baixo=pl('B',4,7),frente=pl('R',4,3),tras=['RRRR','RRRR','bbbb'],dir=['RRRRRRR','RRRRRRR','bbbbbbb'] if k=='a' else ['RRRRRRR','RRRRRRR','bbbbbRR']),
      leque=al(8,1,4),dorso=al(1,3,4),n1=al(1,3,6),n2=al(1,3,6))
    return pintar(GOLFINHO_F,a,f,(64,64),ruido=.006)
if __name__=='__main__':
    A={}
    for n,(fz,k,nm,tx) in {41:(tartaruga,'a','tartaruga','igual ao adulto'),42:(tartaruga,'b','tartaruga','aro claro no casco'),43:(golfinho,'a','golfinho','igual ao adulto'),44:(golfinho,'b','golfinho','barriguinha clara subindo')}.items():
        salvar(fz(k),f'{OUT}{nm}-{n}.png'); A[n]=(Image.open(f'{OUT}{nm}-{n}.png'),tx)
    ad=lambda r:Image.open(E_+r)
    prancha(A,[('turtle/big_sea_turtle.png',41,42)],OUT+'p1.png',ad,TARTARUGA,TARTARUGUINHA,ea=7.5,ef=38,fundo=((104,150,158),)*2)
    prancha(A,[('dolphin.png',43,44)],OUT+'p2.png',ad,GOLFINHO,GOLFINHO_F,ea=10,ef=18.5,fundo=((88,130,150),)*2)
    a,b=Image.open(OUT+'p1.png'),Image.open(OUT+'p2.png'); o=Image.new('RGB',(1500,1240)); o.paste(a,(0,0)); o.paste(b,(0,620)); o.save(OUT+'tartaruga-golfinho-rodada10.png')
