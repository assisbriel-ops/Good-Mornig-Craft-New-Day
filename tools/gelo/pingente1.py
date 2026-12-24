"""Resto do pingente gordinho (26.4): emenda, topo, item e franja (1 a 3); disco Flurry (4 a 6). Rodar de dentro do repositorio."""
import sys; sys.path[:0]=['tools/gelo']; sys.dont_write_bytecode=True
from rodada5 import *
import math
PB='proximas/26.4/assets/minecraft/textures/block/'; S_='/mnt/project-files/gelo/pingente/'; D_='/mnt/project-files/gelo/disco/'
ab=lambda f:np.array(Image.open(f).convert('RGBA')).astype(float)
gelo=ab(T_+'block/packed_ice.png'); ponta=ab(PB+'icicle_tip.png'); frus=ab(PB+'icicle_frustum.png')
rampa=frus[15][4:12]                                        # 8 tons do pingente aprovado, da esquerda para a direita
def fatia(w):                                               # a mesma rampa em outra largura; as beiradas ficam
    if w==1: return rampa[[2]]
    return np.array([rampa[int(round(i*7/(w-1)))] for i in range(w)])
def emenda():                                               # cinturinha macia: 8 px em cima, 4 px no encontro
    t=np.zeros((16,16,4))
    for y in range(16):
        w=8 if y<5 else 6 if y<11 else 4; a=8-w//2; f=fatia(w)
        k=max(0,(y-11)/4)*.8; f=f*(1-k)+(f+f[::-1])/2*k   # a peca de baixo vem girada: no encontro a luz fica igual dos dois lados
        t[y,a:a+w]=f
    t[...,3][t[...,3]>0]=255; return img(t)
def item():                                                 # o pingente inteiro: gola de gelo compactado e ponta redonda
    t=np.zeros((16,16,4)); ws=[10,10,8,8,8,8,8,6,6,6,6,4,4,4,2]
    for y,w in enumerate(ws):
        a=8-w//2; f=fatia(w); k=[.75,.55,.35,.2,.1][y] if y<5 else 0
        t[y,a:a+w]=f*(1-k)+gelo[y,a:a+w]*k
    t[...,3][t[...,3]>0]=255; return img(t)
def franja(gotas,barra,onda=None):
    """gotas: (coluna, largura, comprimento). O alto e o gelo compactado, que vai virando pingente; emenda de bloco em bloco"""
    t=np.zeros((16,16,4))
    for x in range(16):
        for y in range(onda[x] if onda else barra): t[y,x]=[*gelo[y,x][:3],255]
    for x0,w,h in gotas:
        for y in range(h):
            r=h-1-y; ww=w if r>=2 or w<3 else w-2 if r==0 or (w>4 and r==1) else w
            if w==5 and r==1: ww=5
            if ww<1: continue
            a=x0+(w-ww)//2; f=fatia(ww); k=max(0,1-y/(barra+2.5))
            for i in range(ww):
                x=(a+i)%16; t[y,x]=[*(f[i][:3]*(1-k)+gelo[y,x][:3]*k),255]
    return img(t)
FR={1:('gordinhos',lambda:franja([(0,5,10),(5,5,7),(10,6,13)],3)),
 2:('gordos e fininhos',lambda:franja([(0,4,12),(4,2,6),(6,4,9),(10,2,5),(12,3,13),(15,1,6)],3)),
 3:('cobertura escorrendo',lambda:franja([(1,4,8),(6,3,6),(11,4,10)],4,[4,4,4,4,5,5,5,5,5,5,5,4,4,4,5,5]))}
def disco(n):
    d=ab(T_+'item/music_disc_far.png'); L=oklab(d[...,:3].reshape(-1,3)).reshape(16,16,3); t=d.copy(); R=np.random.default_rng(3)
    rot=(d[...,3]>0)&(np.hypot(L[...,1],L[...,2])>.03); m=L[rot][:,0].mean()
    furo=(8,7) if False else (7,7)
    for y,x in zip(*np.where(rot)):
        l=L[y,x,0]-m
        t[y,x,:3]=c_(SN,min(.97,.93+l*.5)) if n==6 else c_(ICE,min(.95,.86+l*.8))
    if n==5:                                                # vinil de gelo, brilho no mesmo lugar dos outros
        corpo=(d[...,3]>0)&~rot; mn,mx=L[corpo][:,0].min(),L[corpo][:,0].max()
        for y,x in zip(*np.where(corpo)):
            v=(L[y,x,0]-mn)/(mx-mn); l=.74+.21*v; t[y,x,:3]=c_(GL if l>.9 else ICE,l)
        for y,x in zip(*np.where(rot)): t[y,x,:3]=c_(SN,min(.98,.955+(L[y,x,0]-m)*.4))
        t[7,7,:3]=c_(ICE,.55)
    if n==6:                                                # rajada: flocos soprados na diagonal do brilho
        for x,y,l in [(3,5,.95),(5,4,.86),(9,3,.93),(12,4,.96),(11,6,.84),(13,7,.93),(1,7,.88),(2,9,.95),(4,8,.80),(6,10,.94),(9,10,.85),(11,9,.95),(8,12,.90),(4,11,.88),(13,9,.80)]:
            if d[y,x,3]>0 and not rot[y,x]: t[y,x,:3]=c_(SN,l)
    return img(t)
DI={4:('rótulo de gelo',lambda:disco(4)),5:('disco de gelo, rótulo de neve',lambda:disco(5)),6:('nevasca no vinil',lambda:disco(6))}
def cena(quads,W,H,esc,cx,cy,az=35,el=8):
    """quads: (origem, eixo u, eixo v, textura, claridade). Camera reta, com profundidade"""
    a,e=math.radians(az),math.radians(el)
    dr=np.array([math.cos(a),0,-math.sin(a)]); f=np.array([math.sin(a)*math.cos(e),math.sin(e),math.cos(a)*math.cos(e)]); up=np.cross(f,dr)
    buf=np.zeros((H,W,4),np.uint8); zb=np.full((H,W),-1e9); X,Y=np.meshgrid(np.arange(W)+.5,np.arange(H)+.5); sx=(X-cx)/esc; sy=(cy-Y)/esc
    for o,u,v,t,l in quads:
        o,u,v=map(lambda q:np.array(q,float),(o,u,v)); M_=np.array([[u@dr,v@dr],[u@up,v@up]]); det=np.linalg.det(M_)
        if abs(det)<1e-6: continue
        I_=np.linalg.inv(M_); a_,b_=sx-o@dr,sy-o@up; p=I_[0,0]*a_+I_[0,1]*b_; q=I_[1,0]*a_+I_[1,1]*b_
        ok=(p>=0)&(p<1)&(q>=0)&(q<1); z=o@f+p*(u@f)+q*(v@f); h,w=t.shape[:2]
        c=t[np.clip((q*h).astype(int),0,h-1),np.clip((p*w).astype(int),0,w-1)]; ok&=(c[...,3]>100)&(z>zb)
        buf[ok]=np.concatenate([np.clip(c[ok][:,:3]*l,0,255),np.full((ok.sum(),1),255)],1); zb[ok]=z[ok]
    return Image.fromarray(buf)
def cubo(x,y,z,t): return [((x,y+1,z+1),(1,0,0),(0,-1,0),t,.86),((x+1,y+1,z+1),(0,0,-1),(0,-1,0),t,.72),((x,y+1,z),(1,0,0),(0,0,1),t,1),((x,y,z),(1,0,0),(0,0,1),t,.6)]
def cruz(x,y,z,t,gira=False):
    if gira: t=t[::-1,::-1]
    r=1.2725*.70711/2; c=(x+.5,z+.5)
    return [((c[0]-r,y+1,c[1]+r),(2*r,0,-2*r),(0,-1,0),t,1),((c[0]-r,y+1,c[1]-r),(2*r,0,2*r),(0,-1,0),t,1)]
def saia(x,y,z,s,topo): return [((x,y+1,z+.999),(1,0,0),(0,-1,0),s,.86),((x+.999,y+1,z+1),(0,0,-1),(0,-1,0),s,.72),((x,y+1,z+.001),(1,0,0),(0,-1,0),s,.86),((x+.001,y+1,z+1),(0,0,-1),(0,-1,0),s,.72),((x,y+.995,z),(1,0,0),(0,0,1),topo,.8)]
def salva():
    emenda().save(S_+'icicle_tip_merge.png'); item().save(S_+'icicle.png'); Image.open(T_+'block/packed_ice.png').convert('RGBA').save(S_+'icicle_top.png')
    for n,(_,f) in FR.items(): f().save(S_+f'icicle_side-{n}.png')
    for n,(_,f) in DI.items(): f().save(D_+f'music_disc_flurry-{n}.png')
if __name__=='__main__':
    salva(); ft=lambda s:ImageFont.truetype(FONTE,s); bege=(74,92,108)
    def tela(w,h): o=Image.new('RGB',(w,h),bege); d=ImageDraw.Draw(o); return o,d,(lambda x,y,s,f=26:d.text((x,y),s,font=ft(f),fill='white')),(lambda im,x,y,e:(lambda q:o.paste(q,(x,y),q))(im.resize((im.width*e,im.height*e),0)))
    em,it=np.array(emenda()),item(); mid,bas,fr,tp=[ab(PB+f'icicle_{n}.png') for n in('middle','base','frustum','tip')]
    o,d,T,cel=tela(1720,1290); W=560
    for k,(n,(nome,f)) in enumerate(FR.items()):
        s=np.array(f()); x=20+k*570; T(x+10,10,str(n),48); T(x+60,26,nome); cel(f(),x+10,80,12); cel(f(),x+202,80,12)
        q=[]
        for a in range(3): q+=cubo(a,3,0,gelo)+cubo(a,3,-1,gelo)
        for a in range(3): q+=saia(a,2,0,s,gelo)
        q+=cruz(0,2,0,tp)+cruz(1,2,0,fr)+cruz(1,1,0,tp)+cruz(2,2,0,tp)
        o.paste(*(lambda i:(i,(x,285),i))(cena(q,W,520,125,150,560)))
    d.line((20,820,1700,820),fill=(110,128,144),width=2); T(30,835,'só um jeito, é só ver se está ok:',26)
    T(30,885,'ponta com ponta'); T(660,885,'item')
    q=cubo(0,4,0,gelo)+cruz(0,3,0,fr)+cruz(0,2,0,em)+cruz(0,1,0,em,True)+cruz(0,0,0,fr,True)
    i=cena(q,300,360,66,120,350); o.paste(i,(20,920),i); cel(emenda(),340,950,16)
    d.rectangle((660,930,948,1218),fill=(139,139,139)); cel(it,676,946,16); d.rectangle((970,930,1042,1002),fill=(139,139,139)); cel(it,974,934,4)
    T(1130,885,'por cima: o próprio gelo compactado'); cel(img(gelo),1130,930,16)
    o.save('/mnt/project-files/gelo/pingente-rodada1.png')
    o,d,T,cel=tela(1720,640)
    for k,(n,(nome,f)) in enumerate(DI.items()):
        x=30+k*565; T(x,10,str(n),48); T(x+50,26,nome); d.rectangle((x,80,x+520,460),fill=(139,139,139)); cel(f(),x+4,15,32)
    T(30,490,'na mochila, junto dos nossos:')
    for k,n in enumerate(['far','otherside',4,5,6,'tears','strad','relic']):
        x=30+k*110; d.rectangle((x,530,x+96,626),fill=(139,139,139)); cel(DI[n][1]() if n in DI else Image.open(T_+f'item/music_disc_{n}.png').convert('RGBA'),x+8,538,5)
        if n in DI: T(x+4,528,str(n),20)
    o.save('/mnt/project-files/gelo/disco-rodada1.png')
