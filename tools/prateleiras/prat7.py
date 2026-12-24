# Prateleiras, rodada 7: 16 mangue, 17 e 18 cerejeira, 19 bambu (com modelo proprio, para a corda dar a volta). Rodar na raiz do repo.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import prat1
from prat6 import *; from prat1 import _f,_img
def aplica(o,W,q): k=~np.isnan(W);o[k,:3]=cor(q,W[k]);return o
def nan(): return np.full((32,32),np.nan)
def aberto(V,F,s,poste=.30):                        # vao inteiro: so a sombra das pontas, nada perto do item
    r=np.random.default_rng(s)
    def f(y,x,a,b,sd):
        V[y:y+8,x:x+16]=.45+grao(8,16,sd)*1.3+np.random.default_rng(sd+500).normal(0,.09,(8,16));F[y:y+8,x:x+16]=True;V[y,x:x+16]-=.35;V[y+1,x:x+16]-=.12
        for c,ok in((0,a),(15,b)):
            if ok and poste is None: V[y+1:y+8,x+c]=.95+r.normal(0,.1,7)      # so uma emenda de leve, longe do item
            elif ok: F[y:y+8,x+c]=False;V[y:y+8,x+c]=poste+r.normal(0,.05,8)
    f(4,0,1,1,s+4)
    for k,(y,x,a,b) in enumerate(LIG): f(y,x,a==1,b==15,s+9+k)
def mangue2(m,s=501):                               # o arco sobe para a tabua da frente; o vao fica livre
    V,F=base_lat('liso')(s);regua(V,0,s+2);regua(V,12,s+3);W=nan();r=np.random.default_rng(s);aberto(V,F,s,None)
    curva=[3,3,2,2,2,1,1,1,1,1,1,2,2,2,3,3]
    V[3,:16]=.45+grao(1,16,s+40)[0]
    for i,c in enumerate(curva):
        W[c,i]=.72+r.normal(0,.11)
        for j in range(c+1,4): V[j,i]=.16+.07*(j-c-1)+r.normal(0,.05)
    W[13,:16]=.52+r.normal(0,.11,16);V[14,:16]-=.16
    for c0,_,_ in LADOS:
        for y in(2,13): W[y,c0:c0+3]=.60+r.normal(0,.10,3);V[y+1,c0:c0+3]-=.2
    return aplica(pinta(V,m,F),W,faixa('mangrove_door_top.png',.74,1.))
def ameixa(o,F,V): # fundo no tom escuro da moldura da porta de cerejeira
    g=faixa('cherry_door_top.png',.2,.5);o[F,:3]=cor(g,np.clip((V[F]-.1)*.9,0,1));return o
def flor(m,s=531):                                  # cerejeira: galho florido correndo na tabua de cima
    V,F=base_lat('liso')(s);regua(V,0,s+2);regua(V,12,s+3);P,G=nan(),nan();r=np.random.default_rng(s);aberto(V,F,s,None);V[1:4,:16]=V[1:4,:16]*.45+.10
    for x,y in enumerate((2,2,2,2,2,1,1,1,1,1,2,2,2,2,2,2)): G[y,x]=.62+r.normal(0,.12)
    G[3,5]=.5;G[4,5]=.45;G[3,10]=.5
    def cacho(y,x,n=0):                              # florzinha 2x2 com uma petala solta
        for j,i,v in((0,0,.92),(0,1,.72),(1,0,.66),(1,1,.42)): P[y+j,x+i]=v+r.normal(0,.04)
        G[y:y+2,x:x+2]=np.nan
        if n: P[y+1,x+n]=.6
    for y,x,n in((0,2,2),(0,8,-1),(1,13,-1)): cacho(y,x,n)
    cacho(4,5);P[4,10]=.9;P[3,7]=.7;P[10,5]=.75;P[11,10]=.6;P[13,3]=.7;P[14,9]=.8;P[13,12]=.62
    for k,(y,x,a,b) in enumerate(LIG): cacho(y,x+5);P[y,x+10]=.7;P[y+7,x+4]=.7;P[y+6,x+10]=.6
    for c0,t,f in LADOS:
        for i in range(3): G[2-(i==1),c0+i]=.6+r.normal(0,.1)
        cacho(1,c0+1);P[13,c0+1]=.7
    o=ameixa(pinta(V,m,F),F,V);o=aplica(o,G,faixa('cherry_door_top.png',.2,.5));return aplica(o,P,rampa_de('pink_petals.png',.55,1.))
def torii(m,s=561):                                 # cerejeira: portal japones, capa escura em cima e viga rosa
    V,F=base_lat('liso')(s);regua(V,0,s+2);regua(V,12,s+3);G=nan();r=np.random.default_rng(s);aberto(V,F,s,None)
    G[0,:16]=.85+r.normal(0,.1,16);G[1,:16]=.45+r.normal(0,.12,16)
    G[1,5:11]=np.nan;V[1,5:11]=.92;V[2,:16]=.74+grao(1,16,s+41)[0];V[2,[0,1,2,3,4,11,12,13,14,15]]-=.12   # a capa curva para baixo nas pontas
    G[15,:16]=.40+r.normal(0,.12,16);G[14,:16]=.75+r.normal(0,.12,16)
    for c0,_,_ in LADOS:
        for y,v in((0,.85),(1,.45),(14,.75),(15,.40)): G[y,c0:c0+3]=v+r.normal(0,.1,3)
        V[2,c0:c0+3]-=.2
    o=ameixa(pinta(V,m,F),F,V);return aplica(o,G,faixa('cherry_door_top.png',.2,.5))
# ---- bambu: folha principal (frente, costas e ligadas) + folha extra com topo, fundo e laterais
def corda_q(): return faixa('bamboo_fence_gate.png',.40,.62)
CORDA=(1,2,13,14)
def bambu2(m,s=591):
    o=prat6_bambu(s);q=corda_q();r=np.random.default_rng(s)
    def fio(a,y,x): a[y,x,:3]=cor(q,(.72 if (x+y//2)%2 else .30)+r.normal(0,.08))
    # costas: so varas deitadas, sem o desenho da lateral
    b=o[:16,16:].copy();b[:,:3]=b[:,4:7][:,::-1];b[:,13:]=b[:,10:13][:,::-1];n=r.uniform(-.014,.014,(16,6));l=oklab(b[:,[0,1,2,13,14,15],:3]);l[...,0]+=n;b[:,[0,1,2,13,14,15],:3]=np.clip(np.rint(rgb(l)),0,255);o[:16,16:]=b
    e=np.zeros((32,32,4));e[...,3]=255
    f=o[:16,:16].copy()
    e[0:5,:16]=np.stack([f[13],f[12],f[1],f[2],f[0]])      # topo: varas da frente vistas de cima (0 = tras, 4 = frente)
    e[5:10,:16]=np.stack([f[15],f[14],f[3],f[2],f[13]]);e[10:12,:16]=f[[1,12]];e[12:14,:16]=f[[15,3]]
    l=oklab(e[:14,:16,:3]);l[...,0]+=r.uniform(-.015,.015,(14,16));e[:14,:16,:3]=np.clip(np.rint(rgb(l)),0,255)
    for x in CORDA:
        for y in(*range(0,4),*range(12,16)): fio(o,y,x)
        for y in range(16): fio(o,y,16+x)
        for y in range(14): fio(e,y,x)
    T=lambda v:np.append(cor(QB,np.array(v)),255)
    QB=tons(m)
    for c0,frente in((16,1),(21,-1)):                       # laterais 5x16: vara grossa em pe e as pontas cortadas das deitadas
        g=grao(16,3,s+80+c0,False)
        for y in range(16):
            for i in range(5):
                k=i if frente==1 else 4-i                    # k: 0 = tras, 4 = frente
                if k<3: v=(.42,.62,.78)[k]+g[y,k]+(.30 if y in(4,11) else -.22 if y in(5,12) else 0)
                else:
                    v=.0 if (k==3)==(y%2==1) and y%2==1 else (.92 if y%2==0 else .70)
                    v+=r.normal(0,.05)
                    if y%2==1 and k==3: v=.14+r.normal(0,.04)
                e[y,c0+i]=T(v)
    for y in range(16,32): e[y]=e[y%14][r.permutation(32)] if False else e[2]
    return o,e
def prat6_bambu(s):                                          # a 15 sem as amarras verdes
    import prat6
    q=prat6.rampa_de;o=bambu('bamboo',461)
    a=o.copy();r=np.random.default_rng(s)
    for x in(1,14):                                          # tira a amarra: continua a vara do lado
        for y in(*range(0,4),*range(12,16)):
            l=oklab(o[y,x+(1 if x==1 else -1),:3]);l[0]+=r.uniform(-.02,.02);a[y,x,:3]=np.clip(np.rint(rgb(l)),0,255)
    return a
def modelo_bambu():                                          # mesmo formato do jogo, com topo, fundo e lados na folha extra
    A,E='#all','#extra';h=lambda *v:[k/2 for k in v]
    def f(uv,t,c=None): d={'uv':h(*uv),'texture':t};d.update({'cullface':c} if c else {});return d
    corpo={'from':[0,0,13],'to':[16,16,16],'faces':{'east':f((21,0,24,16),E,'east') ,'south':f((16,0,32,16),A,'south'),'west':f((18,0,21,16),E,'west'),'up':f((16,3,0,0),E,'up'),'down':f((16,10,0,7),E,'down')}}
    # lado leste: a esquerda da imagem e o fundo; lado oeste: a esquerda e a frente
    corpo['faces']['east']['uv']=h(16,0,19,16);corpo['faces']['west']['uv']=h(23,0,26,16)
    els=[corpo]
    for y0,y1,v0,v1 in((0,4,12,16),(12,16,0,4)):
        fs={'north':f((0,v0,16,v1),A),'east':f((19,v0,21,v1),E,'east'),'west':f((21,v0,23,v1),E,'west')}
        if y0==0: fs['up']=f((0,10,16,12),E);fs['down']=f((16,7,0,5),E,'down')
        else: fs['up']=f((16,5,0,3),E,'up');fs['down']=f((0,12,16,14),E)
        els.append({'from':[0,y0,11],'to':[16,y1,13],'faces':fs})
    return els
if __name__=='__main__':
    o,e=bambu2('bamboo');_img(e).save(OUT+'bamboo-19-extra.png')
    MODELO=prat1.modelo
    def modelo2(folha,itens=(),dx=0,parte='unpowered'):
        els=MODELO(folha,itens,dx,parte)
        if folha!='bamboo': return els
        els=els[3:]
        for x in json.loads(json.dumps(modelo_bambu())):
            x['from'][0]+=dx;x['to'][0]+=dx
            for g in x['faces'].values(): g['texture']={'#all':'bamboo','#extra':'extra'}[g['texture']]
            els.append(x)
        return els
    import prat4
    prat4.modelo=modelo2;B0=prat4.busca;prat4.busca=lambda d:B0({**d,'extra':e})
    def prancha4(MOD,arq):                                    # duas pranchas de duas viram uma
        ims=[]
        for i in(0,2): prat4.prancha(MOD[i:i+2],'_t.png');ims.append(Image.open(OUT+'_t.png').crop((0,0,950,1165)))
        P=Image.new('RGB',(1890,1165),(90,112,80));P.paste(ims[0],(0,0));P.paste(ims[1],(940,0));P.save(OUT+arq);os.remove(OUT+'_t.png')
    prancha4([('16 · Mangue','arco na tábua, vão todo livre','mangrove',mangue2),('17 · Cerejeira florida','galho florido na tábua de cima','cherry',flor),('18 · Cerejeira torii','portal japonês, capa escura em cima','cherry',torii),('19 · Bambu','corda do bote, dando a volta','bamboo',lambda m:o)],'prateleira-rodada7.png')
