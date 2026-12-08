import sys;sys.path.insert(0,'tools')
exec(open('/tmp/cin/s/polido1.py').read().split("aro=(X==0)")[0])
aro=(X==0)|(Y==0)|(X==15)|(Y==15); linha=~aro&((X==1)|(Y==1)|(X==14)|(Y==14))
def polido(topo, baixo=0.53, seed=2):
    t=(30-(X+Y))/30                                   # 1 em cima-esquerda, 0 embaixo-direita
    loc=baixo+(topo-baixo)*t**1.4                      # sobe devagar e acende no canto
    L=loc+grao(seed,.010)
    L[aro]=(loc-0.065+grao(9,.006))[aro]; L[linha]=(loc+0.02+grao(8,.004))[linha]
    return sem_iguais(pela_L(L,cols))
ops=[(0.74,'até o 2º mais claro da rampa'),(0.78,'até o brilho #ED9393'),(0.81,'quase o #F5B4B4')]
outs=[polido(t) for t,_ in ops]
tij=abrir(P+'tijolos45-r1-3.png'); bru=abrir(P+'cinnabar-rampa-final.png'); cz=abrir(P+'cinzelado-r3-1.png')
im=Image.new('RGB',(3*330+20,480),(90,110,80)); d=ImageDraw.Draw(im)
for i,(b,(t,n)) in enumerate(zip(outs,ops)):
    salvar(b,P+f'polido-r2-{i+1}.png'); print(n,medir(b))
    x=10+i*330
    d.text((x,4),str(i+1),fill='white',font=_f(38)); d.text((x+40,18),n,fill=(235,235,220),font=_f(15))
    im.paste(mosaico(b,1,10).convert('RGB'),(x,60)); im.paste(mosaico(b,3,3).convert('RGB'),(x+170,60))
    im.paste(cena([['b','b','t','t'],['p','p','c','t'],['p','p','t','t']],{'t':tij,'c':cz,'b':bru,'p':b},escala=4).convert('RGB'),(x,240))
d.text((10,448),'cena: polido embaixo à esquerda, com o bruto em cima, tijolos e cinzelado à direita',fill=(235,235,220),font=_f(15))
im.save(P+'polido-rodada2.png')
