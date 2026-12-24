"""Cristal de gelo reto, em pe, com ponta (32 a 34). Rodar de dentro do repositorio."""
import sys; sys.path[:0]=['tools/gelo']; sys.dont_write_bytecode=True
from rodada9 import *
def reto(lista,seed=6):
    """lista de (coluna da esquerda, larguras da ponta ate o corpo, linha do topo, faces 2 ou 3, tom). Sempre em pe e simetrico"""
    t=np.zeros((16,16,4)); R=np.random.default_rng(seed)
    for x0,ls,y0,fc,tom in lista:
        W_=ls[-1]
        for y in range(y0,16):
            k=y-y0; w=ls[min(k,len(ls)-1)]; a=x0+(W_-w)//2; ponta=k<len(ls)-1
            for i in range(w):
                x=a+i; u=(x-x0+.5)/W_
                if fc==2: L=.94 if u<=.5 else .815
                else: L=.955 if u<.27 else .885 if u<.73 else .80
                if ponta: L+=.02
                L+=tom-.05*(y-y0)/(16-y0)+R.normal(0,.005)
                if k==0: L=.97
                t[y,x]=[*c_(GL if L>.90 else ICE,min(L,.975)),255]
    return img(t)
S10={32:('um só, fininho',lambda:reto([(5,[1,1,1,3,3,5],0,2,0)])),
 33:('um só, encorpado',lambda:reto([(4,[1,1,3,3,5,5,7],0,3,0)])),
 34:('um alto e um baixinho',lambda:reto([(10,[1,1,3,3],8,2,-.015),(3,[1,1,3,3,5,5,7],0,3,0)]))}
if __name__=='__main__':
    ft=lambda s:ImageFont.truetype(FONTE,s); o=Image.new('RGB',(1720,600),(58,66,78)); d=ImageDraw.Draw(o); T=lambda x,y,s,f=26:d.text((x,y),s,font=ft(f),fill='white')
    cel=lambda im,x,y,e:(lambda q:o.paste(q,(x,y),q))(im.resize((im.width*e,im.height*e),0))
    T(24,26,'nosso citrino'); cel(Image.open(T_+'block/amethyst_cluster.png').convert('RGBA'),24,80,14)
    neve=Image.open(T_+'block/snow.png').convert('RGBA'); gc=Image.open(T_+'block/packed_ice.png').convert('RGBA')
    for k,(n,(t,f)) in enumerate(S10.items()):
        x=330+k*460; i=f(); i.save(f'/mnt/project-files/gelo/cristal/ice_crystal-{n}.png'); T(x,8,str(n),48); T(x+75,26,t); cel(i,x,80,20)
        d.rectangle((x,440,x+84,524),fill=(139,139,139)); cel(i,x+10,450,4)
        for q in range(4): cel(gc if q in(1,2) else neve,x+110+q*64,510,4)
        cel(i,x+110,446,4); cel(i,x+238,446,4)
    o.save('/mnt/project-files/gelo/cristal-rodada10.png')
