from racas1 import *
def fam2(raca):
    v=abrir(P+f'wolf_{raca}.png'); m=opaco(v).copy(); m[14:17,11:15]=0; m[6,4:10]=0; m[14:16,5]=0; m[16,:11]=0
    px=v[m][:,:3]; l=oklab(px); C=np.hypot(l[:,1],l[:,2]); L=l[:,0]
    if raca=='chestnut': return dict(claro=px[(L>.66)&(C<.04)],marrom=px[(C>.05)&(L<.64)]),dict(claro=.785,marrom=.575),dict(claro=1.,marrom=1.1)
    return dict(claro=px[(L>.72)&(C<.05)],cinza=px[(L>.55)&(L<.73)&(C<.05)],escuro=px[(L<.46)&(C<.05)],laranja=px[(C>.08)&(np.degrees(np.arctan2(l[:,2],l[:,1]))>48)]),dict(claro=.79,cinza=.665,escuro=.405,laranja=.60),dict(claro=.9,cinza=.9,escuro=.7,laranja=1.)
def castanho(mais):
    def f_(k,p,n,f,i,j):
        s=np.sin(p[2]*1.5+(.7 if p[0]>0 else -.2)+p[0]*.3)
        if k=='corpo':
            if mais:                                    # coleira branca, peito e barriga; resto castanho
                if f==5 or f==0: return 'claro'
                if p[2]<-2.4+.7*s*(1 if f!=4 else .8): return 'claro'
                return 'claro' if f in(1,2) and p[1]<4 and s>.1 else 'marrom'
            if f==5 or f==0 and (p[1]<6 or abs(p[0])<1): return 'claro'
            if f==3: return 'marrom' if p[1]>5 or p[1]>4 and abs(p[0])>2 else 'claro'
            return 'marrom' if f==4 or p[1]>4.75+.6*s else 'claro'
        if k=='cabeca':
            if f==0:
                if i in(2,3): return 'claro' if not mais or j<4 else 'claro'
                if j>2: return 'claro' if not mais or i in(1,4) else 'marrom'
                return 'marrom'
            if f==4 and abs(p[0])<1 and p[2]<-5: return 'claro'
            if f in(1,2) and p[2]<-6 and p[1]<6 and not mais: return 'claro'
            return 'marrom'
        if k=='orelha': return 'claro' if f==0 and not mais else 'marrom'
        if k=='rabo': return 'claro' if f==4 or f<4 and j<2 else 'marrom'
        if k=='perna' and mais: return 'marrom' if f==4 or f<4 and j==0 else 'claro'
        return 'claro'
    return f_
def merle(calmo):
    M=[((-3,5.8,1.2),1.6),((-3,4,-1.6),1.05),((-.8,7,-1.8),1.1),((3,5.2,-1),1.55),((3,6.8,2.6),1.35),((.6,7,1.7),.95),((-1.4,5.2,4),1.15)]
    if calmo: M=[((1.4,7,1.2),1.9),((3,6.3,1.6),1.5),((-3,6.4,-.6),1.35)]
    def f_(k,p,n,f,i,j):
        if k=='corpo':
            if f==5 or f==0: return 'claro'
            if calmo and p[2]<-2.4+.7*np.sin(p[1]*2+p[0]): return 'claro'
            if f==3 and p[1]>6 and abs(p[0])<1 : return 'laranja'
            return 'escuro' if any(np.linalg.norm((p-np.array(c))*[1,1.1,.85])<r for c,r in M) else 'cinza' if p[1]>4 or f==4 else 'claro' if np.sin(p[2]*1.6)>-.2 else 'cinza'
        if k=='cabeca':
            if f==0:
                if i in(2,3): return 'claro'
                if j==1 or j==2: return 'laranja'
                return 'cinza' if j==0 else ('laranja' if not calmo and i in(0,5) else 'claro')
            if f in(1,2):
                if p[2]<-6 and p[1]<7: return 'laranja' if not calmo or p[1]>5 else 'claro'
                if (p[0]<0 or not calmo) and np.linalg.norm([p[1]-7.2,(p[2]+3.6)*.9])<1.6: return 'escuro'
                return 'cinza'
            if f==4:
                if abs(p[0])<1 and p[2]<-6: return 'claro'
                return 'escuro' if (p[0]<0 or not calmo) and p[2]>-5.2+.8*np.sin(p[0]*2) and abs(p[0])>.9 else 'cinza'
            return 'cinza'
        if k=='orelha': return 'escuro' if calmo and p[0]<0 else 'cinza' if f!=0 else 'claro'
        if k=='rabo': return 'claro' if f==4 or f<4 and j<2 else 'escuro' if f<4 and j in(3,4) and not(j==4 and i==1) else 'cinza'
        if k=='perna': return 'laranja' if f==4 or f<4 and j<(1 if calmo else 2) else 'claro'
        return 'claro'
    return f_
def pinta2(raca,mapa,seed=5):
    v=abrir(P+f'wolf_{raca}.png'); fam,base,amp=fam2(raca); t=np.zeros((32,32,4)); R=np.random.default_rng(seed)
    for c in LOBINHO:
        for f,((u,w0),(w,h),o,di,dj,n) in enumerate(faces(c)):
            for j in range(h):
                for i in range(w):
                    p=o+di*(i+.5)+dj*(j+.5)-n*.01; k=c['n']
                    y0,H=dict(corpo=(3,4),cabeca=(4,5),focinho=(4,2),orelha=(9,2),perna=(0,3),rabo=(0,6))[k]; q=(p[1]-y0)/H if k!='rabo' else .6
                    m=mapa(k,p,n,f,i,j); d=0 if f==4 else -.11 if f==5 else -.075+.055*q
                    t[w0+j,u+i]=[*de(fam[m],base[m]+amp[m]*d+R.normal(0,.008),R),255]
    t[12:14,22:25,:3]=v[16,2:5,:3]; t[15,19:22,:3]=v[16,2:5,:3]; t[14,20,:3]=v[14,5,:3]
    for x,xa in((6,5),(9,8)): t[19,x,:3]=v[6,xa,:3]
    return t
ops2={50:('chestnut',castanho(False),'castanho, igual ao adulto'),51:('chestnut',castanho(True),'castanho, cachecol branco'),
      52:('striped',merle(False),'listrado, igual ao adulto'),53:('striped',merle(True),'listrado, manchas grandes')}
def prancha(ops,pares,pinta,saida):
    im={}
    for n,(r,m,_) in ops.items():
        t=pinta(r,m); salvar(t,f'{OUT}{r}-{n}.png'); salvar(veste(t),f'{OUT}{r}-{n}-manso.png'); im[n]=[Image.open(f'{OUT}{r}-{n}{s}.png') for s in('','-manso')]
    F=lambda t:ImageFont.truetype(FONTE,t); W,Hh=1500,1240
    o=Image.new('RGB',(W,Hh),(136,158,104)); d=ImageDraw.Draw(o); d.rectangle((0,620,W,Hh),fill=(122,143,92))
    def cola(m,cx,base): o.paste(m,(int(cx-m.width/2),int(base-m.height)),m)
    for l,(r,a,b) in enumerate(pares):
        y0=l*620; d.text((20,y0+28),'o adulto, já na GM',font=F(24),fill='white')
        cola(render(Image.open(P+f'wolf_{r}_tame.png'),LOBO,38,20,14),190,y0+430)
        for k,n in enumerate((a,b)):
            cx=640+k*570; d.text((cx-220,y0+12),str(n),font=F(44),fill='white'); d.text((cx-150,y0+28),ops[n][2],font=F(24),fill='white')
            cola(render(im[n][1],LOBINHO,38,20,20),cx-110,y0+380); cola(render(im[n][0],LOBINHO,38,20,14),cx+165,y0+365)
            for dx,y in zip((-215,-90,65,215),(0,-90,90,215)): cola(render(im[n][y==215],LOBINHO,y,14 if y!=215 else 28,9.5),cx+dx,y0+590)
    o.save(OUT+saida)
if __name__=='__main__': prancha(ops2,(('chestnut',50,51),('striped',52,53)),pinta2,'racas-rodada2.png')
