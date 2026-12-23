"""Lhaminhas. Cores, volume e grao da lhama adulta GM, no molde LHAMINHA."""
from potros2 import *
import potros2; potros2.BICHOS[:]=[b for b in BICHOS if not b.startswith('cat')]   # sem o pessego dos gatos
LL='assets/minecraft/textures/entity/llama/'
def faml(c):
    v=abrir(LL+c+'.png'); v3=v[...,:3]; r=lambda y0,y1,x0,x1:v3[y0:y1,x0:x1].reshape(-1,3)
    f=dict(O=np.vstack([r(10,28,29,73),r(20,38,0,28)]),pe=r(45,47,29,45),foc=r(9,13,2,8),ore=r(2,5,19,27))
    if c=='brown': f['O']=np.vstack([r(10,28,29,73),r(30,38,0,28)])
    return f,dict(lado=lum(v3[10:28,29:39]).mean(0),topo=lum(v3[10:28,61:73]).mean(),sd=np.std(lum(v3[10:28,61:73])))
def bicho(nome): v=abrir(nome); return v[opaco(v)][:,:3]
def pintal(c,peso,claro=0,seed=11):
    """peso(nome,p,f,i,j) -> lista de (cor em oklab, forca) somada por cima da la; claro = claridade a mais no filhote"""
    f,P=faml(c); O=np.unique(f['O'],axis=0); LO=lum(O); G=pool(); LG=oklab(G); R=np.random.default_rng(seed); t=np.zeros((64,64,4)); olho=abrir(LL+c+'.png'); cab=olho[20:26,0:20,:3]; y0,x0=np.unravel_index(lum(cab).argmin(),lum(cab).shape); E=cab[y0,x0]
    prof=np.sort(P['lado'])[::-1]; al=prof[0]; bx=prof[-1]
    for q in LHAMINHA:
        k=q['n']
        for F,((u,v),(w,h),o,di,dj,n) in enumerate(faces(q)):
            for j in range(h):
                for i in range(w):
                    y,x=v+j,u+i
                    if t[y,x,3]: continue
                    p=o+di*(i+.5)+dj*(j+.5); X,Y,Z=p
                    if k=='pescoco' and (F==0 and j==1 and i in(0,5) or F in(1,2) and j==1 and Z<-7): t[y,x]=[*E,255]; continue
                    b=P['topo'] if F==4 else bx-.02 if F==5 else dict(corpo=lambda:np.interp(j,(0,h-1),(al,al+(bx-al)*.75)),pescoco=lambda:np.interp(j,(0,h-1),(al+.01,al-.035)),perna=lambda:al-.008*j).get(k,lambda:al)()
                    if k=='corpo' and F==3 and i in(3,4): b+={1:.05,2:.055,3:-.012}.get(j,0)                      # rabinho
                    if k=='pescoco' and F==0 and j==0: b+=.02                                                      # topete
                    a=b+claro+R.normal(0,min(.022,P['sd']*.8)); viz=[t[y,x-1,:3] if x else None,t[y-1,x,:3] if y else None]; livre=lambda c_:not any(m is not None and (c_==m).all() for m in viz)
                    z=np.argsort(abs(LO-a))[:7]; z=[s for s in z if livre(O[s])] or list(z); cor=O[R.choice(z[:4])]
                    ms=[m for m in peso(k,p,F,i,j) if m[1]>0]
                    if ms:
                        a=oklab(cor[None])[0]
                        for m,s in ms: a=a+(np.asarray(m)-a)*s
                        a[0]+=R.normal(0,.006); z=np.argsort(((LG-a)**2).sum(1))[:5]; z=[s for s in z if livre(G[s])] or z; cor=G[z[0]]
                    t[y,x]=[*cor,255]
    return t
med=lambda f:np.median(oklab(f),axis=0)
def marcas(foc,esc,ore,pe,cara=0,alt=4.5):
    """foc focinho, esc narina e boca, ore ponta/dentro da orelha, pe pata; cara = quanto o focinho clareia a testa em volta"""
    def m(k,p,F,i,j):
        X,Y,Z=p
        if k=='focinho':
            r=[(foc,.92)]
            if F==0 and (j==0 and i in(0,2) or j==2 and i==1): r.append((esc,.55))
            return r
        if k=='orelha': return [(ore,.85 if F==0 and j==1 else .55 if F in(0,4) else .4)]
        if k=='perna' and F!=4: return [(pe,1 if F==5 else float(np.interp(Y,(.5,alt),(.9,0))))]
        if k=='pescoco' and cara and F!=3:
            d=np.sqrt((X/3.3)**2+((Y-18)/3.8)**2+((Z+8)/2.6)**2) if F!=4 else 9
            return [(foc,cara*float(np.interp(d,(.45,1.25),(1,0))))]
        return []
    return m
def pranchal(linhas,nome,h=560):
    F=lambda t:ImageFont.truetype(FONTE,t); W=1640; o=Image.new('RGB',(W,h*len(linhas)),(136,158,104)); d=ImageDraw.Draw(o)
    cola=lambda m,cx,b:o.paste(m,(int(cx-m.width/2),int(b-m.height)),m)
    for l,(ad,tit,ops) in enumerate(linhas):
        y=l*h
        if l%2: d.rectangle((0,y,W,y+h),fill=(122,143,92))
        d.text((24,y+16),tit,font=F(26),fill='white'); cola(render(Image.open(ad),LHAMA,38,20,11.5),210,y+h-40)
        for c,(n,arq,txt) in enumerate(ops):
            x=430+c*605; im=Image.open(arq).convert('RGBA')
            d.text((x+10,y+10),str(n),font=F(46),fill='white'); d.text((x+80,y+26),txt,font=F(23),fill='white')
            for yw,p,e,dx,b in((38,20,13.5,130,40),(0,8,8.5,425,290),(90,8,9.5,330,40),(215,28,9.5,520,40)): cola(render(im,LHAMINHA,yw,p,e),x+dx,y+h-b)
    o.save(OUT+nome)
if __name__=='__main__':
    w,_=faml('white'); c,_=faml('creamy'); esc=med(w['pe']); caramelo=med(c['O'])
    branco=oklab(w['O']); branco=branco[branco[:,0]>np.quantile(branco[:,0],.8)].mean(0); escc=oklab(c['O']); escc=escc[escc[:,0]<np.quantile(escc[:,0],.05)].mean(0)
    ops={14:('white',marcas(med(w['foc']),esc,med(w['ore']),esc)),15:('white',marcas(caramelo,esc,caramelo,caramelo,.75,6.5)),
         16:('creamy',marcas(med(c['foc']),escc,escc,med(c['pe']))),17:('creamy',marcas(branco,esc,escc,branco,.85,6))}
    for n,(k,m) in ops.items(): salvar(pintal(k,m),f'{OUT}lhama-{k}-{n}.png')
    g=lambda n:f'{OUT}lhama-{ops[n][0]}-{n}.png'
    pranchal([(LL+'white.png','branca, adulta atual',[(14,g(14),'igual à mãe'),(15,g(15),'carinha e patas caramelo')]),
              (LL+'creamy.png','creme, adulta atual',[(16,g(16),'igual à mãe'),(17,g(17),'carinha e patas de leite')])],'lhamas-rodada5.png')
