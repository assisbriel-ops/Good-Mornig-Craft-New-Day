"""Aldeaozinhos da 26.1, rodada 2: nariz pintado no rosto, sem relevo, como o dos pais (a pecinha do nariz fica vazia). Rodar na raiz do repositorio.
Cores lidas do aldeao adulto da GM; a camada de regiao ('villager/baby/<regiao>') leva o aldeao inteiro, como no adulto."""
import sys; sys.path[:0]=['/mnt/project-files/filhotes','/mnt/project-files/filhotes/floresta','tools','tools/filhotes']; sys.dont_write_bytecode=True
from pintor import *
import inspect,render3d; exec(inspect.getsource(render3d.render).replace('q.append((np.mean([m[2] for m in k])',"q.append((np.mean([m[2] for m in k])-c.get('frente',c.get('inf',0)*3)"))   # camada de cima sempre na frente
OUT='/mnt/project-files/bebes/aldeao/'; A='assets/minecraft/textures/entity/villager/'; Q=-1.0472
ADULTO=arvore([('cabeca',None,(0,0,0),(0,0,0),[((0,0),(-4,-10,-4),(8,10,8))]),('nariz','cabeca',(0,-2,0),(0,0,0),[((24,0),(-1,-1,-6),(2,4,2))]),
 ('chapeu',None,(0,0,0),(0,0,0),[((32,0),(-4,-10,-4),(8,10,8))]),('corpo',None,(0,0,0),(0,0,0),[((16,20),(-4,0,-3),(8,12,6))]),
 ('bracos',None,(0,3,-1),(-.75,0,0),[((44,22),(-8,-2,-2),(4,8,4)),((44,22),(4,-2,-2),(4,8,4)),((40,38),(-4,2,-2),(8,4,4))]),
 ('perna',None,(-2,12,0),(0,0,0),[((0,22),(-2,0,-2),(4,12,4))]),('perna',None,(2,12,0),(0,0,0),[((0,22),(-2,0,-2),(4,12,4))])])
for c in ADULTO:
    if c['n']=='chapeu': c['inf']=.51; c['aberto']=True
BEBE=arvore([('corpo',None,(0,18.75,0),(0,0,0),[((0,15),(-2,-2.75,-1.5),(4,5,3))]),('casaco',None,(.5,24,0),(0,0,0),[((16,21),(-2.5,-8,-1.5),(4,6,3))]),
 ('cabeca',None,(0,16,0),(0,0,0),[((0,0),(-4,-8,-3.5),(8,8,7))]),('chapeu',None,(0,12,0),(0,0,0),[((0,30),(-4,-4,-3.5),(8,8,7))]),
 ('nariz','cabeca',(0,-2,-4),(0,0,0),[((23,0),(-1,0,-.5),(2,2,1))]),('bracos',None,(0,17.5,0),(0,0,0),[]),
 ('maoD','bracos',(-3,1.4025,-.9599),(Q,0,0),[((36,15),(-1,-2.4925,-1.8401),(2,4,2))]),('maoE','bracos',(-3,1.4025,-.9599),(Q,0,0),[((16,15),(5,-2.4925,-1.8401),(2,4,2))]),
 ('meio','bracos',(0,.9024,-1.8175),(Q,0,0),[((24,17),(-2,-.9924,-.9825),(4,2,2))]),
 ('pernaD',None,(-1,21.5,0),(0,0,0),[((8,23),(-1,-.5,-1),(2,3,2))]),('pernaE',None,(1,21.5,0),(0,0,0),[((0,23),(-1,-.5,-1),(2,3,2))])])
for c in BEBE:
    if c['n']=='casaco': c['inf']=.2; c['aberto']=True
    if c['n']=='chapeu': c['inf']=.3; c['aberto']=True
def fam(reg,x,y,w,h,L=None):
    a=abrir(A+reg+'.png')[y:y+h,x:x+w]; a=np.unique(a[opaco(a)][:,:3],axis=0); return a,(np.median(oklab(a)[:,0]) if L is None else L)
def clara(f,d): return f[0],f[1]+d
# ---- cores
def cores(reg):
    p='type/plains'; r='type/'+reg; F=dict(p=fam(p,0,8,8,4),q=fam(p,0,14,8,3),n=fam(p,11,8,2,5),N=fam(p,11,13,2,1),o=fam(p,9,14,1,1),b=fam(p,8,13,2,1),r=fam('type/snow',8,14,2,1),m=fam(p,46,38,8,4),s=fam(p,40,42,8,4))
    F['o']=(np.array([[0x38,0x34,0x32],[0x33,0x30,0x2f],[0x3c,0x37,0x35]],float),.33)
    if reg=='plains': F.update(C=fam(p,20,17,3,1),l=fam(p,18,29,20,6),k=fam(p,16,28,8,1),K=fam(p,16,37,28,2),x=fam(p,16,36,28,1),t=fam(p,0,28,16,7),S=fam(p,0,36,16,3))
    if reg=='snow': F.update(l=fam(r,30,20,8,5),k=fam(r,16,28,12,1),w=fam(r,16,31,28,1),t=fam(r,0,28,16,4),S=fam(r,0,35,16,4),x=fam(r,0,32,16,1),h=fam('villager',0,8,16,8))
    return F
SK=dict(plains=dict(H=('type/plains',9,15,6,1)),snow=dict(H=('villager',8,0,8,8)))
corpo=dict(
 plains=dict(corpo=dict(frente=['kpqk','llll','llll','xxxx','tttt'],dir=['kkk','lll','lll','xxx','ttt'],tras=['kkkk','llll','llll','xxxx','tttt'],cima=['kkkk','kppk','kppk'],baixo=['tttt']*3),
  casaco=dict(frente=['k..k','lkkl','llll','llll','kkkk','....'],dir=['kkk','lll','lll','lll','kkk','...'],tras=['kkkk','llll','llll','llll','kkkk','....'],cima=['....']*3,baixo=['....']*3),
  mao=dict(frente=['ll','ll','kk','mm'],dir=['ll','ll','kk','mm'],tras=['ll','ll','kk','mm'],cima=['ll']*2,baixo=['mm']*2),
  meio=dict(frente=['mmmm','mmmm'],dir=['mm']*2,tras=['mmmm']*2,cima=['mmmm']*2,baixo=['ssss']*2),
  perna=dict(frente=['tt','tt','SS'],dir=['tt','tt','SS'],tras=['tt','tt','SS'],cima=['tt']*2,baixo=['SS']*2)),
 snow=dict(corpo=dict(frente=['kpqk','llll','llll','kkkk','tttt'],dir=['kkk','lll','lll','kkk','ttt'],tras=['kkkk','llll','llll','kkkk','tttt'],cima=['kkkk','kppk','kppk'],baixo=['tttt']*3),
  casaco=dict(frente=['l..l','llll','wwww','wkwk','wwww','kkkk'],dir=['lll','lll','www','kwk','www','kkk'],tras=['llll','llll','wwww','kwkw','wwww','kkkk'],cima=['....']*3,baixo=['....']*3),
  mao=dict(frente=['ll','ww','ll','kk'],dir=['ll','ww','ll','kk'],tras=['ll','ww','ll','kk'],cima=['ll']*2,baixo=['kk']*2),
  meio=dict(frente=['wmmw','wmmw'],dir=['ww']*2,tras=['wwww']*2,cima=['wmmw']*2,baixo=['wssw']*2),
  perna=dict(frente=['tt','xx','SS'],dir=['tt','xx','SS'],tras=['tt','xx','SS'],cima=['tt']*2,baixo=['SS']*2)))
VZ=dict(frente=['........']*8,dir=['.......']*8,tras=['........']*8,cima=['........']*7,baixo=['........']*7)
lz=(.01,.01,.005,0,0,-.01,-.02,-.035)
P8='pppppppp'; P7='ppppppp'
GG='GgGgGgGg'
def cabeca(op):
    base=dict(frente=([P8,P8,P8,P8,P8,'popnnpop','rrpNNprr',P8],lz),dir=([P7]*8,lz),tras=([P8]*8,lz),cima=[P8]*7,baixo=['qqqqqqqq']*7)
    ch={k:list(v) for k,v in VZ.items()}
    if op==1:      # carequinha com topete
        base['cima']=['pppppppp']*4+['pppHHppp','pppHHHpp','ppHHHppp']
        base['frente'][0][0]='pppHHppp'; base['frente'][0][1]='pppHpppp'
    if op==2:      # tigela
        base['cima']=['HHHHHHHH']*7
        base['frente']=(['HHHHHHHH','HHHHHHHH','HHHHHHHH','HppHppHH','HppppppH','popnnpop','rrpNNprr',P8],lz)
        base['dir']=(['HHHHHHH']*4+['HHHHHHH','pHHHHHH','ppppHHH','pppppHH'],lz); base['tras']=(['HHHHHHHH']*7+['pHHHHHHp'],lz)
    if op==3:      # touca de la, com a franjinha escapando
        base['frente'][0][3]='pppHHHpp'; base['dir']=([P7]*4+['HHHHHHH','ppHHHHH','pppppHH',P7],lz); base['tras']=([P8]*4+['HHHHHHHH','HHHHHHHH','HHHHHHHH','pHHHHHHp'],lz)
        ch=dict(frente=(['LLLLLLLL','LLLLLLLL',GG]+['........']*5),dir=(['LLLLLLL','LLLLLLL','LLLLLLL',GG[:7]]+['.......']*4),tras=['LLLLLLLL']*3+[GG]+['........']*4,cima=['LLLLLLLL']*2+['LLLGGLLL','LLGgGgLL','LLLGGLLL']+['LLLLLLLL']*2,baixo=['........']*7)
    return base,ch
def faz(reg,op,seed=7):
    F=cores(reg); F['H']=fam(*SK[reg]['H'])
    F['L'],F['G']=(F['l'],F['k']) if reg=='plains' else (F['l'],F['w'])
    F['g']=F['k'] if reg=='plains' else clara(F['w'],-.06)
    if reg=='plains': F['G']=fam('type/plains',20,17,3,1); F['G']=(F['l'][0],F['l'][1]+.03)
    c=corpo[reg]; cb,ch=cabeca(op)
    art=dict(corpo=c['corpo'],casaco=c['casaco'],maoD=c['mao'],maoE=c['mao'],meio=c['meio'],pernaD=c['perna'],pernaE=c['perna'],cabeca=cb,chapeu=ch,
      nariz=dict(frente=['..','..'],dir=['.','.'],tras=['..','..'],cima=['..'],baixo=['..']))
    return pintar(BEBE,art,F,(64,64),seed)
NOME={6:'carequinha de topete',7:'cabelo de tigela',8:'touca de lã'}
if __name__=='__main__':
    f=lambda s:ImageFont.truetype(FONTE,s); W,H=1500,1130; o=Image.new('RGB',(W,H),(134,158,104)); d=ImageDraw.Draw(o)
    cola=lambda m,cx,b:o.paste(m,(int(cx-m.width/2),int(b-m.height)),m)
    for l,reg in enumerate(('plains','snow')):
        y=60+l*535
        if l: d.rectangle((0,y,W,H),fill=(122,142,92))
        d.text((20,y+8),'planície' if not l else 'neve',font=f(24),fill='white')
        a=Image.open(A+f'type/{reg}.png'); cola(render(a,ADULTO,30,14,10),165,y+400); cola(render(a,ADULTO,0,8,4),165,y+522)
        for n in(6,7,8):
            p=f'{OUT}{reg}-{n}.png'; salvar(faz(reg,n-5),p); m=Image.open(p); cx=470+(n-6)*400
            cola(render(m,BEBE,30,14,17),cx,y+350)
            for dx,yw,pt in((-120,0,6),(0,90,8),(120,205,22)): cola(render(m,BEBE,yw,pt,8.5),cx+dx,y+525)
            if not l: d.text((cx-160,8),str(n),font=f(42),fill='white'); d.text((cx-125,24),NOME[n],font=f(22),fill='white')
    d.text((20,24),'o adulto, já na GM',font=f(22),fill='white'); o.save(OUT+'aldeaozinhos-rodada2.png')
