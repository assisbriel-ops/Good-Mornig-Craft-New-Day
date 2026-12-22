from gatos2 import *
import gatos1,gatos2; _f=gatos2._f
E_='assets/minecraft/textures/entity/'
def px(arq,Lm,Cm,hm=None):                              # pixels de um bicho da GM numa faixa de claridade e cor
    v=abrir(E_+arq+'.png'); p=v[opaco(v)][:,:3]; l=oklab(p); C=np.hypot(l[:,1],l[:,2]); h=np.degrees(np.arctan2(l[:,2],l[:,1]))
    m=(l[:,0]>Lm[0])&(l[:,0]<Lm[1])&(C>=Cm[0])&(C<Cm[1])
    if hm: m&=(h>hm[0])&(h<hm[1])
    return np.unique(p[m],axis=0)
_r=_f('red'); _b=_f('black'); vb=abrir(A+'black.png'); vr=abrir(A+'red.png'); _w=np.vstack([_b['W'],_b['F']])
_rosa,_olho=vb[26,3:4,:3],np.array([vr[6,6,:3],vr[6,8,:3]])
FAM=dict(
 marrom=dict(O=px('rabbit/salt',(.42,.80),(.045,.09)),D=px('llama/brown',(.28,.46),(.04,.09)),W=np.vstack([_r['C'],px('cat/ocelot',(.74,.90),(.02,.07))]),P=_rosa,E=_olho),
 cinza=dict(O=px('llama/gray',(.40,.85),(0,.03)),D=px('wolf/wolf_black',(.26,.44),(0,.03)),W=_w,P=_rosa,E=_olho),
 tri=dict(O=_r['O'],D=_b['O'],W=_w,P=_rosa,E=_olho))
for r in FAM: FAM[r]['F']=FAM[r]['W']; FAM[r]['C']=FAM[r]['W']
BT=dict(marrom=dict(O=.585,D=.395,W=.90,F=.86,C=.86),cinza=dict(O=.60,D=.365,W=.91,F=.86,C=.86),tri=dict(O=.685,D=.33,W=.91,F=.86,C=.88))
gatos1.BASE.update(BT)
_f2=gatos1.familias
gatos2.familias2=lambda r:FAM[r] if r in FAM else _f2(r)
LR,LB=(oklab(v[...,:3].reshape(-1,3)).reshape(32,64,3)[...,0] for v in(vr,vb))
BR=(LB>.55)&(vb[...,3]>127)                             # onde o adulto GM e branco
LISTRA=(.67+(LB-.31)*1.5-LR>.075)&~BR                   # as listras do laranja GM, no lugar delas
GRAO={}                                                # quanto do volume e do grao do adulto GM cada pelagem usa (1 = tudo)
def gira(c,p):
    if 'rot' not in c: return p
    r=np.radians(c['rot']); k=np.array(c['pv'],float); s=p-k; return np.array([s[0],s[1]*np.cos(r)+s[2]*np.sin(r),-s[1]*np.sin(r)+s[2]*np.cos(r)])+k
def adulto(r,mapa,seed=4):
    fam=FAM[r]; t=np.zeros((32,64,4)); R=np.random.default_rng(seed)
    for c in GATO:
        for f,((u,v),(w,h),o,di,dj,n) in enumerate(faces(c)):
            for j in range(h):
                for i in range(w):
                    y,x=v+j,u+i; p=gira(c,o+di*(i+.5)+dj*(j+.5)); k=mapa(c['n'],p,f,i,j,y,x)
                    if t[y,x,3]: continue
                    if k not in BT[r]: cor=fam[k][(i//2)%len(fam[k])]
                    else:
                        g=(LB[y,x]-.31)*(1.25 if k!='D' else .55) if not BR[y,x] else R.normal(-.01,.01)
                        if k=='W': g=g*.8 if not BR[y,x] else (LB[y,x]-.91)*.7
                        g*=GRAO.get(r,1)
                        a=BT[r][k]+g+R.normal(0,.005); q=np.argsort(abs(oklab(fam[k])[:,0]-a))[:6]
                        viz=[t[y,x-1,:3] if x else None,t[y-1,x,:3] if y else None]
                        q=[z for z in q if not any(s is not None and (fam[k][z]==s).all() for s in viz)] or list(q); cor=fam[k][R.choice(q[:4])]
                    t[y,x]=[*cor,255]
    return t
def rosto(k,f,i,j):                                     # olhos e nariz no lugar dos adultos GM
    if k=='cabeca' and f==0 and j==1 and i in(1,3): return 'E'
    if k=='focinho' and f==0 and j==0 and i==1: return 'P'
def rajado(peito):
    def m(k,p,f,i,j,y,x):
        a=rosto(k,f,i,j)
        if a: return a
        if k=='focinho': return 'W' if j==1 and f<4 or f==5 or peito and f<4 else 'O'
        if k=='cabeca':
            if f==5: return 'W' if BR[y,x] or peito else 'O'
            if f==0: return 'D' if j==0 and i in(0,2,4) else 'W' if peito and j>1 and i in(1,2,3) else 'O'
            if f==4: return 'D' if i in(0,2,4) and j>1 or i in(1,3) and j<1 else 'O'
            return 'D' if LISTRA[y,x] else 'O'
        if k=='rabo' : return 'D' if f<4 and j in(2,5) else 'O'
        if k=='rabo2': return ('W' if peito else 'D') if f in(5,) or f<4 and j>5 else 'D' if f<4 and j in(0,3) else 'O'
        if k in('tras','frente'):
            if peito: return 'W' if BR[y,x] or f==5 or k=='frente' and j>5 else 'D' if LISTRA[y,x] and y<17 and k=='frente' else 'O'
            return 'W' if (f<4 and j>=(9 if k=='frente' else 5)) or f==5 else 'D' if f<4 and (j in(5,7) if k=='frente' else j==2) and (i+j)%4 else 'O'
        if BR[y,x]: return 'W'
        return 'D' if LISTRA[y,x] else 'O'
    return m
def tricolor(lisa):
    M=[('O',(-1.6,10,-4),3.3),('D',(1.8,9.6,.6),3.0),('O',(-2,8.6,2.6),2.0),('D',(-1.4,10,5.4),2.7),('O',(2,8.8,6.6),3.1)] if not lisa else [('O',(1.6,9.8,-1.8),3.2),('D',(-1.6,9.8,5.4),3.4)]
    def m(k,p,f,i,j,y,x):
        a=rosto(k,f,i,j)
        if a: return a
        if k=='corpo':
            for c,q,r in M:
                if np.linalg.norm((p-np.array(q))*[.9,1.0,.85])<r+.25*np.sin(p[1]*2+p[2]*1.7): return c
            return 'W'
        if k=='cabeca':
            lado='D' if p[0]<0 else 'O'
            if f==5 or f==0 and i==2 or f==4 and abs(p[0])<.6: return 'W'
            if lisa: return lado if p[1]>10 and p[2]>-10.5 or f==4 and p[2]>-10 else 'W'
            if f==0: return lado if j==0 or j<3 and i in(0,4) else 'W'
            if f in(1,2): return lado if p[1]>(8 if p[2]<-9 else 9) else 'W'
            return lado if p[1]>9 else 'W'
        if k=='orelha': return 'W' if f==0 else 'D' if x<6 else 'O'
        if k=='rabo': return 'D'
        if k=='rabo2': return 'D' if f<4 and j<(6 if lisa else 3) else 'W' if lisa else 'O' if f<4 and j<6 else 'W'
        return 'W'
    return m
CHn=dict(queixo=['WWWWW']*4,nuca=['OOOOO','OODOO','OOOOO','OOOOO'])
f9=gato(['ODODO','OOOOO','DODOD','DODOD'],(['OLOL','OLOL','OLOO','OOOO'],['OLOL','OLOL','OOOL','OOOO']),['DODOD','OEOEO','OOOOO','OOOOO'],CHn,
 ['OOOO','DDDO','OOOO','ODDD','OOOO','DDDD','OOOO'],(['ODODODO','ODODODO','OOODOOO'],['ODODODO','OOODODO','ODODOOO']),
 ['OOOO','OWWO','WWWW'],['ODDO','OOOO','OOOO'],['OWWO','WWWW','WWWW','WWWW','WWWW','WWWW','WWWW'],'DODOO',[['OOOOOO','WWWWWW']]*4,['OOO','OPO','WWW','WWW'],'OW')
f10=gato(['ODODO','OOOOO','DODOD','DODOD'],(['OOLO','OOLO','OOOO','OOOW'],['OOLO','OOLO','OOOO','OOOW']),['DODOD','OEOEO','OOWOO','WWWWW'],CHn,
 ['ODDO','ODDO','DDDD','ODDO','DDDD','ODDO','ODDO'],(['OODODOO','OODOOOO','OOOOOOW'],['OODODOO','OOOODOO','OOOOOOW']),
 ['OWWO','WWWW','WWWW'],['ODDO','OOOO','OOOO'],['OWWO']+['WWWW']*6,'WWODO',[['WWWWWW','WWWWWW']]*2+[['OOOOOO','WWWWWW']]*2,['OWO','WPW','WWW','WWW'],'OW')
def tri(topo,l1,l2,frente,nuca,lombo,f1,f2,anca,rabo):  # orelha: uma preta, outra laranja
    P=gato(topo,(l1,l2),frente,dict(queixo=['WWWWW']*4,nuca=nuca),lombo,(f1,f2),['WWWW']*3,anca,['WWWW']*7,rabo,[['WWWWWW']*2]*4,['WWW','WPW','WWW','WWW'],'OW')
    P=[(x,y,[s.replace('O','D') for s in g],z) if x in(18,20,21) and y<3 else (x,y,g,z) for x,y,g,z in P]
    return [(x,y,['WWW']*2,z) if (x,y)==(23,4) else (x,y,g,z) for x,y,g,z in P]
f11=tri(['DDWOO']*4,['DDDD','DDDD','WDDD','WWWW'],['OOOO','OOOO','WOOO','WWWW'],['DDWOO','DEWEO','DWWWO','WWWWW'],['OOWDD','OOWDD','WWWWW','WWWWW'],
 ['DDOO','DDDO','WDDO','WWWW','OODD','OOOD','OOWD'],['DDDWOOO','WDDWOOO','WWWWWOW'],['OOOWDDW','WOOWDDW','WOWWWWW'],['DDOO','WWOO','WWWW'],'WOODD')
f12=tri(['DDWOO','DDWOO','DWWWO','WWWWW'],['DDDW','DDWW','WWWW','WWWW'],['OOOW','OOWW','WWWW','WWWW'],['WWWWW','WEWEW','WWWWW','WWWWW'],['OOWDD','OOWDD','WWWWW','WWWWW'],
 ['DDDW','DDDW','DDWW','WWWW','WWOO','WOOO','WWOO'],['DDDWWWW','DDWWWWW','WWWWWWW'],['WWWWOOO','WWWWOOW','WWWWWWW'],['WWDD','WWWD','WWWW'],'WDDDD')
for P in(f9,f10):
    for k,(x,y,g,z) in enumerate(P): P[k]=(x,y,[s.replace('L','D') for s in g],z)
ops3={9:('marrom',rajado(False),f9,'rajado marrom'),10:('cinza',rajado(True),f10,'rajado cinza, peito branco'),11:('tri',tricolor(False),f11,'tricolor, bem manchada'),12:('tri',tricolor(True),f12,'tricolor, quase branca')}
def casal(ops,linhas,nome):
    F=lambda t:ImageFont.truetype(FONTE,t); W,Hh=1500,620*len(linhas); o=Image.new('RGB',(W,Hh),(136,158,104)); d=ImageDraw.Draw(o); d.rectangle((0,620,W,Hh),fill=(122,143,92))
    cola=lambda m,cx,base:o.paste(m,(int(cx-m.width/2),int(base-m.height)),m)
    for l,ns in enumerate(linhas):
        for c,n in enumerate(ns):
            r,ma,gr,txt=ops[n]; x,y=c*750,l*620; im=[]
            for s,t in(('adulto',adulto(r,ma)),('filhote',gatos2.pinta2(r,gr))): salvar(t,f'{OUT}{r}-{n}-{s}.png'); im.append(Image.open(f'{OUT}{r}-{n}-{s}.png'))
            d.text((x+20,y+12),str(n),font=F(44),fill='white'); d.text((x+(75 if n<10 else 95),y+28),txt,font=F(24),fill='white')
            cola(render(im[0],GATO,38,20,15),x+235,y+390); cola(render(im[1],GATINHO,38,20,15),x+585,y+390)
            for m,g,e,X in((im[0],GATO,8,(45,195,370)),(im[1],GATINHO,10,(495,590,695))):
                for w,q in zip((0,90,215),X): cola(render(m,g,w,28 if w==215 else 14,e),x+q,y+590)
    o.save(OUT+nome)
if __name__=='__main__': casal(ops3,((9,10),(11,12)),'gatos-rodada3.png')
