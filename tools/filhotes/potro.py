"""Pintor dos potrinhos: volume, grao e cores saem do cavalo adulto da GM; o desenho vem de um mapa por pelagem.
Rodar na raiz do repositorio, com PYTHONDONTWRITEBYTECODE=1."""
import sys; sys.path[:0]=['tools','/mnt/project-files/filhotes']; sys.dont_write_bytecode=True
from gm_tools import *; from render3d import *
OUT='/mnt/project-files/filhotes/cavalo/'; H='assets/minecraft/textures/entity/horse/'
lum=lambda a:oklab(np.asarray(a,float).reshape(-1,3))[:,0].reshape(np.shape(a)[:-1])
def adulto(c):
    v=abrir(H+f'horse_{c}.png'); r=lambda y0,y1,x0,x1:v[y0:y1,x0:x1,:3].reshape(-1,3)
    f=dict(O=np.vstack([r(32,64,22,42),r(54,64,0,64),r(13,25,7,13)]),M=r(38,54,56,64),N=r(30,35,0,18),H=r(33,36,48,64),B=r(32,42,32,42))
    if c!='white':                                       # focinho: so os pixels acinzentados, sem o pelo da bochecha
        l=oklab(f['N']); C=np.hypot(l[:,1],l[:,2]); f['N']=f['N'][C<=np.quantile(C,.4)]
    cab=v[20:25,0:7,:3]; l=lum(cab); y,x=np.unravel_index(l.argmin(),l.shape); f['E']=cab[y:y+1,x]
    foc=v[30:32,5:9,:3]; l=lum(foc); y,x=np.unravel_index(l.argmin(),l.shape); f['n']=foc[y:y+1,x]
    v3=v[...,:3]
    perf=dict(lado=lum(v3[54:64,:22]).mean(1),dorso=lum(v3[32:54,22:32]).mean(0),crina=lum(f['M']).mean(),foc=lum(f['N']).mean(),casco=lum(f['H']).mean())
    return f,perf
def pinta(c,mapa,extra={},seed=7,suave=.75):
    """mapa(nome,p,f,i,j) -> (familia, claridade a mais). suave: quanto da sombra da barriga do adulto o potro usa."""
    f,P=adulto(c); f.update(extra); t=np.zeros((64,64,4)); R=np.random.default_rng(seed); topo=P['lado'][:3].mean()
    for q in POTRO:
        for F,((u,v),(w,h),o,di,dj,n) in enumerate(faces(q)):
            for j in range(h):
                for i in range(w):
                    y,x=v+j,u+i
                    if t[y,x,3]: continue
                    p=o+di*(i+.5)+dj*(j+.5); k,d=mapa(q['n'],p,F,i,j); fam=np.unique(f[k],axis=0)
                    if k in 'En': t[y,x]=[*f[k][0],255]; continue
                    if k=='O':
                        if q['n']=='corpo': b=P['dorso'][min(9,int(i*10/w))] if F==4 else topo+(np.interp(j*9/6 if F<4 else 9,range(10),P['lado'])-topo)*suave
                        elif F==4: b=(topo+P['dorso'].mean())/2
                        else: b=topo-(.03 if F==5 else .008*j if q['n']!='perna' else .012)
                    else: b=dict(M=P['crina'],N=P['foc'],H=P['casco']).get(k) or lum(fam).mean()
                    L=lum(fam); a=b+d+R.normal(0,.011); s=np.argsort(abs(L-a))[:7]
                    viz=[t[y,x-1,:3] if x else None,t[y-1,x,:3] if y else None]
                    s=[z for z in s if not any(m is not None and (fam[z]==m).all() for m in viz)] or list(s)
                    t[y,x]=[*fam[R.choice(s[:4])],255]
    return t
def base(leite=False,cinza=False):
    def m(k,p,f,i,j):
        X,Y,Z=p
        if k=='cabeca':
            if f in(1,2) and j==1 and abs(Z+8.5)<.1: return 'E',0
            if f==0 and j==1 and i in(1,4): return 'n',0
            if f==4 and Z>-6 and i in(2,3) or f==4 and i==(2 if Z>-7 else 9) and Z>-7: return 'M',.03   # topete
            if f==3 and i in(1,2,3,4): return 'M',0
            lim=-11 if f!=4 else -12
            if f==0 or Z<lim+(1 if f in(1,2) and j==3 else 0): return ('L' if leite else 'C' if cinza else 'N'),(-.03 if f==5 else (.03,.015,-.01,-.03)[j%4] if f<4 else .05)
            return 'O',0
        if k=='pescoco':
            if f==3: return 'M',(.02 if i in(1,2) else 0)
            if f in(1,2) and Z>-5 and j in(0,1,3,4,6): return 'M',.02                                   # crina curta e arrepiada
            if leite and f in(0,) and i in(1,2): return 'L',-.06
            return 'O',0
        if k=='orelha': return ('M',.08) if f==0 and i==0 and j>0 and X<0 or f==0 and i==1 and j>0 and X>0 else ('O',.0)
        if k=='rabo':                                                                                   # tufo curto: nasce na cor do pelo
            z=Z-6
            return ('O',-.03) if z<1 or (z<2 and f in(1,2) and j!=1) else ('M',.02 if f==4 else 0)
        if k=='perna':
            if Y<2 or f==5: return 'H',(.02 if Y>1 else 0)
            if cinza and f<4:
                if Y<4+(i%2): return 'C',-.07
                if Y<6+((i+f)%2): return 'C',.03
            return 'O',0
        if leite:
            if f==5: return 'L',-.06
            if f in(1,2) and (j==6 or j==5 and i%5 in(1,2,3)): return 'L',-.05
            if f==0 and (j,i) in((3,4),(4,3),(4,4),(5,2),(5,3),(5,4),(5,5),(6,1),(6,2),(6,3),(6,4),(6,5),(6,6)): return 'L',.09-.03*j   # peito em gota
        return 'O',0
    return m
def prancha(linhas,nome,h=640):
    F=lambda t:ImageFont.truetype(FONTE,t); W=1640; o=Image.new('RGB',(W,h*len(linhas)),(136,158,104)); d=ImageDraw.Draw(o)
    cola=lambda m,cx,b:o.paste(m,(int(cx-m.width/2),int(b-m.height)),m)
    for l,(ad,tit,ops) in enumerate(linhas):
        y=l*h
        if l%2: d.rectangle((0,y,W,y+h),fill=(122,143,92))
        a=Image.open(ad); d.text((24,y+16),tit,font=F(26),fill='white'); cola(render(a,CAVALO,38,20,12.1),220,y+h-60)
        for c,(n,arq,txt) in enumerate(ops):
            x=430+c*605; im=Image.open(arq).convert('RGBA'); [im.paste((0,0,0,0),(0,q,24,q+1)) for q in(37,49)]; d.text((x+10,y+10),str(n),font=F(46),fill='white'); d.text((x+(55 if n<10 else 80),y+26),txt,font=F(23),fill='white')
            cola(render(im,POTRO,38,20,12.5),x+140,y+h-60); cola(render(im,POTRO,90,8,8.5),x+345,y+h-60); cola(render(im,POTRO,215,24,8.5),x+510,y+h-60); cola(render(im,POTRO,0,8,8.5),x+440,y+h-330)
    o.save(OUT+nome)
