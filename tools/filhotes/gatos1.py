import sys; sys.path[:0]=['tools','/mnt/project-files/filhotes']; sys.dont_write_bytecode=True
from gm_tools import *; from render3d import *
OUT='/mnt/project-files/filhotes/gato/'; A='assets/minecraft/textures/entity/cat/'
def familias(r):                                        # todas as cores saem do adulto da GM
    v=abrir(A+r+'.png'); m=opaco(v).copy(); m[24:28,:8]=0; m[6,5:10]=0; m[:,40:]&=True
    px=v[m][:,:3]; l=oklab(px); L=l[:,0]; C=np.hypot(l[:,1],l[:,2]); f={}
    f['W']=px[(L>.86)&(C<.02)]; f['F']=px[(L>.60)&(L<.86)&(C<.03)]
    if r=='red':
        f['O']=px[(C>.10)&(L>.55)]; f['L']=px[(C>.05)&(C<.105)&(L>.40)&(L<.60)]; f['C']=px[(L>.83)&(C>.03)&(C<.09)]
    else: f['O']=px[(L<.36)]; f['L']=f['O']
    f['G']=np.array([v[27,x,:3] for x in range(1,6)]); f['g']=np.array([v[26,x,:3] for x in(2,4)])
    f['P']=np.array([v[26,3,:3]]); f['E']=np.array([v[6,x,:3] for x in(6,8)])
    return f
BASE=dict(red=dict(O=.685,L=.545,W=.93,C=.90,F=.80),black=dict(O=.335,L=.30,W=.93,F=.83))
def pinta(r,partes,seed=3):
    f=familias(r); t=np.zeros((32,32,4)); R=np.random.default_rng(seed); ant={}
    for x,y,linhas,luz in partes:
        for j,s in enumerate(linhas):
            for i,k in enumerate(s):
                fam=f[k]
                if k in 'GgPE': cor=fam[(i+j)%len(fam)]
                else:
                    a=BASE[r][k]+luz[min(j,len(luz)-1)]*(.5 if k in'WC' or r=='black' else 1)+R.normal(0,.008)
                    o=np.argsort(abs(oklab(fam)[:,0]-a))[:6]; viz=[t[y+j,x+i-1,:3] if x+i else None,t[y+j-1,x+i,:3] if y+j else None]
                    o=[q for q in o if not any(z is not None and (fam[q]==z).all() for z in viz)] or list(o); cor=fam[R.choice(o[:4])]
                t[y+j,x+i]=[*cor,255]
    return t
LADO=(-.005,-.03,-.06,-.08)
def gato(topo,lados,frente,bochecha,lombo,flanco,peito,anca,barriga,rabo,pata,foc,orelha):
    """flanco: colunas da traseira (esq) para a frente; o outro lado sai espelhado com o proprio desenho."""
    e=lambda g:[s[::-1] for s in g]; P=[]; a=lambda *k:P.append(k)
    a(4,0,topo,(0.02,)); a(9,0,bochecha['queixo'],(-.05,)); a(0,4,lados[0],LADO); a(4,4,frente,LADO); a(9,4,e(lados[1]),LADO); a(13,4,bochecha['nuca'],LADO)
    for x in(18,24):
        a(x+2,0,[orelha[0]]*2,(.02,)); a(x+3,0,['O']*2,(-.04,)); a(x,2,[orelha[0]*2+orelha[1]+orelha[0]*2+orelha[0]],(0,))
    a(19,3,[foc[0]],(.02,)); a(22,3,[foc[3]],(-.04,)); a(18,4,[foc[1][0],foc[2][0]],(-.02,-.05)); a(19,4,foc[1:3],(0,)); a(22,4,[foc[1][2],foc[2][2]],(-.02,-.05)); a(23,4,['OOO']*2,(-.05,))
    a(7,8,lombo,(0.02,)); a(11,8,barriga,(-.02,)); a(0,15,flanco[0],LADO); a(7,15,peito,LADO); a(11,15,e(flanco[1]),LADO); a(18,15,anca,LADO)
    a(5,18,list(rabo),(0.02,)); a(6,18,list(rabo),(-.05,)); a(0,23,[rabo],(-.02,)); a(5,23,[rabo[-1]],(0,)); a(6,23,[rabo[::-1]],(-.02,)); a(11,23,[rabo[0]],(0,))
    for (x,y),q in zip(((12,18),(18,18),(12,22),(18,22)),pata):
        a(x+2,y,[q[0][0]]*2,(0,)); a(x+3,y,['F']*2,(-.1,)); a(x,y+2,q,(-.04,-.09))
    return P
CH=dict(queixo=['WWWWW']*2+['CWWWC']*2,nuca=['OOOOO']*4)
um=gato(['OLOLO','OLOLO','OOOOO','OOOOO'],(['OLOL','OLOL','OLOO','OOOO'],['OLOL','OLOL','OOOL','OOOO']),['OOOOO','OEOEO','OOOOO','OOOOO'],CH,
 ['OOOO','LLLO','OOOO','OLLL','OOOO','LLLL','OOOO'],(['OLOLOLO','OLOLOLO','OOOLOOO'],['OLOLOLO','OOOLOLO','OLOLOOO']),
 ['OOOO','OCWO','CWWC'],['OLLO','OOOO','OOOO'],['OCCO','CWWC','WWWW','CWWW','WWWC','WWWW','CWWC'],'WCOOO',
 [['OOOOOO','FFFFFF']]*4,['OOO','gPg','GGG','GGG'],'OC')
dois=gato(['OOOOO','OOLOO','OLOLO','OLOLO'],(['OOLO','OOLO','OOOO','OOOW'],['OOLO','OOLO','OOOO','OOOW']),['OLOLO','OEOEO','OOWOO','WWWWW'],CH,
 ['OLLO','OLLO','LLLL','OLLO','LLLL','OLLO','OLLO'],(['OOLOLOO','OOLOOOO','OOOOOOW'],['OOLOLOO','OOOOLOO','OOOOOOW']),
 ['OWWO','WWWW','WWWW'],['OLLO','OOOO','OOOO'],['OCCO','CWWC']+['WWWW']*5,'WWOLO',
 [['WWWWWW','WWWWWW']]*2+[['OOOOOO','WWWWWW']]*2,['OWO','WPW','WWW','WWW'],'OC')
CHb=dict(queixo=['WWWWW']*2+['OWWWO']*2,nuca=['OOOOO']*4)
pl=lambda n,h:['O'*n]*h
tres=gato(pl(5,4),(pl(4,4),pl(4,4)),['OOOOO','OEOEW','OOOOO','OOOOO'],CHb,pl(4,7),(pl(7,3),pl(7,3)),
 ['OOOO','OWWO','WWWW'],pl(4,3),['OWWO','OWWO','WWWW','WWWO','WWWW','OWWW','OWWO'],'WWOOO',[['OOOOOO','FFFFFF']]*4,['OOO','gPg','GGG','GGG'],'OW')
quatro=gato(pl(5,4),(['OOOO','OOOO','OOOO','OOOW'],['OOOO','OOOO','OOOW','OOWW']),['OOWOO','OEWEO','OWWWO','WWWWW'],CHb,pl(4,7),
 (['OOOOOOO','OOOOOOO','OOOWWWW'],['OOOOOOO','OOOOOOW','OOOOWWW']),['OWWO','WWWW','WWWW'],pl(4,3),['OWWO']+['WWWW']*6,'WWWOO',
 [['WWWWWW','WWWWWW']]*2+[['OOOOOO','WWWWWW']]*2,['WWW','WPW','WWW','WWW'],'OW')
ops={1:('red',um,'laranja, igual ao adulto'),2:('red',dois,'laranja, peitinho branco'),3:('black',tres,'preto e branco, igual ao adulto'),4:('black',quatro,'preto e branco, de smoking')}
def prancha(ops,linhas,nome,adulto=lambda r:Image.open(A+r+'.png')):
    F=lambda t:ImageFont.truetype(FONTE,t); W,Hh=1500,620*len(linhas); im={}
    for n,(r,m,_) in ops.items(): salvar(pinta(r,m),f'{OUT}{r}-{n}.png'); im[n]=Image.open(f'{OUT}{r}-{n}.png')
    o=Image.new('RGB',(W,Hh),(136,158,104)); d=ImageDraw.Draw(o)
    if Hh>620: d.rectangle((0,620,W,Hh),fill=(122,143,92))
    def cola(m,cx,base): o.paste(m,(int(cx-m.width/2),int(base-m.height)),m)
    for l,(r,a,b) in enumerate(linhas):
        y0=l*620; d.text((20,y0+28),'o adulto, já na GM',font=F(24),fill='white')
        cola(render(adulto(r),GATO,38,20,13),195,y0+400); cola(render(adulto(r),GATO,0,14,9.5),195,y0+590)
        for n,cx in((a,640),(b,1210)):
            d.text((cx-220,y0+12),str(n),font=F(44),fill='white'); d.text((cx-170,y0+28),ops[n][2],font=F(24),fill='white')
            cola(render(im[n],GATINHO,38,20,26),cx,y0+390)
            for dx,y in zip((-220,-95,75,220),(0,-90,90,215)): cola(render(im[n],GATINHO,y,14 if y!=215 else 28,11),cx+dx,y0+590)
    o.save(OUT+nome)
if __name__=='__main__': prancha(ops,(('red',1,2),('black',3,4)),'gatos-rodada1.png')
