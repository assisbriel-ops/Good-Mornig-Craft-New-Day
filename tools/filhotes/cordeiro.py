import sys; sys.path[:0]=['tools','/mnt/project-files/filhotes']; sys.dont_write_bytecode=True
from gm_tools import *; from render3d import *
OUT='/mnt/project-files/filhotes/cordeiro/'; P='assets/minecraft/textures/entity/sheep/'
v=abrir(P+'sheep.png'); fur=abrir(P+'sheep_fur.png')
f=v[8:14,8:14,:3]; print([hexs(x) for x in f]); print('casco',hexs(v[31,0:16,:3])); 
pr=rampa(v[14:30,28:56],7); pr2=rampa(v[0:8,8:20],7); lã=fur[15:29,44:55,:3]; print(hexs(pr),hexs(pr2),lch(pr2)[0].round(2),hexs(rampa(fur,6)))
olho=f[2,1]; nariz=f[4,2]; casco=v[31,0:12,:3]; Lm=np.median(oklab(lã)[...,0])
preto=rampa(v,9,mascara=(lch(v)[0]>.2)&(lch(v)[0]<.32)&opaco(v)); print('preto',hexs(preto))
def pinta(la,seed=2):
    b=np.zeros((32,64,4)); w_=b.copy(); R=np.random.default_rng(seed)
    for c in CORDEIRO:
        for (u,w0),(w,h),o,di,dj,n in faces(c):
            for j in range(h):
                for i in range(w):
                    p=o+di*(i+.5)+dj*(j+.5)-n*.01; k=c['n']; y0,Hh=dict(corpo=(5,4),cabeca=(8,5),perna=(0,5))[k]; q=(p[1]-y0)/Hh
                    L=.30 if n[1]>.5 else .235 if n[1]<-.5 else .25+.04*q
                    l=oklab(preto).mean(0); col=rgb(np.array([L+R.normal(0,.009),l[1],l[2]]))
                    if k=='perna' and (n[1]<-.5 or j==4 and abs(n[1])<.5): col=casco[(i+j*3+int(p[2]))%12]
                    b[w0+j,u+i]=[*col,255]
                    m_=la(k,p,n,i,j)
                    if m_:
                        a=lã[(j+int(p[1]*2)+(0 if abs(n[1])>.5 else 3))%14,(i+u)%11]
                        w_[w0+j,u+i]=[*rgb(oklab(a)+[(.03 if n[1]>.5 else -.07 if n[1]<-.5 else -.035+.045*q)-(.075 if m_ is not True and m_==2 else 0),0,0]),255]
    for x in(6,8): b[7,x,:3]=olho; w_[7,x]=0
    b[8,7,:3]=nariz
    for x0 in(1,11): b[7,x0:x0+2,:3]=b[8,x0+(x0==1),:3]=rgb(np.array([.17,0,0])) if not w_[7,x0,3] else 0
    return b,w_
def corpo(k,p,n,i,j): return k=='corpo' and n[1]>-.5 and not(abs(n[1])<.5 and j==3 and i%2==1)      # borda picotada como na mae
def cabecinha(k,p,n,i,j): return corpo(k,p,n,i,j)
def capuz(k,p,n,i,j):
    if k=='cabeca':
        if n[2]<-.5: return j==0 or (j==1 and i in(0,4))
        if n[1]>.5 or n[2]>.5: return True
        return n[1]>-.5 and not(p[2]<-5 and p[1]<11) and not(j==4 and p[2]<-4)
    if k=='perna': return abs(n[1])<.5 and (j<2 or j==2 and i%2==0)
    return 2 if k=='corpo' and abs(n[1])<.5 and j==3 and i%2==1 else k=='corpo' and n[1]>-.5   # picote em la mais escura, como na mae
def topete(k,p,n,i,j):
    if k=='cabeca':
        if n[1]>.5: return p[2]<-2 and abs(p[0])<2.1 or p[2]<-4
        if n[2]<-.5: return j==0 and i in(1,2,3) or j==1 and i==2
        return abs(n[0])>.5 and j==0 and p[2]<-4
    return corpo(k,p,n,i,j)
def mistura(k,p,n,i,j): return capuz(k,p,n,i,j) if k=='cabeca' else cabecinha(k,p,n,i,j)
ops={38:pinta(cabecinha),41:pinta(mistura)}
nome={38:'aprovado',41:'corpo do 38, cabeça do 39'}
def junta(b,w): o=b.copy(); m=w[...,3]>127; o[m]=w[m]; return Image.fromarray(np.clip(o,0,255).astype(np.uint8),'RGBA')
im={}
for n,(b,w) in ops.items(): salvar(b,f'{OUT}cordeiro-{n}.png'); salvar(w,f'{OUT}cordeiro-{n}-la.png'); im[n]=junta(b,w)
mae=np.zeros((64,64,4)); mae[:32]=v; mae[32:]=fur; mae=Image.fromarray(mae.astype(np.uint8),'RGBA')
F=lambda t:ImageFont.truetype(FONTE,t); W,Hh=1250,960
o=Image.new('RGB',(W,Hh),(136,158,104)); d=ImageDraw.Draw(o); d.rectangle((0,600,W,Hh),fill=(122,143,92))
def cola(m,cx,base): o.paste(m,(int(cx-m.width/2),int(base-m.height)),m)
for k,n in enumerate(ops):
    cx=312+k*625
    d.text((cx-275,16),str(n),font=F(44),fill='white'); d.text((cx-205,32),nome[n],font=F(24),fill='white')
    cola(render(im[n],CORDEIRO,38,20,22),cx,400)
    for dx,y in zip((-180,0,180),(0,-90,215)): cola(render(im[n],CORDEIRO,y,14 if y!=215 else 28,11),cx+dx,585)
d.text((20,614),'com a mãe, na mesma escala',font=F(24),fill='white')
e=10; cola(render(mae,OVELHA,38,20,e),260,920)
for n,x in zip(ops,(620,900)): cola(render(im[n],CORDEIRO,38,20,e),x,880); d.text((x-14,895),str(n),font=F(24),fill='white')
o.save(OUT+'cordeiro-rodada2.png')
