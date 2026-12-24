# Prateleiras, rodada 3: 4, 5 e 6 com lateral propria; carvalho sem prego. Rodar na raiz do repo.
# "salvar" no fim da linha grava em proximas/1.21.9.
import prat1, prat2
from prat2 import *; from prat1 import _f,_img
VELHA=prat1.base
def base_lat(tipo):                     # lateral = colunas 16..18 (frente = 18) e 29..31 (frente = 29); vai inteira de cima a baixo
    def b(s):
        V,F=VELHA(s)
        for k,(c0,frente) in enumerate(((16,18),(29,29))):
            tras=16 if c0==16 else 31
            V[:16,c0:c0+3]=.60+grao(16,3,s+60+k,False)*1.15
            V[0,c0:c0+3]+=.20;V[15,c0:c0+3]-=.24
            V[:16,tras]-=.13;V[1:15,frente]+=.10
            if tipo=='caixote': V[3,c0:c0+3]-=.20;V[12,c0:c0+3]-=.20   # emenda das ripas de cima e de baixo
            if tipo=='cabana':
                for y in(2,14): V[y,c0+1]=.10
        return V,F
    return b
def caixote3(m):
    prat1.base=base_lat('caixote');velho=prat1.FERRO
    o=caixote(m);prat1.base=VELHA
    q=o.copy();V=grao(16,2,83,False)                     # sem prego: o canto volta a ser poste de madeira
    for y0 in(1,13):
        for x in(0,15):
            for y in(y0,y0+1): o[y,x,:3]=q[y0+2 if y0==1 else y0-1-(y-y0),x,:3]
    return ajeita(o,m)
def ajeita(o,m):                                        # luz de leve em cada pixel do canto, para nao repetir
    r=np.random.default_rng(5)
    for y in(1,2,13,14):
        for x in(0,15): 
            l=oklab(o[y,x,:3]);l[0]+=r.uniform(-.018,.018);o[y,x,:3]=np.clip(np.rint(rgb(l)),0,255)
    return o
def com(tipo,f):
    def g(m):
        prat2.base=base_lat(tipo);o=f(m);prat2.base=VELHA;return o
    return g
def cabana3(m):
    o=com('cabana',cabana)(m);cl=o[1,1,:3].copy()
    for x in(17,30):
        for y in(1,13): o[y,x,:3]=cl
    return o
arcos3=com('arcos',arcos)
FIM=[('4 · Carvalho','sem prego, canto de caixote inteiro','oak',caixote3,caixote),('5 · Pinheiro','cavilha também na lateral','spruce',cabana3,cabana),('6 · Bétula','lateral lisa, com a quina clara','birch',arcos3,arcos)]
if __name__=='__main__':
    C=470;P=Image.new('RGB',(C*3+20,1130),(90,112,80));d=ImageDraw.Draw(P)
    for i,(n,s,m,f,ant) in enumerate(FIM):
        X=10+i*C;d.text((X+10,14),n,font=_f(28),fill='white');d.text((X+10,52),s,font=_f(18),fill='#E3E8DA')
        a=f(m);b=ant(m);_img(a).save(OUT+f'{m}-final.png');t=busca({m:a,'v':b,'P'+m:tab(m)})
        if 'salvar' in sys.argv:
            p='proximas/1.21.9/'+B_;os.makedirs(p,exist_ok=True);salvar(a,p+m+'_shelf.png')
        v=dict(altura=14,esc=10.5,lado=300,centro=(8,8,13))
        for k,(fo,nm) in enumerate((('v','antes'),(m,'agora'))):
            P.paste(render(modelo(fo),t,52,**v).crop((40,20,260,280)),(X+10+k*225,110));d.text((X+20+k*225,90),nm,font=_f(18),fill='#FFE08A')
        P.paste(render(modelo(m),t,-52,**v).crop((40,20,260,280)),(X+10,410));P.paste(render(modelo(m),t,150,28,10.5,300,centro=(8,8,13)).crop((40,20,260,280)),(X+235,410))
        d.text((X+20,390),'outro lado',font=_f(18),fill='#FFE08A');d.text((X+245,390),'por trás',font=_f(18),fill='#FFE08A')
        w=parede(m,-16,32,-16,32)
        P.paste(render(w+modelo(m,('book','','potion'),16)+modelo(m,('apple','clock_00','bread'),0)+modelo(m,('','honey_bottle',''),-16),t,34,14,8.6,460,centro=(8,8,14)).crop((10,60,450,430)),(X+10,730))
        for nome,q in(('frente',a[:16,:16,:3]),('costas',a[:16,16:,:3])):
            e=np.zeros((16,16),bool)
            for ax in(0,1):
                for k in(1,-1): e|=(q==np.roll(q,k,ax)).all(-1)
            print(n,nome,'iguais %.0f%%'%(e.mean()*100))
    d.text((20,700),'Na parede, com itens',font=_f(20),fill='#FFE08A')
    P.save(OUT+'prateleira-rodada3.png')
