"""Tatuzinho (10 e 11, com a bolinha) e camelinho (12 e 13). So cores dos adultos da GM."""
import sys; sys.path.insert(0,'/mnt/project-files/filhotes/terra/tatu_camelo'); sys.dont_write_bytecode=True
from moldes2 import *
OUT='/mnt/project-files/filhotes/terra/tatu_camelo/'; E_='assets/minecraft/textures/entity/'
def ler(arq):
    v=abrir(E_+arq); return v,lambda x0,x1,y0,y1:v[y0:y1,x0:x1][opaco(v[y0:y1,x0:x1])][:,:3]
pl=lambda c,w,h:[c*w]*h
def rampa(a,b,n): return tuple(np.linspace(a,b,n))
def tatu(rosa):
    v,u=ler('armadillo.png'); k=np.r_[u(12,20,20,32),u(0,40,32,37)]; b=u(0,40,0,20); r=np.r_[u(43,53,17,22)]; r=r[oklab(r)[:,0]>.72]; p=np.r_[u(42,59,33,36),u(42,59,45,48)]; f_=u(0,40,52,60); bg=u(20,28,40,52); m=np.r_[u(45,48,15,22)]
    f=dict(C=(k,0),b=(k,-.035),O=(b,0),a=(b,-.04),i=(b,.02),R=(r,.82),r=(r,.80),P=(p,.76),S=(p,.70),F=(f_,0),B=(bg,.84),M=(m,.55),m=(m,.57),E=(v[18,[44,48],:3],.312),
      k=(v[12:14,[43,48]].reshape(-1,4)[:,:3],.84),d=(v[12:14,[44,47]].reshape(-1,4)[:,:3],.69),n=(u(48,51,15,17),.68))
    fx='CCbCbCC'; lado=[fx,fx,fx,'CC.C.CC']; r4=rampa(.585,.50,4)
    perna=dict(cima=pl('S',2,2),baixo=pl('S',2,2),frente=['PP','RR'],tras=['PP','RR'],dir=['PP','RR'])
    a=dict(casco=dict(cima=['CCCCC','CCCCC','bbbbb','CCCCC','bbbbb','CCCCC','CCCCC'],baixo=pl('.',5,7),frente=(['CCCCC','CCCCC','CC.CC','C...C'],r4),tras=(['CCCCC','CCCCC','CCCCC','CC.CC'],r4),dir=(lado,r4)),
      corpo=dict(cima=pl('C',5,6),baixo=pl('B',5,6),frente=(pl('F',5,4),rampa(.52,.66,4)),tras=(pl('F',5,4),rampa(.52,.66,4)),dir=(pl('F',6,4),rampa(.52,.66,4))),
      rabo=dict(cima=(['C']*4,rampa(.58,.52,4)),baixo=(['C']*4,(.52,)),frente=(['C'],(.55,)),tras=(['C'],(.55,)),dir=(['CCCC'],(.55,))),
      cabeca=dict(cima=['MM','mM','Mm','RR'],baixo=pl('R',2,4),frente=['nn','RR'],tras=pl('R',2,2),dir=['RErR','rRRR']),
      orelha1=dict(frente=['..','dk','dk'],tras=['..']*3),
      bola=dict(cima=['CCCCCC','bbbbbb','CCCCCC','bbbbbb','CCCCCC','CCCCCC'],baixo=(pl('C',6,6),(.50,)),frente=(['CCCCCC','CCbbCC','CCCCCC','CCbbCC','CCCCCC','CCbbCC'],rampa(.585,.52,6)),
        tras=(['CCCCCC','bbbbbb','CCCCCC','bbbbbb','CCCCCC','CCCCCC'],rampa(.585,.52,6)),dir=(['OOOOOO','OaaaaO','OaiiaO','OaiiaO','OaaaaO','OOOOOO'],rampa(.585,.53,6))),**{f'perna{i}':perna for i in(1,2,3,4)})
    a['casco']['cima']=(a['casco']['cima'],(.59,)); a['corpo']['cima']=(a['corpo']['cima'],(.5,)); a['bola']['cima']=(a['bola']['cima'],(.59,)); a['orelha2']=a['orelha1']
    t=pintar(TATUZINHO+BOLINHA,a,f,(64,64),ruido=.007)
    if rosa:
        q=lambda w,n:[str(z)*w for z in n]; n4=(0,2,4,7); n6=(0,1,2,4,5,7); o=t[...,3].copy()
        t=mescla(t,TATUZINHO+BOLINHA,dict(casco=dict(dir=q(7,n4),frente=q(5,n4),tras=q(5,n4)),bola=dict(dir=q(6,n6),frente=q(6,n6),tras=q(6,n6),baixo=['8'*6]*6),
          rabo=dict(cima=q(1,(1,3,5,7)),baixo=q(1,(4,5,6,7)),dir=['2456'],frente=['3'],tras=['7'])),p); t[...,3]=o
    return t
def camelo(creme):
    v,u=ler('camel/camel.png'); s=np.r_[u(0,84,52,64),u(27,42,25,52),u(21,42,10,21),u(0,20,5,14)]; g=u(6,9,15,17); h=u(0,20,23,26); h=h[np.ptp(h,axis=1)>22]; fz=u(50,72,6,11)
    f=dict(T=(s,.79),t=(s,.775),s=(s,0),x=(s,-.012),B=(np.r_[u(42,57,25,52)],.655),b=(np.r_[u(24,28,8,9),u(35,39,8,9)],.67),E=(v[9,[25,26,36,37],:3],.312),g=(g,.68),H=(h,.62),h=(h,.60),c=(h,.565),D=(u(10,15,0,5),.3),
      f=(fz,.80),F=(fz,.775),n=(fz,.665),m=(fz,.71),R=(u(122,128,9,14),.62),r=(u(122,128,9,14),.655),l=(u(122,128,0,9),.735),o=(u(45,55,0,3),.78),O=(u(45,55,0,3),.70))
    F_='sxssxsxs'*2; fr=lambda w,n,a,b:([F_[:w]]*n,rampa(a,b,n))
    L_=tuple(rampa(.755,.70,10))+(.06,0,0); pl_=['sxs']*10+['HHH','HHH','HHH']
    Lf=list(L_); Lf[5]=Lf[6]=0                          # joelho cinza na claridade dele
    f['Y']=(s,.73); f['y']=(s,.775); fre=(['sxs']*5+['YgY']*2+['sxs']*3+['HHH','HHH','HcH'],tuple(Lf))
    pe=dict(cima=pl('s',3,3),baixo=pl('D',3,3),frente=fre,tras=(pl_,L_),dir=(pl_,L_)); pe['cima']=(pe['cima'],(.70,))
    a=dict(corpo=dict(cima=['TtTTtTTtT']*16,baixo=pl('B',9,16),frente=fr(9,8,.765,.68),tras=fr(9,8,.765,.68),dir=fr(16,8,.765,.68)),
      rabo=dict(frente=['lll']+['.l.']*5+['rRr','RRR','.R.'],tras=['lll']+['.l.']*5+['rRr','RRR','.R.']),
      pescoco=dict(cima=['TtTTt']*7,baixo=pl('B',5,7),frente=fr(5,5,.75,.695),tras=fr(5,5,.75,.695),dir=fr(7,5,.75,.695)),
      cabeca=dict(cima=['TtTTt']*5,baixo=pl('s',5,5),frente=fr(5,9,.785,.755),tras=fr(5,9,.785,.755),dir=(['sxsxs','bbbyy','yEEyy']+['sxsxs']*6,(.785,0,0)+rampa(.78,.755,6))),
      focinho=dict(cima=['TtTTt']*3,baixo=pl('F',5,3),frente=['fffff','fnfnf','ffnff','mmmmm'],tras=pl('F',5,4),dir=['fFF','FFF','FFF','mmF']),
      orelha1=dict(cima=['ooo','ooo'],baixo=['OOO','OOO'],frente=['OOO'],tras=['ooo'],dir=['oo']),**{f'perna{i}':pe for i in(1,2,3,4)})
    a['cabeca']['baixo']=(pl('s',5,5),(.72,)); a['orelha2']=a['orelha1']
    t=pintar(CAMELINHO,a,f,(64,64),ruido=.006)
    if creme:
        cr=fz[oklab(fz)[:,0]>.79]; q=lambda w,n:[str(z)*w for z in n]; n8=(0,0,0,1,3,5,7,8); l=(8,)*10+(4,0,0); n9=(0,)*9; n5=(0,1,3,5,7)
        cb=lambda w:dict(dir=q(w[0],w[1]),frente=q(w[2],w[1]),tras=q(w[2],w[1]))
        kn=q(3,l); kn[5]=kn[6]='808'
        t=mescla(t,CAMELINHO,dict(corpo=dict(cb((16,n8,9)),baixo=['8'*9]*16),pescoco=dict(cb((7,n5,5)),baixo=['8'*5]*7),perna=dict(frente=kn,tras=q(3,l),dir=q(3,l)),
          focinho=dict(frente=['77777','70707','77077','44444'],dir=['777','777','777','447'],cima=['55555','66666','77777'],baixo=['77777']*3)),cr)
    return t
if __name__=='__main__':
    A={}
    for n,(fz,k,nm,tx) in {10:(tatu,0,'tatuzinho','igual ao adulto'),11:(tatu,1,'tatuzinho','casquinho rosado'),12:(camelo,0,'camelinho','igual ao adulto'),13:(camelo,1,'camelinho','creme embaixo')}.items():
        salvar(fz(k),f'{OUT}{nm}-{n}.png'); A[n]=(Image.open(f'{OUT}{nm}-{n}.png'),tx)
    ad=lambda r:Image.open(E_+r)
    def limpo(im,x,y,d,larg,alt):                       # so para a prancha: some com o que o casco ja cobre (o desenhista embaralha faces coladas)
        q=np.array(im.convert('RGBA')); q[y:y+d,x+d:x+d+larg,3]=0; q[y+d:y+d+alt,x:x+2*(d+larg),3]=0; return Image.fromarray(q)
    for n in(10,11): A[n]=(limpo(A[n][0],0,11,6,5,2),A[n][1])
    adt=lambda r:limpo(ad(r),0,40,12,8,6)
    prancha(A,[('armadillo.png',10,11)],OUT+'p1.png',adt,TATU,TATUZINHO,ea=12,ef=25,fundo=((146,150,112),)*2)
    prancha(A,[('camel/camel.png',12,13)],OUT+'p2.png',ad,CAMELO,CAMELINHO,ea=7,ef=11.5,fundo=((112,146,160),)*2)
    a,b=Image.open(OUT+'p1.png'),Image.open(OUT+'p2.png'); o=Image.new('RGB',(1500,1240)); o.paste(a,(0,0)); o.paste(b,(0,620))
    for n,x in((10,815),(11,1375)):
        r=render(A[n][0],BOLINHA,38,20,11); o.paste(r,(x-r.width//2,215-r.height),r)
    r=render(ad('armadillo.png'),TATU_BOLA,38,20,7); o.paste(r,(330-r.width//2,215-r.height),r)
    o.save(OUT+'tatu-camelo-rodada4.png')
