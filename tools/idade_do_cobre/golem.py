import sys, numpy as np
sys.path.insert(0,'/home/user/assisbriel-ops/good-mornig-craft-new-day/tools')
import gm_tools as g; from gm_tools import *
from PIL import Image, ImageDraw
ig=abrir(caminho('entity/iron_golem/iron_golem'))
# tirar vinhas: verde -> mediana dos vizinhos cinza
L,C,H=lch(ig); verde=(C>0.04)&(H>100)&(H<160)&opaco(ig)
a=ig.copy()
for _ in range(6):
    nv=verde.copy()
    for y,x in zip(*np.where(verde)):
        viz=[(y+dy,x+dx) for dy in (-1,0,1) for dx in (-1,0,1) if 0<=y+dy<128 and 0<=x+dx<128 and opaco(a)[y+dy,x+dx] and not verde[y+dy,x+dx]]
        if viz: a[y,x]=np.median([a[p] for p in viz],0); nv[y,x]=False
    verde=nv
def face(tex,u,v,w,h): return tex[v:v+h,u:u+w]
def caixa(u,v,w,h,d):  # faces de um box: frente, lado direito, lado esquerdo, topo
    return dict(frente=(u+d,v+d,w,h), dir=(u,v+d,d,h), esq=(u+d+w,v+d,d,h), costas=(u+2*d+w,v+d,w,h), topo=(u+d,v,w,d))
FE=dict(cab=caixa(0,0,8,10,8), corpo=caixa(0,40,18,12,11), braco=caixa(60,21,4,30,6), perna=caixa(37,0,6,16,5))
FC=dict(cab=caixa(0,0,8,5,10), corpo=caixa(0,15,8,6,6), bracoD=caixa(36,16,3,10,4), bracoE=caixa(50,16,3,10,4), pernaD=caixa(0,27,4,5,4), pernaE=caixa(16,27,4,5,4))
out=np.zeros((64,64,4))
def put(dst,src,modo='box',crop=None):
    u,v,w,h=src; s=face(a,u,v,w,h)
    if crop: s=s[crop[0]:crop[1]]
    im=g._img(s).resize((dst[2],dst[3]),Image.BOX if modo=='box' else Image.NEAREST)
    U,V,W,Hh=dst; out[V:V+Hh,U:U+W]=np.asarray(im,float)
for f in ('frente','dir','esq','costas','topo'):
    # cabeça: recorte das 5 linhas do olho em vez de achatar
    put(FC['cab'][f],FE['cab'][f], crop=(1,6) if f!='topo' else None, modo='near' if f!='topo' else 'box')
    put(FC['corpo'][f],FE['corpo'][f])
    put(FC['bracoD'][f],FE['braco'][f]); put(FC['bracoE'][f],FE['braco'][f])
    put(FC['pernaD'][f],FE['perna'][f]); put(FC['pernaE'][f],FE['perna'][f])
np.save('/tmp/w/g/golem_ferro.npy',out)
def F(n,f): u,v,w,h=FC[n][f]; return g._img(out[v:v+h,u:u+w])
# vista de frente (16 de alto) e de lado
fr=Image.new('RGBA',(14,16),(0,0,0,0))
fr.paste(F('cab','frente'),(3,0)); fr.paste(F('corpo','frente'),(3,5))
fr.paste(F('bracoD','frente'),(0,5)); fr.paste(F('bracoE','frente'),(11,5))
fr.paste(F('pernaD','frente'),(3,11)); fr.paste(F('pernaE','frente'),(7,11))
la=Image.new('RGBA',(10,16),(0,0,0,0))
la.paste(F('cab','dir'),(0,0)); la.paste(F('corpo','dir'),(2,5)); la.paste(F('pernaD','dir'),(3,11)); la.paste(F('bracoD','dir'),(3,5))
# ferro de referência, frente
def FI(n,f): u,v,w,h=FE[n][f]; return g._img(a[v:v+h,u:u+w])
W=Image.new('RGB',(14*12*2+10*12+120, 16*12+70),(150,190,230)); d=ImageDraw.Draw(W)
W.paste(fr.resize((14*12,16*12),Image.NEAREST),(20,50),fr.resize((14*12,16*12),Image.NEAREST))
W.paste(la.resize((10*12,16*12),Image.NEAREST),(14*12+60,50),la.resize((10*12,16*12),Image.NEAREST))
pl=g._img(out).resize((192,192),Image.NEAREST)
W2=Image.new('RGB',(W.width+230,W.height),(150,190,230)); W2.paste(W,(0,0)); W2.paste(pl,(W.width+20,50),pl)
d=ImageDraw.Draw(W2); f=g._f(22)
d.text((20,12),'frente',fill='black',font=f); d.text((14*12+60,12),'lado',fill='black',font=f); d.text((W.width+20,12),'arquivo 64x64',fill='black',font=f)
W2.save('/tmp/w/golem1.png')
