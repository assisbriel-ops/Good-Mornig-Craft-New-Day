"""Bebe do zumbi congelado (4 igual ao pai, 5 pijama de pinguim) e bola de gelo (6 lisa, 7 pedra de gelo). Rodar de dentro do repositorio."""
import sys; sys.path.insert(0,'/mnt/project-files/gelo/zumbi-congelado'); sys.dont_write_bytecode=True
import frost1 as F1; from frost1 import *
OUTB='/mnt/project-files/gelo/bola-de-gelo/'; os.makedirs(OUTB,exist_ok=True)
F1.UV.clear(); F1.UV.update(cabeca=(3,3,6,6,6),chapeu=(35,3,6,6,6),corpo=(16,16,4,5,2),bracoD=(36,16,2,5,2),bracoE=(28,16,2,5,2),pernaD=(8,16,2,4,2),pernaE=(0,16,2,4,2))
M.update(L=(LP,.30,.010),l=(LP,.25,.008),Y=(AMB,.74,.012),y=(AMB,.64,.012),U=(LB,.90,.012))
M['x']=(NAR,.68,.008)
def igual():
    s=Pele(11); inteiro(s,'cabeca','P')
    s.faixa('cabeca',['.'*6+l+'.'*12 for l in('PPPPPP','BBBBBB','BAaBWp','BBBBBB','xPXXPx','PPPPPP')])
    s.tampa('chapeu',['VVVVVV','VVNNVV','VNNNNV','NNNNNN','FNNNNF','FFfFFf'])
    s.faixa('chapeu',['VVVVfF FFfFFf FfVVVV VVVVVV','VVVVFf f....F fFVVVV VVVVVV','VVVVfF F....f FfVVVV VVVVVV','VVVVFF f....F FFVVVV VVVVVV','VVVVfF F....f fFVVVV VVVVVV','VVVVFf fFFfFF FfVVVV VVVVVV'])
    s.cai('chapeu',[1,1,2,1,0,0]+[0]*6+[0,0,2,1,2,1]+[1,0,1,2,1,0],'N','n'); s.tampa('chapeu',['VVVVVV']*5+['FfFFfF'],True)
    inteiro(s,'corpo','V'); s.faixa('corpo',['VV FfFF VV FFfF','vv vvEv vv vvvv','VV VVEV VV VVVV','vv vvEv vv vvvv','fF FFfF fF FfFF'])
    for p in('bracoD','bracoE'): inteiro(s,p,'V'); s.faixa(p,['NN NN NN NN','VN NV VV NV','vv vv vv vv','FF fF FF fF','EE EE EE EE']); s.tampa(p,['NN']*2); s.tampa(p,['EE']*2,True)
    for p in('pernaD','pernaE'): inteiro(s,p,'C'); s.faixa(p,['CC CC CC CC','fF Ff FF fF','EN EE NE EE','NN NN NN NN']); s.tampa(p,['nn']*2,True)
    return img(s.pinta())
def pinguim():
    s=Pele(12); inteiro(s,'cabeca','P')
    s.faixa('cabeca',['.'*6+l+'.'*12 for l in('PPPPPP','PPPPPP','dWPPWd','xPPPPx','PPDDPP','PPPPPP')])
    s.tampa('chapeu',['LLLLLL','LLNNLL','LNNNNL','LLNNLL','LLLLLL','LLYYLL'])
    s.faixa('chapeu',['LLLLLL LUYYUL LLLLLL LLLLLL','LLLLLL U.yy.U LLLLLL LLLLLL','LLLLLL U....U LLLLLL LLLLLL','LLLLLL U....U LLLLLL LLLLLL','LLLLLL U....U LLLLLL LLLLLL','LLLLLL UUUUUU LLLLLL LLLLLL'])
    s.tampa('chapeu',['LLLLLL']*5+['UUUUUU'],True); s.cai('chapeu',[1,2,1,0,1,0]+[0]*6+[0,1,0,2,1,1]+[1,2,1,1,0,1],'N','n')
    inteiro(s,'corpo','L'); s.faixa('corpo',['LL LUUL LL LLLL','LL UUUU LL LLLL','LL UUUU LL LLLL','LL UUUU LL LLLL','LL LUUL LL LLLL'])
    for p in('bracoD','bracoE'): inteiro(s,p,'L'); s.faixa(p,['NN NN NN NN','LN NL LL NL','LL LL LL LL','LL LL LL LL','LL LL LL LL']); s.tampa(p,['NN']*2)
    for p in('pernaD','pernaE'): inteiro(s,p,'L'); s.faixa(p,['LL LL LL LL','LL UU LL LL','YY YY YY YY','yN NY Ny yN']); s.tampa(p,['yy']*2,True)
    return img(s.pinta())
# ---------------------------------------------------------------- bola de gelo
def cor(p,L,R): o=np.argsort(abs(p[:,0]-L))[:4]; c=p[R.choice(o)].copy(); c[0]=L; return np.clip(rgb(c[None])[0],0,255)
NIV={'0':(ICE,.60),'1':(ICE,.67),'2':(ICE,.74),'3':(ICE,.80),'4':(ICE,.86),'5':(GL,.92),'6':(GL,.97),'c':(ICE,.63)}
def item(linhas,seed=3):
    t=np.zeros((16,16,4)); R=np.random.default_rng(seed); assert len(linhas)==16
    for j,l in enumerate(linhas):
        assert len(l)==16,(j,l)
        for i,k in enumerate(l):
            if k=='.': continue
            p,L=NIV[k]; t[j,i]=[*cor(p,L+R.normal(0,.008),R),255]
    return img(t)
LISA=['.'*16]*3+['.....4444.......','...44555543.....','...45665543.....','..4566555432....','..4565554432....','..4555544322....','..3554443321....','..3444433221....','...33332231.....','...22222110.....','.....1110.......']+['.'*16]*2
PEDRA=['.'*16]*2+['......4455......','....4556654.....','...455666544....','..45566655442...','..34556554432...','..33455544322...','..333344c3222...','..23333c33221...','..222cc3c2211...','...22c22c2111...','...1222221110...','.....111110.....']+['.'*16]*2
OB={4:('entity',igual,'igual ao pai'),5:('entity',pinguim,'pijama de pinguim'),6:('item',lambda:item(LISA),'lisa, de vidro'),7:('item',lambda:item(PEDRA),'pedra de gelo, trincada')}
if __name__=='__main__':
    im={n:f() for n,(_,f,_) in OB.items()}
    for n in(4,5): im[n].save(f'{OUT}frostbite_baby-{n}.png')
    for n in(6,7): im[n].save(f'{OUTB}ice_ball-{n}.png')
    ft=lambda s:ImageFont.truetype(FONTE,s); W=1700; o=Image.new('RGB',(W,1130),(74,96,112)); d=ImageDraw.Draw(o); d.rectangle((0,0,360,1130),fill=(62,82,97)); d.rectangle((0,660,W,1130),fill=(92,112,96)); d.rectangle((0,660,360,1130),fill=(78,97,82))
    cola=lambda m,x,b:o.paste(m,(int(x-m.width/2),int(b-m.height)),m); T=lambda x,y,s,f=26:d.text((x,y),s,font=ft(f),fill='white')
    pai=Image.open(OUT+'frostbite-2.png'),Image.open(OUT+'frostbite_outer_layer-2.png'); jb=Image.open(J+'frostbite_baby.png').convert('RGBA')
    
    def b(i,br,y,p,e):                                   # previa: some a cabeca escondida dentro do capuz
        i=i.copy()
        if i.getpixel((42,4))[3]: i.paste((0,0,0,0),(9,3,21,9)); i.paste((0,0,0,0),(3,9,9,15)); i.paste((0,0,0,0),(15,9,27,15))
        return render(i,ZUMBINHO(br),y,p,e)
    T(20,22,'o pai (aprovado)'); cola(V(pai,0,32,15,10),110,400); T(20,440,'bebê do jogo'); cola(b(jb,0,32,18,11),255,640)
    for n,x in((4,360),(5,1030)):
        T(x+24,8,str(n),48); T(x+70,26,OB[n][2]); cola(b(im[n],0,32,18,27),x+215,630); cola(b(im[n],0,0,8,14),x+510,230); cola(b(im[n],-1.45,40,15,13),x+455,430); cola(b(im[n],0,212,18,12),x+590,560)
    gm=Image.open(T_+'item/snowball.png').convert('RGBA'); ji=Image.open('/tmp/mc/jar/assets/minecraft/textures/item/ice_ball.png').convert('RGBA'); slot=(139,139,139)
    def sl(i,x,y,e): d.rectangle((x-e,y-e,x+17*e,y+17*e),fill=slot); q=i.resize((16*e,16*e),0); o.paste(q,(x,y),q)
    T(20,680,'bola do jogo'); sl(ji,40,730,8); T(20,890,'bola de neve da GM'); sl(gm,40,940,8)
    for n,x in((6,360),(7,1030)):
        T(x+24,668,str(n),48); T(x+70,686,OB[n][2]); sl(im[n],x+50,760,20); sl(gm,x+430,780,4); sl(im[n],x+506,780,4); q=im[n].resize((96,96),0)
        for k,(a,c) in enumerate(((430,900),(530,940))): o.paste(q,(x+a,c),q)
    o.save('/mnt/project-files/gelo/bebe-e-bola-rodada2.png')
