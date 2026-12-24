"""Icone de slot da armadura do nautilo na bancada de ferraria (gui slot/nautilus_armor). 16 cinza pintado (como as ferramentas), 17 so o traco (como as pecas de armadura)."""
from icones1 import *
R_='/home/user/good-mornig-craft-new-day/';S_=R_+'proximas/1.21.4/assets/minecraft/textures/gui/sprites/container/slot/'
def cinza():
    a=np.array(Image.open('icone-15-iron.png'));m=a[...,3]>0;L=oklab(a[...,:3].reshape(-1,3).astype(float))[:,0].reshape(16,16)
    c=np.concatenate([q[q[...,3]>200][:,:3] for q in(np.array(Image.open(S_+n+'.png').convert('RGBA')) for n in('sword','pickaxe','ingot'))]);r=oklab(np.unique(c,axis=0).astype(float));r=r[np.argsort(r[:,0])]
    o=np.zeros((16,16,4),np.uint8);r[:,0]=r[:,0]
    lo,hi=L[m].min(),L[m].max()
    for y,x in zip(*np.where(m)): o[y,x]=[*np.clip(np.rint(rgb(r[int((L[y,x]-lo)/(hi-lo)*(len(r)-1))].reshape(1,3))[0]),0,255),255]
    return o
TR=['....aaaaaaaa....','...a........a...','..a..........a..','..a..........a..','..a.aaa..aaa.a..','..a..........a..','..a..a.aa.a..a..','..a..........a..','..a..a.aa.a..a..','..a..........a..','..aaaaaaaaaaaa..','.......aa.......','.......aa.......','.....bbbbbb.....']
def traco():
    o=np.zeros((16,16,4),np.uint8)
    for j,l in enumerate(TR):
        for i,ch in enumerate(l):
            if ch!='.': o[j+1,i]=[*de_hex(['#42362F' if j<11 else '#3B302A' if j<13 else '#352B26'])[0],255]
    return o
if __name__=='__main__':
    Image.fromarray(cinza()).save('slot-16.png');Image.fromarray(traco()).save('slot-17.png')
    F=lambda s,b=1:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
    W,H=1560,760;o=Image.fromarray(np.linspace([104,150,164],[62,104,122],H)[:,None].repeat(W,1).astype(np.uint8));d=ImageDraw.Draw(o)
    sm=Image.open(R_+'assets/minecraft/textures/gui/container/smithing.png').convert('RGBA');prov=R_+'proximas/1.21.11/assets/minecraft/textures/gui/sprites/container/slot/nautilus_armor.png'
    for i,(f,t,s) in enumerate([(prov,'atual','provisório, a concha em cinza'),('slot-16.png','16  pintado','em cinza, como as nossas ferramentas'),('slot-17.png','17  só o traço','como o nosso capacete e o peitoral')]):
        cx=260+i*520;d.text((cx,38),t,font=F(27),fill='white',anchor='mm');d.text((cx,72),s,font=F(17,0),fill='#E4EEF0',anchor='mm')
        im=Image.open(f).convert('RGBA');c=sm.crop((22,44,46,68)).copy();c.alpha_composite(im,(4,4));c=c.resize((384,384),0);o.paste(c,(cx-192,100))
        b=sm.crop((3,40,63,68)).copy()
        for x,q in((5,Image.open(S_+'sword.png').convert('RGBA')),(23,im),(41,Image.open(S_+'helmet.png').convert('RGBA'))): b.alpha_composite(q,(x,8))
        b=b.resize((480,224),0);o.paste(b,(cx-240,510))
    o.save('slot-rodada1.png')
