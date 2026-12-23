"""Stridinhos: quente (14 e 15) e friorento (16 e 17). Cores e carinha do adulto da GM; molde da 26.1."""
import sys; sys.path.insert(0,'/mnt/project-files/filhotes/floresta'); sys.dont_write_bytecode=True
from pintor import *
OUT='/mnt/project-files/filhotes/nether/strider/'; E_='assets/minecraft/textures/entity/strider/'; Z=(0,0,0)
def T(n,pos,cx,pai=None): return (n,pai,pos,Z,[cx])
STRIDER=arvore([T('p',(-4,8,0),((0,32),(-2,0,-2),(4,16,4))),T('p',(4,8,0),((0,55),(-2,0,-2),(4,16,4))),T('corpo',(0,1,0),((0,0),(-8,-6,-8),(16,14,16)))])   # as cerdas do adulto GM sao vazias
STRIDINHO=arvore([T('corpo',(0,16.75,0),((0,0),(-3.5,-3.75,-4),(7,7,8))),T('perna1',(-1.5,20,0),((0,24),(-1,0,-1),(2,4,2))),T('perna2',(1.5,20,0),((8,24),(-1,0,-1),(2,4,2))),
 *[T(f'topete{i}',(0,-4.25,z),((0,v),(-3.5,-2.5,0),(7,3,0)),'corpo') for i,z,v in((0,2,21),(1,0,18),(2,-2,15))]])
def rampa(a,b,n): return tuple(np.linspace(a,b,n))
def stridinho(frio,topete):
    v=abrir(E_+('strider_cold.png' if frio else 'strider.png')); u=lambda x0,x1,y0,y1:v[y0:y1,x0:x1].reshape(-1,4)[:,:3]
    s=np.r_[u(0,16,16,30),u(32,64,16,30)]; tp=u(16,32,0,16); pe=u(0,16,36,52); L=lambda p,q=50:float(np.percentile(oklab(p)[:,0],q))
    b=u(37,43,7,12); bo=np.r_[u(32,48,0,2)]; k=u(16,32,16,30); k=k[(oklab(k)[:,0]<.4)&(np.ptp(k,axis=1)<10)]
    f=dict(s=(s,0),x=(s,.022),t=(tp,L(tp,32)),T=(tp,L(tp,45)),U=(tp,L(tp,60)),V=(tp,L(tp,76)),p=(pe,0),q=(pe,.018),B=(b,L(b)),b=(bo,L(bo)),K=(k,-9),h=(np.r_[s,pe],0))
    F='sxsxsxsx'; r7=rampa(L(s,12),L(s,92),7); lado=lambda w:([F[:w]]*7,r7)
    cara=[list(F[:7]) for _ in range(7)]
    for y,x in((1,1),(2,1),(1,5),(2,5)): cara[y][x]='K'
    for x in(2,3,4): cara[4 if frio else 5][x]='K'
    for x in(1,5): cara[5 if frio else 4][x]='K'
    a=dict(corpo=dict(cima=['tttTttt','tTTUTTt','tTUVUTt','TUVVVUT','TUVVVUT','tTUVUTt','tTTUTTt','tttTttt'],baixo=['bbbbbbb']+['bBBBBBb']*6+['bbbbbbb'],
        frente=([''.join(l) for l in cara],r7),tras=lado(7),dir=lado(8)))
    r4=rampa(L(pe,15),L(pe,92),4); pn=(['pq']*4,r4); a['perna1']=a['perna2']=dict(cima=['pp','pp'],baixo=['BB','BB'],frente=pn,tras=pn,dir=pn)
    a['perna1']['cima']=(['pp','pp'],(L(pe,15),))
    vz=['.......']*3; tuf=[['...h...','..hh...','..hhh..'],['..h.h..','..hhh..','..hhh..'],['...h...','...hh..','..hhh..']]
    for i in range(3):
        g=(tuf[i],(L(s,95),L(s,75),L(s,55))) if topete else vz
        e=([l[::-1] for l in g[0]],g[1]) if topete else vz   # verso espelhado: o mesmo fio dos dois lados
        a[f'topete{i}']=dict(frente=g,tras=e)
    return pintar(STRIDINHO,a,f,(32,32),ruido=.006)
if __name__=='__main__':
    A={}
    for n,(k,tp,nm,tx) in {14:(0,0,'quente','igual ao adulto'),15:(0,1,'quente','com topetinho'),16:(1,0,'frio','igual ao adulto'),17:(1,1,'frio','com topetinho')}.items():
        salvar(stridinho(k,tp),f'{OUT}{nm}-{n}.png'); A[n]=(Image.open(f'{OUT}{nm}-{n}.png'),tx)
    ad=lambda r:Image.open(E_+r)
    prancha(A,[('strider.png',14,15)],OUT+'p1.png',ad,STRIDER,STRIDINHO,ea=8.6,ef=21,fundo=((196,160,130),)*2)
    prancha(A,[('strider_cold.png',16,17)],OUT+'p2.png',ad,STRIDER,STRIDINHO,ea=8.6,ef=21,fundo=((160,170,166),)*2)
    a,b=Image.open(OUT+'p1.png'),Image.open(OUT+'p2.png'); o=Image.new('RGB',(1500,1240)); o.paste(a,(0,0)); o.paste(b,(0,620)); o.save(OUT+'strider-rodada5.png')
