import sys;sys.path.insert(0,'tools')
exec(open('/tmp/cin/s/polido1.py').read().split("aro=(X==0)")[0])
st=abrir(caminho('block/stone')); Ls=lch(st)[0]; Ls=Ls-np.median(Ls)
an=lch(abrir(caminho('block/andesite')))[0]; an=an-np.median(an)
pol=abrir(P+'polido-r2-1.png'); Lp=float(np.median(lch(pol)[0])); G=1.2
def fazer(m): return sem_iguais(pela_L(Lp+m*G,cols))
m1=np.rot90(Ls)                                               # veios em pe
m2=0.55*np.roll(Ls[:, ::-1],(5,3),(0,1))+0.45*an               # pedra espelhada + grao da andesita
k=(Ls+np.roll(Ls,1,1)+np.roll(Ls,1,0)+np.roll(np.roll(Ls,1,0),1,1))/4
m3=0.6*k+0.4*np.roll(np.rot90(Ls,2),(0,4),(0,1))*0.6           # manchas maiores e calmas
ops=[('veios em pé',fazer(m1)),('pedra + grão da andesita',fazer(m2)),('manchas maiores',fazer(m3))]
tij=abrir(P+'tijolos44-final.png'); cz=abrir(P+'cinzelado-r3-1.png'); lj=abrir(P+'laje-r1-2.png')
im=Image.new('RGB',(3*330+20,540),(90,110,80)); d=ImageDraw.Draw(im)
for i,(n,b) in enumerate(ops):
    salvar(b,P+f'bruto-r5-{i+1}.png'); print(n,medir(b))
    x=10+i*330
    d.text((x,4),str(i+1),fill='white',font=_f(38)); d.text((x+40,18),n,fill=(235,235,220),font=_f(15))
    im.paste(mosaico(b,1,10).convert('RGB'),(x,60)); im.paste(mosaico(b,3,3).convert('RGB'),(x+170,60))
    im.paste(cena([['l','l','l','l'],['b','b','p','t'],['b','b','c','t'],['s','s','','']],{'b':b,'p':pol,'t':tij,'c':cz,'l':lj,'s':st},escala=4).convert('RGB'),(x,240))
d.text((10,505),'cena: bruto com polido, cinzelado, tijolos e laje; embaixo a pedra GM pra comparar o desenho',fill=(235,235,220),font=_f(14))
im.save(P+'bruto-rodada5.png')
