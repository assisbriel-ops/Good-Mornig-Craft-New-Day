import copy
from panda1 import *
H=lambda *c:np.array([[int(x[i:i+2],16) for i in(0,2,4)] for x in c],float)   # tudo tirado do adulto da mesma personalidade
EXTRA=dict(aggressive_panda=dict(P=(H('2b211c','3d2f27','2b211c','1d1612'),.25)),
 lazy_panda=dict(V=(H('4a4e78','5b6090'),.47),v=(H('3a3d60','2c2e48'),.36),L=(H('c9c6e4'),.84),A=(H('a9d3db','86bccb'),.80)),
 playful_panda=dict(Q=(H('d77f7c'),.7),X=(H('a32b2f','9c2a2e'),.46),x=(H('7c1f24'),.38)),
 weak_panda=dict(c=(H('c47a52'),.66),d=(H('d08a62'),.71),H=(H('e2aaa6'),.79)),
 worried_panda=dict(G=(H('f6fbfd','f2f7f9'),.98),g=(H('e6f1f5','dbebf0'),.94),k=(H('2e2e2e','282020'),.29)))
v=abrir(A+'playful_panda.png'); pv=v[opaco(v)][:,:3]; ver=pv[(pv[:,0]>pv[:,1]*2.6)&(pv[:,0]>120)&(pv[:,1]<60)]   # vermelho da gravatinha
if len(ver): l=oklab(ver)[:,0]; EXTRA['playful_panda']['X']=(np.unique(ver,axis=0),float(np.quantile(l,.85))); EXTRA['playful_panda']['x']=(np.unique(ver,axis=0),float(l.min()))
def muda(**k):                                          # troca linhas de uma face: 'peca_face'={linha:texto}
    a=copy.deepcopy(clara)
    for n,d in k.items():
        p,f=n.split('_'); m=a[p][f]; t=list(m[0] if isinstance(m,tuple) else m)
        for j,s in d.items(): t[j]=s
        a[p][f]=(t,m[1]) if isinstance(m,tuple) else t
        if f=='dir' and p+'_esq' not in k: pass
    return a
bravo=muda(cabeca_cima={2:'PRRRRRR',3:'RPRRRRR',4:'RRPRRRR'},cabeca_frente={0:'RRRPRRR',1:'WWRRPPR',2:'WERRPPP',3:'WWTRTPW'},cabeca_dir={0:'RRPRR',1:'WRRPR',2:'WRRRP'},cabeca_tras={2:'PPPPPPP'})
bravo['cabeca']['esq']=(['RRRRR','RRRRR','PPPPP','WWRRR','WWWRR','WWWRR'],S6)
soneca=muda(cabeca_cima={4:'VLVVVLV',3:'RVVVVVR'},cabeca_frente={0:'vvvRvvv',2:'WEERREE'[:5]+'EW'},cabeca_dir={0:'vvvvv'},cabeca_tras={0:'vvvvvvv'},focinho_frente={1:'WWAW'})
gravata=muda(cabeca_frente={2:'WERREEW'},focinho_frente={1:'WQQW'},corpo_tras={1:'RRqRRRqRR',2:'rrXRRRXrr',3:'rrXXxXXrr',4:'qqXRRRXqq',5:'DDqqqqqDD'},corpo_baixo={8:'DDXDDDXDD',9:'DDXXxXXDD',10:'DDXDDDXDD'})
dengo=muda(cabeca_cima={4:'dcdcdcd'},cabeca_frente={0:'cdcdcdc',4:'HWWWWWH'},cabeca_dir={4:'HWWRR'})
oculos=muda(cabeca_frente={1:'WGGRGGW',2:'kggkggk'},cabeca_dir={2:'kkkkR'})
OPS={27:('aggressive_panda',bravo,'invocado, de tapa-olho'),28:('lazy_panda',soneca,'dorminhoco'),29:('playful_panda',gravata,'brincalhão, de laço'),30:('weak_panda',dengo,'dengoso'),31:('worried_panda',oculos,'de óculos')}
if __name__=='__main__':
    f=lambda t:ImageFont.truetype(FONTE,t); o=Image.new('RGB',(1560,1200),(136,158,104)); d=ImageDraw.Draw(o)
    for i,(n,(r,a,tx)) in enumerate(OPS.items()):
        salvar(pintar(PANDINHA,a,{**fam(r),**EXTRA[r]},(64,64),ruido=.022 if n in(27,29) else .009),f'{OUT}{r}-{n}.png'); im=Image.open(f'{OUT}{r}-{n}.png')
        x,y=(i%3)*520,i//3*600; d.rectangle((x,y,x+520,y+600),fill=((136,158,104),(122,143,92))[i%2])
        d.text((x+20,y+12),str(n),font=f(44),fill='white'); d.text((x+90,y+28),tx,font=f(24),fill='white')
        for m,c,b in((render(im,PANDINHA,38,18,17),265,370),(render(Image.open(A+r+'.png'),PANDA,28,12,4.6),90,575),(render(im,PANDINHA,0,8,14),265,575),(render(im,PANDINHA,205,26,9),435,575)): o.paste(m,(int(x+c-m.width/2),y+b-m.height),m)
        d.text((x+90,y+400),'adulto',font=f(18),fill='white',anchor='mm')
    o.save(OUT+'panda-rodada8.png')
