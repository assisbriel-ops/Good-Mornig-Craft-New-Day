# Prateleiras, rodada 9: 21 e 23 acertadas, carvalho palido refeito (24 gaveta, 25 filete). Rodar na raiz do repo. "salvar" grava 21, 22 e 23.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import prat1,prat4,prat8
from prat8 import *; from prat1 import _f,_img
def carmesim(s=5):                                  # sem o laranja embaixo da pinta e sem o filete na lateral: ali entram as lamelas
    o,e=chapeu('crimson');talo=tonsde(B_+'crimson_stem.png');r=np.random.default_rng(s)
    lam=lambda n:cor(talo,np.array([.95 if i%2 else .05 for i in range(n)])+r.normal(0,.05,n))
    l=lam(16);o[3,7:9,:3]=l[7:9];o[3,16:,:3]=lam(16)
    for c0 in(16,21): e[3,c0:c0+5,:3]=lam(5)
    return desigual(o),desigual(e)
def choupo2(m='poplar',s=761):                      # sem folhas; as ripas do fundo em pe
    V,F=base_lat('liso')(s);regua(V,0,s+2);regua(V,12,s+3);C=nan();r=np.random.default_rng(s)
    def fundo(y,x):
        C[y:y+8,x:x+16]=.52+grao(8,16,s+y+x,False)*1.6
        for i in(3,7,11,15): C[y:y+8,x+i]=.03+r.normal(0,.04,8)
        C[y,x:x+16]=.04+r.normal(0,.04,16);C[y+1,x:x+16]-=.22
    fundo(4,0)
    for y,x,a,b in LIG: fundo(y,x)
    return desigual(aplica(pinta(V,m,F),C,tonsde('/mnt/project-files/choupo/porta-16-bottom.png',.28,.62)))
def fundo_casca(E,s,listras=True):                  # vao na casca do carvalho palido, escuro o bastante para o item aparecer
    r=np.random.default_rng(s)
    def f(y,x):
        E[y:y+8,x:x+16]=.42+grao(8,16,s+y+x,False)*1.5
        if listras:
            for i in(5,10): E[y:y+8,x+i]-=.26
        E[y,x:x+16]=.02+r.normal(0,.03,16);E[y+1,x:x+16]-=.2
    f(4,0)
    for y,x,a,b in LIG: f(y,x)
def gaveta(m,s=901):                                # uma gaveta na tabua de baixo, com o puxador comprido da porta
    V,F=base_lat('liso')(s);regua(V,0,s+2);regua(V,12,s+3);E,I=nan(),nan();r=np.random.default_rng(s);fundo_casca(E,s+4)
    V[12,:16]=.95+r.normal(0,.03,16);V[13:15,:16]=.72+grao(2,16,s+6);V[13,:16]+=.08
    E[13:15,[1,14]]=.35+r.normal(0,.05,(2,2));E[15,1:15]=.30+r.normal(0,.05,14);V[15,[0,15]]-=.1
    for c0,_,_ in LADOS: E[15,c0:c0+3]=.30+r.normal(0,.05,3)
    E[15,[0,15]]=.30
    I[13,6:10]=.95+r.normal(0,.04,4);I[14,6:10]=.30+r.normal(0,.05,4)
    o=aplica(pinta(V,m,F),E,tonsde(P214+'pale_oak_log.png',.30,.50))
    g=np.linspace(.42,.80,6);return desigual(aplica(o,I,np.stack([g,g*0,g*0],-1)))
def filete(m,s=931):                                # madeira clara com um filete escuro embutido, que da a volta
    V,F=base_lat('liso')(s);regua(V,0,s+2);regua(V,12,s+3);E=nan();r=np.random.default_rng(s);fundo_casca(E,s+4,False)
    E[2,:16]=.45+r.normal(0,.08,16);E[13,:16]=.45+r.normal(0,.08,16)
    for c0,_,_ in LADOS: E[2,c0:c0+3]=.45+r.normal(0,.08,3);E[13,c0:c0+3]=.45+r.normal(0,.08,3)
    for x in(7,8):                                   # losango embutido no meio
        E[1,x]=.6;E[3,x]=.3
    E[2,6]=.3;E[2,9]=.3;V[2,7:9]=.95;E[2,7:9]=np.nan
    return desigual(aplica(pinta(V,m,F),E,tonsde(P214+'pale_oak_log.png',.30,.50)))
if __name__=='__main__':
    o,e=carmesim();_img(e).save(OUT+'crimson-21-extra.png');MODELO=prat1.modelo
    if 'salvar' in sys.argv:
        T='proximas/1.21.9/'+B_;salvar(o,T+'crimson_shelf.png');salvar(e,T+'crimson_shelf_extra.png')
        salvar(desigual(ferro_fita('warped')),T+'warped_shelf.png');salvar(choupo2(),P263+'poplar_shelf.png')
        M='proximas/1.21.9/assets/minecraft/models/block/'
        for n in('bamboo_shelf','bamboo_shelf_inventory'):
            t=open(M+n+'.json').read().replace('stripped_bamboo_block','stripped_crimson_stem').replace('bamboo_shelf','crimson_shelf');json.loads(t);open(M+n.replace('bamboo','crimson')+'.json','w').write(t)
    def modelo2(folha,itens=(),dx=0,parte='unpowered'):
        els=MODELO(folha,itens,dx,parte)
        if folha!='crimson': return els
        els=els[3:]
        for x in json.loads(json.dumps(modelo_bambu())):
            x['from'][0]+=dx;x['to'][0]+=dx
            for g in x['faces'].values(): g['texture']={'#all':'crimson','#extra':'extra'}[g['texture']]
            els.append(x)
        return els
    prat4.modelo=modelo2;B0=prat4.busca;prat4.busca=lambda d:B0({**d,'extra':e})
    sys.argv=sys.argv[:1]
    MOD=[('21 · Carmesim','sem o laranja, lamelas na lateral','crimson',lambda m:o),('23 · Choupo','limpo, com as ripas em pé','poplar',choupo2),('24 · Carvalho pálido','gaveta com puxador de ferro','pale_oak',gaveta),('25 · Carvalho pálido','filete escuro embutido na madeira','pale_oak',filete)]
    ims=[]
    for i in(0,2): prat4.prancha(MOD[i:i+2],'_t.png');ims.append(Image.open(OUT+'_t.png').crop((0,0,950,1165)))
    P=Image.new('RGB',(1890,1165),(90,112,80));P.paste(ims[0],(0,0));P.paste(ims[1],(940,0));P.save(OUT+'prateleira-rodada9.png');os.remove(OUT+'_t.png')
