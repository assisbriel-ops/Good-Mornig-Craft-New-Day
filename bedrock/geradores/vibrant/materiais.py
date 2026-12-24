"""Materiais da GM para o Vibrant Visuals (Bedrock).
uso: python3 materiais.py <pasta pacote/> <bedrock-samples> <saida>
Para cada textura da GM escreve <nome>.texture_set.json e <nome>_mers.tga
(R metal, G brilho proprio, B aspereza, A luz que atravessa). O original serve so de
guia do que cada coisa e feita; a mascara nasce dos pixels da GM. Sem relevo: a GM e pintada."""
import json,os,re,sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from scipy.spatial import cKDTree
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from tga import ler,gravar
from regras import *

PACOTE,AMOSTRA,SAIDA=(sys.argv[1:4]+['','',''])[:3]
GM=PACOTE+'/textures/';VN=AMOSTRA+'/resource_pack/textures/'
PASTAS=('blocks','entity','items','models','painting','particle','particles','trims')

def achar(raiz,k):
    for e in('.tga','.png'):
        if os.path.exists(raiz+k+e):return raiz+k+e
def oklab(c):
    c=c[...,:3]/255.;c=np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
    l=c@np.array([[.4122214708,.5363325363,.0514459929],[.2119034982,.6806995451,.1073969566],[.0883024619,.2817188376,.6299787005]]).T
    return np.cbrt(l)@np.array([[.2104542553,.7936177850,-.0040720468],[1.9779984951,-2.4285922050,.4505937099],[.0259040371,.7827717662,-.8086757660]]).T
def visivel(k,c):
    if k.startswith('entity'):return np.ones(c.shape[:2],bool)
    v=c[...,3]>8
    return v if v.any() else np.ones(c.shape[:2],bool)
def quadros(k,c):
    """altura de um quadro da tira animada"""
    h,w=c.shape[:2];return w if k.startswith('blocks') and h>w and h%w==0 else h
def tracos(k,c,peso):
    h,w=c.shape[:2];q=quadros(k,c);y,x=np.mgrid[:h,:w];o=oklab(c)
    p=np.stack([(x+.5)/w,((y%q)+.5)/q],-1)*peso
    return np.concatenate([o*np.array([1,2.2,2.2]),p],-1)

def guia(k):
    """textura do original que diz de que material e feita"""
    if k in GUIA:return GUIA[k]
    if 'sculk' in k and k.startswith('blocks/'):return PAINEL
    if os.path.exists(VN+k+'.texture_set.json'):return k
    if k.startswith('items/egg_'):return 'items/spawn_eggs/spawn_egg_cow'
    n=k.split('/')[-1]
    if k.startswith('blocks/gm/'):
        for x in variantes(n):
            for b in('blocks/','blocks/deepslate/'):
                if os.path.exists(VN+b+x+'.texture_set.json'):return b+x
    return None

def mers_original(g):
    t=open(VN+g+'.texture_set.json',encoding='utf-8').read();t=re.sub(r'//.*','',t)
    j=json.loads(t)['minecraft:texture_set'];m=j['metalness_emissive_roughness_subsurface'];d=os.path.dirname(g)
    if isinstance(m,str):m=ler(achar(VN,d+'/'+m))
    else:m=np.array(m,np.uint8).reshape(1,1,4)
    c=ler(achar(VN,g))
    if m.shape[:2]!=c.shape[:2]:
        H,W=c.shape[:2];h,w=m.shape[:2];m=m[(np.arange(H)*h//H)[:,None],np.arange(W)*w//W]
    return c,m.astype(float)

def mascara(k,c,regra):
    """onde a luz (ou a pedrinha do minerio) esta no desenho da GM"""
    o=oklab(c);L=o[...,0];C=np.hypot(o[...,1],o[...,2]);t=regra[0]
    if t=='tudo':return np.ones(L.shape,bool)
    if t=='nada':return np.zeros(L.shape,bool)
    alto=lambda n:np.arange(L.shape[0])[:,None]%L.shape[1]<(regra[n] if len(regra)>n else 1)*L.shape[1]
    if t=='claro':return (L>=regra[1])&alto(2)
    if t=='cor':
        h=np.degrees(np.arctan2(o[...,2],o[...,1]))%360;a,b=regra[1];d=(h>=a)&(h<=b) if a<=b else (h>=a)|(h<=b)
        return d&(C>=regra[2])&(L>=(regra[3] if len(regra)>3 else 0))&alto(4)
    if t=='diferenca':
        b=ler(achar(GM,regra[1]%('gm/waxed_' if 'waxed_' in k else '')));hh=min(b.shape[0],b.shape[1]);h,w=c.shape[:2]
        b=b[(np.arange(h)%w)*hh//w][:,np.arange(w)*b.shape[1]//w]
        return (np.linalg.norm(o-oklab(b),axis=-1)>regra[2])&(L>=(regra[3] if len(regra)>3 else 0))
    if t=='fora':  # pixels que nao sao da pedra em volta
        P=np.concatenate([oklab(ler(achar(GM,b))).reshape(-1,3) for b in regra[1]])
        d,_=cKDTree(P).query(o.reshape(-1,3));return d.reshape(L.shape)>regra[2]
    raise ValueError(t)

def fazer(k):
    c=ler(achar(GM,k));g=guia(k);h,w=c.shape[:2];vis=visivel(k,c);L=oklab(c)[...,0]
    if g is None:vc,vm=c,np.zeros(c.shape)+[0,0,225,0]
    else:vc,vm=mers_original(g)
    vv=visivel(g or k,vc) if vc[...,3].any() else np.ones(vc.shape[:2],bool)
    a=vm[vv];med=a.mean(0);out=np.zeros((h,w,4));sem=k[:6]!='blocks'
    base=nome_base(k)
    um=(np.ptp(a[:,0])<=40 and np.ptp(a[:,3])<=215 and a[:,1].max()==0) or UM_SO.search(k) or a.shape[0]<2
    luz=LUZ.get(base)
    if luz is None and k[:5] in('block','items','paint'):luz=(('nada',),0,None)
    if um and g:out[:]=[np.median(a[:,0]) if np.ptp(a[:,0])==0 else med[0],0,med[2],med[3]]
    elif g:
        peso=.25 if not k.startswith('entity') else 3.
        T=tracos(g,vc,peso)[vv];A=a
        if len(T)>40000:s=np.linspace(0,len(T)-1,40000).astype(int);T,A=T[s],A[s]
        n=min(5,len(T));d,i=cKDTree(T).query(tracos(k,c,peso).reshape(-1,5),k=n)
        i=i.reshape(-1,n);out=np.median(A[i],1).reshape(h,w,4)
        out[...,2]=A[i][...,2].mean(1).reshape(h,w)
    else:out[:]=med
    if not sem and not re.search(r'enchanting|honey|chorus|lamp|bulb',k):out[...,3]=0 if re.search(r'door|chest|piston',k) else med[3]
    if k.startswith('items/'):
        onde,val=metal_item(k);o=oklab(c);C=np.hypot(o[...,1],o[...,2]);h=np.degrees(np.arctan2(o[...,2],o[...,1]))%360
        if out[...,3].min()<out[...,3].max():out[...,3]=med[3]
        out[...,0]=0;out[...,2]=med[2]
        if onde:
            m=C<.035 if onde=='cinza' else ~((h>35)&(h<95)&(C>.02)&(C<.11)&(L<.72)&('copper' not in k or L<.42)) if not 'chain' in k else C>=0
            out[m,0]=val[0]/.7;out[m,2]=val[1];out[...,3]=0
    if SEM_ATRAVESSAR.match(k):out[...,3]=0
    if base in MINERIO:
        host,val=MINERIO[base];m=mascara(k,c,('fora',host,.05));out[:]=[0,0,228,0];out[m]=val
    if luz:
        regra,forca,fundo=luz;m=mascara(k,c,regra)&(c[...,3]>8);out[...,1]=0
        f=forca if forca else max(a[:,1].max(),20)
        out[m,1]=f;out[m,0]=0
        if fundo:out[~m]=[fundo[0],0,fundo[1],fundo[2]]
    # acabamento da GM: fosco e calmo; metal acetinado; so vidro, gelo, agua e gema brilham
    M,E,R,S=[out[...,j].copy() for j in range(4)]
    M[M<40]=0
    vidro=VIDRO.search(k);metal=M>=40
    if not vidro:
        M=M*.7
        r=np.where(R>=140,226,np.where(metal,np.maximum(R,115),R*.5+90))
        Lm=L[vis].mean();r=r-np.clip((L-Lm)*60,-9,9)*(1-(E>0))
        R=np.where(E>0,np.maximum(R,200),r)
    out=np.stack([M,E,R,S],-1)
    if not vis.all():
        q=out[vis].mean(0);q[1]=0;out[~vis]=q
    return np.clip(out.round(),0,255).astype(np.uint8)

def um(k):
    try:
        m=fazer(k);d=SAIDA+'/textures/'+k;os.makedirs(os.path.dirname(d),exist_ok=True);n=os.path.basename(k)
        gravar(d+'_mers.tga',m)
        json.dump({'format_version':'1.21.30','minecraft:texture_set':{'color':n,'metalness_emissive_roughness_subsurface':n+'_mers'}},open(d+'.texture_set.json','w'),indent=1)
        return None
    except Exception as e:return f'{k}: {type(e).__name__} {e}'
def lista():
    r=set()
    for p in PASTAS:
        for d,_,x in os.walk(GM+p):
            for f in x:
                b,e=os.path.splitext(f)
                if e in('.png','.tga') and not b.endswith('_mers'):r.add(os.path.relpath(d+'/'+b,GM))
    if achar(GM,'flame_atlas'):r.add('flame_atlas')
    return sorted(r-FORA)
if __name__=='__main__':
    ks=lista();sem=[k for k in ks if guia(k) is None]
    with ProcessPoolExecutor() as ex:er=[e for e in ex.map(um,ks,chunksize=20) if e]
    print(len(ks),'materiais; sem guia (fosco simples):',sem);print('\n'.join(er) or 'sem erros');sys.exit(bool(er))
