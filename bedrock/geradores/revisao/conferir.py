import os,re,json,sys,struct,collections
P,V=sys.argv[1].rstrip('/')+'/',sys.argv[2].rstrip('/')+'/'
from PIL import Image
def walk(b): return {os.path.relpath(os.path.join(d,f),b) for d,_,x in os.walk(b) for f in x}
p,v=walk(P),walk(V)
IMG=('.png','.tga','.jpg')
stem=lambda s:s.rsplit('.',1)[0]
def show(t,l,n=60):
    l=sorted(l);print(f'\n## {t}: {len(l)}');[print('  ',x) for x in l[:n]]
def strip(t):
    out=[];i=0;s=False
    while i<len(t):
        c=t[i]
        if s:
            out.append(c)
            if c=='\\':out.append(t[i+1]);i+=1
            elif c=='"':s=False
        elif c=='"':s=True;out.append(c)
        elif t[i:i+2]=='//':
            while i<len(t) and t[i]!='\n':i+=1
            continue
        elif t[i:i+2]=='/*':i=t.index('*/',i)+2;continue
        else:out.append(c)
        i+=1
    return re.sub(r',(\s*[}\]])',r'\1',''.join(out))
def dup(pairs):
    k=[a for a,_ in pairs];d=[a for a in set(k) if k.count(a)>1]
    if d:dups.append(d)
    return dict(pairs)
def load(f):
    t=open(f,encoding='utf-8-sig').read()
    try:return json.loads(t)
    except Exception:return json.loads(strip(t))
if __name__=='__main__':
    ext=collections.Counter(os.path.splitext(f)[1] for f in p);print(ext)
    pi={f for f in p if f.endswith(IMG)};vi={f for f in v if f.endswith(IMG)}
    ps={stem(f) for f in pi};vs={stem(f) for f in vi}
    c=collections.Counter(stem(f) for f in pi)
    show('stem duplicado em 2 formatos',[k for k,n in c.items() if n>1])
    show('nome com maiusc/espaco/nao-ascii',[f for f in p if re.search(r'[^A-Za-z0-9_./-]',f)])
    low=collections.Counter(f.lower() for f in p);show('colisao de caixa',[f for f in p if low[f.lower()]>1])
    vl={s.lower():s for s in vs};show('caixa diferente do original',[s+' x '+vl[s.lower()] for s in ps-vs if s.lower() in vl])
    show('ext diferente do original',[f for f in pi if f not in vi and stem(f) in vs])
    # json
    parsed={}
    for f in sorted(x for x in p if x.endswith('.json')):
        dups=[]
        try:
            t=open(P+f,encoding='utf-8').read();parsed[f]=json.loads(t,object_pairs_hook=dup)
            if dups:print('CHAVE DUPLA',f,dups[:5])
        except Exception as e:print('JSON RUIM',f,e)
    # referencias
    vj={}
    alltext=''
    for b,s in((V,v),(P,p)):
        for f in s:
            if f.endswith('.json') and not f.startswith(('sounds','texts')):
                alltext+=open(b+f,encoding='utf-8-sig',errors='replace').read()
    refs=set(re.findall(r'textures/[\w/.\-]+',alltext));refs|={stem(r) for r in refs if r.endswith(IMG)}
    show('orfaos (nao existe no original nem e citado)',[s for s in ps-vs if s not in refs],80)
    for f,j in parsed.items():
        bad=[r for r in set(re.findall(r'textures/[\w/.\-]+',json.dumps(j))) if (stem(r) if r.endswith(IMG) else r) not in ps|vs]
        if bad:print('REF QUEBRADA',f,bad)
    # imagens
    size=[];broken=[];alpha=[];tot=0;meta=0
    for f in sorted(pi):
        try:
            a=Image.open(P+f);a.load()
        except Exception as e:broken.append(f+' '+str(e));continue
        tot+=os.path.getsize(P+f)
        o=next((stem(f)+e for e in IMG if stem(f)+e in vi),None)
        if o:
            b=Image.open(V+o)
            if a.size!=b.size:
                r=a.size[0]/b.size[0],a.size[1]/b.size[1]
                size.append(f"{f} {b.size}->{a.size}"+('' if r[0]==r[1] else ' !!PROPORCAO'))
            A=a.convert('RGBA').getchannel('A').getextrema();B=b.convert('RGBA').getchannel('A').getextrema()
            if A!=B and (A[0]==255)!=(B[0]==255):alpha.append(f'{f} original{B} gm{A}')
        if max(a.size)>2048:size.append('GIGANTE '+f+str(a.size))
    show('imagem quebrada',broken)
    show('tamanho desproporcional',[s for s in size if '!!' in s or 'GIG' in s],150)
    show('tamanho diferente em escala',[s for s in size if '!!' not in s and 'GIG' not in s],10)
    show('alfa diferente',alpha,150)
    print('MB imagens',tot/1e6)
    miss=[f for f in vi if stem(f) not in ps and not re.search(r'_(mer|mers|normal|heightmap)\.',f)]
    d=collections.Counter(os.path.dirname(f) for f in miss);print('\n## faltando',len(miss));[print('  ',n,k) for k,n in d.most_common(70)]
    json.dump(sorted(miss),open('/tmp/rev/falta.json','w'),indent=0)
