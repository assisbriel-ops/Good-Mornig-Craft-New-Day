"""Bebes da 26.1: piglin, piglin zumbi, zumbi, zumbi do deserto e afogado. Todas as cores saem do adulto GM.
Letras por face (pintor.py). Lados escritos da frente para tras; topo e baixo: a 1a linha e a de tras."""
import sys; sys.path.insert(0,'/mnt/project-files/bebes/piglins-zumbis'); sys.dont_write_bytecode=True
from moldes import *
OUT='/mnt/project-files/bebes/piglins-zumbis/'; A_='assets/minecraft/textures/entity/'
def pal(arq,*ret):                                       # cores unicas dos retangulos (x,y,w,h) do adulto
    p=abrir(arq); q=np.concatenate([p[y:y+h,x:x+w].reshape(-1,4) for x,y,w,h in ret]); return np.unique(q[q[:,3]>128][:,:3],axis=0)
def filtro(p,f): o=oklab(p); return p[f(o[:,0],np.hypot(o[:,1],o[:,2]),np.degrees(np.arctan2(o[:,2],o[:,1]))%360)]
def F(p,q=50,d=0): return (p,float(np.percentile(oklab(p)[:,0],q))+d)
def cx(f=None,l=None,t=None,c=None,b=None): return {k:v for k,v in zip(('frente','dir','tras','cima','baixo'),(f,l,t,c,b)) if v is not None}
def rep(s,h): return [s]*h
B=('.'*0,)
# ---------------------------------------------------------------- piglins
def piglin(zumbi,fralda):
    a=A_+'piglin/'+('zombified_piglin.png' if zumbi else 'piglin.png')
    pele=pal(a,(0,8,8,7),(18,8,18,7),(8,0,10,8)); cab=pal(a,(8,8,10,8)); foc=pal(a,(31,1,10,5)); roupa=pal(a,(20,20,8,12),(32,20,8,12))
    roupa=filtro(roupa,(lambda L,C,h:(h>50)&(h<72)&(C>.05)) if zumbi else (lambda L,C,h:(h>40)&(C<.05)))
    preto=filtro(cab,lambda L,C,h:C<.005); cab=filtro(cab,lambda L,C,h:C>.01); osso=pal(a,(2,0,4,8)); perna=pal(a,(0,20,16,12)); ouro=pal('assets/minecraft/textures/block/gold_block.png',(0,0,16,16))
    fam=dict(P=F(pele),L=F(pele,85),S=F(cab,40),s=F(cab,14),K=F(preto),T=F(osso),N=F(foc,3),n=F(foc,20),C=F(roupa,68),c=F(roupa,28),O=F(ouro,45),
     m=F(perna,45) if zumbi else F(perna,64),h=F(perna,28) if zumbi else F(perna,44),H=F(perna,10))
    corpo=cx(['PPPPPP','PPPPPP','PPPSPP','CCCCOC','cCCCCc'],['PPP','PPP','PPP','CCC','ccc'],['PPPPPP','PPPPPP','PPPPPP','CCCCCC','cccccc'],rep('PPPPPP',3),rep('cccccc',3)) if fralda else \
     cx(['CCPPCC','CCCCCC','CPCCCC','CCCCCC','cPccPc'],['CCC','CCC','CCC','ccc','ccP'],['CCCCCC','CCCCCC','CCCCCC','cccccc','cPcccc'],rep('CCCCCC',3),rep('cccccc',3))
    if fralda and zumbi: corpo['frente']=['PPPPPP','PPPPPP','PPPSPP','CPCCOC','cCCPCc']; corpo['tras']=['PPPPPP','PPPPPP','PPPPPP','CCCCPC','cPcccc']
    if fralda: per=cx(['CCC','PPP','mhm','HHH'],['CCC','PPP','mhm','HHH'],['ccc','PPP','mhm','HHH'],rep('CCC',3),rep('HHH',3))
    else: per=cx(['PPP','mPm','hmh','HHH'],['PPP','PmP','hhm','HHH'],['PPP','mPm','hhh','HHH'],rep('PPP',3),rep('HHH',3))
    if fralda: br=cx(['PP','PP','mP','hm','HH'],['PPP','PPP','PmP','hhm','HHH'],['PP','PP','Pm','hh','HH'],rep('PP',3),rep('HH',3))
    else: br=cx(['CC','CP','mP','hm','HH'],['CCC','CPC','PmP','hhm','HHH'],['CC','PC','Pm','hh','HH'],rep('CC',3),rep('HH',3))
    or_=cx(['L','P','P','P','P','.'],['PPPP','PPPP','PPPP','PPPP','PPPP','.SS.'],['P','P','P','P','P','.'],['P']*4,['.','S','S','.'])
    arte=dict(corpo=corpo,bracoD=br,bracoE=br,pernaD=per,pernaE=per,orelhaD=or_,orelhaE=or_,
     cabeca=cx(['PPPPPPPPP','PSSPPPSSP','PPKPPPKPP','PPPPPPPPP','PPPPPPPPP','SSTSSSTSS'],[*rep('PPPPPPP',5),'SSSSSSS'],[*rep('PPPPPPPPP',5),'SSSSSSSSS'],['PPPPPPPPP','PPPPPPPPP','PLLLLLLLP','PLLLLLLLP','PLLLLLLLP','PLLLLLLLP','PPPPPPPPP'],rep('sssssssss',7)),
     focinho=cx(['PPP','NPN','SSS'],['P','P','S'],['PPP']*3,['LLL'],['sss']))
    return pintar(PIGLINHO,arte,fam,(64,64),seed=5,ruido=.007)
# ---------------------------------------------------------------- zumbis
O2,O4,O6='..','....','......'
def zumbi(babador):
    a=A_+'zombie/zombie.png'; ca=pal(a,(0,8,32,8),(8,0,8,8)); pele=filtro(ca,lambda L,C,h:(h>95)&(C>.05)); ver=filtro(ca,lambda L,C,h:(h<40)&(C>.1)); jeans=filtro(pal(a,(16,20,24,12),(20,16,8,4)),lambda L,C,h:(h>200)&(h<260))
    calca=pal(a,(0,20,16,9)); sap=pal(a,(0,29,16,3)); br=pal(a,(40,25,16,7)); br=filtro(br,lambda L,C,h:(h>90)&(C>.05)); pano=pal(A_+'zombie/husk.png',(0,8,32,4),(8,0,8,8))
    fam=dict(P=F(pele,62),L=F(pele,82),S=F(pele,38),s=F(pele,14),R=F(ver,20),B=F(ver,92),b=F(ver,60),W=(np.array([[252,252,252.]]),.99),J=F(jeans,72),j=F(jeans,38),C=F(calca,72),c=F(calca,30),G=F(sap,60),g=F(sap,10),Y=F(br,55),y=F(br,20),T=F(pano,75),t=F(pano,35))
    corpo=cx(['JPPJ','JJJJ','JJJR','jYJJ','jjRj'],['JJ','JJ','JJ','jj','jj'],['jJJj','JJJJ','JJJJ','jJJj','jjjj'],rep('JPPJ',2),rep('cccc',2))
    if babador: corpo['frente']=['TRRT','TRTT','TTTT','tTRt','jjjj']; corpo['tras']=['TttT','JJJJ','JJJJ','jJJj','jjjj']; corpo['dir']=['TT','JJ','JJ','jj','jj']; corpo['cima']=rep('TPPT',2)
    bra=cx(['JJ','jj','YY','YY','YY'],['JJ','jj','YY','YY','yY'],['jj','jj','yy','YY','yy'],rep('JJ',2),rep('yy',2)); per=cx(['cc','CC','CC','GG'],['cc','CC','CC','GG'],['cc','CC','CC','GG'],rep('cc',2),rep('gg',2))
    cab=cx(['RPLLRP','RPLLPP','PSSPWS','SWSSSS','PPBBBP','SSbbbS'],['RPRPPP','PPRPPP','PPRSPP','PPPPPP','PPPPSP','SSSSSS'],['PPPPPP','PLLPPP','PLLPPP','PPPPPP','PPPPPP','SSSSSS'],['PPPPPP','PLLLLP','PLLLLP','RPLLLR','RRPLPP','RPPPRP'],rep('ssssss',6))
    cab['esq']=['PRPPPP','PRPPPP','PPPSPP','PPPPPP','PPPPPP','SSSSSS']
    return pintar(ZUMBINHO()[:2]+ZUMBINHO()[3:],dict(cabeca=cab,corpo=corpo,bracoD=bra,bracoE=bra,pernaD=per,pernaE=per),fam,(64,64),seed=5,ruido=.008),None
def husk(embrulho):
    a=A_+'zombie/husk.png'; tudo=pal(a,(0,0,56,32)); pano=filtro(tudo,lambda L,C,h:(L>.6)&(h>70)); mar=filtro(tudo,lambda L,C,h:(L<.6)&(L>.3)&(C<.085)&(h>40)&(h<70)); bo=filtro(pal(a,(8,8,8,8)),lambda L,C,h:(h<35)&(L<.4))
    fam=dict(L=F(pano,88),P=F(pano,62),S=F(pano,38),s=F(pano,12),D=F(mar,60),d=F(mar,20),M=F(bo,50),W=(np.array([[252,252,252.]]),.99))
    cab=cx(['LLLLLL','PPPPPP','LLLdDd','PPPDdP','LLLLLL','sMMMMs'],['LLLLLL','PPPPPP','LLLLLL','PPPPPP','LLLLLL','ssssss'],['LLLLLL','PPPPPP','LLLLLL','PPPPPP','LLLLLL','ssssss'],['LLLLLL','PPPPPP']*3,rep('ssssss',6))
    corpo=cx(['ssss','LLLL','PDPP','LDDL','PPPP'],['ss','LL','PP','LL','PP'],['ssss','LLLL','PPDP','LLLL','PPPP'],rep('PPPP',2),rep('SSSS',2))
    br=cx(['PP','LL','PP','LD','DD'],['PP','LL','PP','DL','DD'],['PP','LL','PP','LL','PD'],rep('LL',2),rep('dd',2)); pe=cx(['ss','PP','DL','dD'],['ss','PP','LD','Dd'],['ss','PP','LL','Dd'],rep('ss',2),rep('dd',2))
    if embrulho:
        cab['frente']=['LLLLLL','PPPPPP','dWddWd','PPPPPP','LLLLLL','ssssss']; cab['dir']=['LLLLLL','PPPPPP','LLLLLL','PPPPPP','LLLLLL','ssssss']
        z=lambda q:['s'*len(q)]+[''.join('LP'[(i+j)%4>1] for i in q) for j in range(4)]; corpo=cx(z(range(4)),z((-1,-2)),z(range(6,10)),rep('PPPP',2),rep('SSSS',2)); corpo['esq']=z((4,5))
        br=cx(['PP','LL','PP','LL','SS'],['PP','LL','PP','LL','SS'],['PP','LL','PP','LL','SS'],rep('LL',2),rep('ss',2)); pe=cx(['ss','PP','LL','SS'],['ss','PP','LL','SS'],['ss','PP','LL','SS'],rep('ss',2),rep('ss',2))
    return pintar(ZUMBINHO()[:2]+ZUMBINHO()[3:],dict(cabeca=cab,corpo=corpo,bracoD=br,bracoE=br,pernaD=pe,pernaE=pe),fam,(64,64),seed=5,ruido=.005),None
def afogado(gorro):
    a=A_+'zombie/drowned.png'; e=A_+'zombie/drowned_outer_layer.png'; ca=pal(a,(0,8,32,8),(8,0,8,8)); pele=filtro(ca,lambda L,C,h:(h>140)&(h<190)&(C>.02)); cab_=filtro(ca,lambda L,C,h:(h>60)&(h<100)&(C<.06)&(L<.62)); ouro=filtro(ca,lambda L,C,h:(h>60)&(h<100)&(C>.09))
    cam=pal(a,(16,20,40,12)); azul=filtro(cam,lambda L,C,h:(h>215)&(h<250)&(L<.5)); creme=filtro(cam,lambda L,C,h:(h>60)&(h<100)&(L>.65)); br=filtro(pal(a,(40,25,16,7)),lambda L,C,h:(h>140)&(h<190)); cal=filtro(pal(a,(0,20,16,12)),lambda L,C,h:C<.01)
    ban=filtro(pal(e,(0,0,32,16)),lambda L,C,h:(h<40)&(C>.08)); alga=filtro(pal(e,(16,16,48,48)),lambda L,C,h:h>90)
    fam=dict(P=F(pele,55),L=F(pele,88),S=F(pele,30),N=F(pele,4),X=F(cab_,55),x=F(cab_,20),O=F(ouro),W=(np.array([[252,252,252.]]),.99),A=F(azul,55),a=F(azul,20),C=F(creme,65),c=F(creme,25),Y=F(br,60),y=F(br,20),K=F(cal,60),k=F(cal,25),R=F(ban,75),r=F(ban,15),V=F(alga,70),v=F(alga,25))
    cab=cx(['XXXXXX','XLLLLX','PWPPWP','LPPPPL','PNNNNP','SSSSSS'],['XXXXXX','XXXXXX','PXXXXX','PPXXXX','PPPXXX','SSSSSS'],['XXXXXX','XXXXXX','XXXXXX','XXXXXX','XxXXxX','SPSSPS'],rep('XXXXXX',6),rep('SSSSSS',6)); cab['esq']=['XXXXXX','XXXXXX','PXXXXX','PPXXXX','PPOXXX','SSSSSS']
    corpo=cx(['CPPC','AAAA','CCCC','AAPA','cCcc'],['CC','AA','CC','AA','cc'],['CCCC','AAAA','CCCC','aaaa','cccc'],rep('CPPC',2),rep('kkkk',2))
    bra=cx(['CC','AA','cc','YY','YY'],['CC','AA','cc','YY','yY'],['CC','AA','cc','yy','yy'],['AA','CC'],rep('yy',2)); per=cx(['kk','KK','KP','SP'],['kk','KK','PK','PS'],['kk','KK','KK','SS'],rep('kk',2),rep('SS',2))
    t=pintar(ZUMBINHO()[:2]+ZUMBINHO()[3:],dict(cabeca=cab,corpo=corpo,bracoD=bra,bracoE=bra,pernaD=per,pernaE=per),fam,(64,64),seed=5,ruido=.006)
    vz={k:cx(rep('.'*w,h),rep('..',h),rep('.'*w,h),rep('.'*w,2),rep('.'*w,2)) for k,w,h in(('corpo',4,5),('bracoD',2,5),('bracoE',2,5),('pernaD',2,4),('pernaE',2,4))}
    vz['corpo']['tras']=['....','..V.','..v.','.V..','.V..']; vz['bracoE']['dir']=['V.','V.','.v','.V','..']; vz['pernaD']['dir']=['..','.V','.v','V.']
    if gorro: ch=cx(['CCCCCC','AAAAAA',*rep(O6,4)],['CCCCCC','AAAAAA',*rep(O6,4)],['CCCCCC','AAAAAA','..AA..','.A..A.','.A..a.',O6],['cCCCCc','CCCCCC','CCCCCC','CCCCCC','CCCCCC','cCCCCc'],rep(O6,6))
    else: ch=cx(['RRRRRR',*rep(O6,5)],['RRRRRR','.rrrrr',*rep(O6,4)],['RRRRRR','rrrrrr','..RR..','..r.R.','.r..r.',O6],rep('RRRRRR',6),rep(O6,6))
    vz['chapeu']=ch; m=[c for c in ZUMBINHO(0,.25) if c['n']!='cabeca']
    return t,pintar(m,vz,fam,(64,64),seed=6,ruido=.006)
def junta(t,f):                                          # base e camada de fora numa imagem so, para ver em 3D
    o=Image.new('RGBA',(64,128)); o.paste(t,(0,0)); o.paste(f,(0,64)) if f else None; return o
def duas(m0,m1): return m0+[dict(c,uv=(c['uv'][0],c['uv'][1]+64)) for c in m1]
AB=lambda br=0:duas([c for c in ZUMBINHO(br) if c['n']!='chapeu'],[c for c in ZUMBINHO(br,.25) if c['n']!='cabeca'])
AA=lambda br=0:duas([c for c in AFOGADO(br) if c['n']!='chapeu'],AFOGADO(br,.25))
OPS={1:('piglin/piglin_baby','igual ao adulto',lambda:(piglin(0,0),None)),2:('piglin/piglin_baby','de fraldinha',lambda:(piglin(0,1),None)),3:('piglin/zombified_piglin_baby','igual ao adulto',lambda:(piglin(1,0),None)),4:('piglin/zombified_piglin_baby','de fraldinha',lambda:(piglin(1,1),None)),
 5:('zombie/zombie_baby','igual ao adulto',lambda:zumbi(0)),6:('zombie/zombie_baby','de babador',lambda:zumbi(1)),7:('zombie/husk_baby','igual ao adulto',lambda:husk(0)),8:('zombie/husk_baby','todo enrolado',lambda:husk(1)),
 9:('zombie/drowned_baby','igual ao adulto',lambda:afogado(0)),10:('zombie/drowned_baby','gorro de marinheiro',lambda:afogado(1))}
AD={'piglin/piglin_baby':('piglin',lambda:Image.open(A_+'piglin/piglin.png')),'piglin/zombified_piglin_baby':('piglin zumbi',lambda:Image.open(A_+'piglin/zombified_piglin.png')),'zombie/zombie_baby':('zumbi',lambda:Image.open(A_+'zombie/zombie.png')),'zombie/husk_baby':('zumbi do deserto',lambda:Image.open(A_+'zombie/husk.png')),
 'zombie/drowned_baby':('afogado',lambda:junta(Image.open(A_+'zombie/drowned.png').convert('RGBA'),Image.open(A_+'zombie/drowned_outer_layer.png').convert('RGBA')))}
def quadro(pares,saida,fundos,H=560):
    ft=lambda s:ImageFont.truetype(FONTE,s); o=Image.new('RGB',(1500,H*len(pares)),fundos[0]); d=ImageDraw.Draw(o)
    cola=lambda m,x,b:o.paste(m,(int(x-m.width/2),int(b-m.height)),m)
    for l,(a,b) in enumerate(pares):
        y=l*H; d.rectangle((0,y,1500,y+H),fill=fundos[l%len(fundos)]); r=OPS[a][0]; pg='piglin' in r; nome,ad=AD[r]
        mA=(lambda br:PIGLIN) if pg else AA if 'drowned' in r else ZUMBI
        mB=(lambda br:PIGLINHO) if pg else AB if 'drowned' in r else (lambda br:ZUMBINHO(br))
        d.text((20,y+20),nome+' adulto (GM)',font=ft(24),fill='white'); cola(render(ad(),mA(0),32,15,11),140,y+H-20); cola(render(ad(),mA(0),205,15,6.5),320,y+H-20)
        for n,x0 in((a,420),(b,960)):
            t,f=IM[n]; im=junta(t,f); e=17 if pg else 21
            d.text((x0+20,y+8),str(n),font=ft(46),fill='white'); d.text((x0+(80 if n<10 else 100),y+26),OPS[n][1],font=ft(24),fill='white')
            cola(V(im,mB(0),32,18,e),x0+175,y+H-40); cola(V(im,mB(0 if pg else -1.4),0,8,e*.55),x0+410,y+290); cola(V(im,mB(0),205,22,e*.55),x0+410,y+H-40)
    o.save(saida)
IM={}
def V(im,m,y,p,e): a,b=previa(im,m,y); return render(a,b,y,p,e)
if __name__=='__main__':
    im=lambda t:None if t is None else Image.fromarray(t.astype('uint8'),'RGBA')
    for n,(r,tx,f) in OPS.items():
        t,g=f(); IM[n]=(im(t),im(g)); IM[n][0].save(f'{OUT}{r.split("/")[1]}-{n}.png'); g is not None and IM[n][1].save(f'{OUT}drowned_outer_layer_baby-{n}.png')
    quadro([(1,2),(3,4)],OUT+'piglins-rodada1.png',((104,70,66),(92,60,58)))
    quadro([(5,6),(7,8),(9,10)],OUT+'zumbis-rodada1.png',((104,122,92),(158,136,100),(74,104,122)))
