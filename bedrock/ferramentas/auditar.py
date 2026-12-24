"""Procura no .mcpack o que costuma quebrar no Bedrock. uso: python3 auditar.py (precisa de /tmp/bedrock-samples com textures)"""
import zipfile,io,json,os,re,collections
from PIL import Image
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));V='/tmp/bedrock-samples/resource_pack/'
z=zipfile.ZipFile(B+'/GM-interface-bedrock.mcpack');N=z.namelist();S=set(N);A=collections.defaultdict(list)
def load(t):
    t=re.sub(r'("(?:\\.|[^"\\])*")|//[^\n]*|/\*.*?\*/',lambda m:m.group(1) or '',t,flags=re.S);return json.loads(re.sub(r',(\s*[}\]])',r'\1',t))
low=collections.Counter(n.lower() for n in N)
for n in N:
    if len(n)>80:A['caminho com mais de 80 letras'].append(n)
    if low[n.lower()]>1:A['nome repetido mudando so maiuscula'].append(n)
    b,e=os.path.splitext(n)
    if e in('.png','.tga'):
        o='.tga' if e=='.png' else '.png'
        if b+o in S:A['png e tga com o mesmo nome'].append(n)
        if not os.path.exists(V+n) and os.path.exists(V+b+o):A['formato diferente do original'].append(n)
        i=Image.open(io.BytesIO(z.read(n)))
        try:i.load()
        except Exception as x:A['imagem quebrada'].append(n);continue
        if i.mode.startswith('I'):A['16 bits'].append(n)
        if max(i.size)>2048:A['maior que 2048'].append(f'{n} {i.size}')
        if n.startswith(('textures/blocks','textures/items')) and os.path.exists(V+n):
            v=Image.open(V+n)
            if n.startswith('textures/blocks') and i.width/i.height!=v.width/v.height:A['bloco com proporcao diferente do original'].append(f'{n} {i.size} x {v.size}')
    if n.startswith('ui/') and n!='ui/_ui_defs.json' and os.path.exists(V+n):
        a=json.loads(z.read(n))
        try:v=load(open(V+n,encoding='utf-8-sig').read())
        except Exception as x:A['original nao lido'].append(n);continue
        if a.get('namespace')!=v.get('namespace'):A['namespace diferente'].append(n)
        K={k.split('@')[0]:k for k in v}
        for k in a:
            q=k.split('@')[0]
            if '/' not in q and '@' in k and q in K and K[q]!=k:A['troca a heranca de um elemento do original'].append(f'{n}: {k} (era {K[q]})')
            if '/' in q and q.split('/')[0] not in K and q.split('/')[0] not in {x.split("@")[0] for x in a}:A['caminho sem dono'].append(f'{n}: {k}')
b=json.loads(z.read('blocks.json'));vb=load(open('/tmp/vblocks.json',encoding='utf-8-sig').read()) if os.path.exists('/tmp/vblocks.json') else None
t=json.loads(z.read('textures/terrain_texture.json'))['texture_data'];vt=load(open(V+'textures/terrain_texture.json',encoding='utf-8-sig').read())['texture_data']
def refs(x):
    if isinstance(x,str):yield x
    elif isinstance(x,dict):
        for y in x.values():yield from refs(y)
for k,v in b.items():
    if isinstance(v,dict):
        for q in('textures','carried_textures'):
            for r in refs(v.get(q,{})):
                if r not in t and r not in vt:A['bloco aponta para textura sem nome'].append(f'{k}: {r}')
        if vb is not None and k not in vb:A['bloco que nao existe'].append(k)
for k,v in t.items():
    if k in vt:
        a,c=v.get('textures'),vt[k].get('textures');la=len(a) if isinstance(a,list) else 1;lc=len(c) if isinstance(c,list) else 1
        if la!=lc:A['lista de texturas com tamanho diferente'].append(f'{k} {la} x {lc}')
print(len(N),'arquivos')
for k,v in A.items():print(f'\n## {k}: {len(v)}');print('\n'.join(v[:12]))
