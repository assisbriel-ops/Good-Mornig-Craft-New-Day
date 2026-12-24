"""Nautilo zumbi do mar quente, em cima do zumbi 21. Todo pixel de coral sai dos corais da GM (block/*_coral*).
1 recife (vivo, sem alga), 2 desbotando (com a alga do 21), 3 coral morto com as pontas ainda vivas."""
from alga2 import *
from moldec import CORAL,PECAS
import rosto1
ESP=dict(azul='tube',laranja='brain',rosa='bubble',vermelho='fire',amarelo='horn')
S1=lambda n:np.array(Image.open(B+n+'.png').convert('RGBA'))[:16]
BLO={(k,m):S1(('dead_' if m else '')+e+'_coral_block') for k,e in ESP.items() for m in(0,1)}
TUFO={(k,q,m):S1(('dead_' if m else '')+e+'_coral'+q) for k,e in ESP.items() for q in('','_fan') for m in(0,1)}
def apara(s,m=None):                                       # so a parte pintada
    w=s[...,3]>99;l=np.where(w.any(1))[0];c=np.where(w.any(0))[0];return (s if m is None else m)[l[0]:l[-1]+1,c[0]:c[-1]+1]
def lab1(c): return oklab(np.array(c[:3],float).reshape(1,3))[0]
def mistura(v,m,k): return lab1(v)*k+lab1(m)*(1-k)
# pecas em 3D: desenho em letras (1 escuro .. 5 claro), cores lidas do coral correspondente
def rampa(k,m):
    s=TUFO[k,'',m];c=s[s[...,3]>99][:,:3];u=np.unique(c,axis=0);l=np.array([lab1(q) for q in u]);o=np.argsort(l[:,0]);return l[o][np.linspace(0,len(o)-1,5).round().astype(int)]
PEC={'amarelo':((0,85),['...5.5','.5.4.4','.45343','..3432','5..32.','43232.','..321.','...21.']),
 'rosa':((0,94),['.45...','3443.5','.3245.','45323.','34454.','.3343.','54.32.','43....']),
 'azul':((0,102),['.45..','51245','41235','43234','.3234','33223','32323','.2322','32213','22122']),
 'vermelho':((0,112),['.5.5..','.4.4.5','.34.4.','..343.','5.33..','4323.5','.32234','..232.','..221.','.2211.'])}
def pecas(out,k):                                          # k(altura 0 pe..1 ponta) = quanto o coral esta vivo
    r=np.random.default_rng(4)
    for c,((u,v),d) in PEC.items():
        V_,M=rampa(c,0),rampa(c,1)
        for j,l in enumerate(d):
            for i,ch in enumerate(l):
                if ch=='.': continue
                h=1-j/(len(d)-1);q=k(h if c!='rosa' else 1-min(1,abs(j-3.5)/9));L=V_[int(ch)-1]*q+M[int(ch)-1]*(1-q);L=L.copy();L[0]+=r.normal(0,.008)
                out[v+j,u+i]=[*np.clip(np.rint(rgb(L.reshape(1,3))[0]),0,255),255]
GALHO={'galho':['.5...5....','.4.5.4..5.','.34..3.45.','..345..3..','5..33.43..','43..3432..','.333.32...','...3322...','....22....','...2212...'],
 'galhinho':['..5...','5.4.5.','43.34.','.332..','..22..','..21..']}
def desenho(c,t):                                          # ramo desenhado para abracar a concha, nas cores do coral da GM
    d=GALHO[t];s=np.zeros((len(d),len(d[0]),4),np.uint8);m=s.copy();r=np.random.default_rng(7)
    for j,l in enumerate(d):
        for i,ch in enumerate(l):
            if ch!='.':
                for q,k in((s,0),(m,1)):
                    L=lab1(rgb(rampa(c,k)[int(ch)-1].reshape(1,3))[0]);L[0]+=r.normal(0,.010);q[j,i]=[*np.clip(np.rint(rgb(L.reshape(1,3))[0]),0,255),255]
    return s,m
OP={ # crosta: (cor,x,y,z,raio)   tufo: (lado,cor,tipo,coluna,pe,espelhado)
 '1':dict(alga=0,viva=lambda h:1,crosta=[('amarelo',7,16.5,2,2.9),('rosa',-6.5,18,6,3.9),('azul',-7,2,-5,3.4),('vermelho',7,2,-9,4.0),('laranja',1,18.5,-7.5,3.6),('rosa',7,0,3,2.5)],
   tufo=[('L','laranja','_fan',-6,1,0),('O','vermelho','galho',-4,2,0),('T','azul','',-6,0,0),('F','amarelo','galhinho',-1,8,0)]),
 '2':dict(alga=1,viva=lambda h:.30+.62*h,crosta=[('amarelo',7,16.5,2,2.5),('rosa',-6.5,18,6,3.3),('azul',-7,2,-5,3.4),('vermelho',7,2,-9,3.9)],tufo=[]),
 '3':dict(alga=0,viva=lambda h:max(0,(h-.45)/.55)*.9,crosta=[('amarelo',7,16.5,2,2.7),('rosa',-6.5,18,6,3.9),('azul',-7,2,-5,3.4),('vermelho',7,2,-9,4.0),('laranja',1,18.5,-7.5,3.0)],
   tufo=[('L','amarelo','galho',-7,1,1),('O','vermelho','galho',-4,2,0),('T','azul','',-6,0,1),('F','rosa','galhinho',-4,8,0)])}
def faz(op):
    o=OP[op];rosto1.ALGA=dict(musgo=[(99,99,99,0)],fios=[])
    limpo=rosto1.monta('17');out=np.array(Image.open('nautilo-21.png').convert('RGBA')) if o['alga'] else limpo.copy()
    P=[q for q in pixels() if q[0] in('casco','saia')];A={}
    tf=[]
    for f,c,t,a0,pe,esp in o['tufo']:
        s,m=desenho(c,t) if t in GALHO else (apara(TUFO[c,t,0]),apara(TUFO[c,t,0],TUFO[c,t,1]))
        tf.append((f,s[:,::-1] if esp else s,m[:,::-1] if esp else m,a0,pe))
    def cor(p,n,g):
        f=lado(n)
        if f=='B' or f in 'LO' and p[1]<8 and p[2]>8 and op!='1': return None
        a=p[2] if f in 'LO' else p[0];i0=int(np.floor(a));v=int(np.floor(p[2] if f=='C' else p[1]))
        for l,s,m,a0,pe in tf:
            i,j=i0-a0,v-pe
            if l==f and 0<=i<s.shape[1] and 0<=j<len(s) and s[-1-j,i,3]>99:
                return mistura(s[-1-j,i],m[-1-j,i],o['viva'](j/(len(s)-1)))
        for c,x,y,z,r in o['crosta']:
            d=np.sqrt(((p-np.array([x,y,z]))**2).sum())+.55*g
            if d<r:
                q=BLO[c,0][(15-v)%16,i0%16];w=BLO[c,1][(15-v)%16,i0%16];L=mistura(q,w,o['viva'](.55 if op!='3' else .5));L=L.copy();L[0]+=.03*(1-d/r)-(.05 if d>r-.9 else 0);return L
    for nome,face,p,n,g,Y,X in P: A[tuple(np.round(p,2))+(lado(n),)]=cor(p,n,g)
    for nome,face,p,n,g,Y,X in P:
        f=lado(n);L=A[tuple(np.round(p,2))+(f,)]
        if L is None:
            t1=np.array([0,0,1.]) if f in 'LO' else np.array([1.,0,0]);t2=np.array([0,1.,0]) if f!='C' else np.array([0,0,1.])
            viz=lambda d:A.get(tuple(np.round(p+d,2))+(f,)) is not None
            if not(viz(t1) or viz(-t1) or viz(t2) or viz(-t2)): continue
            L=lab1(out[Y,X]);L[0]-=.07 if viz(t2) else .035   # sombra: colado na concha
        out[Y,X,:3]=np.clip(np.rint(rgb(np.array(L).reshape(1,3))[0]),0,255)
    pecas(out,o['viva']);return out
if __name__=='__main__':
    for k in '123': Image.fromarray(faz(k)).save(f'coral-{k}.png')
    F=lambda s,b=1:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
    W,H=2080,1000;o=Image.fromarray(np.linspace([104,150,164],[62,104,122],H)[:,None].repeat(W,1).astype(np.uint8));d=ImageDraw.Draw(o)
    def cola(m,cx,cy): o.paste(m,(int(cx-m.width/2),int(cy-m.height/2)),m)
    for i,(n,t,s) in enumerate([('21','zumbi aprovado','o do mar frio, para comparar'),('1','recife vivo','virou casa de coral, sem a alga'),('2','desbotando','a alga fica, corais perdendo a cor'),('3','coral morto','esbranquiçado, só as pontas vivas')]):
        im=Image.open(('nautilo-' if n=='21' else 'coral-')+n+'.png');cx=260+i*520;K=NAUTILO if n=='21' else CORAL
        d.text((cx,38),t if n=='21' else f'{n}  {t}',font=F(27),fill='white',anchor='mm');d.text((cx,72),s,font=F(17,0),fill='#E4EEF0',anchor='mm')
        cola(render(im,K,140,20,17),cx,310);cola(render(im,K,220,20,9),cx-125,650);cola(render(im,K,320,28,9),cx+125,650);cola(render(im,K,90,4,8),cx-128,890);cola(render(im,K,270,4,8),cx+128,890)
    o.save('coral-rodada1.png')
