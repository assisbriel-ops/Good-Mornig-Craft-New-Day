import sys; sys.path[:0]=['tools','/mnt/project-files/filhotes']; sys.dont_write_bytecode=True
from gm_tools import *; from render3d import *
OUT='/mnt/project-files/filhotes/porquinho/'; MAE='proximas/1.21.5/assets/minecraft/textures/entity/pig/cold_pig.png'
v=abrir(MAE)[:32]; L_,C_,H_=lch(v); mb=np.zeros(L_.shape,bool); mb[8:32,28:64]=True; op=opaco(v)
esc=np.vstack([rampa(v,7,mascara=mb&(L_<.55)),rampa(v[0:8,8:16],5)]); cla=rampa(v,9,mascara=mb&(L_>.7))
foc=v[17:20,17:21,:3]; nar=min(foc.reshape(-1,3),key=lambda x:oklab(x)[0]); rosto=v[8:16,8:16,:3].reshape(-1,3); olho=min(rosto,key=lambda x:oklab(x)[0])
casco=v[25,0:16,:3]; rb=v[8:16,46:56]; rabo=rampa(rb,9)[0]
print(hexs(esc),lch(esc)[0].round(2),hexs(cla),lch(cla)[0].round(2),hexs(foc[1]),hexs([nar,olho,rabo]),hexs(casco[:4]))
def tom(r,L):
    l=oklab(r); l=l[np.argsort(l[:,0])]; L=np.clip(L,l[0,0]-.02,l[-1,0]+.01); return rgb(np.array([L,np.interp(L,l[:,0],l[:,1]),np.interp(L,l[:,0],l[:,2])]))
def pinta(branco,seed=2):
    t=np.zeros((32,32,4)); R=np.random.default_rng(seed)
    for c in PORQUINHO:
        for (u,w0),(w,h),o,di,dj,n in faces(c):
            for j in range(h):
                for i in range(w):
                    p=o+di*(i+.5)+dj*(j+.5)-n*.01; k=c['n']; g=R.normal(0,.008)
                    if k=='focinho':
                        col=rgb(oklab(foc[1,1])+[g+(.17 if n[1]>.5 else .12-.03*j),0,0])
                        if n[2]<-.5 and j==0 and i!=1: col=esc[0]
                    elif k=='perna': col=casco[(i*3+j*5+int(p[2]))%16] if j==1 and abs(n[1])<.5 or n[1]<-.5 else tom(esc,.42+g)
                    else:
                        q=(p[1]-(2 if k=='corpo' else 4))/6
                        if branco(k,p,n): col=tom(cla,(.91 if n[1]>.5 else .78 if n[1]<-.5 else .82+.08*q)+g)
                        else: col=tom(esc,(.475 if n[1]>.5 else .36 if n[1]<-.5 else .39+.07*q)+g)
                    t[w0+j,u+i]=[*col,255]
    for x0 in(1,15):
        for dx,dy in((0,1),(0,2),(2,1),(2,2),(1,3)): px=t[21+dy,x0+dx]; px[:3]=rgb(oklab(px)+[-.13,0,0])
    for x in(7,11): t[23,x]=[*olho,255]
    for dx,dy in((3,1),(4,1),(4,2),(3,3),(2,2)): px=t[9+dy,25+dx]; px[:3]=rabo if oklab(px)[0]>.6 else rgb(oklab(px)+[-.11,0,0])
    return t
OND=[0,1,1,0,-1,0,0,1,0,0,-1,0,1]
def borda(p,n): return OND[int(np.floor((p[0]+3.5) if abs(n[1])>.5 else p[1]+(5 if n[0]>0 else 2)))%13]
def meio(k,p,n): return k=='corpo' and (n[2]>.5 or (abs(n[2])<.5 and p[2]>-.5+borda(p,n)))
def cinta(k,p,n): return k=='corpo' and abs(n[2])<.5 and 0+borda(p,n)*.99<p[2]<3
cinza=lambda k,p,n: False

ops={35:pinta(meio),36:pinta(cinta),37:pinta(cinza)}
nome={35:'meio a meio',36:'cintinha branca',37:'cinza inteiro'}
for n,t in ops.items(): salvar(t,f'{OUT}porquinho-{n}.png')
F=lambda t:ImageFont.truetype(FONTE,t); W,Hh=1350,1000
o=Image.new('RGB',(W,Hh),(136,158,104)); d=ImageDraw.Draw(o); d.rectangle((0,590,W,Hh),fill=(122,143,92))
def cola(im,cx,base): o.paste(im,(int(cx-im.width/2),int(base-im.height)),im)
ab=lambda n: Image.open(f'{OUT}porquinho-{n}.png')
for k,n in enumerate(ops):
    im=ab(n); cx=225+k*450
    d.text((cx-195,16),str(n),font=F(44),fill='white'); d.text((cx-125,32),nome[n],font=F(24),fill='white')
    cola(render(im,PORQUINHO,38,24,22),cx,395)
    for dx,y in zip((-150,0,150),(0,-90,215)): cola(render(im,PORQUINHO,y,14 if y!=215 else 28,10),cx+dx,565)
d.text((20,604),'o adulto, como já está na GM',font=F(22),fill='white'); d.text((400,604),'mesma escala',font=F(22),fill='white')
e=12; cola(render(Image.open(MAE),PORCO,38,20,e),200,950)
for n,x in zip(ops,(480,650,820)): cola(render(ab(n),PORQUINHO,38,20,10),x,880); d.text((x-14,895),str(n),font=F(24),fill='white')
d.line((920,605,920,Hh-15),fill=(200,212,175),width=2)
d.text((945,604),'javali: 31 antes e 34 suave',font=F(22),fill='white')
for n,x in((31,1030),(34,1240)): cola(render(ab(n),PORQUINHO,38,28,13),x,880); d.text((x-14,895),str(n),font=F(24),fill='white')
o.save(OUT+'cinza-rodada1.png')
