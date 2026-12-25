# Cogumelo prateleira, rodada 2: a 1 aprovada, so a parte de baixo muda (4 lamelas, 5 poros com filhote, 6 aneis). Rodar na raiz do repo.
from cogu1 import *
QUEN=np.vstack([MARR[1:2],MARR[3:4],hx('AF9A73 C8B398 D5C49E E8D7B0')])     # marrom do cogumelo ate o creme do favo
def baixo(k,est):
    m,t0=cor1(est);cap,pe=m['elements'];t=t0.copy();j=json.loads(json.dumps(m))
    caixa=lambda e:(e['from'][0],e['to'][0],e['from'][2],e['to'][1],e['from'][1])
    CX0,CX1,CZ0,_,_=caixa(cap);PX0,PX1,PZ0,PY1,PY0=caixa(pe)
    def cor(f,p,e):
        x,y,z=p;n=ruido(x,y,z,11)*.07;X0,X1,Z0,Y1,Y0=caixa(e);d=int(min(x-X0,X1-x,z-Z0));tampa=e['from'][1]==cap['from'][1]
        larg=(X1-X0)/2;lado=min(x-X0,X1-x)<z-Z0                       # o pixel pertence ao lado ou a frente
        risca=int(z if lado else x)%2
        som=0
        if tampa and f=='down':                                        # sombra em volta do pe e junto do tronco
            v=max(PX0-x,x-PX1,PZ0-z)
            if v<1: som=.16
        if z>15: som=max(som,.10)
        if k=='4':
            if f=='down':
                if d==0: return tom(QUEN,.97+n)
                return tom(QUEN,(.78 if risca else .42)-.05*d-som+n) if tampa else tom(QUEN,(.60 if int(x)%2 else .36)+n)
            return tom(QUEN,(.80 if int(x if f in('north','south') else z)%2 else .48)-.15*(Y1-y-.5)/(Y1-Y0)+n)
        if k=='5':
            if f=='down':
                if d==0: return tom(QUEN,.95+n)
                poro=int(z)%2==0 and (int(x)+int(z)//2)%2==0
                return tom(QUEN,(.34 if poro else .76)-.02*d-som*.8+n)
            if Y1-Y0>1: return tom(ABOB,(.35 if z>13 and f!='north' else .62)+n) if Y1-y<1 else tom(QUEN,.90+n)
            return tom(ABOB,.60+n)
        if k=='6':
            if f=='down':
                s=[.97,.80,.62,.74,.50,.36,.44] if tampa else [.70,.46,.28,.14]
                return tom(QUEN,s[min(d,len(s)-1)]-som*.7+n)
            return tom(QUEN,.80-.22*(Y1-y-.5)/(Y1-Y0)-.02*(z-Z0)+n)
    t1=pintar(m,cor,ABOB[1])
    for e in m['elements']:                                            # so o fundo da caixa grande e o pe inteiro
        for f,g in e['faces'].items():
            if (e is cap and f!='down') or f=='south' or (e is pe and f=='up'): continue
            u=[int(q*2) for q in g['uv']];a,b,c,d=min(u[0],u[2]),max(u[0],u[2]),min(u[1],u[3]),max(u[1],u[3]);t[c:d,a:b]=t1[c:d,a:b]
    return m,t
if __name__=='__main__':
    from PIL import ImageDraw,ImageFont
    F=lambda t:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',t)
    lg,tp=ler(P+'poplar_log.png'),ler(P+'poplar_log_top.png');W,H1,H2=430,400,430;L=70
    NOM={'1':'1 · de antes','4':'4 · Lamelas','5':'5 · Poros e filhote','6':'6 · Anéis'}
    o=Image.new('RGB',(W*4+50,L+H1+H2+30),(244,238,226));d=ImageDraw.Draw(o)
    for i,k in enumerate(NOM):
        x=10+i*(W+10);d.text((x+W/2,L/2),NOM[k],(60,36,20),F(28),'mm');fs=[]
        for s in(1,0):
            m,t=cor1(s) if k=='1' else baixo(k,s)
            fs.append([(f,p+np.array((0,0 if s else 13,0),float),uv,tx) for f,p,uv,tx in elementos(m,t)])
            if k!='1': Image.fromarray(np.uint8(np.rint(t))).save(AQ+f'{k}-stage{s}.png')
        c=cubo(lg,tp)+cubo(lg,tp,(0,16,16))
        o.paste(render(cubo(lg,tp)+fs[0],yaw=-28,pitch=-42,esc=20,tam=(W,H1),centro=(7.5,8,10.5)),(x,L))
        o.paste(render(c+fs[0]+fs[1],yaw=-30,pitch=-14,esc=15,tam=(W,H2),centro=(6.5,15,13)),(x,L+H1+10))
    o.save(AQ+'cogumelo-rodada2.png')
