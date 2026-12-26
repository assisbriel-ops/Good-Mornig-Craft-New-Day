"""Abinhas do telefone sem distorcer o circulo. Roda depois de telefone.py; pode repetir. uso: abas.py PACOTE ORIGINAIS
O circulo saiu da imagem que estica: a pedra lisa estica e o circulo (18x18) vai por cima, sempre redondo.
Cores: as da propria aba da GM (a aba do Java em gui/sprites/advancements)."""
import sys,os,json,re
import numpy as np
from PIL import Image,ImageDraw
P,B=sys.argv[1].rstrip('/')+'/',sys.argv[2].rstrip('/')+'/'
J='/home/user/good-mornig-craft-new-day/assets/minecraft/textures/gui/sprites/advancements/'
U=P+'textures/ui/';A=U+'gm/abas/';os.makedirs(A,exist_ok=True)
def lisa(lado,n,acesa):
    """aba da GM sem o circulo: cada coluna do circulo refeita com o tom das linhas de cima e de baixo"""
    a=np.array(Image.open(J+f'tab_{lado}_{n}{"_selected" if acesa else ""}.png').convert('RGBA')).astype(float);o=a.copy()
    x0,x1=(8,24) if lado=='left' else (7,23)
    m=np.array(Image.new('L',(32,28)));e=Image.new('L',(32,28));ImageDraw.Draw(e).ellipse((x0-1,4,x1,23),fill=255);m=np.array(e)>0
    linhas=[3,4,23,24];perfil=a[linhas][:,:,:3].mean(0)
    # grao: o das quatro linhas de pedra limpa, embaralhado
    gr=(a[linhas][:,:,:3]-perfil)[:,3:29].mean(2).ravel();rng=np.random.default_rng(5);g=rng.choice(gr,(28,32));g=(g+.6*np.roll(g,1,1)+.4*np.roll(g,1,0))/1.25
    for y,x in zip(*np.where(m)):o[y,x,:3]=perfil[x]+g[y,x]*(.4 if x in (x0-1,x0,x1-1,x1) else 1)
    return o,a,(x0,x1)
def circulo(o,a,xs):
    """cor e forca do circulo em cima da pedra, medidas no original"""
    y0,y1=9,19;c=a[y0:y1,xs[0]+4:xs[1]-4,:3].mean((0,1));p=o[y0:y1,xs[0]+4:xs[1]-4,:3].mean((0,1));return c,p
def novo(q,w,h,ls=4):
    """pedra no tamanho w x h: repete o miolo em vez de esticar"""
    i=q;H,W=i.shape[:2]
    def eixo(n,N):
        r=list(range(n))
        if N<=n:k=(n-N)//2+n//4;return [v for v in r if not k<=v<k+n-N]
        meio=n//2;ex=N-n;return r[:meio]+[meio-1-(v if v<ex/2 else ex-1-v)%6 for v in range(ex)]+r[meio:]
    return i[eixo(H,h)][:,eixo(W,w)]
def disco(cor,al,n=18):
    e=Image.new('L',(n,n));ImageDraw.Draw(e).ellipse((0,0,n-1,n-1),fill=255);m=np.array(e)>0
    o=np.zeros((n,n,4));o[m]=[*cor,al*255];return o
def poe(q,d,cx,cy):
    q=q.copy();n=d.shape[0];x,y=round(cx-n/2),round(cy-n/2);r=q[y:y+n,x:x+n];al=d[...,3:]/255;r[...,:3]=r[...,:3]*(1-al)+d[...,:3]*al;return q
sv=lambda a,n:Image.fromarray(np.clip(np.round(a),0,255).astype('uint8'),'RGBA').save(U+n+'.png')
D={}
for ac in(0,1):   # forca: a que leva a pedra ate a cor do circulo, com o tom mais escuro (ou mais claro) da propria aba
    o,a,xs=lisa('left','middle',ac);c,p=circulo(o,a,xs);px=a[a[...,3]>0][:,:3];t=px[px.sum(1).argsort()[8 if not ac else -8]]
    al=float(np.clip(np.dot(c-p,t-p)/np.dot(t-p,t-p),.05,.95));D[ac]=disco(t,al);sv(D[ac],'gm/abas/circulo_'+('aceso' if ac else 'apagado'));print('circulo',ac,'cor',t,'forca',round(al,2))
for lado in('left','right'):
    for suf,n in(('TopMost','top'),('','middle'),('BottomMost','bottom')):
        for ac in(0,1):
            q=novo(lisa(lado,n,ac)[0],35,33);
            for h in('','Hover'):
                f=f'Tab{lado.title()}{"Front" if ac else "Back"}{suf}{h}';sv(q,f);json.dump({'nineslice_size':8,'base_size':[35,33]},open(U+f+'.json','w'))
# imagens fixas no tamanho exato, com o circulo ja pintado
R=lisa('right','top',0)[0];L=lisa('left','top',0)[0];F=lisa('left','middle',1)[0]
sv(poe(novo(R,35,29),D[0],17.5,14.5),'gm/abas/fechar_29');sv(poe(novo(R,35,33),D[0],17.5,16.5),'gm/abas/fechar_33')
m16=disco(D[0][8,8,:3],D[0][8,8,3]/255,16);sv(poe(poe(novo(R,35,51),m16,17.5,16.5),m16,17.5,35.5),'gm/abas/fechar_ajuda')
sv(poe(novo(L,34,32),D[0],17,16),'gm/abas/cavalo_apagada');sv(poe(novo(F,34,32),D[1],17,16),'gm/abas/cavalo_acesa')
# telas
le=lambda n:json.load(open(P+'ui/'+n+'.json',encoding='utf-8'))
def gr(n,d):json.dump(d,open(P+'ui/'+n+'.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
T='textures/ui/gm/abas/'
t=le('ui_template_tabs')
t['gm_aba_redonda@common_tabs.tab_image']={'controls':[{'gm_circulo':{'type':'image','size':[18,18],'layer':0,'texture':'$gm_circulo','$gm_circulo|default':T+'circulo_apagado',
  'variables':[{'requires':'($is_checked_state or $is_hover_state)','$gm_circulo':T+'circulo_aceso'}]}}]}
for k in('tab_left','tab_right'):t.setdefault(k,{})['$tab_image']='common_tabs.gm_aba_redonda'
t['pocket_tab_close_button']={'texture':T+'fechar_33'};t['pocket_tab_help_button']={'texture':T+'fechar_33'};t['pocket_tab_close_and_help_button']={'texture':T+'fechar_ajuda'}
gr('ui_template_tabs',t)
for n,k in(('furnace_screen_pocket','right_tab_navigation_panel_pocket/content/close'),('inventory_screen_pocket','right_tab_navigation_panel_pocket/content/close'),('stonecutter_screen_pocket','right_navigation_tabs/close')):
    d=le(n);d.setdefault(k,{})['texture']=T+'fechar_29';gr(n,d)
d=le('horse_screen_pocket');d.setdefault('tab_front',{})['texture']=T+'cavalo_acesa';d.setdefault('tab_back',{})['texture']=T+'cavalo_apagada';gr('horse_screen_pocket',d)
