"""Ursinho polar (6 e 7) e cabritinho (8 e 9). So cores dos adultos da GM."""
import sys; sys.path.insert(0,'/mnt/project-files/filhotes/terra/urso_cabra'); sys.dont_write_bytecode=True
from moldes import *
OUT='/mnt/project-files/filhotes/terra/urso_cabra/'; E_='assets/minecraft/textures/entity/'
def ler(arq):
    v=abrir(E_+arq); return v,lambda x0,x1,y0,y1:v[y0:y1,x0:x1][opaco(v[y0:y1,x0:x1])][:,:3]
pl=lambda c,w,h:[c*w]*h
def fio(w,h,k): return [(k*4)[:w]]*h                    # fios em pe: cada coluna tem o seu tom, como no adulto
def rampa(a,b,n): return tuple(np.linspace(a,b,n))
def ursinho(meia):
    v,u=ler('bear/polarbear.png'); g=np.r_[u(0,50,30,44),u(0,28,7,14),u(7,14,0,7)]; g=g[oklab(g)[:,0]>.6]; cr=u(50,74,38,40); cr=cr[np.ptp(cr,axis=1)>14]
    f=dict(W=(g,.91),w=(g,.90),s=(g,0),t=(g,-.008),B=(g,.775),P=(cr,float(np.median(oklab(cr)[:,0]))),p=(np.r_[u(50,74,36,38)],.845),D=(u(62,66,22,30),.36),
      E=(np.array([v[9,8,:3],v[9,12,:3]]),.25),N=(v[46:48,4:7,:3].reshape(-1,3),.27))
    lado=(['stts'*3]*7,rampa(.895,.785,7)); fr=lambda w,h,a,b:(fio(w,h,'sts'),rampa(a,b,h)); r5=rampa(.90,.83,5)
    perna=dict(cima=pl('W',3,3),baixo=pl('D',3,3),**{k:['WWW','ppp','PPP'] for k in('frente','tras')},dir=['WWW','ppp','PPP'])
    perna={k:(q,(-.04,0,0)) if k in('frente','tras','dir') else q for k,q in perna.items()}
    olho=['ssssss','ssssss','sEssEs','ssssss','ssssss']; f['E']=(f['E'][0],.25)
    ore=dict(frente=(['ss','ss'],(.89,.84)),tras=(['ss','ss'],(.88,.85)),dir=(['s','s'],(.87,.84)),cima=['WW'],baixo=['BB'])
    a=dict(corpo=dict(cima=['WwWWwWwW']*12,baixo=pl('B',8,12),frente=fr(8,7,.89,.79),tras=fr(8,7,.89,.79),dir=lado),
      cabeca=dict(cima=pl('W',6,4),baixo=pl('B',6,4),frente=(olho,r5),tras=fr(6,5,.88,.82),dir=(['stst']*5,r5)),
      focinho=dict(cima=['WWWW','WNNW'],baixo=pl('B',4,2),frente=['sNNs','ssss'],tras=(pl('s',4,2),(.88,.85)),dir=(pl('s',2,2),(.88,.85))),
      orelha1=ore,orelha2=ore,**{f'perna{i}':perna for i in(1,2,3,4)})
    a['focinho']['frente']=(['sNNs','ssss'],(.88,.86))
    t=pintar(URSINHO,a,f,(64,64),ruido=.006)            # olhos e nariz sao os pretos do adulto, sem subir com a luz
    if meia: t=mescla(t,URSINHO,dict(corpo=dict(dir=[str(k)*12 for k in(0,0,0,1,3,5,7)],frente=[str(k)*8 for k in(0,0,0,1,3,5,7)],tras=[str(k)*8 for k in(0,0,0,1,3,5,7)],baixo=['8'*8]*12),
        perna=dict(frente=['777','888','999'],tras=['777','888','999'],dir=['777','888','999'])),cr)
    return t
def cabrito(barriga):
    v,u=ler('goat/goat.png'); h=np.r_[u(0,44,39,53),u(1,51,17,28),u(11,22,28,39)]; m=np.r_[u(35,47,10,13),u(49,61,10,13)]; w=u(45,48,46,52); c=u(35,47,13,15); g=u(12,20,55,64)
    f=dict(H=(h,.625),x=(h,.605),s=(h,0),t=(h,-.022),y=(h,.018),B=(h,.48),F=(np.r_[w,u(42,50,56,59)],.88),M=(m,.82),K=(c,.44),k=(c,.40),G=(g,.62),q=(g,.56),n=(np.array([v[56,45,:3],v[56,47,:3]]),.6),E=(v[58,36:38,:3],.3))
    F_='sytssyts'; r5=rampa(.61,.52,5); fr=lambda w,n:([(F_+F_)[:w]]*n,rampa(.61,.52,n))
    corpo=lambda w,n,d:dict(cima=[(('HxHHxH')*2)[:w]]*d,baixo=pl('B',w,d),frente=fr(w,n),tras=([(F_+F_)[:w]]*n,rampa(.57,.49,n)),dir=fr(d,n))
    lp=(['ss','ss','MM','MM','KK'],(.55,.55,0,0,0)); perna=dict(cima=pl('H',2,2),baixo=pl('k',2,2),frente=lp,tras=lp,dir=lp)
    a=dict(corpo=corpo(6,5,9),miolo=corpo(5,4,8),
      cabeca=dict(cima=['HFFH']*4+['HHHH','FFFF'],baixo=pl('B',4,6),tras=fr(4,4),
        frente=(['FnnF','FFFF','ssss','ssss'],(0,-.03,.57,.54)),dir=(['FHHHHH','FHHEHH','ssssss','ssssss'],(-.02,-.04,.57,.54))),
      chifre=dict(frente=['G','q'],tras=['G','q'],dir=['G','q'],cima=['G'],baixo=['q']),
      orelha=dict(frente=['MM'],tras=['MM'],dir=['M'],cima=['MM'],baixo=['MM']),**{f'perna{i}':perna for i in(1,2,3,4)})
    t=pintar(CABRITO,a,f,(64,64),ruido=.006)
    if barriga:
        b=lambda w,d,n:dict(dir=[str(k)*d for k in n],frente=[str(k)*w for k in n],tras=[str(k)*w for k in n],baixo=['9'*w]*d)
        t=mescla(t,CABRITO,dict(corpo=b(6,9,(0,0,2,5,9)),miolo=b(5,8,(0,2,5,9)),perna=dict(frente=['99']*4+['00'],tras=['99']*4+['00'],dir=['99']*4+['00'])),m)
    return t
if __name__=='__main__':
    A={}
    for n,(fz,k,nm,tx) in {6:(ursinho,0,'ursinho','igual ao adulto'),7:(ursinho,1,'ursinho','creme embaixo'),8:(cabrito,0,'cabrito','igual à mãe'),9:(cabrito,1,'cabrito','barriguinha creme')}.items():
        salvar(fz(k),f'{OUT}{nm}-{n}.png'); A[n]=(Image.open(f'{OUT}{nm}-{n}.png'),tx)
    ad=lambda r:Image.open(E_+r); ver=[c for c in CABRITO if c['n']!='miolo']   # o miolo fica escondido dentro do corpo
    prancha(A,[('bear/polarbear.png',6,7)],OUT+'p1.png',ad,URSO,URSINHO,ea=8.3,ef=19,fundo=((112,146,160),)*2)
    prancha(A,[('goat/goat.png',8,9)],OUT+'p2.png',ad,CABRA,ver,ea=9.5,ef=20,fundo=((124,146,128),)*2)
    a,b=Image.open(OUT+'p1.png'),Image.open(OUT+'p2.png'); o=Image.new('RGB',(1500,1240)); o.paste(a,(0,0)); o.paste(b,(0,620)); o.save(OUT+'urso-cabra-rodada3.png')
