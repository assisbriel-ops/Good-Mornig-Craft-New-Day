import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'base.py')).read())
SAI=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def g(a,b,c): return (G[a],G[b],G[c])
R={}
# 1 bico-de-papagaio: estrela vermelha de folhas, miolinho dourado
t=T(); t.fio([(8,9),(8,15)],G[2])
t.folha(8,15,2,11,1.5,g(1,3,4)); t.folha(8,15,14,11,1.5,g(1,2,3))
for x,y in [(1,9),(15,9),(4,12),(12,12)]: t.folha(8,6,x,y,1.3,g(1,2,4))
r1=(RE[0],RE[1],RE[2]); r2=(RE[1],RE[3],RE[4])
for x,y in [(3,1),(13,1),(2,8),(14,8),(8,12)]: t.folha(8,6,x,y,1.7,r1)
for x,y in [(8,0),(1,4),(15,4),(5,10),(11,10)]: t.folha(8,6,x,y,1.6,r2)
t.carimbo(7,5,'ba\nag\n',{'a':AM[3],'b':AM[4],'g':G[3]}); t.p(9,5,AM[2]); t.p(8,7,AM[2])
R[1]=('bico_de_papagaio','bico-de-papagaio',t)
# 2 ave-do-paraiso: cabeca de passaro com crista laranja e lingua azul
t=T(32)
t.folha(6,31,1,14,1.9,g(1,2,4),-2,0,G[1]); t.folha(9,31,15,17,2.0,g(1,2,3),2,0,G[1])
t.fio([(7,31),(7,18),(6,9)],[G[2],G[1]]); t.fio([(9,31),(10,24),(11,20)],G[2])
AVE='''
..o....l...
..oo..lo...
o.olo.lo..o
oo.lo.oo.oo
.oolooolbb.
..oolOObbB.
gGooOObB...
vvggggGGG..
.vvvggggGGe
...vvv.....'''
pa={'o':OR[2],'l':OR[3],'O':OR[1],'b':AZ[2],'B':AZ[1],'g':G[3],'G':G[4],'v':G[1],'e':RE[3]}
t.carimbo(4,0,AVE,pa)
t.carimbo(8,14,'.o..l.\n.oolo.\no.oobb\n.ooOB.\nggggGG\n.vvgg.',pa)
t.folha(8,31,4,23,1.3,g(1,3,4)); 
R[2]=('ave_do_paraiso','ave-do-paraíso',t)
# 3 azevinho: raminho de folhas espinhudas com uma trinca de frutinhas no meio
t=T(); t.fio([(8,15),(8,5)],MA[1]); t.p(7,15,MA[2])
AZE=["l..l....",".lll.l..",".ldlll..","llldllm.","..lldmm.",".lmmmdm.","...m.m.d"]
for y,o in [(1,1),(8,0)]:
    e=AZE; dd=[l[::-1] for l in AZE]
    t.carimbo(0,y,'\n'.join(e),{'l':GF[4+o],'m':GF[3],'d':GF[0]})
    t.carimbo(9,y,'\n'.join(l[1:] for l in dd),{'l':GF[3+o],'m':GF[2],'d':GF[0]})
B='.rR.\nrrRR\nRRRd\n.Rd.'
pr={'r':RE[4],'R':RE[3],'d':RE[1]}
t.carimbo(6,2,'rR\nRd',pr); t.carimbo(8,4,'rR\nRd',pr); t.carimbo(6,5,'rR\nRd',pr); t.p(8,3,RE[3])
t.carimbo(8,9,'rR\nRd',pr); t.carimbo(6,11,'rR\nRd',pr)
R[3]=('azevinho','azevinho',t)
# 4 bananeirinha: folhas largas que caem em arco, um cacho e o coracao roxo
t=T(32)
t.fio([(5,31),(5,11)],[G[4],G[3],G[1]],3); t.p(4,31,G[2]); t.p(8,31,G[1]); t.fio([(6,29),(6,17)],G[2])
t.folha(6,12,3,1,1.9,g(1,2,3),-2,0,G[0],.6); t.folha(6,12,11,1,2.1,g(1,2,3),1,0,G[0],.6)
t.folha(6,12,0,15,2.1,g(1,3,5),-1,-11,G[1],.6); t.folha(6,12,15,13,2.2,g(1,3,5),1,-11,G[1],.6)
t.fio([(7,12),(9,12),(11,14),(11,15)],G[1])
t.carimbo(9,15,'ylyly\nydydy\nlylyd\nydydo\n.yly.\n.ydo.',{'l':AM[4],'y':AM[3],'d':AM[1],'o':AM[0]})
t.fio([(11,21),(11,23)],G[1]); t.carimbo(10,23,'.b.\nabc\nabc\n.c.',{'a':H('#A64FAF'),'b':H('#6D5567'),'c':H('#5F516A')})
t.folha(5,31,1,25,1.2,g(1,3,4))
R[4]=('bananeirinha','bananeirinha',t)
# 5 planta carnivora: boca aberta, dentinhos, mais susto que perigo
t=T(); t.fio([(8,15),(9,12),(9,9)],G[2]); t.fio([(7,15),(4,12),(3,10)],G[2])
t.folha(8,15,14,12,1.3,g(1,2,4)); t.folha(7,15,1,14,1.0,g(1,2,4))
t.carimbo(5,0,'''
...llll...
.llggggg..
lgggggggg.
wrwrwrrggd
.....rRRgd
......RRgd
w.w.wrRRgd
grgrgrrggd
.gggggggd.
..dddddd..''',{'l':G[5],'g':G[4],'d':G[2],'r':RO[1],'R':RO[0],'w':BR[3]})
t.carimbo(0,6,'.lgg.\nlgggd\nwrwrw\ngggdd\n.ddd.',{'l':G[5],'g':G[4],'d':G[2],'r':RO[1],'w':BR[3]})
R[5]=('planta_carnivora','planta carnívora',t)
# 6 abacaxi no pe
t=T()
for x,y,b in [(0,11,-2),(15,11,-2),(2,8,-1),(13,8,-1)]: t.folha(7.5,15,x,y,1.1,g(1,2,4),0,b)
t.fio([(7,15),(7,11)],[G[2],G[1]],2)
t.carimbo(5,5,'''
.lyly.
lydydo
ydydyo
lydydo
ydydyo
.dodo.''',{'l':AM[4],'y':AM[3],'d':AM[1],'o':AM[0]})
t.carimbo(4,0,'''
...l....
.l.g.l..
.gglgg.l
..glgdg.
...ggd..''',{'l':G[5],'g':G[3],'d':G[1]})
t.folha(7.5,15,4,12,1.0,g(2,3,5)); t.folha(7.5,15,12,12,1.0,g(1,2,4))
R[6]=('abacaxi','abacaxi no pé',t)
# 7 heliconia pendente: ziguezague vermelho de pontas amarelas
t=T(32)
t.folha(4,31,1,9,2.0,g(1,2,4),-1,0,G[1]); t.folha(5,31,14,24,1.6,g(1,2,3),2,-1,G[1])
t.fio([(4,31),(4,6),(6,2),(10,2),(11,4)],G[2]); 
HE='....hh\n.hhhRR\nyhRRRr\n..rrr.'
ph={'h':RE[4],'R':RE[3],'r':RE[1],'y':AM[3]}
HD='\n'.join(l[::-1] for l in HE.split('\n'))
for i in range(6):
    y=3+i*3
    t.carimbo(6 if i%2==0 else 10,y,HE if i%2==0 else HD,ph)
t.p(10,22,RE[3]); t.p(11,22,RE[2]); t.p(10,23,AM[3])
R[7]=('heliconia','helicônia pendente',t)
# 8 palma (figo-da-india): orelhas empilhadas com flor rosa
t=T(32); pg=[G[1],G[2],G[3],G[4]]
t.bola(7.5,26,4.4,5.8,pg); t.bola(3.6,17,3.2,4.4,pg); t.bola(11.4,16.5,3.5,5,pg); t.bola(9,8,2.8,3.9,pg); t.bola(14,9.5,1.8,2.9,pg); t.bola(2.4,10.4,2.1,2.8,pg)
for x,y in [(6,23),(9,25),(6,28),(10,29),(3,15),(4,19),(11,14),(13,17),(10,19),(8,7),(10,10),(2,10)]: t.p(x,y,G[5]); t.p(x,y+1,G[1])
F='p.p\npPp\n.r.'; pf={'p':RO[2],'P':AM[3],'r':RO[0]}
t.carimbo(8,2,F,pf); t.carimbo(1,5,F,pf); t.carimbo(13,4,F,pf)
t.carimbo(5,11,'p\nr',pf); t.p(13,12,RO[0])
R[8]=('palma','palma florida',t)
# 9 algodao: chumacos brancos na casquinha marrom
t=T(); 
t.fio([(8,15),(8,10),(7,5)],MA[2]); t.fio([(8,13),(4,10),(3,9)],MA[1]); t.fio([(8,12),(12,9),(12,8)],MA[1])
t.folha(8,15,2,12,1.3,g(1,2,4)); t.folha(8,15,14,12,1.3,g(1,2,4)); t.folha(8,9,12,5,1,g(1,2,4)); t.folha(7,8,3,4,1,g(1,3,4))
ALG='''
.aa.bb.
aaabbbc
abbabcc
.bccbd.
.mc.dm.
..mmm..'''
pw={'a':BR[3],'b':BR[2],'c':BR[1],'d':BR[0],'m':MA[2]}
t.carimbo(4,0,ALG,pw)
A2='.aab.\naabbc\nabacd\nmbcdm\n.mmm.'
t.carimbo(0,5,A2,pw); t.carimbo(10,4,A2,pw)
R[9]=('algodao','algodão',t)
# 10 taboa
t=T(32)
for a in [(6,31,1,12,1.0,-2,0),(9,31,15,10,1.0,2,0),(7,31,4,5,1.0,0,0),(8,31,13,16,.9,0,0),(6,31,0,21,.9,-1,-1),(9,31,15,22,.9,1,-1)]:
    x0,y0,x1,y1,w,b,c=a; t.folha(x0,y0,x1,y1,w,g(1,3,4),b,c)
for x,y,h in [(7,3,8),(11,8,7),(3,11,6)]:
    t.fio([(x,y-3),(x,y)],AM[0]); t.fio([(x,y+h),(8,31)],G[2])
    for k in range(h):
        for i in range(3):
            if k in (0,h-1) and i!=1 and k==0: continue
            t.p(x-1+i,y+k,[MA[3],MA[2],MA[0]][i])
R[10]=('taboa','taboa',t)
# 11 tinhorao: coracoes de miolo rosa
t=T(); 
t.fio([(8,15),(7,9),(7,3)],G[2]); t.fio([(8,15),(4,11),(3,8)],G[2]); t.fio([(8,15),(12,11),(12,6)],G[2])
C1='''
.ll.gg.
llgggggd
lgpgpgd
lgpPpgd
.gpPpd.
.ggpgd.
..gpd..
...d...'''
C2='''
.l.gg.
lggggd
lpgpgd
gpPpgd
.gPpd.
..gd..
..d...'''
pc={'l':G[5],'g':G[3],'d':G[1],'p':RO[2],'P':RO[0]}
t.carimbo(0,6,C2,pc); t.carimbo(10,4,C2,pc); t.carimbo(4,0,C1,pc); t.carimbo(6,9,'.l.gg\nlpgpd\ngpPpd\n.gPd.\n..d..',pc)
R[11]=('tinhorao','tinhorão',t)
# 12 jabuticabeira: frutas grudadas no tronco
t=T(32); tr=[MA[3],MA[2],MA[1]]
t.fio([(7,31),(7,22)],tr,3); t.p(6,31,MA[2]); t.p(10,31,MA[1])
t.fio([(7,22),(4,15),(3,9)],tr,2); t.fio([(8,22),(8,9)],tr,2); t.fio([(9,21),(12,15),(12,9)],tr,2)
co=[GF[0],GF[1],GF[2],GF[3],GF[4],GF[5]]
t.bola(3.4,8,3.6,3.4,co); t.bola(12,8,3.7,3.4,co); t.bola(7.6,4.6,5,4.4,co)
for x,y in [(5,3),(9,2),(3,7),(12,6),(8,6),(14,8),(6,8)]: t.p(x,y,G[5]); t.p(x+1,y+1,GF[1])
J='ab\nbc'; pj={'a':VI[3],'b':VI[1],'c':VI[0]}
for x,y in [(6,28),(9,26),(6,24),(8,22),(4,19),(10,19),(7,18),(3,15),(12,16),(9,14),(5,13),(11,12),(3,12)]: t.carimbo(x,y,J,pj)
R[12]=('jabuticabeira','jabuticabeira',t)

def salva(n):
    k,nm,t=R[n]; a=t.fim(n)
    if t.h==32: salvar(a[:16],f'{SAI}/texturas/{n:02d}_{k}_top.png'); salvar(a[16:],f'{SAI}/texturas/{n:02d}_{k}_bottom.png')
    else: salvar(a,f'{SAI}/texturas/{n:02d}_{k}.png')
    return a
def chao():
    gr=abrir(caminho('block/grass_block_side')); 
    return gr
def prancha(ns,arq,cena_extra):
    e=14; L=16*e; W=60+4*(L+50)-10; Hh=40+60+32*e+5*e+40+34*5+150
    im=Image.new('RGB',(W,Hh),(240,233,214)); d=ImageDraw.Draw(im); y0=80
    gs=chao()
    for i,n in enumerate(ns):
        a=salva(n); x=30+i*(L+50); 
        d.rectangle((x-12,y0,x+L+11,y0+33*e+4*e-1),fill=(150,190,230))
        tt=_amp(a,e); by=y0+33*e
        im.paste(tt,(x,by-a.shape[0]*e),tt)
        fx=_amp(np.concatenate([gs[:4,-1:],gs[:4],gs[:4,:1]],1),e); im.paste(fx.crop((e-12,0,e+L+12,4*e)).convert('RGB'),(x-12,by))
        d.text((x-10,26),str(n),font=_f(34),fill=(60,50,40)); d.text((x-10+(54 if n>9 else 30),40),R[n][1],font=_f(17),fill=(60,50,40))
    # jardim: as quatro juntas, com flores que ja sao da GM
    s=5; yy=y0+37*e+30; h=Hh-yy-30; d.rectangle((18,yy,W-20,yy+h),fill=(150,190,230))
    gy=yy+h-16*s; 
    for x in range(18,W-20,16*s): 
        t=_amp(gs,s).convert('RGB'); im.paste(t.crop((0,0,min(16*s,W-19-x),16*s)),(x,gy))
    itens=[]
    for i,n in enumerate(ns): itens+= [('n',n),('v',cena_extra[i]),('n',n)] 
    for i,(k,v) in enumerate(itens):
        a=R[v][2].fim(v) if k=='n' else abrir(v if '/' in v and v.endswith('.png') else caminho(v),False)
        if i%3==2: a=a[:,::-1]
        t=_amp(a,s); im.paste(t,(18+(W-38-12*16*s)//2+i*16*s,gy-t.height+s//5),t)
    im.save(f'{SAI}/{arq}')
if __name__=='__main__':
    P='prototipos/plantas/'
    prancha([1,2,3,4],'prancha-1-a-4.png',[P+'releitura_tulipa.png',P+'touceira.png',P+'flor_ranunculo.png',P+'taioba.png'])
    prancha([5,6,7,8],'prancha-5-a-8.png',[P+'releitura_tulipa.png',P+'touceira.png',P+'flor_ranunculo.png',P+'costela_de_adao.png'])
    prancha([9,10,11,12],'prancha-9-a-12.png',[P+'releitura_tulipa.png',P+'touceira.png',P+'flor_ranunculo.png',P+'ginkgo.png'])
