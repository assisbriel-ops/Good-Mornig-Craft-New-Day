"""Alga da concha do nautilo zumbi 17, com os proprios pixels das algas da GM. 19 = kelp, 20 = capim-marinho.
A planta nasce embaixo, sobe pelo lado e dobra a quina para cima da concha."""
from rosto1 import *
B='/home/user/good-mornig-craft-new-day/assets/minecraft/textures/block/'
S=lambda n:np.array(Image.open(B+n+'.png').convert('RGBA'))[:16]
def junta(*a):                                             # de cima para baixo, sem linhas vazias no alto
    a=np.concatenate(a);return a[np.argmax((a[...,3]>99).any(1)):]
K,KP,SG_,TT,TB=map(S,['kelp','kelp_plant','seagrass','tall_seagrass_top','tall_seagrass_bottom'])
KALTA,KCURTA,KMEDIA=junta(K,KP),junta(K),junta(K,KP[:7]);CALTA,CCURTA=junta(TT,TB),junta(SG_);CMEDIA=junta(TT,TB[:3])
# (lado, planta, coluna onde comeca, altura do pe, espelhada)
KMEDIA=junta(K,KP[:5]);TIRA=junta(TT)
PL={'19':[('L',KMEDIA,-7,0,0),('O',KCURTA,-8,0,1),('T',KMEDIA,-7,0,1),('C',KCURTA,-9,-6,0)],
    '20':[('L',TIRA,-10,0,0),('L',TIRA,-3,8,1),('O',TIRA,-5,0,1),('O',TIRA,-12,9,0),('T',TIRA,-11,0,0),('T',TIRA,-4,6,1),('F',TIRA,-3,8,0)]}
def planta(op,lado_,a,v):
    for l,s,c0,pe,esp in reversed(PL[op]):
        if l!=lado_: continue
        i,j=int(np.floor(a))-c0,int(np.floor(v))-pe
        if 0<=i<16 and 0<=j<len(s):
            q=s[len(s)-1-j,15-i if esp else i]
            if q[3]>99: return q[:3]
def onde(p,n):                                             # em cima, cada planta continua a do seu lado
    x,y,z=p;f=lado(n)
    if f in 'LO': return [(f,z,y)]
    if f in 'FT': return [(f,x,y)]
    if f=='C': return [('L',z,18+7-x),('O',z,18+7+x),('T',x,18+z+8),('F',x,18+8-z),('C',x,z)]
    return []
def alga(op):
    import rosto1
    rosto1.ALGA=dict(musgo=[(99,99,99,0)],fios=[]);out=rosto1.monta('17');base=out.copy()
    for nome,face,p,n,g,Y,X in pixels():
        if nome not in('casco','saia'): continue
        for l,a,v in onde(p,n):
            q=planta(op,l,a,v)
            if q is not None: out[Y,X,:3]=q;break
        else:                                              # sombra leve da planta na concha
            viva=np.hypot(*oklab(ve[Y,X,:3].reshape(1,3).astype(float))[0][1:])>.07
            perto=any(planta(op,l,a+d,v+e) is not None for l,a,v in onde(p,n) for d,e in((0,1),(1,0),(-1,0),(0,-1)))
            if viva and perto:                             # a listra some em volta da folha, para a planta aparecer
                L=tom(RAMP(['#8A7F6C','#A79C86','#B9AF9A']),.35+.03*(p[1]-6)+.12*g);out[Y,X,:3]=np.clip(np.rint(rgb(np.array(L).reshape(1,3))[0]),0,255)
            elif any(planta(op,l,a,v+1) is not None for l,a,v in onde(p,n)):
                L=oklab(base[Y,X,:3].reshape(1,3).astype(float))[0];L[0]-=.055;out[Y,X,:3]=np.clip(np.rint(rgb(L.reshape(1,3))[0]),0,255)
    return out
if __name__=='__main__':
    for k in('19','20'): Image.fromarray(alga(k)).save(f'nautilo-{k}.png')
    F=lambda s,b=1:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
    W,H=1560,1240;o=Image.fromarray(np.linspace([104,150,164],[62,104,122],H)[:,None].repeat(W,1).astype(np.uint8));d=ImageDraw.Draw(o)
    def cola(m,cx,cy): o.paste(m,(int(cx-m.width/2),int(cy-m.height/2)),m)
    E=lambda a,k:(lambda i:i.resize((i.width*k,i.height*k),0))(Image.fromarray(a))
    for i,(n,t,s) in enumerate([('17','atual','a alga que parecia gosma'),('19','alga','a nossa alga alta, dourada na ponta'),('20','capim-marinho','a nossa grama do mar, em fitas')]):
        im=Image.open(f'nautilo-{n}.png');cx=260+i*520
        d.text((cx,38),f'{n}  {t}',font=F(27),fill='white',anchor='mm');d.text((cx,72),s,font=F(17,0),fill='#E4EEF0',anchor='mm')
        cola(render(im,NAUTILO,140,20,17),cx,310);cola(render(im,NAUTILO,90,4,13),cx,690);cola(render(im,NAUTILO,320,28,8),cx-115,940);cola(render(im,NAUTILO,215,20,8),cx+125,940)
        if i:
            for q,(a,nm) in enumerate(((KALTA,''),(KCURTA,'')) if i==1 else ((CALTA,''),(CCURTA,''))): m=E(a,4);o.paste(m,(cx-30+q*80,1200-m.height),m)
            d.text((cx-50,1190),'a nossa, no jogo:',font=F(16,0),fill='#E4EEF0',anchor='rm')
    o.save('nautilo-rodada8.png')
