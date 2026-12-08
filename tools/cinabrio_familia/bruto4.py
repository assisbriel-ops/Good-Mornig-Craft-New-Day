import sys;sys.path.insert(0,'tools')
exec(open('/tmp/cin/s/polido1.py').read().split("aro=(X==0)")[0])
st=abrir(caminho('block/stone')); Ls=lch(st)[0]
pol=abrir(P+'polido-r2-1.png')
Lp=float(np.median(lch(pol)[0]))
def bruto(extra=0, g=1.6, cint=False):
    L=Lp+(Ls-np.median(Ls))*g+extra
    if cint:
        top=Ls>=np.percentile(Ls,95); L[top]=0.78+(Ls[top]-Ls[top].mean())
    return sem_iguais(pela_L(L,cols))
t=(30-(X+Y))/30
ops=[('pedra GM na rampa',bruto()),('pedra + brilho do polido',bruto(extra=(t-0.5)*0.10)),('pedra + cintilas',bruto(cint=True))]
tij=abrir(P+'tijolos44-final.png'); cz=abrir(P+'cinzelado-r3-1.png'); lj=abrir(P+'laje-r1-2.png')
gr=abrir(caminho('block/granite')); pg=abrir(caminho('block/polished_granite'))
im=Image.new('RGB',(3*330+20,560),(90,110,80)); d=ImageDraw.Draw(im)
for i,(n,b) in enumerate(ops):
    salvar(b,P+f'bruto-r4-{i+1}.png'); print(n,medir(b))
    x=10+i*330
    d.text((x,4),str(i+1),fill='white',font=_f(38)); d.text((x+40,18),n,fill=(235,235,220),font=_f(15))
    im.paste(mosaico(b,1,10).convert('RGB'),(x,60)); im.paste(mosaico(b,3,3).convert('RGB'),(x+170,60))
    im.paste(cena([['l','l','l','l'],['b','b','p','t'],['b','b','c','t'],['g','G','','']],{'b':b,'p':pol,'t':tij,'c':cz,'l':lj,'g':gr,'G':pg},escala=4).convert('RGB'),(x,240))
d.text((10,515),'cena: bruto à esquerda com polido, cinzelado, tijolos e laje; embaixo o par granito / granito polido GM de referência',fill=(235,235,220),font=_f(13))
im.crop((0,0,1010,540)).save(P+'bruto-rodada4.png')
