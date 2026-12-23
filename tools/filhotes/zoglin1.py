"""Zoglin = javali do mundo real (ideia do Gabriel, 23/12): o nosso hoglin vestido com a pelagem do javali da GM (warm_pig)."""
import sys; sys.path.insert(0,'/mnt/project-files/filhotes/nether/hoglin'); sys.dont_write_bytecode=True
from hoglin1 import *
JAV='proximas/1.21.5/assets/minecraft/textures/entity/pig/warm_pig.png'
def zoglin(zumbi,semrabo=False):
    v=abrir(JAV); u=lambda x0,x1,y0,y1:v[y0:y1,x0:x1][opaco(v[y0:y1,x0:x1])][:,:3]
    pata=u(0,16,20,26); lama=pata[np.ptp(pata,axis=1)<18]; corpo_=np.r_[u(28,64,16,32),u(8,16,0,8),u(0,32,8,16),u(36,56,8,16)]
    k=oklab(corpo_); C=np.hypot(k[:,1],k[:,2]); sob=corpo_[(k[:,0]<.33)&(C<.05)&(k[:,0]>.2)]; pelo=corpo_[(C>.045)&(k[:,0]>.27)]
    ho=abrir(B_+'entity/hoglin/hoglin.png')
    pal=dict(pele=pelo,lama=lama,sob=np.r_[sob,lama],osso=cor('item/bone.png'),narina=lama,olho=OLHO,casco=lama,branco=cor('item/bone.png',lambda L,C,p:L>.88))
    R=np.random.default_rng(11); bor=[R.integers(0,4,64) for _ in range(4)]
    def corpo(f,x,y,z):
        if f=='cima': return ('pele',.485-.02*abs(x)/8,.016)
        if f=='baixo': return ('pele',.31,.012)
        return ('pele',lin(.315,.465,(y+7)/13),.016)
    def cab(f,x,y,z,i,j):
        kk=int(-z); X=abs(x)
        if f=='cima':
            if tufo(kk,x,(4,3,2,1,0,0,0)): return ('sob',.30,.008)          # topete, como no hoglin
            if kk==8 and 4<X<5.01: return ('branco',.92,0) if zumbi else ('olho',.31,0)
            if kk in(5,6) and X<6 and not(kk==6 and X<3): return ('sob',.29,.006)   # sobrancelha emendada do javali
            if kk<5: return ('pele',.525-.01*X/7,.012)                       # testa clara
            if kk<11 and X>5: return ('pele',.40,.012)
            return ('pele',lin(.445,.51,(kk-8)/6)-.015*X/7,.012)
        r=rosto(f,x,y,z,'pele',.50,.42)
        return (r[0],r[1]-(.0 if f=='frente' else .02),.012 if r[0]=='pele' else .003)
    def perna(f,x,y,z,d,HH):
        if f=='cima': return ('pele',.36,.012)
        i=int((x if f in('frente','tras') else z)+3); q=bor['frente dir esq tras'.split().index(f)][i+(7 if HH==14 else 0)]
        if d>HH-3-q*.8: return ('lama',.29,.012)                             # barro subindo, picotado como no javali
        return ('pele',lin(.41,.33,d/HH)-(.03 if d<2 else 0),.016)
    P=dict(rabo=99 if semrabo else 0,corpo=corpo,cabeca=cab,casco=.27,crina=lambda y,a,k:('sob',lin(.25,.36,(y+3)/(a+3))-(.02 if k%2 else 0),.006),orelha=lambda f,x,y,z:('pele',.33 if f=='baixo' else .43,.012),perna=perna)
    f0=base(P)
    def fn(n,f,x,y,z,i,j,w,h):
        if n=='crina': return P['crina'](y+7,7,int(z+9))                     # inteira; a silhueta vem do hoglin
        return f0(n,f,x,y,z,i,j,w,h)
    t=pinta(fn,pal,seed=9,grao=.012); m=np.zeros(t.shape[:2],bool); m[33:62,90:128]=1; t[m&(ho[...,3]<128)]=0
    if zumbi:                                                                # crina falhada: alguns fios pela metade
        for c in (3,4,8,12,13,16):
            for x in(90+c,127-c):
                ys=np.where(t[33:62,x,3]>0)[0]
                if len(ys)>4: t[33+ys[:max(1,len(ys)-4)],x]=0
    return t
if __name__=='__main__':
    I=Image.open; A={}
    for n,z in((21,0),(22,1)): salvar(zoglin(z),f'{OUT}zoglin-{n}.png'); A[n]=I(f'{OUT}zoglin-{n}.png')
    from render3d import PORCO
    o=Image.new('RGB',(1500,900),(124,146,110)); d=ImageDraw.Draw(o); F=lambda s:ImageFont.truetype(FONTE,s); ho=I(B_+'entity/hoglin/hoglin.png'); jv=I(JAV)
    cola=lambda m,cx,b:o.paste(m,(int(cx-m.width/2),int(b-m.height)),m)
    d.text((190,36),'o nosso hoglin',font=F(24),fill='white',anchor='mm'); cola(render(ho,HOGLIN,38,20,8),190,350)
    d.text((190,410),'+ a pelagem do javali',font=F(24),fill='white',anchor='mm'); cola(render(jv,PORCO,38,20,10),190,650)
    d.text((190,700),'zoglin atual',font=F(20),fill='white',anchor='mm'); cola(render(I(B_+'entity/hoglin/zoglin.png'),HOGLIN,38,20,4.6),190,890)
    for n,cx,tx in((21,640,'javali de verdade'),(22,1190,'com um toque de zumbi')):
        d.text((cx-215,36),str(n),font=F(44),fill='white',anchor='mm'); d.text((cx-175,36),tx,font=F(24),fill='white',anchor='lm'); im=A[n]
        cola(render(im,HOGLIN,38,20,12.5),cx,500)
        for dx,(y,p,e) in zip((-185,-15,165),((0,14,6.6),(90,12,5.2),(218,28,5.6))): cola(render(im,HOGLIN,y,p,e),cx+dx,800)
    o.save(OUT+'zoglin-rodada7.png')
