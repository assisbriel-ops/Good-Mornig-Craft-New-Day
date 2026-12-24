"""Materiais que repetem sem emenda, tirados das pinturas do Java da GM (espacos pintados retirados)."""
import os
import numpy as np
from PIL import Image,ImageFilter
G='/home/user/good-mornig-craft-new-day/assets/minecraft/textures/';C=G+'gui/container/'
im=lambda p:Image.open(p if p.startswith('/') else G+p+'.png').convert('RGBA')
arr=lambda i:np.asarray(i.convert('RGB')).astype(float)
pil=lambda a:Image.fromarray(np.clip(np.round(a),0,255).astype('uint8'),'RGB').convert('RGBA')
def tira_espacos(a,cels,t=16):
    """Desfaz o escurecido de cada espaco (mesma razao de claridade em volta) e costura a borda."""
    a=a.copy();m=np.zeros(a.shape[:2],bool)
    ks=[]
    for x,y in cels:
        fora=np.concatenate([a[y-2,x:x+t],a[y+t+1,x:x+t]]);dentro=np.concatenate([a[y+2,x+3:x+t-3],a[y+t-3,x+3:x+t-3]])
        ks.append(fora.mean(0)/dentro.mean(0))
    k=np.median(ks,0)
    for x,y in cels:
        a[y+1:y+t-1,x+1:x+t-1]*=k
        m[y-1:y+t+1,x-1:x+t+1]=True;m[y+2:y+t-2,x+2:x+t-2]=False
    ok=~m;rng=np.random.default_rng(7)
    for y,x in zip(*np.where(m)):   # borda: copia um pixel bom vizinho
        for r in range(1,9):
            c=[(y+d,x+e) for d in range(-r,r+1) for e in range(-r,r+1) if max(abs(d),abs(e))==r and 0<=y+d<a.shape[0] and 0<=x+e<a.shape[1] and ok[y+d,x+e]]
            if len(c)>2:a[y,x]=np.mean([a[q] for q in rng.permutation(c)[:2].tolist() and [tuple(k) for k in rng.permutation(c)[:2]]],0);break
    return a
def borra(a,s):
    p=int(s*2.5);b=np.pad(a,((p,p),(p,p),(0,0)),'reflect');k=np.exp(-np.arange(-p,p+1)**2/(2*s*s));k/=k.sum()
    for e in(0,1):b=np.apply_along_axis(lambda v:np.convolve(v,k,'same'),e,b)
    return b[p:-p,p:-p]
def repete(a,w,h,mx,my,s=None):
    """Recorta w x h que emenda nos quatro lados."""
    med=a.mean((0,1))
    if s:a=a-borra(a,s)+med
    def junta(a,n,m):
        a=a-med;t=np.linspace(0,1,m+2)[1:-1][:,None,None];o=a[:n].copy()
        o[:m]=(a[:m]*t+a[n:n+m]*(1-t))/np.sqrt(t*t+(1-t)**2);return o+med
    a=junta(a,h,my);return junta(a.transpose(1,0,2),w,mx).transpose(1,0,2)
def cels(x0,y0,c,r):return [(x0+18*i,y0+18*j) for i in range(c) for j in range(r)]
def papel():
    a=arr(im(C+'generic_54.png'));a=tira_espacos(a,cels(8,18,9,6)+cels(8,140,9,3))
    d=a[122:126].mean(0)-a[126:130].mean(0);d=np.stack([np.convolve(np.pad(d[:,c],8,'edge'),np.ones(17)/17,'valid') for c in(0,1,2)],1)  # degrau da emenda do bau do Java
    for q in range(24):a[126+q]+=d*(1-q/24)
    return repete(a[6:194,5:171],128,144,36,40,34)
def chapa():
    a=arr(im(C+'furnace.png'));a=tira_espacos(a,cels(8,84,9,3)+[(56,53)]);return repete(a[58:140,5:171],128,64,36,18,26)
def pedra_do_fim():
    a=arr(im(C+'shulker_box.png'));a=tira_espacos(a,cels(8,84,9,3));return repete(a[70:140,5:171],128,52,36,16,30)
def madeira():
    a=arr(im(C+'smithing.png'));return repete(a[28:70,117:171],40,34,4,8)
def mapa():
    a=arr(im('map/map_background'));return repete(a[5:59,5:59],42,42,12,12,14)
def metal():
    a=arr(im(C+'hopper.png'));return repete(a[13:27,20:156],112,11,20,3)
if __name__=='__main__':
    ms={'papel':papel(),'chapa':chapa(),'fim':pedra_do_fim(),'mapa':mapa(),'madeira':madeira(),'metal':metal()}
    o=Image.new('RGBA',(1200,900),(255,0,255,255));x=0
    for k,a in ms.items():
        t=pil(a);print(k,t.size,a.mean((0,1)).round())
        for i in range(0,290,t.width):
            for j in range(0,290,t.height):o.paste(t.crop((0,0,min(t.width,290-i),min(t.height,290-j))),(x%1200+i,x//1200*300+j))
        x+=300
    b=im(C+'generic_54.png').crop((0,0,176,222));o.paste(b,(0,320));o.paste(pil(tira_espacos(arr(im(C+'generic_54.png')),cels(8,18,9,6)+cels(8,140,9,3))[:222,:176]),(200,320));o.paste(im(C+'shulker_box.png').crop((0,0,176,84)).resize((528,252),0),(400,620))
    o.save('/tmp/w/m.png')
