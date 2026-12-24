"""Confere a entrega contra o bedrock-samples. uso: python3 conferir.py <bedrock-samples> [pasta da entrega]"""
import sys,os,glob,json,re
import numpy as np
from PIL import Image
V=os.path.abspath(sys.argv[1])+'/resource_pack/';O=(sys.argv[2] if len(sys.argv)>2 else os.path.dirname(os.path.abspath(__file__)))+'/'
P=O+'para-a-base/'
def lj(p):
    t=open(p,encoding='utf-8-sig').read();t=re.sub(r'("(?:\\.|[^"\\])*")|//[^\n]*|/\*.*?\*/',lambda m:m.group(1) or '',t,flags=re.S)
    return json.loads(re.sub(r',(\s*[}\]])',r'\1',t))
B='textures/blocks/';erro=[];aviso=[]
fl=lj(V+'textures/flipbook_textures.json');J=lj(O+'juntar/textures/flipbook_textures.json');an={f['flipbook_texture'] for f in fl}
vs=[os.path.relpath(p,V) for p in glob.glob(V+B+'**/*',recursive=True) if p.endswith(('.png','.tga')) and not re.search(r'_mers?\.|(lava|water)_\w+_normal\.',p)]
for r in vs:
    if not os.path.exists(P+r):erro.append('falta '+r);continue
    a,b=Image.open(P+r).convert('RGBA'),Image.open(V+r).convert('RGBA')
    if r[:-4] not in an|{f['flipbook_texture'] for f in J} and a.size!=b.size:aviso.append(f'tamanho {r} {a.size} original {b.size}')
    x,y=np.asarray(a)[...,3],np.asarray(b)[...,3]
    if y.min()==255 and x.min()<255:aviso.append(f'transparente onde o original e opaco: {r} {(x<255).mean():.2f}')
    if not x.any() and y.any():aviso.append('vazia (de proposito na GM?) '+r)
for f in fl+J:
    im=Image.open(P+f['flipbook_texture']+('.png' if os.path.exists(P+f['flipbook_texture']+'.png') else '.tga'));n=im.height//im.width;fr=f.get('frames')
    if im.height%im.width or (isinstance(fr,list) and max(fr)>=n):erro.append(f"animacao {f['flipbook_texture']} {im.size} {fr and max(fr)}")
T=lj(V+'textures/terrain_texture.json')['texture_data'];TN=lj(O+'juntar/textures/terrain_texture.json')['texture_data'];BN=lj(O+'juntar/blocks.json');BL=lj(V+'blocks.json')
def ca(x):
    if isinstance(x,str):yield x
    elif isinstance(x,list):
        for y in x:yield from ca(y)
    else:
        if 'path' in x:yield x['path']
        for k in('variations','textures'):
            if k in x:yield from ca(x[k])
for k,v in TN.items():
    for p in ca(v):
        if not any(os.path.exists(P+p+e) for e in('.png','.tga')):erro.append(f'{k}: sem {p}')
    if k in T and isinstance(T[k]['textures'],list) and len(T[k]['textures'])!=len(v['textures']):erro.append('lista mudou de tamanho '+k)
for k,v in BN.items():
    if k=='format_version':continue
    if k not in BL:erro.append('bloco inexistente '+k)
    if set(BL[k])-set(v):erro.append('perdeu campo '+k)
    t=v.get('textures',[])
    for c in ([t] if isinstance(t,str) else t.values() if t else []):
        if c not in T and c not in TN:erro.append(f'{k}: chave {c}')
usadas={p for v in {**T,**TN}.values() for p in ca(v)}
for p in glob.glob(P+B+'gm/*'):
    if os.path.relpath(p,P)[:-4] not in usadas:aviso.append('sem uso '+os.path.basename(p))
print(len(vs),'texturas do jogo;',len(erro),'erros;',len(aviso),'avisos');print('\n'.join(erro+aviso))
