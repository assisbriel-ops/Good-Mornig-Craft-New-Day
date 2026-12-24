# Prateleiras, rodada 8: 20 carvalho palido, 21 carmesim (modelo proprio, chapeu em volta), 22 distorcido, 23 choupo. Rodar na raiz do repo.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import prat1,prat4
from prat7 import *; from prat1 import _f,_img
P263='proximas/26.3/'+B_;P214='proximas/1.21.4/'+B_;TAB0=prat1.tab
def tab(m): return abrir(P263+'poplar_planks.png')[:16] if m=='poplar' else TAB0(m)
prat1.tab=prat4.tab=tab
def tonsde(cam,lo=0,hi=1,n=6):                      # tons de um arquivo qualquer da GM
    a=abrir(cam)[:16,:16];l=oklab(a[...,:3])[a[...,3]>127];l=l[(l[:,0]>=lo)&(l[:,0]<=hi)];l=l[np.argsort(l[:,0])]
    return np.array([p.mean(0) for p in np.array_split(l,n)])
def desigual(a,s=5):                                 # quebra par de pixels iguais, um triz de claridade
    o=a.copy();r=np.random.default_rng(s)
    for _ in range(4):
        q=o[...,:3];e=np.zeros(q.shape[:2],bool)
        for ax in(0,1): e|=(q==np.roll(q,1,ax)).all(-1)
        l=oklab(q[e]);l[:,0]+=r.uniform(-.014,.014,len(l));o[e,:3]=np.clip(np.rint(rgb(l)),0,255)
    return o
def vitrine(m,s=701):                               # carvalho palido: a vitrine da porta de padaria
    V,F=base_lat('liso')(s);regua(V,0,s+2);regua(V,12,s+3);E=nan();r=np.random.default_rng(s)
    def fundo(y,x,sd):                               # tabuas em pe, claras, na sombra do vao
        V[y:y+8,x:x+16]=.42+grao(8,16,sd,False)*1.1
        for k in(3,7,11,15): V[y:y+8,x+k]=.06+r.normal(0,.05,8)
        V[y,x:x+16]=.02+r.normal(0,.03,16);V[y+1,x:x+16]-=.2
    fundo(4,0,s+4)
    for k,(y,x,a,b) in enumerate(LIG): fundo(y,x,s+9+k)
    E[0,:16]=.95+r.normal(0,.06,16);E[1:3,:16]=.62+grao(2,16,s+20)*1.3;E[3,:16]=.25+r.normal(0,.08,16)
    E[12,:16]=.85+r.normal(0,.08,16);E[15,:16]=.25+r.normal(0,.08,16)
    V[13:15,:16]=.80+grao(2,16,s+21,False)*.8
    for k in(2,5,8,10,13): V[13:15,k]=.18+r.normal(0,.05,2)
    E[13:15,[0,15]]=.55+r.normal(0,.1,(2,2))
    for c0,t,f in LADOS:                             # lateral: moldura escura e a tabua clara no meio
        E[:16,c0:c0+3]=.58+grao(16,3,s+30+c0,False)*1.3
        E[2:6,c0+1]=np.nan;E[13:15,c0+1]=np.nan;E[0,c0:c0+3]=.9;E[15,c0:c0+3]=.2
    return aplica(pinta(V,m,F),E,tonsde(P214+'pale_oak_log.png',.30,.56))
def ferro_fita(m,s=731):                            # distorcido: listras do fungo e as fitas de ferro da porta
    V,F=base_lat('liso')(s);I=nan();r=np.random.default_rng(s)
    listra=np.array([.62,.50,.82,.55,.40,.66,.90,.58,.45,.60,.80,.52,.42,.70,.86,.56])
    for y in(0,12):
        V[y:y+4,:16]=listra+grao(4,16,s+y,False)*.6;V[y,:16]+=.12;V[y+3,:16]-=.24
        I[y+1,:16]=.74+r.normal(0,.05,16);I[y+2,:16]=.38+r.normal(0,.05,16)
        for c0,_,_ in LADOS: I[y+1,c0:c0+3]=.70+r.normal(0,.08,3);I[y+2,c0:c0+3]=.35+r.normal(0,.08,3)
        for x in(1,14): I[y+1,x]=.02
    def fundo(y,x):
        V[y:y+8,x:x+16]=listra*.85+grao(8,16,s+y+x,False)*.8-.05;F[y:y+8,x:x+16]=True;V[y:y+8,x:x+16]=(V[y:y+8,x:x+16]-.5)*1.5+.75
        V[y,x:x+16]-=.7;V[y+1,x:x+16]-=.3
    fundo(4,0)
    for y,x,a,b in LIG: fundo(y,x)
    g=np.linspace(.42,.80,6);return aplica(pinta(V,m,F),I,np.stack([g,g*0,g*0],-1))   # cinza puro, o ferro da GM
def outono(m,s=761):                               # choupo: madeira branca, ripas da porta ao fundo
    V,F=base_lat('liso')(s);regua(V,0,s+2);regua(V,12,s+3);C,A,Y=nan(),nan(),nan();r=np.random.default_rng(s)
    def fundo(y,x):
        C[y:y+8,x:x+16]=.52+grao(8,16,s+y+x)*1.6
        for j in(3,7): C[y+j,x:x+16]=.02+r.normal(0,.03,16)
        C[y,x:x+16]=.04+r.normal(0,.04,16);C[y+1,x:x+16]-=.22
    fundo(4,0)
    for y,x,a,b in LIG: fundo(y,x)
    def folhas(L):
        for y,x,v in L:
            for j,i,d in((0,0,.22),(0,1,.08),(1,0,-.05),(1,1,-.25)): A[y+j,x+i]=v+d
    folhas([(10,4,.55),(10,9,.70),(11,13,.62),(12,8,.45)]);A[11,11]=.5;A[13,14]=.40;A[11,6]=.35;Y[10,9]=.8;Y[11,3]=.6;Y[12,13]=.7;Y[13,8]=.5
    for y,x,a,b in LIG: folhas([(y+6,x+4,.55),(y+6,x+9,.70)])
    o=pinta(V,m,F);d='/mnt/project-files/choupo/porta-16-bottom.png'
    o=aplica(o,C,tonsde(d,.28,.62));o=aplica(o,A,tonsde(P263+'orange_poplar_leaves.png'));return aplica(o,Y,tonsde(P263+'yellow_poplar_leaves.png'))
def chapeu(m,s=791):                                # carmesim: chapeu de cogumelo em cima, lamelas, e o talo listrado
    o0,F=None,None;V,F=base_lat('liso')(s);r=np.random.default_rng(s)
    ver=tonsde(B_+'nether_wart_block.png',.40,.75);talo=tonsde(B_+'crimson_stem.png')
    def verm(h,w): return .62+grao(h,w,int(r.integers(1e6)))*1.8
    pal=np.array([.45,.40,.55,.85,.50,.35,.48,.60,.95,.45,.38,.50,.80,.55,.40,.52])
    T,R,B=nan(),nan(),nan()
    def ponto(Rm,Bm,y,x,h=2,w=2):
        for j in range(h):
            for i in range(w): Bm[y+j,x+i]=.95-.35*j-.15*i+r.normal(0,.05)
        for yy,xx in((y,x-1),(y+h,x),(y+h,x+w-1)):
            if 0<=yy<Rm.shape[0] and 0<=xx<Rm.shape[1]: Rm[yy,xx]=.08
    R[0:3,:16]=verm(3,16);R[0,:16]+=.22;R[2,:16]-=.2
    T[3,:16]=[.95 if i%2 else .05 for i in range(16)]+r.normal(0,.05,16)          # lamelas
    T[12:16,:16]=pal+grao(4,16,s+3,False)*.6;T[12,:16]+=.25;T[15,:16]-=.35
    for y,x,h,w in((0,1,2,2),(1,7,2,2),(0,13,2,2)): ponto(R,B,y,x,h,w)
    B[1,5]=.7;B[0,10]=.75
    T[4:16,16:]=np.tile(pal,1)+grao(12,16,s+5,False)*.6;T[15,16:]-=.35
    R[0:4,16:]=verm(4,16);R[0,16:]+=.2;R[3,16:]-=.35;ponto(R[:,16:],B[:,16:],0,3);ponto(R[:,16:],B[:,16:],1,11);B[2,23]=.7
    def fundo(y,x):
        V[y:y+8,x:x+16]=(pal-.5)*.9+.62+grao(8,16,s+y+x,False)*.9;F[y:y+8,x:x+16]=True;V[y,x:x+16]-=.7;V[y+1,x:x+16]-=.3
    fundo(4,0)
    for y,x,a,b in LIG: fundo(y,x)
    o=pinta(V,m,F);o=aplica(o,T,talo);o=aplica(o,R,ver);br=tonsde(B_+'nether_wart_block.png',.86,1.);o=aplica(o,B,br)
    # folha extra: topo e lados do chapeu, talo nas laterais
    T,R,B=nan(),nan(),nan()
    R[0:5,:16]=verm(5,16);R[4,:16]+=.15
    for y,x in((0,4),(2,9),(1,13)): ponto(R[:5],B[:5],y,x)
    B[3,1]=.75;B[3,6]=.65
    T[5:10,:16]=pal+grao(5,16,s+8,False)*.6-.1;T[10:12,:16]=pal+.2+grao(2,16,s+9,False)*.6
    T[12:14,:16]=np.array([.95 if i%2 else .05 for i in range(16)])+r.normal(0,.05,(2,16))
    for c0 in(16,21):
        T[4:16,c0:c0+5]=np.array([.50,.85,.45,.60,.42])[None]+grao(12,5,s+c0,False)*.6;T[15,c0:c0+5]-=.35;T[4,c0:c0+5]-=.3
        R[0:3,c0:c0+5]=verm(3,5);R[0,c0:c0+5]+=.2;R[3,c0:c0+5]=.12+r.normal(0,.05,5);T[12,c0:c0+5]+=.1
        ponto(R,B,1,c0+1)
    e=np.zeros((32,32,4));e[...,3]=255;e=aplica(e,T,talo);e=aplica(e,R,ver);e=aplica(e,B,br);e[14:,:16]=e[13,:16];e[16:,16:]=e[13,:16];e[:16,26:]=e[4:20,:6]
    return o,e
if __name__=='__main__':
    o,e=map(desigual,chapeu('crimson'));_img(e).save(OUT+'crimson-21-extra.png');MODELO=prat1.modelo
    def modelo2(folha,itens=(),dx=0,parte='unpowered'):
        els=MODELO(folha,itens,dx,parte)
        if folha!='crimson': return els
        els=els[3:]
        for x in json.loads(json.dumps(modelo_bambu())):
            x['from'][0]+=dx;x['to'][0]+=dx
            for g in x['faces'].values(): g['texture']={'#all':'crimson','#extra':'extra'}[g['texture']]
            els.append(x)
        return els
    prat4.modelo=modelo2;B0=prat4.busca;prat4.busca=lambda d:B0({**d,'extra':e})
    MOD=[('20 · Carvalho pálido','vitrine de padaria, como a porta','pale_oak',lambda m:desigual(vitrine(m))),('21 · Carmesim','chapéu de cogumelo com lamelas','crimson',lambda m:o),('22 · Distorcido','fitas de ferro, como a porta','warped',lambda m:desigual(ferro_fita(m))),('23 · Choupo','ripas da porta e folhas caídas','poplar',lambda m:desigual(outono(m)))]
    ims=[]
    for i in(0,2): prat4.prancha(MOD[i:i+2],'_t.png');ims.append(Image.open(OUT+'_t.png').crop((0,0,950,1165)))
    P=Image.new('RGB',(1890,1165),(90,112,80));P.paste(ims[0],(0,0));P.paste(ims[1],(940,0));P.save(OUT+'prateleira-rodada8.png');os.remove(OUT+'_t.png')
