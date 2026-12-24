# Prateleiras, rodada 2: um modelo por madeira. 4 carvalho, 5 pinheiro, 6 betula. Rodar na raiz do repo.
from prat1 import *; from prat1 import _f,_img
def cabana(m,s=101):                        # pinheiro: tabuas em pe ao fundo, maos francesas grossas, cavilhas de madeira
    V,F=base(s);regua(V,0,s+2);regua(V,12,s+3)
    def fundo(y,x,sd):
        V[y:y+8,x:x+16]=.30+grao(8,16,sd,False)*.9
        for k in(3,8,12): V[y:y+8,x+k]=.10+grao(8,1,sd+k,False)[:,0]*.8;V[y:y+8,x+k+1]+=.07
        V[y,x:x+16]-=.28;V[y+1,x:x+16]-=.12
    def mao(y,x,dir,sd):
        g=grao(8,16,sd,False)
        for j,n in enumerate((4,3,2,2,1,1,1,1)):
            for i in range(n):
                X=x+(i if dir>0 else 15-i);V[y+j,X]=.86+g[j,i]-(.18 if i==n-1 else 0)
            X=x+(n if dir>0 else 15-n);V[y+j,X]-=.14
    fundo(4,0,s+4);mao(4,0,1,s+5);mao(4,0,-1,s+6)
    for k,(y,x,a,b) in enumerate(LIG):
        fundo(y,x,s+9+k)
        if a: mao(y,x,1,s+15)
        if b==15: mao(y,x,-1,s+16)
    for y in(1,13):
        for x in(1,14): V[y+1,x]=.12
    o=pinta(V,m,F);cl=tab('oak')[...,:3];cl=cl[cl.sum(-1)>=np.quantile(cl.sum(-1),.9)].mean(0)   # cavilha na luz da tabua de carvalho
    for y in(1,13):
        for x in(1,14): o[y,x,:3]=cl
    return o
def arcos(m,s=131):                         # betula: tres arquinhos claros, com o contorno mais iluminado
    V,F=base(s);regua(V,0,s+2);regua(V,12,s+3);V[3,:16]+=.2
    V[4:12,:16]=.62+grao(8,16,s+4,False)*.8
    for i,x in enumerate((1,6,11)):
        vao(V,F,4,x,x+4,8,s+5+i)
        for X in(x,x+3): F[4,X]=False;V[4,X]=.66;V[5,X]-=.12
    for x in(0,5,10): V[5:12,x]+=.12
    V[11,[0,5,10,15]]-=.14
    for k,(y,x,a,b) in enumerate(LIG):
        V[y:y+8,x:x+16]=.62+grao(8,16,s+9+k,False)*.8;vao(V,F,y,x+a,x+b,8,s+14+k)
        for lado,cond in((1,a),(14,b==15)):
            if cond:
                d=1 if lado==1 else -1
                for yy,xx in((0,0),(0,1),(1,0)): F[y+yy,x+lado+d*xx]=False;V[y+yy,x+lado+d*xx]=.66
    return pinta(V,m,F)
MOD=[('4 · Carvalho','caixote pregado, como o alçapão','oak',caixote),('5 · Pinheiro','cabana, com apoio grosso e cavilha','spruce',cabana),('6 · Bétula','três arquinhos claros','birch',arcos)]
if __name__=='__main__':
    C=470;P=Image.new('RGB',(C*3+20,1240),(90,112,80));d=ImageDraw.Draw(P)
    for i,(n,s,m,f) in enumerate(MOD):
        X=10+i*C;d.text((X+10,14),n,font=_f(28),fill='white');d.text((X+10,52),s,font=_f(18),fill='#E3E8DA')
        a=f(m);_img(a).save(OUT+f'{m}-{i+4}.png');t=busca({m:a,'P'+m:tab(m)});w=parede(m,-16,32,-16,32)
        P.paste(render(modelo(m),t,24,10,19,450,centro=(8,8,12)),(X,80))
        cr=(10,110,450,370);v=dict(guinada=18,altura=9,esc=8.6,lado=460,centro=(8,8,14))
        P.paste(render(w+modelo(m,('book','','potion'),16)+modelo(m,('apple','clock_00','bread'),0)+modelo(m,('','honey_bottle',''),-16),t,**v).crop(cr),(X+10,580))
        P.paste(render(w+modelo(m,('iron_pickaxe','iron_axe','iron_shovel'),16,'left')+modelo(m,('iron_sword','','bow'),0,'center')+modelo(m,('carrot','apple','bread'),-16,'right'),t,**v).crop(cr),(X+10,930))
        q=a[:16,:16,:3];e=np.zeros((16,16),bool)
        for ax in(0,1):
            for k in(1,-1): e|=(q==np.roll(q,k,ax)).all(-1)
        print(n,'iguais %.0f%%'%(e.mean()*100))
    for y,s in((548,'Na parede de tábuas, com itens'),(898,'Ligadas com redstone, viram uma só')): d.text((20,y),s,font=_f(20),fill='#FFE08A')
    P.save(OUT+'prateleira-rodada2.png')
