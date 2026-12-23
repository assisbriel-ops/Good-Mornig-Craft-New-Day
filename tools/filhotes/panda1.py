from panda_molde import *
def fam(r):                                             # so cores do panda adulto da mesma personalidade
    v=abrir(A+r+'.png'); u=lambda x0,x1,y0,y1:v[y0:y1,x0:x1][opaco(v[y0:y1,x0:x1])][:,:3]; lab=lambda p:oklab(p)[:,0]; med=lambda p:float(np.median(lab(p)))
    D=u(15,30,42,62); costas=u(45,64,38,64); lado=np.r_[u(0,7,38,64),u(37,45,38,64)]; lim=med(D)+.08; lado=lado[lab(lado)>lim]; cor=np.r_[costas,lado]
    rabo=u(38,44,26,34); rabo=rabo[lab(rabo)>lim]; q=np.quantile(lab(rabo),.2); W=u(45,63,18,23); W=W[(lab(W)>.74)&(np.hypot(*oklab(W)[:,1:].T)<.03)]
    ore=u(53,58,26,30); T=ore[lab(ore)<med(ore)+.0]; N=u(47,52,18,20); N=N[lab(N)<.262]; esc=float(np.quantile(lab(cor),.08))
    return dict(R=(cor,med(costas)),r=(cor,(med(costas)+esc)/2),q=(cor,esc),D=(D,med(D)),W=(W,min(.88,float(np.quantile(lab(W),.7)))),S=(rabo[lab(rabo)<=q+.01],q-.01),T=(T,med(T)),N=(N,.27),E=(N,.27))
S6=(.01,0,-.01,-.02,-.03,-.04); S7=(.0,-.01,-.02,-.02,-.0,-.0,-.01); pl=lambda k,w,h:[k*w]*h
def panda(testa,frente,lado,foc,flanco,peito,tras,pata,sobr=True):
    o=dict(frente=['WTT']*3,tras=pl('R',3,3),dir=pl('R',1,3),cima=['WWW'],baixo=['RRR']); oe=dict(o,frente=['TTW']*3)   # so a fileira de cima e a beirada aparecem
    frente=[x.replace('B','W' if sobr else 'R') for x in frente]; p=dict(frente=pata,tras=pata,dir=pata,cima=pl('D',3,3),baixo=pl('D',3,3))
    return dict(corpo=dict(cima=pl('R',9,11),dir=(flanco,S7),frente=(peito,(0,)),tras=(tras,S7),baixo=pl('D',9,11)),
      cabeca=dict(cima=testa,frente=(frente,S6),dir=(lado,S6),tras=(pl('R',7,5)+['D'*7],S6),baixo=pl('D',7,3)+pl('W',7,2)),
      focinho=dict(cima=['WWWW'],frente=(foc,(0,-.03)),dir=['W','W'],tras=pl('W',4,2),baixo=(['WWWW'],(-.05,))),orelhaD=o,orelhaE=oe,perna1=p,perna2=p,perna3=p,perna4=p)
RABO=['RRRRRRRRR','RRqSSSqRR','rrqRRRqrr','DqqSSSqqD','DDqRRRqDD','DDDSSSDDD','DDDDRDDDD']
igual=panda(pl('R',7,5),['RRRRRRR','RBRRRBR','RERRRER','WTRRRTW','WWTRTWW','WWWWWWW'],['RRRRR','RRRRR','RRRRR','WRRRR','WWRRR','WWRRR'],['WNNW','WWWW'],
 ['R'*11,'R'*11,'r'*11,'qrqqrqqrrqr','DqDDqDDDqDD','D'*11,'D'*11],['RRRRRRRRR','qrqDqDqrq']+pl('D',9,5),RABO,pl('D',3,2))
igual_loiro={**igual,'cabeca':{**igual['cabeca'],'frente':(['RRRRRRR','RRRRRRR']+igual['cabeca']['frente'][0][2:],S6)}}
clara=panda(pl('R',7,5),['RRRRRRR','WWRRRWW','WERRREW','WWTRTWW','WWWWWWW','WWWWWWW'],['RRRRR','WRRRR','WRRRR','WWRRR','WWWRR','WWWRR'],['WNNW','WWWW'],
 ['R'*11,'R'*11,'r'*11,'r'*11,'qrqqrqqrrqr','DqDDqDDDqDD','D'*11],['RRRRRRRRR','rrrrrrrrr','qrqDqDqrq']+pl('D',9,4),RABO[:3]+['rrqSSSqrr','qqqRRRqqq','DDqSSSqDD','DDDDRDDDD'],pl('D',3,2))
def salva(ops):
    im={}
    for n,(r,a,tx) in ops.items(): salvar(pintar(PANDINHA,a,fam(r),(64,64)),f'{OUT}{r}-{n}.png'); im[n]=(Image.open(f'{OUT}{r}-{n}.png'),tx)
    return im
if __name__=='__main__':
    im=salva({23:('panda',igual,'igual ao adulto'),24:('panda',clara,'carinha mais branca'),25:('brown_panda',igual_loiro,'igual ao adulto'),26:('brown_panda',clara,'carinha mais branca')})
    prancha(im,[('panda',23,24),('brown_panda',25,26)],OUT+'panda-rodada7.png',lambda r:Image.open(A+r+'.png'),PANDA,PANDINHA,ea=8.5,ef=20)
