"""Montagem de dia e de noite com os materiais. Aproximacao, nao e o jogo. uso: python3 previa.py <pasta pacote/> <entrega> <saida.png>"""
import sys,os,json
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from tga import ler
P,S,O=sys.argv[1:4]
def pega(r,n):
    for e in('.tga','.png'):
        if os.path.exists(r+'/textures/blocks/'+n+e):
            a=ler(r+'/textures/blocks/'+n+e);return a[:a.shape[1]]
L=json.load(open(S+'/local_lighting/local_lighting.json'))['minecraft:local_light_settings']
leg=dict(g='grass_side_carried',d='dirt',s='stone',c='cobblestone',b='stonebrick',p='planks_oak',o='log_oak',f='leaves_oak_carried',w='water_still',i='iron_ore',k='coal_ore',m='diamond_ore',u='gold_ore',G='glass',
 L='lantern_',F='furnace_front_on',J='pumpkin_face_on',R='redstone_lamp_on',B='copper_bulb_lit',S='shroomlight',W='glowstone',v='lava_still',M='magma',I='iron_block',O='gold_block',D='diamond_block',C='copper_block',A='respawn_anchor_side4',P='sea_lantern',x='crying_obsidian',U='soul_fire_0',E='fire_0',n='netherrack',q='soul_sand')
cor={'F':'fire','J':'fire','R':'lit_redstone_lamp','B':'copper_bulb','S':'shroomlight','W':'glowstone','v':'lava','M':'magma','A':'respawn_anchor','P':'sea_lantern','U':'soul_fire','E':'fire'}
cena=['..fff....................','.fffff..ooooooo..........','.fffff..pGGpGGp..........','...o....pGGpGGp....E..U..','...o..J.pFpRpBp.S..n..q..','gggggggggbbbbbbbggggggggg','ddsskssdsssiIODCsWsPsAsxs','sscsssmsssusssssMvvvMssss']
H,Wd=len(cena),len(cena[0]);N=16
A=np.zeros((H*N,Wd*N,3));Mt=np.zeros((H*N,Wd*N,4));Mt[...,2]=226;ceu=np.ones((H*N,Wd*N),bool);luz=np.zeros((H*N,Wd*N,3))
for y,l in enumerate(cena):
    for x,c in enumerate(l):
        if c=='.':continue
        t=pega(P,leg[c]);m=pega(S,leg[c]+'_mers');a=t[...,3:]/255.;z=np.s_[y*N:y*N+N,x*N:x*N+N]
        A[z]=(t[...,:3]/255.)**2.2*a+A[z]*(1-a);Mt[z]=m;Mt[z][...,1]*=a[...,0]>.5;ceu[z]=a[...,0]<.5
        if c in cor:
            h=L['minecraft:'+cor[c]]['light_color'];k=(np.array([int(h[i:i+2],16) for i in(1,3,5)])/255.)**2.2
            yy,xx=np.mgrid[:H*N,:Wd*N];d=np.hypot(yy-(y+.5)*N,xx-(x+.5)*N)/N;luz+=k*(np.clip(1-d/6.,0,1)**2)[...,None]
def cena_luz(amb,sol,cima,baixo,f):
    g=np.linspace(0,1,H*N)[:,None,None];C=(np.array(cima)*(1-g)+np.array(baixo)*g)
    M=Mt[...,:1]/255;E=Mt[...,1:2]/255;R=Mt[...,2:3]/255
    x=np.where(ceu[...,None],C,0);dif=A*(np.array(amb)+np.array(sol)+luz*f)
    ref=(1-R)**2*(.04+.96*M*A/np.maximum(A.max(),.01))*C*1.4
    y=np.where(ceu[...,None],C+0*A,dif*(1-.35*M)+ref)+A*np.sqrt(E)*2.2*(1 if f>.5 else .5)
    b=Image.fromarray((np.clip(A*np.sqrt(E)*2,0,1)*255).astype(np.uint8)).resize((Wd*N*2,H*N*2),0).filter(ImageFilter.GaussianBlur(9))
    y=np.repeat(np.repeat(y,4,0),4,1)+(np.array(b.resize((Wd*N*4,H*N*4),2))/255.)*(.5 if f>.5 else .15)
    y=np.where(y>.8,.8+(1-np.exp(-(y-.8)*2))*.2,y)
    return Image.fromarray((np.clip(y,0,1)**(1/2.2)*255).astype(np.uint8))
d=cena_luz([.32]*3,[.66,.62,.55],[.22,.45,.85],[.6,.78,.95],.12);n=cena_luz([.035,.045,.085],[0,0,0],[.004,.007,.03],[.015,.025,.08],.75)
W,h=d.size;q=52;I=Image.new('RGB',(W,2*(h+q)),(255,246,226));D=ImageDraw.Draw(I);F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';F=ImageFont.truetype(F,26) if os.path.exists(F) else ImageFont.load_default(26)
for i,(t,m) in enumerate((('De dia',d),('De noite',n))):D.text((18,i*(h+q)+10),t+' (montagem, ainda não é o jogo)',font=F,fill=(96,64,40));I.paste(m,(0,i*(h+q)+q))
I.save(O)
