import sys; sys.path[:0]=['tools','/mnt/project-files/filhotes']; sys.dont_write_bytecode=True
from gm_tools import *; from render3d import *
OUT='/mnt/project-files/filhotes/bezerro/'
v=abrir('proximas/1.21.5/a-adaptar/entity/cow/warm_cow.png'); f=v[11:14,7:13].copy()
corpo=rampa(v[4:32,18:62],9); chifre=rampa(v[0:4,22:26],5); creme=rampa(v[26:29,0:16],5); print(hexs(corpo),hexs(chifre),hexs(creme),hexs(f[0]),hexs(f[1]))
perna=v
# --- 19: vaca caramelo no molde novo ---
a=np.zeros((64,64,4)); a[:32]=v; a[0:4,22:26]=0
a[33,2:8]=f[0]; a[33,8:14]=f[2]; a[34:37,2:8]=f; a[34:37,1]=f[:,0]; a[34:37,8]=f[:,5]; a[34:37,9:15]=f
a[11:14,7:13]=v[11:14,[6,6,6,13,13,13]]
R=np.random.default_rng(3)
def chi(u0,w,h,dp,base):       # luz em cima, escuro embaixo, ponta mais clara
    for (u,vv),(fw,fh),*_,n in faces(dict(o=(0,0,0),s=(w,h,dp),uv=(u0,0))):
        for j in range(fh):
            for i in range(fw):
                q=base+(1 if n[1]>.5 else -1 if n[1]<-.5 else -.5*j)+R.uniform(-.4,.4)
                a[vv+j,u+i]=[*chifre[int(np.clip(round(q),0,4))],255]
chi(27,4,2,2,2); chi(39,2,2,2,3)
salvar(a,OUT+'vaca-19.png')
def tom(L): # cor do pelo da mae na claridade pedida
    l=oklab(corpo); l=l[np.argsort(l[:,0])]; L=np.clip(L,l[0,0],l[-1,0]); return rgb(np.array([L,np.interp(L,l[:,0],l[:,1]),np.interp(L,l[:,0],l[:,2])]))
cr=lambda L:rgb(np.array([L,*oklab(f[0,2,:3])[1:]*.9]))      # creme do focinho da mae
def pinta(claro,meia,seed=4):
    t=np.zeros((64,64,4)); R=np.random.default_rng(seed)
    for c in BEZERRO:
        for (u,w0),(w,h),o,di,dj,n in faces(c):
            for j in range(h):
                for i in range(w):
                    p=o+di*(i+.5)+dj*(j+.5)-n*.01; k=c['n']; g=R.normal(0,.009); e=claro(k,p,n)
                    if k in('corpo','cabeca'):
                        y0=6 if k=='corpo' else 9; q=(p[1]-y0)/6
                        L=.675 if n[1]>.5 else .54 if n[1]<-.5 else .575+.085*q
                        col=cr(.86 if n[1]>.5 else .80 if n[1]<-.5 else .80+.05*q+g) if e else tom(L+g)
                        if k=='corpo' and n[2]>.5 and i==4 and j<5: col=v[4+min(j*2,8),45,:3]
                    elif k=='perna':
                        if abs(n[1])>.5: col=v[17,9,:3] if n[1]<0 else tom(.6)
                        else: col=v[(20,22,24,27,28,31)[j] if meia else (20,22,23,24,25,31)[j],(i*5+int(p[0]*3+p[2]))%16,:3]
                    elif k=='orelha': col=chifre[3-2*j] if abs(n[1])<.5 else chifre[4 if n[1]>0 else 0]
                    else:
                        col=f[min(j,2) if abs(n[1])<.5 else 0 if n[1]>0 else 2,2,:3]; col=rgb(oklab(col)+[g*.7+(.015 if n[1]>.5 else 0),0,0])
                        if n[2]<-.5 and j==1 and i in(0,3): col=f[1,1,:3]
                    t[w0+j,u+i]=[*col,255]
    for x0 in(1,12):                                      # orelhas em U, como as da mae
        for dx,dy in((0,1),(0,2),(2,1),(2,2),(1,3)): px=t[23+dy,x0+dx]; px[:3]=rgb(oklab(px)+[-.13,0,0])
    olho=v[8:11,7:13,:3].reshape(-1,3); olho=olho[oklab(olho)[:,0].argmin()]
    for x in(5,10): t[25,x]=[*olho,255]
    return t
igual=lambda k,p,n:False
def barriga(k,p,n):
    if k=='corpo': return p[1]<7+.9*(np.sin(p[2]*.9+.6)>.1) or (n[2]<-.5 and p[1]<9 and abs(p[0])<2.2)
    if k=='cabeca': return p[1]<10 or (p[2]<-9 and p[1]<12.05 and abs(p[0])<2.1)
    return False
def estrela(k,p,n):
    if k=='cabeca':
        if n[2]<-.5: return (abs(p[0])<1 and 13<p[1]<15) or (0<p[0]<1 and 12<p[1]<13)
        return n[1]>.5 and -1<p[0]<0 and p[2]<-9
    return False
ops={20:pinta(igual,1),21:pinta(barriga,1),22:pinta(estrela,1)}
nome={20:'igual à mãe',21:'barriguinha clara',22:'estrelinha'}
for n,t in ops.items(): salvar(t,f'{OUT}bezerro-{n}.png')
F=lambda t:ImageFont.truetype(FONTE,t); W,Hh=1350,1080
o=Image.new('RGB',(W,Hh),(136,158,104)); d=ImageDraw.Draw(o); d.rectangle((0,610,W,Hh),fill=(122,143,92))
def cola(im,cx,base): o.paste(im,(int(cx-im.width/2),int(base-im.height)),im)
for k,n in enumerate(ops):
    im=Image.open(f'{OUT}bezerro-{n}.png'); cx=225+k*450
    d.text((cx-195,16),str(n),font=F(44),fill='white'); d.text((cx-125,32),nome[n],font=F(24),fill='white')
    cola(render(im,BEZERRO,38,20,16),cx,400)
    for dx,y in zip((-150,0,150),(0,-90,215)): cola(render(im,BEZERRO,y,14,7.5),cx+dx,580)
d.text((20,624),'19',font=F(44),fill='white'); d.text((90,640),'a mãe, já no molde novo',font=F(24),fill='white'); d.text((560,640),'todos na mesma escala',font=F(24),fill='white')
cola(render(Image.open(OUT+'vaca-19.png'),VACA_CALOR,38,20,11),260,1040)
for n,x in zip(ops,(660,900,1140)): cola(render(Image.open(f'{OUT}bezerro-{n}.png'),BEZERRO,38,20,11),x,1010); d.text((x-14,1025),str(n),font=F(24),fill='white')
o.save(OUT+'caramelo-rodada1.png')
