"""Confere a entrega: JSON valido, texturas citadas, elementos citados, variaveis gm_ e choque de caminhos com pacote/."""
import json,os,re,sys
from simular import *
O='/tmp/bedrock-samples/resource_pack/';AQ='para-a-base/';PK='../pacote/';erros=[]
s=Sim();ui=[]
for b in(AQ,'juntar/'):
    for r,_,f in os.walk(b):
        for q in f:
            p=os.path.join(r,q)
            if q.endswith('.json'):
                try:j=json.load(open(p))
                except Exception as e:erros.append(f'{p}: {e}');continue
                if '/ui' in r and 'textures' not in r:ui.append((p,j))
            elif q.endswith('.png'):Image.open(p).verify()
def existe(t):return any(os.path.exists(b+t+e) for b in(AQ,PK,O) for e in('.png','.tga'))
nrefs=ntex=0
for p,j in ui:
    ns=j.get('namespace')
    def anda(v,cam):
        global nrefs,ntex
        if isinstance(v,dict):
            for k,w in v.items():
                if '@' in k and '$' not in k.split('@')[1]:
                    nrefs+=1;b=k.split('@')[1];b=b if '.' in b else f'{ns}.{b}'
                    if not s.res(b,ns)[0]:erros.append(f'{p}: sem {b}')
                anda(w,cam+'/'+k)
        elif isinstance(v,list):[anda(w,cam) for w in v]
        elif isinstance(v,str):
            if v.startswith('textures/'):
                ntex+=1
                if not existe(v):erros.append(f'{p}: sem textura {v}')
            elif re.fullmatch(r'(pocket_containers|\w+_pocket|common|gm)\.\w+',v) and v.split('.')[0]!='container':
                nrefs+=1
                if not s.res(v,ns)[0]:erros.append(f'{p}: sem {v}')
    anda(j,'')
dup=[os.path.relpath(os.path.join(r,q),AQ) for r,_,f in os.walk(AQ) for q in f if os.path.exists(PK+os.path.relpath(os.path.join(r,q),AQ))]
import filecmp
dup=[d for d in dup if not filecmp.cmp(AQ+d,PK+d,False)]
print(len(ui),'telas,',nrefs,'elementos e',ntex,'texturas citados; choques com pacote/:',dup or 'nenhum');print('ERROS:' if erros else 'tudo certo',*sorted(set(erros)),sep='\n')
sys.exit(bool(erros))
