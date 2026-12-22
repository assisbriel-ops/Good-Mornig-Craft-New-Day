from racas2 import *
def fam3(raca):
    v=abrir(P+f'wolf_{raca}.png'); m=opaco(v).copy(); m[14:17,:15]=0; m[6,4:10]=0; m[7:14,4:10]=0
    px=v[m][:,:3]; l=oklab(px); C=np.hypot(l[:,1],l[:,2]); L=l[:,0]; h=np.degrees(np.arctan2(l[:,2],l[:,1]))
    if raca=='rusty':
        foc=v[10:14,4:7,:3].reshape(-1,3); return dict(ouro=px[(C>.06)&(L>.5)&(h>58)],pata=px[(C>.075)&(L<.6)&(h>58)],escuro=(lambda e:e[(oklab(e)[:,0]<.47)&(oklab(e)[:,0]>.33)])(np.concatenate([foc,v[14:16,16:22,:3][opaco(v)[14:16,16:22]]])))
    d=abrir(P+'wolf_spotted.png'); d=d[opaco(d)][:,:3]; ld=oklab(d)
    return dict(preto=px[L<.5],claro=d[(ld[:,0]>.72)])
def rusty(mask):
    def f_(k,p,n,f,i,j):
        if k=='focinho': return 'escuro',.36,.6
        if k=='orelha': return 'escuro',.37,.7
        if k=='cabeca':
            if f==0 and (j>=3 or mask and j==2 and i in(2,3)): return ('escuro',.385,.6) if not(j==3 and i in(0,5) and not mask) else ('ouro',.70,1)
            if f in(1,2) and (p[2]<-6 and p[1]<(6 if mask else 5) or mask and p[2]<-5 and p[1]<6): return 'escuro',.375,.5
            if f==0 and j==1 and i in(1,4): return 'ouro',.80,.6
            return 'ouro',.765,1.2
        if k=='perna': return ('pata',(.62,.52,.44)[j],.3) if f<4 else ('pata',.42,0)
        if k=='rabo': return ('escuro',.37,.5) if mask and (f==4 or f<4 and (j==0 or j==1 and i==f%2)) else ('ouro',.73,1)
        if mask and f==4 and abs(p[0]+.3*np.sin(p[2]*2))<1.1 and p[2]>-3: return 'pata',.60,1      # risca do lombo
        return 'ouro',.765,1.2
    return f_
def preto(peito):
    def f_(k,p,n,f,i,j):
        if peito:
            if k=='corpo' and f==0 and (abs(p[0])<2 and p[1]<6 or abs(p[0])<1): return 'claro',.80,.8
            if k=='corpo' and f==5 and p[2]<-2+.8*np.sin(p[0]*2): return 'claro',.80,.6
            if k=='perna' and (f==5 or f<4 and j==2): return 'claro',.80,.8
            if k=='rabo' and (f==4 or f<4 and j==0): return 'claro',.80,.6
        if k=='focinho': return 'preto',.475,.5
        if k=='cabeca' and f==0:
            if j==1 and i in(1,4) or j>=3: return 'preto',.47,.5
        if k=='perna': return 'preto',(.38,.33,.29)[j] if f<4 else .28,.2
        if k=='orelha' and f==0: return 'preto',.46,.5
        return 'preto',.415,.9
    return f_
def pinta3(raca,mapa,seed=5):
    v=abrir(P+f'wolf_{raca}.png'); fam=fam3(raca); t=np.zeros((32,32,4)); R=np.random.default_rng(seed)
    for c in LOBINHO:
        for f,((u,w0),(w,h),o,di,dj,n) in enumerate(faces(c)):
            for j in range(h):
                for i in range(w):
                    p=o+di*(i+.5)+dj*(j+.5)-n*.01; k=c['n']
                    y0,H=dict(corpo=(3,4),cabeca=(4,5),focinho=(4,2),orelha=(9,2),perna=(0,3),rabo=(0,6))[k]; q=(p[1]-y0)/H if k!='rabo' else .6
                    m,L,a=mapa(k,p,n,f,i,j); d=0 if f==4 else -.11 if f==5 else -.075+.055*q
                    t[w0+j,u+i]=[*de(fam[m],L+a*d+R.normal(0,.008),R),255]
    t[12:14,22:25,:3]=v[16,2:5,:3]; t[15,19:22,:3]=v[16,2:5,:3]; t[14,20,:3]=v[14,5,:3]
    for x,xa in((6,5),(9,8)): t[19,x,:3]=v[6,xa,:3]
    print(raca,'olho',hexs(v[6,[5,8],:3]),'nariz',hexs(v[14:16,5,:3]))
    return t
ops3={54:('rusty',rusty(False),'ferrugem, igual ao adulto'),55:('rusty',rusty(True),'ferrugem, máscara grande'),
      56:('black',preto(False),'preto, igual ao adulto'),57:('black',preto(True),'preto, meias brancas')}
if __name__=='__main__': prancha(ops3,(('rusty',54,55),('black',56,57)),pinta3,'racas-rodada3.png')
