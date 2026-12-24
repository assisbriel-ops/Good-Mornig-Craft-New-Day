"""Rodada 3: 8 pinguim sem neve, 9 e 10 cubo de gelo no lugar da bola. Rodar de dentro do repositorio."""
import sys; sys.path.insert(0,'/mnt/project-files/gelo/zumbi-congelado'); sys.dont_write_bytecode=True
from bebe1 import *
def limpo():
    s=Pele(12); inteiro(s,'cabeca','P')
    s.faixa('cabeca',['.'*6+l+'.'*12 for l in('PPPPPP','PPPPPP','dWPPWd','xPPPPx','PPDDPP','PPPPPP')])
    s.tampa('chapeu',['LLLLLL']*5+['LLYYLL'])
    s.faixa('chapeu',['LLLLLL LUYYUL LLLLLL LLLLLL','LLLLLL U.yy.U LLLLLL LLLLLL']+['LLLLLL U....U LLLLLL LLLLLL']*3+['LLLLLL UUUUUU LLLLLL LLLLLL'])
    s.tampa('chapeu',['LLLLLL']*5+['UUUUUU'],True)
    inteiro(s,'corpo','L'); s.faixa('corpo',['LL LUUL LL LLLL','LL UUUU LL LLLL','LL UUUU LL LLLL','LL UUUU LL LLLL','LL LUUL LL LLLL'])
    for p in('bracoD','bracoE'): inteiro(s,p,'L')
    for p in('pernaD','pernaE'): inteiro(s,p,'L'); s.faixa(p,['LL LL LL LL','LL UU LL LL','YY YY YY YY','yy YY yy yy']); s.tampa(p,['yy']*2,True)
    return img(s.pinta())
v='.'*16
QUINA=[v,v,'......4444......','....44666644....','..445555556644..','..664455554466..','..336644446622..','..344466662221..','..345446622321..','..345546623321..','..345546623321..','..344446622221..','..233346622211..','....23362211....','......2311......',v]
DEITADO=[v,v,v,'....55555555....','...5666666653...','..555555555322..','..466444443221..','..464444443221..','..444445443221..','..444455443221..','..344444433221..','..344444363211..','..33333333211...','...222222211....',v,v]
if __name__=='__main__':
    im={8:limpo(),9:item(QUINA),10:item(DEITADO)}; im[8].save(OUT+'frostbite_baby-8.png')
    for n in(9,10): im[n].save(f'{OUTB}ice_ball-{n}.png')
    ft=lambda s:ImageFont.truetype(FONTE,s); W=1700; o=Image.new('RGB',(W,680),(74,96,112)); d=ImageDraw.Draw(o); d.rectangle((800,0,W,680),fill=(92,112,96))
    cola=lambda m,x,b:o.paste(m,(int(x-m.width/2),int(b-m.height)),m); T=lambda x,y,s,f=26:d.text((x,y),s,font=ft(f),fill='white')
    def b(i,br,y,p,e):
        i=i.copy(); [i.paste((0,0,0,0),q) for q in((9,3,21,9),(3,9,9,15),(15,9,27,15))]; return render(i,ZUMBINHO(br),y,p,e)
    pai=Image.open(OUT+'frostbite-2.png'),Image.open(OUT+'frostbite_outer_layer-2.png')
    T(24,8,'8',48); T(70,26,'pinguim, sem neve'); cola(b(im[8],0,32,18,27),200,640); cola(b(im[8],0,0,8,14),420,330); cola(b(im[8],-1.45,40,15,13),440,640); cola(b(im[8],0,212,18,13),590,330); cola(V(pai,0,32,15,10),660,640)
    gm=Image.open(T_+'item/snowball.png').convert('RGBA')
    def sl(i,x,y,e): d.rectangle((x-e,y-e,x+17*e,y+17*e),fill=(139,139,139)); q=i.resize((16*e,16*e),0); o.paste(q,(x,y),q)
    for n,x,t in((9,800,'cubo de quina'),(10,1250,'cubo derretendo')):
        T(x+24,8,str(n),48); T(x+(70 if n<10 else 98),26,t); sl(im[n],x+50,100,20); sl(gm,x+50,500,5); sl(im[n],x+145,500,5); q=im[n].resize((96,96),0); o.paste(q,(x+270,490),q)
    o.save('/mnt/project-files/gelo/pinguim-e-cubo-rodada3.png')
