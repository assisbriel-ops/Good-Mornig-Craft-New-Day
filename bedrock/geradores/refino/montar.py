"""Refino da interface para o telefone (ultima camada, depois das outras frentes).
uso: python3 montar.py PACOTE ORIGINAIS   (ORIGINAIS = bedrock-samples/resource_pack)
1. pixels transparentes sem cor (a mira do jogo soma cor e mostrava um quadrado)
2. pecas que esticam: miolo liso no sentido em que o jogo estica, cantos inteiros dentro da margem
3. materiais do celular sem marcas dos espacos nem emendas
So usa cores que ja estavam em cada peca."""
import sys,os,glob,json,re
import numpy as np
from PIL import Image
P,B=sys.argv[1].rstrip('/')+'/',sys.argv[2].rstrip('/')+'/'
G='/home/user/good-mornig-craft-new-day/assets/minecraft/textures/gui/container/'
U=P+'textures/ui/'
mud=[]
def le(p):return np.array(Image.open(p).convert('RGBA'))
def sv(p,a):
    a=np.clip(np.round(a),0,255).astype('uint8')
    if os.path.exists(p) and Image.open(p).mode=='RGBA' and np.array_equal(le(p),a):return
    Image.fromarray(a,'RGBA').save(p);mud.append(os.path.relpath(p,P))
def suave(a,s,e):
    p=max(1,int(s*3));k=np.exp(-np.arange(-p,p+1)**2/(2*s*s));k/=k.sum()
    b=np.pad(a,[(p,p) if i==e else (0,0) for i in range(a.ndim)],'symmetric' if p<=a.shape[e] else 'edge')
    return np.apply_along_axis(lambda v:np.convolve(v,k,'valid'),e,b)
def pinta(a,s,e):
    "alisa so a cor; o recorte fica e o transparente nao escurece ninguem"
    p=a[...,3:]/255;c=suave(a[...,:3]*p,s,e)/np.maximum(suave(p,s,e),1e-4);return np.dstack([np.where(p>0,c,a[...,:3]),a[...,3]])
# ---------- 1
def transparentes():
    for f in glob.glob(P+'textures/ui/**/*.png',recursive=True)+glob.glob(P+'textures/gui/**/*.png',recursive=True):
        a=le(f);z=a[...,3]==0
        if not a[z][:,:3].any():continue
        o=B+os.path.relpath(f,P)
        if os.path.exists(o):
            v=le(o)
            if v[v[...,3]==0][:,:3].any() and not f.endswith('gui/icons.png'):continue
        a[z]=0;sv(f,a)
# ---------- 2
def esticadas():
    X=('*lassic-button*','button_borderless_*','normal_stroke_button','NormalButton*','disabledButton*','pocket_button_*','edit_box_indent*','dropdown_background','slider_background*','slider_progress*',
       'realms_button_borderless_*','greyBorder','tooltip_default_background','beacon_*button*','gm/celular/linha*','gm/celular/enchantment_slot*','gm/avisos/conquista','pause_screen_border','recipe_back_panel','cell_image_red')
    XY=('realms_button_borderless_*','greyBorder','tooltip_default_background','pause_screen_border','recipe_back_panel','cell_image_red')
    Y=('ScrollBox','ScrollHandle','newTouchScrollBox','touchScrollBox','gm/aldeao/scroller')
    ex=lambda L:{f[:-4] for q in L for f in glob.glob(U+q+'.png')}
    sx,sy=ex(X)|ex(XY),ex(XY)|ex(Y)
    for s in sorted(sx|sy):
        n=os.path.relpath(s,U);j=next((r+'textures/ui/'+n+'.json' for r in(P,B) if os.path.exists(r+'textures/ui/'+n+'.json')),None)
        if not j:continue
        d=json.loads(re.sub(r'//.*','',open(j,encoding='utf-8-sig').read()))
        if 'nineslice_size' not in d:continue
        m=d['nineslice_size'];m=[m]*4 if not isinstance(m,list) else m
        a=le(s+'.png').astype(float);h,w=a.shape[:2]
        if d.get('base_size',[w,h])!=[w,h]:print('escala propria, pulei',n);continue
        l,t,r,b=map(int,m)
        # a margem cresce ate caber o canto (recorte e risco escuro)
        c=a[:,w//2-1:w//2+1].mean(1);c2=a[h//2-1:h//2+1].mean(0)
        if s in sx and w>20:
            dif=lambda x:max(np.abs(a[:3,x,3]-c[:3,3]).max(),np.abs(a[-3:,x,3]-c[-3:,3]).max(),(c[:,:3].mean(1)-a[:,x,:3].mean(1)).max())
            while l<10 and dif(l)>28:l+=1
            while r<10 and dif(w-1-r)>28:r+=1
        q=max(l,r);lim=(h-2)//2
        if q>max(m) and w>20:
            l=r=q;t=b=max(t,min(q,lim))
        inteira=a[...,3].min()==255 and w>100 and s not in ex(('slider_progress*',))   # sem canto: alisa de ponta a ponta
        L,R,T,D=(0,w,0,h) if inteira else (l,w-r,t,h-b)
        if s in sx and R-L>2:a[:,L:R]=pinta(a[:,L:R],(R-L)/3,1)
        if s in sy and D-T>2:a[T:D]=pinta(a[T:D],(D-T)/(3 if s in ex(Y) else 6),0)
        sv(s+'.png',a)
        if [l,t,r,b]!=list(m):
            d['nineslice_size']=[l,t,r,b];d['base_size']=[w,h]
            json.dump(d,open(U+n+'.json','w'));mud.append('textures/ui/'+n+'.json');print('margem',n,m,'->',[l,t,r,b])
    for n in('default','pressed'):   # o X inteiro: a peca so cresce por igual
        f=U+f'legacy_pocket_close_button_{n}'
        if os.path.exists(f+'.png'):
            i=Image.open(f+'.png');json.dump({'nineslice_size':0,'base_size':list(i.size)},open(f+'.json','w'));mud.append(f'textures/ui/legacy_pocket_close_button_{n}.json')
# ---------- 3
def borra(a,s):return suave(suave(a,s,0),s,1)
def limpa(n,cels,t=16):
    """tira o escurecido dos espacos com um ganho que varia macio e refaz so a borda deles"""
    a=np.array(Image.open(G+n+'.png').convert('RGB')).astype(float)[:222,:176];H,W=a.shape[:2]
    den=np.zeros((H,W));bor=np.zeros((H,W))
    for x,y in cels:den[y+2:y+t-2,x+2:x+t-2]=1;bor[y:y+t,x:x+t]=1
    bor-=den;fora=1-den-bor
    mk=lambda m,s:borra(a*m[...,None],s)/np.maximum(borra(m,s),1e-6)[...,None]
    bs=mk(fora,5);bd=mk(den,5);g=np.where(borra(den,5)[...,None]>1e-4,bs/np.maximum(bd,1),1)
    c=np.where(den[...,None]>0,a*np.clip(g,.7,2.2),a)
    ok=1-bor;base=borra(c*ok[...,None],1.6)/np.maximum(borra(ok,1.6),1e-6)[...,None]
    grao=(c-base)*ok[...,None];gr=np.roll(grao,(9,7),(0,1));gr=np.where(np.roll(ok,(9,7),(0,1))[...,None]>0,gr,np.roll(grao,(5,11),(0,1)))
    return np.where(bor[...,None]>0,base+gr,c)
def corte(o):
    """caminho de menor diferenca, de cima a baixo"""
    e=o.copy()
    for y in range(1,len(e)):
        q=np.pad(e[y-1],1,constant_values=1e9);e[y]+=np.minimum(np.minimum(q[:-2],q[1:-1]),q[2:])
    x=int(e[-1].argmin());c=[x]
    for y in range(len(e)-2,-1,-1):
        i=max(0,x-1);x=i+int(e[y,i:x+2].argmin());c.append(x)
    return np.array(c[::-1])
def emenda(a,w,h,mx,my,sg=2.2):
    """repete sem emenda: troca de um lado para o outro por um caminho escolhido, com passagem macia"""
    def lado(a,n,m):
        A,Bb=a[:,:m],a[:,n:n+m];d=borra(((A-Bb)**2).sum(-1),1.5);c=suave(corte(d).astype(float),2,0)
        t=1/(1+np.exp(-(np.arange(m)[None]-np.clip(c,sg*2,m-sg*2)[:,None])/(sg*.7)));t=t[...,None]
        o=a[:,:n].copy();o[:,:m]=A*t+Bb*(1-t);return o
    a=lado(a,w,mx);return lado(a.transpose(1,0,2),h,my).transpose(1,0,2)
def plano(a,s):return a-borra(a,s)+a.mean((0,1))
def cel(x0,y0,c,r):return [(x0+18*i,y0+18*j) for i in range(c) for j in range(r)]
FUROS=[(92,2,101,10),(141,3,152,13),(74,13,80,18),(113,13,118,18),(131,13,137,18),(57,10,60,13),(19,13,22,16),(24,75,30,81),(53,72,59,78),(69,74,75,80)]
LUGARES=[(0,(12,10)),(1,(66,6)),(7,(98,18)),(2,(40,24)),(6,(84,30)),(3,(118,38)),(5,(24,40)),(1,(46,50)),(8,(8,58)),(9,(76,52)),(0,(100,62)),(5,(64,72)),(4,(30,76)),(6,(122,80))]
def materiais():
    def poe(n,a):
        f=U+'gm/celular/chao_'+n+'.png';v=le(f);m=v[...,:3].reshape(-1,3).astype(float).mean(0)
        a=a+(m-a.mean((0,1)));sv(f,np.dstack([a,np.full(a.shape[:2],255.)]))
    a=limpa('generic_54',cel(8,18,9,6)+cel(8,140,9,3))
    d=a[120:125].mean(0)-a[127:132].mean(0);d=suave(d,8,0)   # degrau que o bau do Java tem entre as duas metades
    for q in range(24):a[126+q]+=d*(1-q/24)
    poe('papel',emenda(plano(a[6:194,5:171],30),128,144,36,40))
    a=limpa('furnace',cel(8,84,9,3)+[(56,53),(56,17)])
    poe('chapa',emenda(plano(a[62:138,5:171],24),128,56,36,18))
    # pedra do fim: base limpa com as crateras inteiras do Java por cima (razao de claridade, recorte macio)
    a=limpa('shulker_box',cel(8,84,9,3));f=emenda(plano(a[82:138,5:171],22),128,44,36,12);f=np.tile(f,(2,1,1))
    sh=np.array(Image.open(G+'shulker_box.png').convert('RGB')).astype(float)
    ref=np.median(sh[72:82,20:150].mean(2));fs=[]
    for q in FUROS:
        x0,y0,x1,y1=q;r=sh[y0:y1,x0:x1].mean(2)/ref;hh,ww=r.shape;yy,xx=np.mgrid[:hh,:ww]
        e=((yy-(hh-1)/2)/(hh/2))**2+((xx-(ww-1)/2)/(ww/2))**2;r=np.where(e<=1.02,r,1);fs.append(np.minimum(r,1))
    for k,(x,y) in LUGARES:
        r=fs[k][...,None]
        for i in range(r.shape[0]):
            for c in range(r.shape[1]):f[(y+i)%88,(x+c)%128]*=r[i,c]
    poe('fim',f)
    pg=np.array(Image.open(U+'gm/livro/pagina.png').convert('RGB')).astype(float)
    poe('pagina',emenda(plano(pg[8:140,14:134],40),88,100,30,30))
    for n in('fios','madeira'):   # veio em pe: a emenda de cima com baixo some alisando ao longo do veio
        a=le(U+'gm/celular/chao_'+n+'.png')[...,:3].astype(float);h=len(a)
        poe(n,suave(np.tile(a,(3,1,1)),h/3,0)[h:2*h])
# ---------- 4
def telas():
    "a caixa marrom lisa que sobrava atras do inventario em cinco telas de celular"
    for n in('cartography_screen_pocket','smithing_table_2_screen_pocket','trade_2_screen_pocket','loom_screen_pocket','stonecutter_screen_pocket'):
        f=P+'ui/'+n+'.json';d=json.load(open(f,encoding='utf-8'));e=d.setdefault('inventory_scroll_panel',{})
        if '$scroll_background_image_control' in e:continue
        e['$scroll_background_image_control']='pocket_containers.gm_nada'
        json.dump(d,open(f,'w',encoding='utf-8'),ensure_ascii=False,indent=1);mud.append('ui/'+n+'.json')
if __name__=='__main__':
    transparentes();esticadas();materiais();telas()
    open('mudou.txt','w').write('\n'.join(sorted(set(mud))));print(len(set(mud)),'arquivos')
