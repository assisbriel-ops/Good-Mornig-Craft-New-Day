"""Junta a entrega de uma frente em pacote/. uso: python3 juntar.py FRENTE [--trocar]
<frente>/para-a-base/ e copiado; <frente>/juntar/ e juntado por chave (JSON).
Para se arquivo ou chave ja for de outra frente (donos.json) ou, sem dono, se for diferente. --trocar so depois de conferir."""
import os,sys,shutil,filecmp,json
from concurrent.futures import ThreadPoolExecutor
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));F=sys.argv[1];S=f'{B}/{F}/para-a-base';J=f'{B}/{F}/juntar';P=B+'/pacote';DN=B+'/ferramentas/donos.json'
D=json.load(open(DN)) if os.path.exists(DN) else {};T='--trocar' in sys.argv
ls=lambda r:[os.path.relpath(os.path.join(d,f),r) for d,_,x in os.walk(r) if '__pycache__' not in d for f in x] if os.path.isdir(r) else []
fs=ls(S);js=ls(J)
if not fs and not js:sys.exit('nada em '+F)
def novo(f):
    q=P+'/'+f;return not os.path.exists(q) or not filecmp.cmp(S+'/'+f,q,False)
with ThreadPoolExecutor(16) as ex:muda=[f for f,m in zip(fs,ex.map(novo,fs)) if m]
c=[f'{f} ({D.get(f,"sem dono")})' for f in muda if os.path.exists(P+'/'+f) and D.get(f)!=F]
plano={}
for f in js:
    if not f.endswith('.json'):sys.exit('juntar/ so aceita json: '+f)
    n=json.load(open(J+'/'+f,encoding='utf-8'));p=P+'/'+f;a=json.load(open(p,encoding='utf-8')) if os.path.exists(p) else None
    if isinstance(n,list):
        k=lambda e:f"{e.get('atlas_tile')}|{e.get('atlas_tile_variant')}|{e.get('atlas_index')}|{e.get('replicate')}"
        A={k(e):e for e in a or []};N={k(e):e for e in n}
    else:
        dn=n.get('texture_data');sub=dn is not None
        A=(a.get('texture_data',{}) if sub else a) if a else {};N=dn if sub else {x:y for x,y in n.items() if x not in('namespace','format_version')}
    for x,y in N.items():
        w=D.get(f+'#'+x)
        if x in A and A[x]!=y and w!=F:c.append(f'{f}#{x} ({w or "sem dono"})')
    A.update(N);plano[f]=(n,a,A,N)
if c and not T:sys.exit('JA EXISTEM, de outra frente:\n'+'\n'.join(sorted(c)))
def cp(f):os.makedirs(os.path.dirname(P+'/'+f),exist_ok=True);shutil.copyfile(S+'/'+f,P+'/'+f)
with ThreadPoolExecutor(16) as ex:list(ex.map(cp,muda))
for f in fs:D[f]=F
for f,(n,a,A,N) in plano.items():
    if isinstance(n,list):o=list(A.values())
    elif 'texture_data' in n:o=dict(a or n);o['texture_data']=A
    else:o={**{x:n[x] for x in('namespace','format_version') if x in n},**A}
    os.makedirs(os.path.dirname(P+'/'+f),exist_ok=True);json.dump(o,open(P+'/'+f,'w',encoding='utf-8'),indent=1,ensure_ascii=False)
    for x in N:D[f+'#'+x]=F
json.dump(D,open(DN,'w'),indent=0,sort_keys=True)
print('arquivos',len(fs),'novos ou mudados',len(muda),'| chaves',sum(len(v[3]) for v in plano.values()),'| trocados de outra frente',len(c))
