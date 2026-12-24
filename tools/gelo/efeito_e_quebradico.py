"""Efeito de congelamento (icones 14 a 16 e floquinhos) e gelo quebradico (17 e 18). Rodar de dentro do repositorio."""
import sys; sys.path[:0]=['tools/gelo','/mnt/project-files/bebes/piglins-zumbis','tools']; sys.dont_write_bytecode=True
from frost1 import *
E_='/mnt/project-files/gelo/efeito/'; Q_='/mnt/project-files/gelo/quebradico/'; VJ='/tmp/mc/jar/assets/minecraft/textures/'
MD=pal(T_+'block/oak_planks.png'); HAL=pal(T_+'mob_effect/strength.png')
def c_(p,L): c=p[abs(p[:,0]-L).argmin()].copy(); c[0]=L; return np.clip(rgb(c[None])[0],0,255)
CO={'w':(HAL,.96),'g':(HAL,.86),'s':(HAL,.63),'k':(HAL,.44),'r':(SANG,.50),'R':(SANG,.60),'x':(NAR,.68),'I':(GL,.97),'i':(ICE,.87),'j':(ICE,.80),'b':(ICE,.70),'B':(ICE,.58),'d':(ICE,.42),'m':(MD,.72),'M':(MD,.60),'N':(SN,.96),'n':(SN,.88)}
def ic(l):
    assert len(l)==18; t=np.zeros((18,18,4))
    for j,s in enumerate(l):
        assert len(s)==18,(j,len(s),s)
        for i,k in enumerate(s):
            if k!='.': t[j,i]=[*c_(*CO[k]),255]
    return img(t)
TERMO=['.......sss........','......swggs.......','......swwgs.......','......swwgskkk....','......swwgs.......','......swwgskk.....','......swwgs.......','..II..swwgskkk....','.IIiI.swwgs..III..','.IiiiIswwgsIIiijj.','.jiiiiswrgsiiiijb.','..jiisgrrrgsiijb..','..bjisrRrrrsijb...','..b.jsrRrrrsjb....','..b.bssrrrssb.b...','....b.sssss.b.....','....b..b..b.......','..........b.......']
CARA=['......NNNNNN......','....NNNNNNNNNN....','...NNNNNNNNNNNN...','..nNNnNNNNnNNNnN..','..niinnNNniinniij.','..iiiiinniiiiiiij.','.iiddiiiiiiddiiij.','.iiiiddiiddiiiiij.','.iiddiiiiiiddiijj.','.ixxiiiiiiiixxijj.','.iiiiiiiiiiiiijjb.','.iiddddddddddijjb.','..idNdNdNdNdNjjb..','..jddNdNdNdNdjjb..','...jddddddddjjb...','....jjjjjjjjbb....','......bbbbbb......','..................']
PICO=['......IIIIIi......','....IIiiiiiij.....','...IIiiiiiiijj....','...Iiiiiiiiijj....','...IiIiiIiijjb....','...IiIiiIiijjb....','...IiIiiIiijjb....','...IiiiiIiijjb....','...Iiiiiiiijjb....','...iijiiijjjjb....','...jjjjjjjjbbb....','...b.jbjjb.bb.....','...b..MmmM..b.....','......MmmM........','...b..MmmM........','......MmmM..b.....','......MmmM........','.......MM.........']
ICO={14:(TERMO,'termômetro no zero'),15:(CARA,'batendo os dentes'),16:(PICO,'picolé')}
FL=[['...I....','.i.I.i..','..I.i...','II...Ii.','..i.j...','.i.i.j..','...i....','........'],['...I....','.i.I.i..','..IIi...','IIIbiij.','..iij...','.i.i.j..','...j....','........'],['........','...I....','..IIi...','.IIbij..','..iij...','...j....','........','........'],['........','........','..I.i...','...I....','..i.j...','........','........','........'],['........','........','...I....','..i.j...','...j....','........','........','........'],['........','........','........','...i....','........','........','........','........']]
def floco(l): t=np.zeros((8,8,4)); [t.__setitem__((j,i),[*c_(*CO[k]),255]) for j,s in enumerate(l) for i,k in enumerate(s) if k!='.']; return img(t)
# ---------------------------------------------------------------- gelo quebradico
gelo=abrir(T_+'block/ice.png').astype(float); comp=abrir(T_+'block/packed_ice.png').astype(float)
def fosco(n): return np.array(Image.open(f'{T_}block/frosted_ice_{n}.png').convert('RGBA'))[...,3]>190
def quebra(m,seed):
    """m = trinca; clara, com sombra de 1 px embaixo a direita para aparecer no claro e no escuro"""
    R=np.random.default_rng(seed); a=oklab(gelo[...,:3].reshape(-1,3)).reshape(16,16,3); a[...,0]=a[...,0]-.055; a[...,1:]=ICE[:,1:].mean(0)*.8
    som=np.roll(m,(1,1),(0,1))&~m; t=np.zeros((16,16,4)); a[som,0]-=.10; t[...,:3]=np.clip(rgb(a.reshape(-1,3)).reshape(16,16,3),0,255); t[...,3]=190; t[som,3]=205
    for y,x in np.argwhere(m): t[y,x]=[*c_(SN,.965+R.normal(0,.008)),235]
    return t
def op17():
    ms=[np.rot90(fosco(n),1) for n in range(4)]; y,x=np.mgrid[:16,:16]; m0=ms[0]&(np.hypot(y-7.5,x-7.5)<4.6)
    return [quebra(m,3) for m in(m0,ms[0],ms[2],ms[3])]
def op18():
    """placas de gelo fino: celulas que emendam entre blocos; a trinca corre pelas bordas e, no fim, cada placa ganha um tom"""
    S=np.array([(1,2.5),(5.5,10),(10,3.5),(14,12)]); y,x=np.mgrid[:16,:16]
    dd=np.stack([np.hypot((y-a+8)%16-8,(x-b+8)%16-8) for a,b in S]); reg=dd.argmin(0)
    m=(reg!=np.roll(reg,-1,1))|(reg!=np.roll(reg,-1,0)); dist=np.hypot((y-7)%16-8,(x+1)%16-8); out=[]
    for r,f in((4,0),(6.5,.3),(8.6,.7),(99,1)):
        t=quebra(m&(dist<r),4); lis=~(m&(dist<r)); tom=np.array([.014,-.022,.022,-.010])[reg]*f
        o=oklab(t[...,:3].reshape(-1,3)).reshape(16,16,3); o[...,0]+=tom*lis; t[...,:3]=np.clip(rgb(o.reshape(-1,3)).reshape(16,16,3),0,255); out.append(t)
    return out
if __name__=='__main__':
    ft=lambda s:ImageFont.truetype(FONTE,s); W=1720; o=Image.new('RGB',(W,1250),(74,96,112)); d=ImageDraw.Draw(o); d.rectangle((0,560,W,1250),fill=(66,72,80)); T=lambda x,y,s,f=26:d.text((x,y),s,font=ft(f),fill='white')
    cel=lambda im,x,y,e:(lambda q:o.paste(q,(x,y),q))(im.resize((im.width*e,im.height*e),0))
    fundo=lambda x,y,s,c:d.rectangle((x,y,x+s,y+s),fill=c)
    CL,ES=(198,198,198),(43,43,43)
    T(24,22,'ícone do jogo'); fundo(24,80,132,CL); cel(Image.open(VJ+'mob_effect/freezing.png').convert('RGBA'),36,92,6); T(24,250,'da nossa turma')
    for k,n in enumerate(('hunger','slowness','water_breathing')): fundo(24+k*92,300,84,CL); cel(Image.open(f'{T_}mob_effect/{n}.png').convert('RGBA'),30+k*92,306,4)
    for k,(n,(l,t)) in enumerate(ICO.items()):
        x=330+k*460; i=ic(l); i.save(f'{E_}freezing-{n}.png'); T(x,8,str(n),48); T(x+75,26,t); fundo(x,80,300,CL); cel(i,x+6,86,16); fundo(x+312,80,96,CL); cel(i,x+324,92,4); fundo(x+312,186,96,ES); cel(i,x+324,198,4)
    T(330,420,'floquinhos que saem de quem está congelando'); T(330,460,'(no GIF, em movimento)',20)
    for k,l in enumerate(FL): i=floco(l); i.save(f'{E_}freezing_{k}.png'); cel(i,1010+k*110,410,12)
    agua=np.array(Image.open(T_+'block/deepslate.png').convert('RGB'))
    def placa(ts,x,y,e,n=2):                              # n x n blocos sobre pedra escura
        b=Image.fromarray(np.tile(agua,(n,n,1))).convert('RGBA'); g=img(np.tile(ts,(n,n,1))); b.alpha_composite(g); o.paste(b.resize((16*n*e,16*n*e),0).convert('RGB'),(x,y))
    T(24,580,'do jogo'); [placa(np.array(Image.open(f'{VJ}block/brittle_ice_{k}.png').convert('RGBA')),24+(k%2)*108,625+(k//2)*108,3) for k in range(4)]
    T(24,870,'gelo e fosco, na GM'); placa(gelo,24,915,3); placa(np.array(Image.open(T_+'block/frosted_ice_3.png').convert('RGBA')),132,915,3)
    for r,(n,f,t) in enumerate(((17,op17,'o traço do nosso gelo fosco, só que branco'),(18,op18,'placas soltando, como lago congelado'))):
        y=570+r*340; T(330,y,str(n),48); T(405,y+18,t+'  ·  do inteiro até quase quebrar')
        for k,g in enumerate(f()): img(g).save(f'{Q_}brittle_ice_{k}-{n}.png'); placa(g,330+k*340,y+65,8)
    o.save('/mnt/project-files/gelo/efeito-e-quebradico-rodada5.png')
    # gif: o zumbi da GM congelando, com os floquinhos caindo e derretendo
    R=np.random.default_rng(2); b=render(Image.open(Z_+'zombie.png').convert('RGBA'),ZUMBI(0),32,15,11); ps=[(R.uniform(40,300),R.uniform(30,330),R.integers(0,24)) for _ in range(16)]; fs=[]
    fl=[floco(l).resize((40,40),0) for l in FL]
    for q in range(24):
        a=Image.new('RGB',(340,440),(74,96,112)); a.paste(b,(170-b.width//2+(q%2)*3,420-b.height),b)
        for x,y,z in ps:
            k=(q+z)%24; s=fl[min(k//4,5)]; a.paste(s,(int(x)-20,int(y+k*4)-20),s)
        fs.append(a)
    fs[0].save('/mnt/project-files/gelo/floquinhos.gif',save_all=True,append_images=fs[1:],duration=60,loop=0); fs[5].save('/tmp/w/g.png')
