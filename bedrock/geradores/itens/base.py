"""Base da frente de itens: acha, para cada textura do Bedrock, a mesma textura do Vanilla Java (pelos pixels) e devolve a arte GM.
Precisa do repo da GM e do bedrock-samples (caminhos por variável de ambiente GM_REPO e BEDROCK)."""
import os,sys,glob,hashlib
import numpy as np
from PIL import Image
AQUI=os.path.dirname(os.path.abspath(__file__))
R=os.environ.get('GM_REPO','/home/user/good-mornig-craft-new-day')+'/'
V=os.environ.get('BEDROCK','/tmp/bedrock-samples')+'/resource_pack/textures/'
REPETIDO=[]
OUT=os.environ.get('SAIDA',AQUI)+'/para-a-base/textures/'
sys.path.insert(0,R+'tools')
from gm_tools import oklab,rgb,de_hex,lch
VS=lambda d:sorted((v for v in os.listdir(d) if v[0].isdigit()),key=lambda s:[int(x) for x in s.split('.')])
def abre(p):
    a=np.array(Image.open(p).convert('RGBA'));a[a[...,3]==0]=0;return a
def vazio(h=16,w=16):return np.zeros((h,w,4),np.uint8)
GM={}                                            # caminho Java (item/x) -> arquivo GM; o pacote 1.21.1 vale antes das próximas versões
for d in ['']+['proximas/'+v+'/' for v in VS(R+'proximas')]:
    b=R+d+'assets/minecraft/textures/'
    for p in glob.glob(b+'**/*.png',recursive=True):GM.setdefault(p[len(b):-4],p)
def gm(n):return abre(GM[n])
def q1(a):return a[:a.shape[1]] if a.shape[0]>a.shape[1] else a
FEITO={}
def grava(a,nome,origem):
    """nome com extensão, ex. 'items/apple.png'. TGA de 32 bits sem compressão, como o do jogo."""
    assert os.path.exists(V+nome),'nome não existe no Bedrock: '+nome
    if nome in FEITO:REPETIDO.append(nome);return      # o Java ja tem a peca: vale a dele
    a=np.clip(np.rint(a),0,255).astype(np.uint8);a[a[...,3]==0]=0
    os.makedirs(os.path.dirname(OUT+nome),exist_ok=True);Image.fromarray(a,'RGBA').save(OUT+nome,**({'orientation':1} if nome.endswith('.tga') else {}));FEITO[nome]=origem
def chave(a):return a.shape,hashlib.md5((a//4).tobytes()).hexdigest()
def vanilla_java():
    J={}
    for v in VS(R+'vanilla'):
        for p in glob.glob(R+f'vanilla/{v}/textures/**/*.png',recursive=True):
            n=p.split('/textures/')[1][:-4]
            if n.split('/')[0] in('gui','painting'):continue
            J.setdefault(chave(abre(p)),set()).add(n)
    return J
# ---- cor ----
def mult(a,cor):
    o=a.astype(float).copy();o[...,:3]*=np.asarray(cor,float)/255;return o
def hx(h):return de_hex(['#'+h.strip('#')])[0]
def rampa_de(*arrs,n=9,f=None):
    """n cores do mais escuro ao mais claro, tiradas dos pixels opacos."""
    p=np.concatenate([a[a[...,3]>200][:,:3] for a in arrs]).astype(float)
    if f is not None:p=p[f(p)]
    l=oklab(p);i=np.argsort(l[:,0]);l=l[i]
    return np.array([l[int(k)] for k in np.linspace(len(l)*.03,len(l)*.97-1,n)])
def repinta(a,ramp,m=None,L=None):
    """Troca a cor pela rampa (oklab), mantendo o valor relativo do desenho."""
    m=a[...,3]>0 if m is None else m&(a[...,3]>0)
    o=a.astype(float).copy();l=oklab(a[m][:,:3].astype(float))[:,0]
    lo,hi=(l.min(),l.max()) if L is None else L
    t=np.clip((l-lo)/max(hi-lo,1e-6),0,1)*(len(ramp)-1);i=np.minimum(t.astype(int),len(ramp)-2);f=(t-i)[:,None]
    o[m,:3]=rgb(ramp[i]*(1-f)+ramp[i+1]*f);return o
def cola(b,c,x=0,y=0):
    o=Image.fromarray(np.clip(b,0,255).astype(np.uint8),'RGBA');t=Image.new('RGBA',o.size);t.paste(Image.fromarray(np.clip(c,0,255).astype(np.uint8),'RGBA'),(x,y))
    return np.array(Image.alpha_composite(o,t))
def grade(txt,pal,h=16,w=16):
    """Desenho em letras: cada letra é uma cor da paleta (hex); '.' é vazio."""
    ls=[l for l in txt.strip('\n').split('\n')];assert len(ls)==h,len(ls)
    a=vazio(h,w)
    for y,l in enumerate(ls):
        assert len(l)==w,(y,l,len(l))
        for x,c in enumerate(l):
            if c!='.':a[y,x]=[int(pal[c][i:i+2],16) for i in(0,2,4)]+[int(pal[c][6:8],16) if len(pal[c])>6 else 255]
    return a
def grao(a,amp=.010,semente=1,m=None):
    """Grão leve da GM: traços de 2 px, sem pixel solto."""
    g=np.random.default_rng(semente);h,w=a.shape[:2];n=np.repeat(g.normal(0,1,(h,w//2+1)),2,1)[:,:w]
    s=a[...,3]>0 if m is None else m;o=a.astype(float).copy();l=oklab(o[s][:,:3]);l[:,0]+=np.clip(n[s],-1.5,1.5)*amp;o[s,:3]=rgb(l);return o
