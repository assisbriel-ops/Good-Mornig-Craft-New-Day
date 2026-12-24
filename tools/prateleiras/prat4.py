# Prateleiras, rodada 4: 7 selva, 8 acacia, 9 carvalho escuro. Rodar na raiz do repo. "salvar" grava em proximas/1.21.9.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from prat3 import *; from prat1 import _f,_img
LADOS=((16,16,18),(29,31,29))                       # comeco, coluna de tras, coluna da frente
def rampa_de(arq,a=0,b=1):                          # tons claros->escuros de outra peca da GM
    l=oklab(abrir(B_+arq)[:16,:16,:3]).reshape(-1,3);al=abrir(B_+arq)[:16,:16,3].reshape(-1)>127;l=l[al];l=l[np.argsort(l[:,0])];n=len(l)
    l=l[int(a*n):int(b*n)];return np.array([p.mean(0) for p in np.array_split(l,8)])
def cor(q,v): 
    v=np.clip(v,0,1);x=np.linspace(0,1,len(q));return np.clip(np.rint(rgb(np.stack([np.interp(v,x,q[:,i]) for i in range(3)],-1))),0,255)
def palha(m,s=201):                                 # selva: esteira trancada ao fundo, cantos amarrados com palha
    V,F=base_lat('liso')(s);regua(V,0,s+2);regua(V,12,s+3);V[4:12,:16]=.58+grao(8,16,s+4,False)
    q=rampa_de('jungle_trapdoor.png',.30,.97);W=np.full((32,32),np.nan);r=np.random.default_rng(s)
    def esteira(y,x,x0,x1):
        for j in range(8):
            for i in range(x0,x1):
                a=((x+i)//2+j//2)%2                  # trama 2x2: ora a fita deitada por cima, ora a em pe
                v=(.62 if a else .24)+(.12 if (a and j%2==0) else -.10 if a else (.10 if i%2==0 else -.10))
                v+=-.30 if j==0 else -.12 if j==1 else 0
                W[y+j,x+i]=v+r.normal(0,.035)
    esteira(4,0,1,15)
    for k,(y,x,a,b) in enumerate(LIG): V[y:y+8,x:x+16]=.58+grao(8,16,s+9+k,False);esteira(y,x,a,b)
    def corda(y,x0,x1):
        for x in range(x0,x1):
            for j in(0,1): W[y+j,x]=(.95 if (x+j)%2 else .68)+r.normal(0,.03)
            V[y+2,x]-=.22
    for y in(1,13):
        corda(y,0,2);corda(y,14,16)
        for c0,_,_ in LADOS: corda(y,c0,c0+3)
    o=pinta(V,m,F);k=~np.isnan(W);o[k,:3]=cor(q,W[k]);return o
def veneziana(m,s=231):                             # acacia: ripas largas sobrepostas, como a porta
    V,F=base_lat('liso')(s);regua(V,0,s+2);regua(V,12,s+3)
    for y in(2,14): V[y,2:14]-=.24;V[y+1,2:14]+=(.16 if y==14 else .10)   # sulco comprido na tabua da frente
    for k,(c0,t,f) in enumerate(LADOS):
        V[:16,c0:c0+3]=.62+grao(16,3,s+70+k);V[0,c0:c0+3]+=.2
        for y in(5,12): V[y,c0:c0+3]=.10+grao(1,3,s+75+y)[0]*.5;V[(y+1)%16,c0:c0+3]+=.14
        V[15,c0:c0+3]-=.2;V[:16,t]-=.06
    def ripas(y,x,sd):
        V[y:y+8,x:x+16]=.36+grao(8,16,sd)*1.1
        for j in(1,4,7): V[y+j,x:x+16]+=.24                 # luz na dobra de cada ripa
        for j in(0,3,6): V[y+j,x:x+16]=.04+np.random.default_rng(sd+j).normal(0,.05,16)
    ripas(4,0,s+4)
    for x,q_ in((0,.68),(15,.60)): V[4:12,x]=q_+grao(8,1,s+6+x,False)[:,0]
    for k,(y,x,a,b) in enumerate(LIG):
        ripas(y,x,s+9+k)
        if a: V[y:y+8,x]=.66+grao(8,1,s+20,False)[:,0]
        if b==15: V[y:y+8,x+15]=.60+grao(8,1,s+21,False)[:,0]
    return pinta(V,m,F)
def moldura(m,s=261):                               # carvalho escuro: cornija em degraus e tres vaos entre colunas
    V,F=base_lat('liso')(s);regua(V,0,s+2);regua(V,12,s+3)
    V[0,:16]=.98+grao(1,16,s)[0]*.4;V[1,:16]=.62+grao(1,16,s+1)[0];V[2,:16]=.84+grao(1,16,s+30)[0]*.7;V[3,:16]=.30+grao(1,16,s+31)[0]*.8
    V[12,:16]=.95+grao(1,16,s+32)[0]*.4;V[13,:16]=.34+grao(1,16,s+33)[0]*.8;V[14,:16]=.76+grao(1,16,s+34)[0]
    V[4:12,:16]=.80+grao(8,16,s+4,False)*.9
    for i,x in enumerate((1,6,11)):
        vao(V,F,4,x,x+4,8,s+5+i)
        for X in(x,x+3):
            for y,v in((4,.90),(11,.86)): F[y,X]=False;V[y,X]=v+grao(1,1,s+X+y)[0,0]
            V[5,X]-=.15
    for k,(y,x,a,b) in enumerate(LIG):
        V[y:y+8,x:x+16]=.80+grao(8,16,s+9+k,False)*.9;vao(V,F,y,x+a,x+b,8,s+14+k)
        for X,c in((1,a),(14,b==15)):
            if c:
                for j in(0,7): F[y+j,x+X]=False;V[y+j,x+X]=.88
    for k,(c0,t,f) in enumerate(LADOS):                     # almofada na lateral, acima e abaixo do tampo
        V[1:16,c0:c0+3]+=.10
        for a,b in((2,6),(13,15)):
            V[a:b,c0+1]=.06+np.random.default_rng(s+a+k).normal(0,.05,b-a);V[b-1,c0+1]=.95
    o=pinta(V,m,F);l=oklab(o[...,:3]);n=np.random.default_rng(s+90).normal(0,.012,(32,32));l[...,0]+=np.where(F,.035+n,0)   # fundo menos preto
    o[...,:3]=np.clip(np.rint(rgb(l)),0,255);return o
def prancha(MOD,arq):
    C=470;P=Image.new('RGB',(C*3+20,1165),(90,112,80));d=ImageDraw.Draw(P)
    for i,(n,s,m,f) in enumerate(MOD):
        X=10+i*C;d.text((X+10,14),n,font=_f(28),fill='white');d.text((X+10,52),s,font=_f(18),fill='#E3E8DA')
        a=f(m);_img(a).save(OUT+f'{m}-{n.split()[0]}.png');t=busca({m:a,'P'+m:tab(m)});w=parede(m,-16,32,-16,32)
        if 'salvar' in sys.argv: salvar(a,'proximas/1.21.9/'+B_+m+'_shelf.png')
        P.paste(render(modelo(m),t,24,10,16,400,centro=(8,8,12)).crop((20,30,400,370)),(X,80))
        v=dict(esc=8.6,lado=460,centro=(8,8,14));cr=(10,90,450,400)
        P.paste(render(w+modelo(m,('book','','potion'),16)+modelo(m,('apple','clock_00','bread'),0)+modelo(m,('','honey_bottle',''),-16),t,34,12,**v).crop(cr),(X+10,455))
        P.paste(render(modelo(m,('iron_pickaxe','iron_axe','iron_shovel'),16,'left')+modelo(m,('iron_sword','','bow'),0,'center')+modelo(m,('carrot','apple','bread'),-16,'right'),t,18,9,**v).crop((10,130,450,330)),(X+10,795))
        for k,g in enumerate((62,-62,150)): P.paste(render(modelo(m),t,g,16,6,150,centro=(8,8,13)),(X+k*150,1010))
        for nome,q in(('frente',a[:16,:16,:3]),('costas',a[:16,16:,:3])):
            e=np.zeros((16,16),bool)
            for ax in(0,1):
                for k in(1,-1): e|=(q==np.roll(q,k,ax)).all(-1)
            print(n,nome,'iguais %.0f%%'%(e.mean()*100))
    for y,s in((428,'Na parede, com itens'),(768,'Ligadas com redstone'),(995,'Os dois lados e as costas')): d.text((20,y),s,font=_f(20),fill='#FFE08A')
    P.save(OUT+arq)
if __name__=='__main__':
    prancha([('7 · Selva','esteira de palha e canto amarrado','jungle',palha),('8 · Acácia','ripas largas sobrepostas','acacia',veneziana),('9 · Carvalho escuro','cornija e colunas, a mais nobre','dark_oak',moldura)],'prateleira-rodada4.png')
