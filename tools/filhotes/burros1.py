"""Burrinho e mulinha. Mesmo pintor dos potros, no molde BURRINHO: cores e volume do burro e da mula adultos GM."""
from potros2 import *
def fam(c):
    v=abrir(H+c+'.png'); r=lambda y0,y1,x0,x1:v[y0:y1,x0:x1,:3].reshape(-1,3); v3=v[...,:3]
    f=dict(O=np.vstack([r(32,54,22,31),r(54,60,0,64),r(13,20,7,13)]),M=r(40,54,42,56),H=r(33,36,48,64),B=r(36,50,33,41),N=r(31,35,3,11))
    f['N']=f['N'][lum(f['N'])>np.median(lum(f['N']))]
    cab=v3[20:25,:7]; l=lum(cab); y,x=np.unravel_index(l.argmin(),l.shape); f['E']=cab[y:y+1,x]
    foc=v3[30:32,5:9]; l=lum(foc); y,x=np.unravel_index(l.argmin(),l.shape); f['n']=foc[y:y+1,x]
    return f,dict(lado=lum(v3[54:60,:22]).mean(1),dorso=lum(v3[32:54,22:31]).mean(0),M=lum(f['M']).mean(),H=lum(f['H']).mean())
def pintab(c,cruz=0,barras=0,anel=0,seed=7):
    f,P=fam(c); topo=P['lado'][:3].mean(); R=np.random.default_rng(seed); G=pool(); LG=oklab(G); t=np.zeros((64,64,4)); leite=oklab(f['B']).mean(0); nariz=oklab(f['N']).mean(0); esc=oklab(f['M']).mean(0)
    LF={k:np.unique(v,axis=0) for k,v in f.items()}
    for q in BURRINHO:
        k=q['n']
        for F,((u,v),(w,h),o,di,dj,n) in enumerate(faces(q)):
            for j in range(h):
                for i in range(w):
                    y,x=v+j,u+i
                    if t[y,x,3]: continue
                    X,Y,Z=o+di*(i+.5)+dj*(j+.5); K='O'; d=0; s=0; m=leite; e=0
                    if k=='corpo':
                        s=.9 if F==5 else 0 if F==4 else (0,0,.10,.34,.64,.88)[j]
                        if F==4:
                            if abs(X)<1: e=cruz                                              # risca do dorso
                            elif -4<Z<-2: e=cruz*(.95 if abs(X)<3 else .8)                   # risca dos ombros
                        if F in(1,2) and -4<Z<-2 and j<3: e=cruz*(.7,.45,.2)[j]
                        if F==3 and abs(X)<1 and j<2: e=cruz*(.8,.5)[j]
                    elif k=='perna':
                        if Y<1 or F==5: K='H'
                        elif Y<2: K='H'; d=.02
                        elif F<4:
                            s={1:.60,2:.34,3:.14}.get(j,0)
                            if barras and j in(3,5): e=barras*(1 if (i+F)%3 else .7)
                    elif k=='pescoco':
                        if F==3 or F in(1,2) and Z>-5: K='M'                                 # crina curta em pe, borda reta
                    elif k=='orelha':
                        if F==0 and q['uv'][0]==0 and i==0 or F==0 and q['uv'][0]==22 and i==1: s,m=(.55,.85,.9,.9,.8,.6,.3)[j],leite
                        elif j==0 or F==4: e=.45                                              # pontinha escura
                        elif j==1: e=.2
                    elif k=='rabo':
                        z=Z-6; e=float(np.interp(z,(.5,4.5),(.05,1))); 
                        if e>.9: K='M'; e=0
                    else:
                        if F in(1,2) and j==1 and abs(Z+10.9)<.1: K='E'
                        elif F==0 and j==1 and i in(1,4): K='n'
                        elif F==3 or F==4 and Z>-8.4 and i in(2,3) : K='M'
                        elif F==0: s,m=.92,nariz
                        else:
                            s,m=float(np.interp(Z,(-14.9,-13.9,-12.9,-11.9,-10.9),(.90,.64,.34,.12,0))),nariz
                            if anel and F in(1,2) and max(abs(Z+10.9),abs(j-1))<1.1: s,m=max(s,anel),leite
                    if K in 'En': t[y,x]=[*f[K][0],255]; continue
                    if K=='O':
                        b=P['dorso'][min(8,int(i*9/w))] if k=='corpo' and F==4 else topo+(P['lado'][min(5,j)]-topo)*.15 if k=='corpo' else (topo+P['dorso'].mean())/2 if F==4 else topo-.006*j
                    else: b=P[K]
                    fm=LF[K]; L=lum(fm); viz=[t[y,x-1,:3] if x else None,t[y-1,x,:3] if y else None]; livre=lambda p:not any(a is not None and (p==a).all() for a in viz)
                    z=np.argsort(abs(L-(b+d+R.normal(0,.011))))[:7]; z=[a for a in z if livre(fm[a])] or list(z); cor=fm[R.choice(z[:4])]
                    if s or e:
                        a=oklab(cor[None])[0]; a=a+(m-a)*s; a=a+(esc-a)*e; a[0]+=R.normal(0,.006)
                        z=np.argsort(((LG-a)**2).sum(1))[:5]; z=[r for r in z if livre(G[r])] or z; cor=G[z[0]]
                    t[y,x]=[*cor,255]
    return t
def pranchab(linhas,nome,h=640):
    F=lambda t:ImageFont.truetype(FONTE,t); W=1640; o=Image.new('RGB',(W,h*len(linhas)),(136,158,104)); d=ImageDraw.Draw(o)
    cola=lambda m,cx,b:o.paste(m,(int(cx-m.width/2),int(b-m.height)),m)
    for l,(ad,tit,ops) in enumerate(linhas):
        y=l*h
        if l%2: d.rectangle((0,y,W,y+h),fill=(122,143,92))
        d.text((24,y+16),tit,font=F(26),fill='white'); cola(render(Image.open(ad),BURRO,38,20,11),220,y+h-60)
        for c,(n,arq,txt) in enumerate(ops):
            x=430+c*605; im=Image.open(arq).convert('RGBA'); [im.paste((0,0,0,0),(0,q,24,q+1)) for q in(36,47)]
            d.text((x+10,y+10),str(n),font=F(46),fill='white'); d.text((x+80,y+26),txt,font=F(23),fill='white')
            for yw,p,e,dx,b in((38,20,12.5,140,60),(90,8,8.5,345,60),(215,28,8.5,510,60),(0,8,8.5,440,330)): cola(render(im,BURRINHO,yw,p,e),x+dx,y+h-b)
    o.save(OUT+nome)
if __name__=='__main__':
    ops={10:('donkey',{}),11:('donkey',dict(cruz=.62)),12:('mule',dict(anel=.45)),13:('mule',dict(anel=.45,cruz=.55,barras=.4))}
    for n,(c,k) in ops.items(): salvar(pintab(c,**k),f'{OUT}{c}-{n}.png')
    g=lambda n:f'{OUT}{ops[n][0]}-{n}.png'
    pranchab([(H+'donkey.png','burro, adulto atual',[(10,g(10),'igual à mãe'),(11,g(11),'com a cruz nas costas')]),
              (H+'mule.png','mula, adulta atual',[(12,g(12),'igual à adulta'),(13,g(13),'cruz e listras nas patas')])],'burros-rodada4.png')
