"""Cristal de gelo simples, poucas pontas (28 a 30). Rodar de dentro do repositorio."""
import sys; sys.path[:0]=['tools/gelo']; sys.dont_write_bytecode=True
from rodada7 import *
def gema(lista,seed=6):
    """lista de (xbase, xponta, topo, meia largura, onde comeca a ponta 0..1, tom), de tras para a frente. So duas faces, clara e escura, com quina limpa e degrade macio"""
    t=np.zeros((16,16,4)); R=np.random.default_rng(seed)
    for xb,xp,y0,hw,pt,tom in lista:
        for y in range(y0,16):
            v=(y+.5-y0)/(16-y0); w=hw*(v/pt if v<pt else 1-.22*(v-pt)/(1-pt)); w=max(w,.5); c=xp+(xb-xp)*v; q=c+hw*.18
            for x in range(16):
                if abs(x+.5-c)>w: continue
                L=(.945 if x+.5<q else .815)-.05*v+tom+R.normal(0,.005)
                if y-y0<1: L=.97
                t[y,x]=[*c_(GL if L>.90 else ICE,min(L,.975)),255]
    return img(t)
S8={28:('um só, inclinado',lambda:gema([(6.6,10.4,0,3.6,.42,0)])),
 29:('dois, em V',lambda:gema([(10.2,13.5,6,2.3,.5,-.02),(6.2,4.6,0,3.3,.42,0)])),
 30:('três, baixinhos',lambda:gema([(3.6,1.4,8,2.1,.55,-.015),(12.6,14.6,9,2.0,.55,-.015),(8,8.4,3,3.6,.5,0)]))}
if __name__=='__main__':
    ft=lambda s:ImageFont.truetype(FONTE,s); W=1720; o=Image.new('RGB',(W,600),(58,66,78)); d=ImageDraw.Draw(o); T=lambda x,y,s,f=26:d.text((x,y),s,font=ft(f),fill='white')
    cel=lambda im,x,y,e:(lambda q:o.paste(q,(x,y),q))(im.resize((im.width*e,im.height*e),0))
    T(24,26,'nosso citrino'); cel(Image.open(T_+'block/amethyst_cluster.png').convert('RGBA'),24,80,14)
    neve=Image.open(T_+'block/snow.png').convert('RGBA'); gc=Image.open(T_+'block/packed_ice.png').convert('RGBA')
    for k,(n,(t,f)) in enumerate(S8.items()):
        x=330+k*460; i=f(); i.save(f'/mnt/project-files/gelo/cristal/ice_crystal-{n}.png'); T(x,8,str(n),48); T(x+75,26,t); cel(i,x,80,20)
        d.rectangle((x,440,x+84,524),fill=(139,139,139)); cel(i,x+10,450,4)
        for q in range(4): cel(gc if q in(1,2) else neve,x+110+q*64,510,4)
        cel(i,x+110,446,4); cel(i,x+238,446,4)
    o.save('/mnt/project-files/gelo/cristal-rodada8.png')
