# Cogumelo prateleira, rodada 1. Rodar na raiz do repositorio. Pinta cada pixel pela posicao dele no modelo 3D,
# entao topo, frente, lados e poros sempre continuam um no outro.
import sys,os,json;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from ver3d import *
A='assets/minecraft/textures/block/';P='proximas/26.3/'+A
hx=lambda s:np.array([[int(h[i:i+2],16) for i in(0,2,4)] for h in s.split()],float)
ABOB=hx('9F601D B36C20 C17324 D2802C DC832C EC8E33 FE9C3A')       # abobora
MARR=hx('684F33 8C673E 916D46 94714B')                            # bloco de cogumelo marrom
TALO=hx('A18B67 B79F83 C8B398 D5C49E E8D7B0')                     # miolo e talo do cogumelo, creme do favo
VERM=hx('813524 8F3D2A 9F422D')                                   # folha vermelha do choupo
LARJ=hx('C16F2B CE7931 DF8135 EC893B')                            # folha laranja do choupo
AMAR=hx('D98322 E49229 EBA125 F1AF38')                            # folha amarela do choupo
def tom(r,v):
    v=float(np.clip(v,0,1))*(len(r)-1);i=min(int(v),len(r)-2);return r[i]+(r[i+1]-r[i])*(v-i)
def ruido(*k): return np.random.default_rng(abs(hash(tuple(int(round(q*2))+99 for q in k)))%2**32).uniform(-1,1)
FN=['up','down','north','south','west','east']
def modelo(leques):
    """leque = (caixas [(x0,x1,z0)], y0, y1): meia lua em degraus. Uma folha: topo, fundo, frente e lados de cada leque."""
    els=[];cx=cy=ch=0
    def vaga(w,h):
        nonlocal cx,cy,ch
        if cx+w>32: cx=0;cy+=ch;ch=0
        q=(cx,cy);cx+=w;ch=max(ch,h);assert cy+h<=32,(cy,h);return q
    for cs,y0,y1 in leques:
        X0,X1,Z0=min(c[0] for c in cs),max(c[1] for c in cs),min(c[2] for c in cs);W,D,H=X1-X0,16-Z0,y1-y0
        t,b,n,w,e=vaga(W,D),vaga(W,D),vaga(W,H),vaga(D,H),vaga(D,H);cs=sorted(cs,key=lambda c:-c[2]);z1=16
        for x0,x1,z0 in cs:
            r=lambda o,a,c,d,f:[(o[0]+a)/2,(o[1]+c)/2,(o[0]+d)/2,(o[1]+f)/2];f={}
            f['up']=r(t,x0-X0,z0-Z0,x1-X0,z1-Z0);f['down']=r(b,x0-X0,16-z1,x1-X0,16-z0)
            f['north']=r(n,X1-x1,0,X1-x0,H);f['west']=r(w,z0-Z0,0,z1-Z0,H);f['east']=r(e,16-z1,0,16-z0,H)
            els.append(dict(**{'from':[x0,y0,z0],'to':[x1,y1,z1]},faces={k:{'uv':v,'texture':'#all'} for k,v in f.items()}));z1=z0
    return {'elements':els}
def pintar(m,cor,fundo):
    im=np.zeros((32,32,4));im[...,:3]=fundo;im[...,3]=255
    for e in m['elements']:
        for f,g in e['faces'].items():
            u=np.array(g['uv'],float)*2;o,a,b=[np.array(q,float) for q in cantos(f,e['from'],e['to'])]
            nu,nv=int(round(abs(u[2]-u[0]))),int(round(abs(u[3]-u[1])))
            for j in range(nv):
                for i in range(nu):
                    p=o+(a-o)*(i+.5)/nu+(b-o)*(j+.5)/nv
                    x=int(np.floor(u[0]+(i+.5)*np.sign(u[2]-u[0])));y=int(np.floor(u[1]+(j+.5)*np.sign(u[3]-u[1])))
                    im[y,x,:3]=cor(f,p,e)
    return np.clip(im,0,255)
def dist_borda(cs,x,z):                 # 0 = pixel da borda de fora; segue o contorno do leque
    dentro=lambda a,b:b>16 or any(c[0]<a<c[1] and b>c[2] for c in cs)
    for d in range(0,16):
        for i in range(-d-1,d+2):
            k=d+1-abs(i)
            for s in(-k,k):
                if not dentro(x+i,z+s): return d
    return 15
# ---------- 1: no modelo do jogo, aneis quadrados que acompanham a caixa
def cor1(est):
    m=json.load(open(AQ+f'shelf_mushroom_stage{est}.json'));cap,pe=m['elements']
    X0,_,Z0=cap['from'];X1=cap['to'][0]
    def topo(x,z,k=0):
        d=int(min(x-X0,X1-x,z-Z0)+k);t=(16-z);n=ruido(x,z,est)*.12
        seq=[(ABOB,.97),(ABOB,.80),(ABOB,.40),(ABOB,.66),(ABOB,.46),(ABOB,.38),(ABOB,.46)] if est else [(ABOB,.95),(ABOB,.72),(ABOB,.36),(ABOB,.50),(ABOB,.42)]
        r,v=seq[min(d,len(seq)-1)]
        if t<2: r,v=MARR,.62 if t<1 else .95                # encosta no tronco
        return tom(r,v+n)*(.90 if t<1 else 1)
    def cor(f,p,e):
        x,y,z=p;n=ruido(x,y,z,7)*.13
        if e is cap or e==cap:
            if f=='up': return topo(x,z)
            if f=='down':
                d=min(x-X0,X1-x,z-Z0)
                if d<1: return tom(TALO,.80+n)
                return tom(TALO,.50+(.16 if int(x)%2 else -.16)+n-.03*(z-Z0))
            r=cap['to'][1]-y;alt=cap['to'][1]-cap['from'][1]
            if r<1: return tom(MARR,.8+n) if z>15 else tom(ABOB,(.45 if z>13 and f!='north' else .72)+n)   # a cor vira a quina
            return tom(TALO,(.95 if r<2 else .55)+n)
        if f in('up','down'): return tom(MARR if z>14 else TALO,.30+(.2 if int(x)%2 else 0)+n)
        return tom(TALO,.25+(.22 if int(x if f in('north','south') else z)%2 else 0)+n)
    return m,pintar(m,cor,ABOB[1])
# ---------- 2 e 3: leques em meia lua
def leques(ls,estilo):
    m=modelo(ls);idx=[]
    for l in ls: idx+= [l]*len(l[0])
    dono={id(e):l for e,l in zip(m['elements'],idx)}
    def cor(f,p,e):
        cs,y0,y1=dono[id(e)];x,y,z=p;eps=1e-3;q=min(z,15.99);qx=x
        if f=='north': q=z+.5
        if f=='west': qx=x+.5
        if f=='east': qx=x-.5
        return estilo(f,cs,y0,y1,x,y,z,dist_borda(cs,qx,q),ls.index((cs,y0,y1)))
    return m,pintar(m,cor,ABOB[1])
def frango(f,cs,y0,y1,x,y,z,d,i):       # orelha gorda: laranja da folha, beira amarela, poros claros
    n=ruido(x,y,z,i)*.14;Z0=min(c[2] for c in cs);D=16-Z0
    if i==2: return tom(TALO,.45+(.22 if int(x if f in('north','up','down') else z)%2 else 0)+n)      # pe
    if f=='up':
        if i==1: return tom(MARR,.9+n) if z>15 else tom(ABOB,(.22 if z>14 else .42)+n)              # calombo junto do tronco
        if d==0: return tom(AMAR,.92+n)
        if d==1: return tom(LARJ,.95+n)
        ang=np.arctan2(x-8,16.5-z);g=.10*np.cos(ang*9)
        return tom(ABOB,.80-.55*(d-1)/(D-3)+g+n)
    if f=='down':
        if d==0: return tom(TALO,.95+n)
        return tom(TALO,.62-.05*d+(.12 if (int(x)+int(z))%3==0 else 0)+n)
    r=y1-y
    if i==1: return tom(ABOB,.36+n)
    if r<1: return tom(AMAR,.85+n)
    return tom(TALO,.95-.35*(r-1)/max(y1-y0-1,1)+n)
FAIXAS=[(TALO,.95),(ABOB,.80),(ABOB,.45),(MARR,.75),(ABOB,.22),(MARR,.6),(ABOB,.05),(MARR,.4),(MARR,.2)]
def peru(f,cs,y0,y1,x,y,z,d,i):         # cauda de peru: faixas finas de cores alternadas
    n=ruido(x,y,z,i)*.15
    if f=='up':
        r,v=FAIXAS[min(d,8)];return tom(r,v+n)
    if f=='down': return tom(TALO,(.9 if d==0 else .5+(.14 if int(x)%2 else -.05))+n)
    return tom(TALO,.88+n) if y1-y<1 else tom(TALO,.42+n)
G2=[([(1,15,11),(2,14,8),(4,12,6)],8,11),([(4,12,12),(5,11,11)],11,12),([(5,11,11)],6,8)]
P2=[([(3,13,12),(4,12,10),(6,10,9)],9,11),([(5,11,14)],11,12),([(6,10,13)],8,9)]
G3=[([(2,14,10),(3,13,8),(5,11,6)],8,10),([(7,15,12),(8,14,10)],12,14),([(1,9,12),(2,8,10)],4,6)]
P3=[([(3,12,12),(4,11,10),(5,10,9)],9,11),([(7,13,13),(8,12,12)],6,8)]
OPC={'atual':lambda s:(json.load(open(AQ+f'shelf_mushroom_stage{s}.json')),ler(P+f'shelf_mushroom_stage{s}.png')),
 '1':cor1,'2':lambda s:leques(G2 if s else P2,frango),'3':lambda s:leques(G3 if s else P3,peru)}
def tudo(k,s,pos=(0,0,0)):
    m,t=OPC[k](s);out=[]
    for f,p,uv,tx in elementos(m,t): out.append((f,p+np.array(pos,float),uv,tx))
    return out
if __name__=='__main__':
    from PIL import ImageDraw,ImageFont
    F=lambda t:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',t)
    lg,tp=ler(P+'poplar_log.png'),ler(P+'poplar_log_top.png');W,H1,H2=430,560,300;L=70
    NOM={'atual':'atual','1':'1 · Forma do jogo','2':'2 · Orelha gorda','3':'3 · Cachinho em leque'}
    o=Image.new('RGB',(W*4+50,L+H1+H2+30),(244,238,226));d=ImageDraw.Draw(o)
    for i,k in enumerate(NOM):
        x=10+i*(W+10);d.text((x+W/2,L/2),NOM[k],(60,36,20),F(28),'mm')
        c=[q for j in range(2) for q in cubo(lg,tp,(0,j*16,16))]
        cena=c+tudo(k,1)+tudo(k,0,(0,16,0))
        o.paste(render(cena,yaw=-38,pitch=28,esc=13,tam=(W,H1),centro=(6.5,16,14)),(x,L))
        o.paste(render(cubo(lg,tp)+tudo(k,1),yaw=-30,pitch=-32,esc=15,tam=(W,H2),centro=(8,8,11)),(x,L+H1+10))
        for s in(0,1):
            m,t=OPC[k](s)
            if k!='atual':
                j=json.load(open(AQ+f'shelf_mushroom_stage{s}.json'));m={**j,**m} if k!='1' else m
                if k!='1': m['textures']={'all':f'block/shelf_mushroom_stage{s}','particle':'block/shelf_mushroom_particle'}
                Image.fromarray(np.uint8(np.rint(t))).save(AQ+f'{k}-stage{s}.png');json.dump(m,open(AQ+f'{k}-stage{s}.json','w'))
    o.save(AQ+'cogumelo-rodada1.png')
