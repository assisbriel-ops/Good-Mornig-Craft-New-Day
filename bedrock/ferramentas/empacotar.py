"""Confere pacote/ e monta GM-interface-bedrock.mcpack. uso: python3 empacotar.py"""
import json,os,re,sys,zipfile
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));P=B+'/pacote';V='/tmp/bedrock-samples/resource_pack/'
fs=sorted(os.path.relpath(os.path.join(d,f),P) for d,_,x in os.walk(P) for f in x);erros=[]
for f in fs:
    if not f.endswith(('.json','.png','.tga')):erros.append('arquivo estranho: '+f)
    if f.endswith('.json'):
        try:t=open(P+'/'+f,encoding='utf-8').read();json.loads(t)
        except Exception as e:erros.append(f'{f}: {e}');continue
        if f.startswith('textures/') and f.endswith(('terrain_texture.json','item_texture.json','flipbook_textures.json')):
            for r in set(re.findall(r'"(textures/[\w/.-]+)"',t)):
                if not any(os.path.exists(b+r+e) for b in(P+'/',V) for e in('','.png','.tga')):erros.append(f'{f}: sem textura {r}')
        if f.startswith('ui/'):
            for r in set(re.findall(r'"(textures/[\w/.-]+)"',t)):
                r2=r if r.endswith('.png') else r+'.png'
                if not any(os.path.exists(b+q) for b in(P+'/',V) for q in(r2,r+'.tga')):erros.append(f'{f}: sem textura {r}')
            if os.path.isdir(V+'ui') and not os.path.exists(V+f) and f!='ui/_ui_defs.json' and f not in json.load(open(P+'/ui/_ui_defs.json'))['ui_defs']:erros.append('tela fora do _ui_defs: '+f)
if erros:print('\n'.join(erros));sys.exit(1)
o=B+'/GM-interface-bedrock.mcpack'
with zipfile.ZipFile(o,'w',zipfile.ZIP_DEFLATED) as z:
    for f in fs:z.write(P+'/'+f,f)
print('ok',len(fs),'arquivos',os.path.getsize(o)//1024,'KB')
