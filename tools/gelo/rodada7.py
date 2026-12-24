"""Picole 24 (o 16 com cabo menor, corpo maior e grao) e cristal de gelo primo do citrino (25 a 27). Rodar de dentro do repositorio."""
import sys; sys.path[:0]=['tools/gelo']; sys.dont_write_bytecode=True
from rodada6 import *
LV_={'I':(GL,.965),'i':(ICE,.885),'j':(ICE,.81),'b':(ICE,.715),'m':(MD,.72),'M':(MD,.60)}
PIC2=['.....IIIIIIi......','...IIIiiiiiiij....','..IIiiiiiiiiijj...','..IiiiiiiiiiijjbX.','..IiiIiiiIiiijjb..','..IiiIiiiIiiijjb..','..IiiIiiiIiiijjb..','..IiiIiiiIiiijjb..','..IiiIiiiIiiijjb..','..IiiiiiiIiiijjb..','..Iiiiiiiiiiijjb..','..iiiiiiiiiijjjb..','..jijjijjjjjjbbb..','..bjbjjbjjbjbb.b..','..b..bmmmMb.b..b..','......mmmM..b.....','..b...mmmM.....b..','.......mM.........']
def pic24():
    t=np.zeros((18,18,4)); R=np.random.default_rng(8)
    for j,l in enumerate(PIC2):
        l=l.replace('X','.')
        for i,k in enumerate(l):
            if k=='.': continue
            p,L=LV_[k]; L+=R.normal(0,.007)
            if k in'ij': L-=.045*(i-3)/11+.035*(j/12)-.02          # degrade: clareia em cima a esquerda, escurece embaixo a direita
            if k=='I': L-=.03*(j/12)
            t[j,i]=[*c_(p,L),255]
    return img(t)
def prismas(lista,neve,seed=5):
    """lista de (xbase, ybase, xponta, yponta, meia largura, tom), de tras para a frente. Tres faces: clara, media e escura, como o citrino; ponta chanfrada"""
    t=np.zeros((16,16,4)); R=np.random.default_rng(seed)
    for xb,yb,xp,yp,hw,tom in lista:
        d=np.array([xp-xb,yp-yb]); n=np.hypot(*d); d=d/n; q=np.array([-d[1],d[0]]); q=q if q[0]>0 else -q; te=hw*1.5
        for y in range(16):
            for x in range(16):
                r=np.array([x+.5-xb,y+.5-yb]); v=r@d; u=r@q/hw
                if v<-1.5 or v>n: continue
                w=min(1,(n-v)/te*.85+.15)
                if abs(u)>w+.02: continue
                s=u/w; L=.945 if s<-.38 else .875 if s<.36 else .785
                if n-v<te: L+=.035
                L+=tom-.07*max(0,1-v/(n*.6)); L+=R.normal(0,.007)
                if n-v<1.15: L=.975
                t[y,x]=[*c_(GL if L>.90 else ICE,min(L,.98)),255]
    for x,y in neve: t[y,x]=[*c_(SN,.965+R.normal(0,.012)),255]
    return img(t)
CR={25:('um grandão tombado',lambda:prismas([(12,15.5,14.6,9.2,1.5,-.04),(6.4,16,10.6,.4,2.7,0),(4.6,16,1.6,7.6,1.8,.0),(10.6,16,12.4,11.2,1.3,.02)],[(2,15),(3,15),(4,15),(7,15),(8,15),(12,15),(13,15),(3,14)])),
 26:('leque aberto',lambda:prismas([(6.4,15.5,3.4,3.2,1.6,-.045),(9.6,15.5,12.8,3.0,1.6,-.045),(5.6,15.8,.6,8.6,1.5,.0),(10.4,15.8,15.4,8.6,1.5,-.015),(8,16,8,.2,2.2,.01),(8,16.5,5.2,10.6,1.1,.03),(8.4,16.5,11,10.8,1.1,.02)],[(6,15),(7,15),(8,15),(9,15)])),
 27:('duplinha cruzada',lambda:prismas([(4.2,16,12.2,2.2,2.2,-.04),(11.4,16,4.2,.6,2.4,.0),(2.4,16,1.2,11.2,1.2,.01),(13.8,16,14.8,11.8,1.1,.01)],[(1,15),(2,15),(5,15),(6,15),(9,15),(10,15),(13,15)]))}
if __name__=='__main__':
    ft=lambda s:ImageFont.truetype(FONTE,s); W=1720; o=Image.new('RGB',(W,1010),(74,96,112)); d=ImageDraw.Draw(o); d.rectangle((0,410,W,1010),fill=(58,66,78)); T=lambda x,y,s,f=26:d.text((x,y),s,font=ft(f),fill='white')
    cel=lambda im,x,y,e:(lambda q:o.paste(q,(x,y),q))(im.resize((im.width*e,im.height*e),0)); fundo=lambda x,y,s,c:d.rectangle((x,y,x+s,y+s),fill=c); CL,ES=(198,198,198),(43,43,43)
    def icone(i,x): fundo(x,80,300,CL); cel(i,x+6,86,16); fundo(x+312,80,96,CL); cel(i,x+324,92,4); fundo(x+312,186,96,ES); cel(i,x+324,198,4)
    T(330,26,'16, o anterior'); icone(ic(PICO),330); i=pic24(); i.save(E_+'freezing-24.png'); T(860,8,'24',48); T(935,26,'cabo menor, picolé maior, grão ajustado'); icone(i,860)
    T(24,430,'nosso citrino'); cel(Image.open(T_+'block/amethyst_cluster.png').convert('RGBA'),24,480,12); T(24,700,'nosso pingente')
    for k,n in enumerate(('base','tip')): cel(Image.open(f'proximas/26.4/{T_}block/icicle_{n}.png').convert('RGBA'),24,745+k*128,8)
    neve=Image.open(T_+'block/snow.png').convert('RGBA'); gc=Image.open(T_+'block/packed_ice.png').convert('RGBA')
    for k,(n,(t,f)) in enumerate(CR.items()):
        x=330+k*460; i=f(); i.save(f'/mnt/project-files/gelo/cristal/ice_crystal-{n}.png'); T(x,418,str(n),48); T(x+75,436,t); cel(i,x,490,20)
        fundo(x,850,84,(139,139,139)); cel(i,x+10,860,4)
        for q in range(4): cel(gc if q in(1,2) else neve,x+110+q*64,920,4)
        cel(i,x+110,856,4); cel(i,x+238,856,4)
    o.save('/mnt/project-files/gelo/picole-e-cristal-rodada7.png')
