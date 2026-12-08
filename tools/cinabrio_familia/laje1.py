import sys;sys.path.insert(0,'tools')
exec(open('/tmp/cin/s/polido1.py').read().split("aro=(X==0)")[0])
ss=abrir(caminho('block/smooth_stone_slab_side')); Lss=lch(ss)[0]
pol=abrir(P+'polido-r2-1.png')
def laje(g,base=0.60):
    L=base+(Lss-0.66)*g+grao(4,.006)
    return sem_iguais(pela_L(L,cols))
gs=[(0.55,'suave (como a calcita)'),(0.75,'médio'),(0.95,'forte (quase a pedra lisa)')]
outs=[laje(g) for g,_ in gs]
# cena: laje em cima do polido; lado da laje mostrado como meia altura (usa as duas metades iguais)
im=Image.new('RGB',(3*330+20,480),(90,110,80)); d=ImageDraw.Draw(im)
tij=abrir(P+'tijolos45-r1-3.png')
for i,(b,(g,n)) in enumerate(zip(outs,gs)):
    salvar(b,P+f'laje-r1-{i+1}.png'); print(n,medir(b))
    x=10+i*330
    d.text((x,4),str(i+1),fill='white',font=_f(38)); d.text((x+40,18),n,fill=(235,235,220),font=_f(15))
    im.paste(mosaico(b,1,10).convert('RGB'),(x,60)); im.paste(mosaico(b,3,3).convert('RGB'),(x+170,60))
    im.paste(cena([['l','l','l','l'],['p','p','t','t'],['p','p','t','t']],{'l':b,'p':pol,'t':tij},escala=4).convert('RGB'),(x,240))
d.text((10,448),'cena: lajes duplas em cima, polido embaixo à esquerda, tijolos à direita',fill=(235,235,220),font=_f(15))
im.save(P+'laje-rodada1.png')
