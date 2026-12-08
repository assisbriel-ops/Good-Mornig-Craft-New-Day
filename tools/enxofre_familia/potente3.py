# Potente rodada 3 (desenho da opção 2 "bem poroso", luz sem direção) + estalactites rodada 1
import sys, numpy as np
src=open('/mnt/project-files/enxofre-familia/potente2.py').read()
exec(src.split('# ---- potente')[0].split('def tij(')[0])
from PIL import Image, ImageDraw
bruto=g.abrir(OUT+'bruto_r1_1.png'); Lb,Cb,Hb=g.lch(bruto)
def pintaLCH(L,C,H,ref=bruto):
    h=np.radians(H); o=ref.copy(); o[...,:3]=g.rgb(np.stack([L,C*np.cos(h),C*np.sin(h)],-1)); return sem_iguais(o)
def pontos():
    r=np.random.default_rng(4)
    def sorteia(n,grande,dist):
        pts=[];cels=[]
        while len(pts)<n:
            y,x=r.integers(0,16,2)
            if all(min(abs(y-a),16-abs(y-a))+min(abs(x-b),16-abs(x-b))>dist for a,b in pts):
                pts.append((y,x)); cels.append([(0,0)]+([(0,1),(1,0),(1,1)] if grande and r.random()<.6 else ([(0,1)] if r.random()<.5 else [])))
        return pts,cels
    sorteia(9,False,4)            # mesma sequência da rodada 2 (opção 1 sorteada antes)
    return sorteia(13,True,3)
PTS,CELS=pontos()
def poroso(modo):
    L=Lb.copy()-.02; C=Cb.copy()+.012
    buraco=np.zeros((16,16),bool)
    for (y,x),cel in zip(PTS,CELS):
        for dy,dx in cel: buraco[(y+dy)%16,(x+dx)%16]=True
    # anel = vizinhos (4 lados) do buraco
    anel=np.zeros((16,16),bool)
    for s in ((1,0),(-1,0),(0,1),(0,-1)): anel|=np.roll(buraco,s,(0,1))
    anel&=~buraco
    L[buraco]-=.13
    if modo==1: L[anel]-=.035                      # funil: escurece por igual em volta
    if modo==2: L[anel]+=.03                       # lábio claro em volta toda
    if modo==3: L[anel]-=.015; C[anel]+=.03; C[buraco]+=.01   # crosta mais concentrada em volta (gás)
    return pintaLCH(L,np.clip(C,0,.16),Hb)
P1,P2,P3=[poroso(m) for m in (1,2,3)]
for i,o in enumerate([P1,P2,P3],1): g._img(o).save(OUT+f'potente_r3_{i}.png')
cenP=lambda a: g.cena([['b','b','a','a'],['b','b','a','a']],{'a':a,'b':bruto},escala=4)
A=g.prancha_revisao(g.abrir(OUT+'potente_r2_2.png'),[P1,P2,P3],nomes=['halo escuro','borda clara','crosta amarela'],extra=cenP,escala=10)
d=ImageDraw.Draw(A); d.rectangle([0,0,250,50],fill=(90,110,80)); d.text((10,4),'antes',fill='white',font=g._f(38))
# ---- estalactites: 3 caminhos, montadas em coluna (de cima p/ baixo: base, middle, frustum, tip)
ns=['base','middle','frustum','tip']
def repinta(a, rugas=0.0):
    a=a.copy(); m=a[...,3]>127; L,_,_=g.lch(a)
    q0,q1=np.percentile(L[m],3),np.percentile(L[m],97); Ln=.68+(np.clip(L,q0,q1)-q0)/(q1-q0+1e-6)*(.885-.68)
    if rugas: Ln=Ln+(Lb-Lb.mean())*rugas
    o=bege(sem_iguais(pinta(grao(Ln))),cla); o[...,3]=np.where(m,255,0); return o
def coluna(fonte, dirc, rugas=0):
    pegar=(lambda n: g.vanilla(f'block/sulfur_spike_{dirc}_{n}','26.2')) if fonte=='v' else (lambda n: g.abrir(g.caminho(f'block/pointed_dripstone_{dirc}_{n}')))
    ts={n:repinta(pegar(n),rugas) for n in ns}
    ordem=['base','middle','frustum','tip'] if dirc=='down' else ['tip','frustum','middle','base']
    return ts,ordem
def montar(op):
    im=Image.new('RGBA',(16*2+8,16*4),(0,0,0,0))
    for j,dirc in enumerate(['down','up']):
        ts,ordem=coluna(*op[:1],dirc,*op[1:]) if False else coluna(op[0],dirc,op[1])
        for k,n in enumerate(ordem): t=g._img(ts[n]); im.paste(t,(j*24,k*16),t)
        for n in ns: g._img(ts[n]).save(OUT+f'espinho_{op[2]}_{dirc}_{n}.png')
    fundo=Image.new('RGBA',im.size,(150,190,230,255)); fundo.alpha_composite(im); return fundo.resize((im.width*5,im.height*5),Image.NEAREST)
ops=[('g',0,'1'),('v',0,'2'),('g',.8,'3')]
cols=[montar(o) for o in ops]
B=Image.new('RGB',(3*260+20,cols[0].height+70),(90,110,80)); d=ImageDraw.Draw(B)
for i,(c,nm) in enumerate(zip(cols,['coluna lisa GM','cacho de cristais','coluna GM + manchas'])):
    B.paste(c,(10+i*260,60)); d.text((10+i*260,4),str(i+1),fill='white',font=g._f(38)); d.text((50+i*260,18),nm,fill=(235,235,220),font=g._f(18))
d.text((10,B.height-14),'',fill='white')
W=Image.new('RGB',(max(A.width,B.width),A.height+B.height+20),(90,110,80)); W.paste(A,(0,0))
dd=ImageDraw.Draw(W); dd.line([0,A.height+8,W.width,A.height+8],fill=(200,200,180),width=3); W.paste(B,(0,A.height+20))
W.save(OUT+'potente3-espinhos1.png')
