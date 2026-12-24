# Golem de cobre refeito, rodada 2: 3 desenhos na cor do bloco de cobre. Uso: python3 golem_novo2.py <repo> <saida>
import sys,os; AQ=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[AQ,AQ+'/../bau',AQ+'/..']
import golem_ox1 as V; from golem_ox1 import *
from bau1 import R,med,pix
import bau1; from gm_tools import _f,_img
CC=caminho('block/copper_block'); V.CX.update({'nariz':((56,0),(-1,-13,-6),(2,3,2)),'haste':((37,8),(-1,-20,-1),(2,4,2)),'bola':((37,0),(-2,-24,-2),(4,4,4))})
R.update(d=med(pix('block/cut_copper',lambda c:c[0]<135),4), l=med(pix('block/copper_bulb_lit',lambda c:c[2]>190 and c[2]-c[0]>12),6),
 g=med(pix('entity/iron_golem/iron_golem',lambda c:c[1]>c[2]+22 and c[1]>=c[0] and abs(c[0]-c[1])<35),8), y=np.sort(oklab(de_hex(['#C29C56','#D5AB5E'])),0))
def F(w,h,L=.63,mat='c',g=.05): return bau1.F(h,w,L,g,mat)
class Golem:
    def __init__(s): s.f={}
    def monta(s):
        o=np.zeros((64,64,4))
        for n,(uv,_,(w,h,d)) in V.CX.items():
            u,v=uv
            for k,x,y in (('dir',0,d),('frente',d,d),('esq',d+w,d),('costas',2*d+w,d),('topo',d,0),('base',d+w,0)):
                if (n,k) in s.f: a=s.f[n,k].rgb(); o[v+y:v+y+a.shape[0],u+x:u+x+a.shape[1]]=a
        return np.rint(o)
def caixa(G,n,L=.63,mat='c'):
    w,h,d=V.CX[n][2]
    for k,a,b in (('frente',w,h),('costas',w,h),('dir',d,h),('esq',d,h)): G.f[n,k]=F(a,b,L,mat)
    G.f[n,'topo']=F(w,d,L+.05,mat,.03); G.f[n,'base']=F(w,d,L-.10,mat,.02)
    return [G.f[n,k] for k in('dir','frente','esq','costas')]
def faixa(fs,y0,y1,L=None,d=0,m=None):
    for f in fs: f.r(0,y0,f.w-1,y1,L,d,m)
def pt(f,x,y,L,m='c'): f.r(x,y,x,y,L,m=m)
def membros(G,ombro=('c',.52),punho=('c',.55),bota=('d',.36)):
    for n in('bd','be'):
        fs=caixa(G,n); m,L=ombro; faixa(fs,0,2,L,m=m); faixa(fs,0,0,d=.05); faixa(fs,3,3,.72); faixa(fs,6,6,d=-.07)
        m,L=punho; faixa(fs,7,9,L,m=m); faixa(fs,7,7,d=.07); faixa(fs,9,9,d=-.05)
        G.f[n,'topo'].r(0,0,2,3,ombro[1]+.08,m=ombro[0]); G.f[n,'base'].r(0,0,2,3,punho[1]-.08,m=punho[0])
    for n in('pd','pe'):
        fs=caixa(G,n,.61); faixa(fs,0,0,.47); faixa(fs,1,1,.69); m,L=bota; faixa(fs,3,4,L,m=m); faixa(fs,3,3,d=.05); G.f[n,'base'].r(0,0,3,3,L-.05,m=m)
def olho(f,m,a,b):
    for x,y in ((1,1),(5,2)): f.r(x,y,x+1,y,m=m); f.r(x,y+1,x+1,y+1,m=m); f.L[y,x:x+2]=a; f.L[y+1,x:x+2]=b
def orelha(f,m='c',a=.72,b=.50):   # parafuso redondo do lado da cabeca, 4x3
    f.r(4,1,5,1,.78,m=m); f.r(4,2,5,2,.70,m=m); f.r(4,3,5,3,.48,m=m)
def g3():   # irmao caçula do golem de ferro: visor de ondas no peito, engrenagem nas costas
    G=Golem(); membros(G); di,fr,es,co=caixa(G,'cab'); faixa([di,fr,es,co],0,0,d=.06); faixa([di,fr,es,co],4,4,.50)
    fr.r(1,4,6,4,.34,m='d'); olho(fr,'y',.76,.70); orelha(di); orelha(es)
    t=G.f['cab','topo']; t.r(0,0,7,9,d=-.02); t.r(2,2,5,7,d=.06); t.r(2,7,5,7,d=-.12)
    di,fr,es,co=caixa(G,'corpo'); faixa([di,fr,es,co],5,5,.50); faixa([di,fr,es,co],0,0,.52)
    fr.r(0,0,7,5,.52); fr.r(1,1,6,4,.50,m='g'); fr.r(1,1,6,1,d=-.05)
    for x,y in ((1,3),(2,2),(3,1),(3,2),(4,3),(4,4),(5,2),(6,3)): fr.r(x,y,x,y,.90,m='g')
    co.r(0,1,7,4,.50); D={'1':('c',.76),'2':('c',.64),'0':('d',.33)}
    bau1.desenho(co,1,0,['..11..','.1112.','110022','110022','.1222.','..22..'],D)
    return G
def g4():   # lampada de cobre: peito e olhos acesos em azul, ombros de ardosia, antena com bulbo
    G=Golem(); membros(G,('a',.46),('a',.46),('a',.40)); fs=di,fr,es,co=caixa(G,'cab'); faixa(fs,0,0,d=.06); faixa(fs,4,4,d=-.08)
    fr.r(0,1,7,3,.42,m='a'); di.r(7,1,9,3,.42,m='a'); es.r(0,1,2,3,.42,m='a'); fr.r(0,3,7,3,.36,m='a'); olho(fr,'l',.95,.82)
    t=G.f['cab','topo']; t.r(2,3,5,6,.44,m='a'); t.r(2,3,5,3,.52,m='a')
    fs=di,fr,es,co=caixa(G,'corpo'); faixa(fs,5,5,.52)
    B={'c':('c',.62),'C':('c',.72),'a':('a',.42),'A':('a',.54),'1':('l',.98),'2':('l',.88),'3':('l',.78),'k':('a',.34)}
    bau1.desenho(fr,0,0,['aCCCCCCA','ac2211cA','ac3221ca','ac3322ca','kc3332ca','kkcccckk'],B)
    for f in(di,es): f.r(1,1,4,4,.44,m='a'); f.r(1,1,4,1,.52,m='a'); f.r(1,4,4,4,.36,m='a')
    co.r(1,1,6,4,.54); [co.r(1,y,6,y,.36,m='a') for y in(1,3)]; [co.r(1,y,6,y,.72) for y in(2,4)]
    caixa(G,'haste',.62); fs=caixa(G,'bola',.85,'l'); faixa(fs,3,3,.44,m='a'); faixa(fs,2,2,.78)
    for f in fs: f.r(2,0,3,0,.98,m='l'); f.r(0,1,0,2,.76,m='l')
    G.f['bola','topo'].r(0,0,3,3,.92,m='l'); G.f['bola','base'].r(0,0,3,3,.40,m='a'); return G
def g5():   # bau ambulante: cabeca = tampa do bau de cobre, com alca, e o ferrolho vira nariz
    G=Golem(); membros(G,('c',.54),('f',.62),('a',.42)); fs=di,fr,es,co=caixa(G,'cab'); faixa(fs,0,0,d=.10); faixa(fs,3,3,d=.05); faixa(fs,4,4,.44,m='c'); olho(fr,'y',.76,.70)
    t=G.f['cab','topo']; t.r(0,0,7,9,.72); t.r(1,1,6,8,.50,m='a'); t.r(1,1,6,1,.42,m='a'); t.r(1,8,6,8,.55,m='a'); t.r(1,4,6,4,.86,m='f'); t.r(1,5,1,5,.72,m='f'); t.r(6,5,6,5,.72,m='f'); t.r(2,5,5,5,.38,m='a')
    fs=di,fr,es,co=caixa(G,'corpo'); faixa(fs,0,0,.50); faixa(fs,5,5,.52)
    for f in fs: f.r(1,1,f.w-2,4,.66); f.r(1,1,f.w-2,1,.56); f.r(1,4,f.w-2,4,.74)
    fr.r(2,2,5,2,.84,m='f'); fr.r(2,3,2,3,.66,m='f'); fr.r(5,3,5,3,.66,m='f'); fr.r(3,3,4,3,.46)
    for x in(1,5): co.r(x,0,x+1,1,.72,m='f'); co.r(x,1,x+1,1,.58,m='f')
    fs=caixa(G,'nariz',.70,'f'); faixa(fs,0,0,.84); faixa(fs,1,1,.52); return G
NOME=[('3','robozinho','irmão do golem de ferro',g3),('4','lâmpada','peito e olhos acesos',g4),('5','baú ambulante','tampa, alça e ferrolho',g5)]
def ver2(a,*k,**q): return V.ver(a,*k,**q)
if __name__=='__main__':
    b=fundos(abrir(G+'copper_golem.png',False)) if False else abrir(V.G+'copper_golem.png',False); T=[('atual','','',b)]
    for n,t,s,f in NOME: a=f().monta(); salvar(a,f'{OUT}/golem-novo-{n}.png'); T.append((n+'. '+t,s,n,a))
    K=400; o=Image.new('RGB',(20+4*K,90+3*K),(90,110,80)); d=ImageDraw.Draw(o)
    for i,(t,s,n,a) in enumerate(T):
        x=20+i*K; d.text((x+4,10),t,fill='white',font=_f(28)); d.text((x+4,48),s,fill=(225,230,210),font=_f(20))
        for j,(gi,al) in enumerate(((-30,18),(30,18),(150,18))): o.paste(V.ver(a,gi,al,13.5,K-12,K-12,centro=-12.3),(x,86+j*K))
    bl=_img(abrir(CC)).resize((96,96),0); o.paste(bl,(30,86+K-12-106)); d.text((30,86+K-12-134),'bloco',fill='white',font=_f(18))
    o.save(OUT+'/golem-rodada2.png')
