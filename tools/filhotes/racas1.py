import sys; sys.path[:0]=['tools','/mnt/project-files/filhotes']; sys.dont_write_bytecode=True
from gm_tools import *; from render3d import *
OUT='/mnt/project-files/filhotes/cachorro/'; P='assets/minecraft/textures/entity/wolf/'
T='proximas/26.1/assets/minecraft/textures/entity/wolf/'; car=abrir(T+'wolf_tame_baby.png'); nu=abrir(T+'wolf_baby.png'); col=abrir(T+'wolf_collar_baby.png')
G=np.where(col[...,3:]>127,car,0)                       # toquinha ja aprovada
def familias(v):
    m=opaco(v).copy(); m[14:17,11:15]=0; m[6,4:10]=0; m[14:16,5]=0; m[16,:11]=0
    px=v[m][:,:3]; l=oklab(px); C=np.hypot(l[:,1],l[:,2]); L=l[:,0]; h=np.degrees(np.arctan2(l[:,2],l[:,1]))
    return dict(claro=px[(L>.66)&(C<.045)],escuro=px[(L<.42)&(C<.04)],marrom=px[(L>.36)&(L<.56)&(C>.055)&(h>20)])
def de(fam,L,R): k=np.argsort(abs(oklab(fam)[:,0]-L))[:5]; return fam[R.choice(k)]
def beagle(capa):
    def f_(k,p,n,f,i,j):
        s=np.sin(p[2]*1.35+p[0]*.4+(.5 if p[0]>0 else 0))
        if k=='corpo':
            if f==5: return 'claro'
            if capa=='curta':                              # sela so no meio e na anca, ombros brancos
                if p[2]<-2+.6*s: return 'claro'
                lim=5.6+.5*s
            else: lim=5.1+.35*s
            if f==0: return 'marrom' if p[1]>6 and abs(p[0])>1 else 'claro'
            if f==3: return 'escuro' if p[1]>6 or p[1]>5 and abs(p[0])>2 else 'marrom' if p[1]>5 else 'claro'
            if f==4:
                if capa=='curta' and p[2]<-1+.6*s: return 'marrom'
                return 'escuro'
            return 'escuro' if p[1]>lim+.7 else 'marrom' if p[1]>lim-.35 else 'claro'
        if k=='cabeca':
            if f==0 and i in(2,3): return 'claro'
            if f==4 and abs(p[0])<1 and p[2]<(-5 if capa=='curta' else -6): return 'claro'
            if capa=='curta' and f==0 and j>2: return 'claro'
            if capa=='curta' and f in(1,2) and p[2]<-6 and p[1]<6: return 'claro'
            return 'marrom'
        if k=='orelha': return 'marrom'
        if k=='rabo': return 'claro' if f==4 or f<4 and j<2 else 'escuro'
        return 'claro'
    return f_
def dalmata(novo):
    # manchas em 3D (centro, raio): contornam as quinas sem emenda
    M=[((-3,5.6,1.6),1.75),((-1.2,7,2.6),1.2),((3,4.4,-1.3),1.25),((3,6.9,2.2),1.45),((1.2,7,-1.7),1.0),((-3,3.6,-2.6),1.1),((1.6,5.4,4),1.2)]
    if novo: M=[((-3,5.7,1.8),1.5),((2.2,7,-.6),1.15)]
    def f_(k,p,n,f,i,j):
        if k=='orelha': return 'escuro' if not novo or p[0]<0 or f in(3,) else 'claro'
        if k=='corpo': return 'escuro' if any(np.linalg.norm((p-np.array(c))*[1,1.1,.85])<r for c,r in M) else 'claro'
        if k=='cabeca':
            if f==0: return 'escuro' if (j,i) in((1,0),(1,1),(2,0),(3,0),(2,1)) else 'claro'
            if f==1 and p[2]<-5 and 5<p[1]<8 and not(p[2]>-6 and p[1]<6): return 'escuro'
            if not novo and (f==2 and -5<p[2]<-3 and 5<p[1]<7 and not(p[2]>-4 and p[1]>6) or f==3 and p[0]>1 and p[1]<6): return 'escuro'
            return 'claro'
        if k=='rabo': return 'escuro' if not novo and f<4 and (j==4 and i==0 or j==5) else 'claro'
        return 'claro'
    return f_
def pinta(raca,mapa,seed=5):
    v=abrir(P+f'wolf_{raca}.png'); fam=familias(v); t=np.zeros((32,32,4)); R=np.random.default_rng(seed)
    base=dict(claro=np.quantile(oklab(fam['claro'])[:,0],.93),escuro=.33 if raca=='woods' else .30,marrom=.47)
    amp=dict(claro=1.,escuro=.75,marrom=.8)
    for c in LOBINHO:
        for f,((u,w0),(w,h),o,di,dj,n) in enumerate(faces(c)):
            for j in range(h):
                for i in range(w):
                    p=o+di*(i+.5)+dj*(j+.5)-n*.01; k=c['n']
                    y0,H=dict(corpo=(3,4),cabeca=(4,5),focinho=(4,2),orelha=(9,2),perna=(0,3),rabo=(0,6))[k]; q=(p[1]-y0)/H if k!='rabo' else .6
                    m=mapa(k,p,n,f,i,j); d=0 if f==4 else -.11 if f==5 else -.075+.055*q
                    cor=de(fam[m],base[m]+amp[m]*d+R.normal(0,.008),R)
                    t[w0+j,u+i]=[*cor,255]
    for u in range(22,25): t[12:14,u,:3]=v[16,2+u-22,:3]; 
    for (y,x) in((15,x) for x in range(17,24)): t[y,x,:3]=v[16,(x-17)%8,:3] if x in(19,20,21) else t[y,x,:3]
    t[14,20,:3]=v[14,5,:3]
    for x,xa in((6,5),(9,8)): t[19,x,:3]=v[6,xa,:3]
    if raca=='spotted':                                 # mancha do olho no tom mais claro do preto dele, para o olho aparecer
        preto=fam['escuro']; e=preto[oklab(preto)[:,0].argmin()]
        for y,x in((18,5),(18,6),(19,5),(20,5)): t[y,x,:3]=de(preto,.40,R)
        t[19,6,:3]=t[19,9,:3]=e
    return t
def veste(t): o=t.copy(); m=G[...,3]>127; o[m]=G[m]; return o
ops={45:('woods',beagle('inteira'),'beagle, igual ao adulto'),46:('woods',beagle('curta'),'beagle, mais branquinho'),
     47:('spotted',dalmata(False),'dálmata, igual ao adulto'),48:('spotted',dalmata(True),'dálmata, recém-nascido')}
if __name__=='__main__':
    im={}
    for n,(r,m,_) in ops.items():
        t=pinta(r,m); salvar(t,f'{OUT}{r}-{n}.png'); salvar(veste(t),f'{OUT}{r}-{n}-manso.png'); im[n]=[Image.open(f'{OUT}{r}-{n}{s}.png') for s in('','-manso')]
    F=lambda t:ImageFont.truetype(FONTE,t); W,Hh=1500,1240
    o=Image.new('RGB',(W,Hh),(136,158,104)); d=ImageDraw.Draw(o); d.rectangle((0,620,W,Hh),fill=(122,143,92))
    def cola(m,cx,base): o.paste(m,(int(cx-m.width/2),int(base-m.height)),m)
    for l,(r,a,b) in enumerate((('woods',45,46),('spotted',47,48))):
        y0=l*620; d.text((20,y0+28),'o adulto, já na GM',font=F(24),fill='white')
        cola(render(Image.open(P+f'wolf_{r}_tame.png'),LOBO,38,20,14),190,y0+430)
        for k,n in enumerate((a,b)):
            cx=640+k*570; d.text((cx-220,y0+12),str(n),font=F(44),fill='white'); d.text((cx-150,y0+28),ops[n][2],font=F(24),fill='white')
            cola(render(im[n][1],LOBINHO,38,20,20),cx-110,y0+380); cola(render(im[n][0],LOBINHO,38,20,14),cx+165,y0+365)
            for dx,y in zip((-215,-90,65,215),(0,-90,90,215)): cola(render(im[n][y==215],LOBINHO,y,14 if y!=215 else 28,9.5),cx+dx,y0+590)
    o.save(OUT+'racas-rodada1.png')
