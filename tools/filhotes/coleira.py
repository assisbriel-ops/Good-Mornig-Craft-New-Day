from gatos6 import *
g_=abrir('assets/minecraft/textures/entity/wolf/wolf_collar.png'); CZ=np.unique(g_[opaco(g_)][:,0])   # cinzas da toquinha aprovada
TOM=dict(e=127,m=163,c=179); BR_=232                   # guizo = branco dos gatos GM (#E8E8E8)
def cinza(k,R):
    if k=='b': return BR_
    q=np.argsort(abs(CZ-TOM[k]))[:3]; return CZ[R.choice(q)]
def ad(mapa,seed=2):
    t=np.zeros((32,64,4)); R=np.random.default_rng(seed); c=GATO[0]
    for f,((u,v),(w,h),o,di,dj,n) in enumerate(faces(c)):
        for j in range(h):
            for i in range(w):
                p=gira(c,o+di*(i+.5)+dj*(j+.5)); k=mapa(p,f)
                if k: t[v+j,u+i]=[*[cinza(k,R)]*3,255]
    return t
def bb(partes,seed=2):
    t=np.zeros((32,32,4)); R=np.random.default_rng(seed)
    for x,y,g in partes:
        for j,s in enumerate(g):
            for i,k in enumerate(s):
                if k!='.': t[y+j,x+i]=[*[cinza(k,R)]*3,255]
    return t
def lenco(p,f):                                         # f4 = peito, f3 = dorso, f0 = barriga (o corpo do gato e deitado)
    x,y,z=p; q=lambda a,b:'e' if (int(np.floor(a))+int(np.floor(b)))%2 else 'c'
    if f==4: return q(x,y) if y>5 or abs(x)<1 else None
    if f==3: return q(x,z) if z<-5 or z<-4 and abs(x)<1 else None
    if f in(1,2): return q(z,y) if z<-6 or z<-5 and y>8 else None
def guizo(p,f):
    x,y,z=p
    if f==4: return 'b' if 5<y<6 and abs(x)<1 else 'm' if 6<y<7 else 'e' if y>7 else None
    if f==3: return 'm' if z<-6 else None
    if f in(1,2): return 'e' if z<-6 and y>6 else None
BL=bb([(7,12,['.ec.','cece']),(5,15,['c','e','c']),(4,15,['e']),(6,17,['e']),(12,15,['c','e','c']),(13,15,['e']),(11,17,['e']),(7,17,['cece']),(11,14,['.ec.'])])
BG=bb([(7,13,['mmmm']),(5,15,['e','e','m']),(6,17,['m']),(12,15,['e','e','m']),(11,17,['m']),(7,17,['mbbm']),(11,14,['.bb.'])])
ops7={26:(ad(lenco),BL,'lencinho xadrez'),27:(ad(guizo),BG,'coleira fina com guizo')}
COR=dict(vermelho='#B02E26',azul='#3C44AA',amarelo='#FED83D',ciano='#169C9C')
def veste_c(gato,col,cor):
    c=de_hex([COR[cor]])[0]; o=gato.copy(); m=opaco(col); o[m,:3]=col[m][:,:3]*c/255; salvar(o,'/tmp/_v.png'); return Image.open('/tmp/_v.png').copy()
if __name__=='__main__':
    F=lambda t:ImageFont.truetype(FONTE,t); W,Hh=1500,1240; o=Image.new('RGB',(W,Hh),(136,158,104)); d=ImageDraw.Draw(o); d.rectangle((0,620,W,Hh),fill=(122,143,92))
    cola=lambda m,cx,base:o.paste(m,(int(cx-m.width/2),int(base-m.height)),m)
    D26='proximas/26.1/'+A
    for l,(n,(a,b,txt)) in enumerate(ops7.items()):
        y=l*620; d.text((20,y+12),str(n),font=F(44),fill='white'); d.text((95,y+28),txt,font=F(24),fill='white'); salvar(a,f'{OUT}coleira-{n}-adulto.png'); salvar(b,f'{OUT}coleira-{n}-filhote.png')
        for k,(r,rb,cor) in enumerate((('white','cat_white_baby','vermelho'),('british_shorthair','cat_british_shorthair_baby','amarelo'),('red','cat_red_baby','ciano'))):
            x=k*500; ga=veste_c(abrir(A+r+'.png'),a,cor); gb=veste_c(abrir(D26+rb+'.png'),b,cor)
            cola(render(ga,GATO,38,16,13),x+170,y+330); cola(render(gb,GATINHO,38,16,13),x+410,y+330)
            cola(render(ga,GATO,0,8,13),x+60,y+600); cola(render(ga,GATO,215,30,9),x+195,y+600); cola(render(gb,GATINHO,0,8,13),x+330,y+600); cola(render(gb,GATINHO,215,30,11),x+435,y+600)
    o.save(OUT+'coleira-rodada7.png')
