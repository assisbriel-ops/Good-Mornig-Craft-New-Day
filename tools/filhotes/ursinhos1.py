"""Pandinhas da 26.1 iguais aos novos adultos (tipos de urso). O pelo e lido do adulto no mesmo lugar do corpo; rosto e marcas em letras.
O preguicoso usa o pandinha vermelho 24, ja aprovado. Rodar na raiz do repositorio."""
import sys; sys.path.insert(0,'/mnt/project-files/filhotes/floresta/panda'); sys.dont_write_bytecode=True
from panda_molde import *
OUT='/mnt/project-files/filhotes/ursinhos/'
hexa=lambda s:np.array([int(s[k:k+2],16) for k in(0,2,4)],float)
def urso(r,rosto,foc,extra,cores,seed=5):
    cores={k:hexa(x) for k,x in cores.items()}; v=abrir(A+r+'.png'); R=np.random.default_rng(seed); t=np.zeros((64,64,4)); pal=np.unique(v[opaco(v)][:,:3],axis=0); lp=oklab(pal); po={}
    for c in PANDA: po.setdefault(c['n'],c)
    F={n:{nf:v[b:b+h,a:a+w,:3] for nf,((a,b),(w,h),*_) in zip(FACES,faces(c))} for n,c in po.items()}
    def media(f,y,x,ry,rx):                              # cor tipica do pedacinho do adulto
        h,w=f.shape[:2]; y0=int(np.clip(y-ry/2,0,h-1)); x0=int(np.clip(x-rx/2,0,w-1)); p=f[y0:max(y0+1,int(np.ceil(min(h,y+ry/2)))),x0:max(x0+1,int(np.ceil(min(w,x+rx/2))))].reshape(-1,3); return np.median(oklab(p),axis=0)
    def poe(y,x,o,i,j,g=.007):
        o=o+[R.normal(0,g),0,0]; s=np.argsort(np.linalg.norm((lp-o)*[1,2,2],axis=1))[:5]; d=np.linalg.norm((lp[s]-o)*[1,2,2],axis=1); s=s[d<d[0]+.02]
        viz=[t[y,x-1,:3] if i else None,t[y-1,x,:3] if j else None]; b=[k for k in s if not any(z is not None and (pal[k]==z).all() for z in viz)] or list(s); t[y,x]=[*pal[b[R.integers(min(3,len(b)))]],255]
    for c in PANDINHA:
        n=c['n']; p=n.rstrip('1234DE')
        for nf,((u,w0),(w,h),*_) in zip(FACES,faces(c)):
            arte=extra.get(n,extra.get(p,{})).get(nf); arte=rosto if (p,nf)==('cabeca','frente') else foc if (p,nf)==('focinho','frente') else arte
            for j in range(h):
                for i in range(w):
                    fx,fy=(i+.5)/w,(j+.5)/h
                    if p=='corpo':                       # o corpo do adulto e deitado: troca de face
                        nome,X,Y=dict(cima=('tras',1-fx,1-fy),baixo=('frente',fx,1-fy),frente=('cima',fx,fy),tras=('baixo',1-fx,fy),dir=('dir',fy,1-fx),esq=('esq',1-fy,fx))[nf]
                    else: nome,X,Y=nf,fx,fy
                    if p=='orelha': nome='tras'
                    if p=='perna' and nf not in('cima','baixo'): Y=.6+.35*fy
                    f=F[p][nome]; H,W=f.shape[:2]; k='.'
                    if arte: k=arte[j][w-1-i if nf=='dir' else i]
                    if p=='focinho' and k=='.': k='W'
                    if p=='cabeca' and nf=='frente' and k=='.': o=media(f,Y*H,.5 if fx<.5 else W-.5,2,1)
                    elif k=='.': o=media(f,Y*H,X*W,2,2)
                    else: o=oklab(cores[k][None])[0]
                    poe(w0+j,u+i,o,i,j,.004 if k!='.' else .007)
    return t
RB=['.........','...eWe...','...WWW...','...eWe...','.........','.........','.........']   # rabinho branco
ore=lambda k:dict(orelhaD=dict(frente=[f'.{k}{k}']*2+['...']),orelhaE=dict(frente=[f'{k}{k}.']*2+['...']))
V='.........'; v11='...........'
T={'panda':(['.......','.DD.DD.','DDH.HDD','DDK.KDD','m.....m','.......'],['WKKW','WmmW'],dict(corpo=dict(tras=RB)),dict(W='E0E0DC',D='2B2B2B',H='ECECE8',K='181818',m='B2B2B0',e='CACAC6')),
 'worried_panda':(['.......','.CC.CC.','DHDCDHD','DKDCDKD','eCCCCCe','eCCCCCe'],['WKKW','WmmW'],dict(ore('i'),corpo=dict(baixo=[V]*7+['....e....','...eCe...','..eCCCe..','..CCCCC..'])),
   dict(W='CBC4AE',C='C4BDA6',e='89867A',D='343434',H='F0EADA',K='181818',m='9A9580',i='6F6B61')),
 'aggressive_panda':(['.......','.......','.H.d.H.','.KdAdK.','.dAAAd.','.dAAAd.'],['WKKW','WmmW'],dict(ore('i'),corpo=dict(baixo=[V]*4+['ppppppppp','pppddpppp','ppdAAAdpp','pdAdpdAAp','pApppppdp','ppppppppp',V])),
   dict(W='D59A5E',A='C08A50',d='7A5835',H='F0EADA',K='181818',m='9A6C38',i='94683E',p='28221C')),
 'playful_panda':(['.......','.......','.K...K.','.K...K.','.dAAAd.','.dAAAd.'],['WKKW','WmmW'],ore('i'),dict(W='C08C58',A='BA8652',d='84502A',K='181818',m='8A6034',i='8A5630')),
 'weak_panda':(['.......','.e...e.','eKe.eKe','eKe.eKe','.eCCCe.','.eCCCe.'],['WKKW','WmmW'],ore('i'),dict(W='C4BEA8',C='BEB8A2',e='6E584A',K='181818',m='918B77',i='75655A')),
 'brown_panda':(['...s...','.......','KH...HK','KK...KK','...s...','.......'],['WKKW','WmmW'],
   dict(ore('W'),cabeca=dict(cima=['...s...','.......','...s...','.......','...s...'],tras=['...s...','.......']*3),
    corpo=dict(tras=['....s....','...eWe...','...WWW...','...eWe...','....s....','.........','....s....'],
     cima=['....s....',V,'.....s...'.replace('.....s','....s.'),V,'....s....','.CRC.....','.RCR.....','.CRC.....','....s....','rrrrrrrrr',V],
     dir=[v11,'.r.....qb..','.r....bbbq.','.r....qbb..','.r.........','.r.........','.r.........'],
     esq=['.r.........','.r..CRCRC..','.r..RRRRR..','.r..CRRRC..','.r...CRC...','.r....C....','.r.........'],
     baixo=[V,'...sWs...','..WWWWW..','.sWWWWWs.','.WWWWWWW.','.sWWWWWs.','..WWWWW..','...sWs...','..RRrRR..','rrRrrrRrr',V],
     frente=[V]*7)),
   dict(W='D3CDB6',C='DCD5C2',s='A5683F',e='D2BA98',H='DEDACB',K='242424',m='8A5A38',R='B0484E',r='7A2B33',b='3F6B84',q='C9C6B8'))}
T['brown_panda'][2]['corpo']['dir'][0]='.r.........'
NOME=dict(panda='comum',lazy_panda='preguiçoso',worried_panda='preocupado',aggressive_panda='bravo',playful_panda='brincalhão',weak_panda='dengoso',brown_panda='raro, a pelúcia')
def faz():
    im={}
    for n,r in enumerate(NOME,5):
        p=f'{OUT}{r}-{n}.png'
        if r=='lazy_panda': Image.open('/mnt/project-files/filhotes/floresta/panda/panda-24.png').save(p)
        else: salvar(urso(r,*T[r]),p)
        im[n]=(r,Image.open(p))
    return im
if __name__=='__main__':
    im=faz(); F=lambda s:ImageFont.truetype(FONTE,s); hl=265; o=Image.new('RGB',(1500,hl*7),(134,158,104)); d=ImageDraw.Draw(o)
    cola=lambda m,cx,b:o.paste(m,(int(cx-m.width/2),int(b-m.height)),m)
    for k,(n,(r,m)) in enumerate(im.items()):
        y=k*hl
        if k%2: d.rectangle((0,y,1500,y+hl),fill=(122,142,92))
        d.text((16,y+8),str(n),font=F(40),fill='white'); d.text((22+22*len(str(n))+12,y+22),NOME[r],font=F(22),fill='white')
        cola(render(Image.open(A+r+'.png'),PANDA,38,20,6.4),160,y+hl-12)
        for cx,(yw,p,e) in zip((440,655,830,1015,1210,1405),((38,20,12),(0,8,12.5),(90,8,10),(270,8,10),(215,28,10),(0,-62,10.5))): cola(render(m,PANDINHA,yw,p,e),cx,y+hl-12)
    o.save(OUT+'ursinhos-rodada1.png')
