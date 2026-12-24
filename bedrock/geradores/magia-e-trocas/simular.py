"""Copia do ferramentas/simular.py com textos, listas e barras parciais (--textos, --listas, --parcial).
Simula uma tela do Bedrock (JSON UI) com o pacote da GM por cima do original.
uso: python3 simular.py NAMESPACE.ELEMENTO LARGURA ALTURA SAIDA.png [--itens nome=item ...] [--vars '$x=valor' ...]
     [--esconder nome ...] [--mostrar nome ...] [--posicoes nome ...]
Elemento = o painel da tela (ex.: furnace.right_panel). Nao avalia bindings: use --esconder/--mostrar."""
import json,re,sys,os,glob,subprocess,argparse
from PIL import Image
P=os.environ.get('GM_PACOTE') or os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'pacote')
R='/tmp/bedrock-samples';V=R+'/resource_pack/'
if not os.path.isdir(V+'textures/ui'):
    subprocess.run(['git','clone','-q','--depth','1','--filter=blob:none','--sparse','https://github.com/Mojang/bedrock-samples',R],check=True)
    subprocess.run(['git','-C',R,'sparse-checkout','set','resource_pack/ui','resource_pack/textures/ui'],check=True)
ap=argparse.ArgumentParser();ap.add_argument('el');ap.add_argument('w',type=int);ap.add_argument('h',type=int);ap.add_argument('out')
for n in('itens','vars','esconder','mostrar','posicoes','textos','listas','parcial','grades'):ap.add_argument('--'+n,nargs='*',default=[])
a=ap.parse_args();S=2
def load(p):
    t=open(p,encoding='utf-8-sig').read()
    t=re.sub(r'("(?:\\.|[^"\\])*")|//[^\n]*|/\*.*?\*/',lambda m:m.group(1) or '',t,flags=re.S)
    return json.loads(re.sub(r',(\s*[}\]])',r'\1',t))
D={}
for f in glob.glob(V+'ui/*.json'):
    if os.path.basename(f).startswith('_'):continue
    try:j=load(f)
    except Exception as e:print('nao li',f,e);continue
    ns=j.pop('namespace',None)
    if ns:
        for k,v in j.items():n,_,b=k.partition('@');D.setdefault(ns,{})[n]=[b,v]
def child(v,name,k):
    for c in v.get('controls',[]):
        for q in c:
            if q.split('@')[0]==name:return c[q]
    sys.exit('ERRO caminho inexistente no original: '+k)
def mod(v,ms,k):
    for m in ms:
        L=v.setdefault(m['array_name'],[]);op=m['operation'];val=m.get('value',[]);val=val if isinstance(val,list) else [val]
        i=next((i for i,c in enumerate(L) if any(q.split('@')[0]==m.get('control_name') for q in c)),None)
        if 'control_name' in m and i is None:sys.exit(f'ERRO {k}: sem controle {m["control_name"]}')
        if op=='insert_back':L+=val
        elif op=='insert_front':L[:0]=val
        elif op=='insert_after':L[i+1:i+1]=val
        elif op=='insert_before':L[i:i]=val
        elif op=='remove' and i is not None:del L[i]
        elif op=='replace' and i is not None:L[i:i+1]=val
        else:print('aviso: operacao nao simulada',op,k)
fs=sorted(glob.glob(P+'/ui/*.json'))
for f in fs:
    if os.path.basename(f).startswith('_'):continue
    j=load(f);ns=j.pop('namespace');F=D.setdefault(ns,{})
    for k,v in j.items():
        n,_,b=k.partition('@');ps=n.split('/')
        if ps[0] in F:
            t=F[ps[0]][1]
            for p in ps[1:]:t=child(t,p,ns+'.'+k)
            mod(t,v.get('modifications',[]),ns+'.'+k);t.update({x:y for x,y in v.items() if x!='modifications'})
        elif len(ps)>1:sys.exit(f'ERRO elemento inexistente: {ns}.{k}')
        else:F[n]=[b,v]
print('todos os caminhos existem')
def res(ref,ns):
    if '$' in ref:return {},ns
    n2,n=ref.split('.',1) if '.' in ref else (ns,ref)
    if n not in D.get(n2,{}):return {},ns
    b,v=D[n2][n];r=dict(res(b,n2)[0]) if b else {}
    r.update(v);return r,n2
def num(s,par,c=0,cm=0,fill=0):
    if isinstance(s,(int,float)):return s*S
    if s=='fill':return fill
    if s=='default':return par
    t=0
    for m in re.finditer(r'([+-]?)\s*([\d.]+)(%cm|%c|%|px)?',s):
        x=float(m[2]);u=m[3];x=x/100*(cm if u=='%cm' else c if u=='%c' else par) if u and u[0]=='%' else x*S;t+=-x if m[1]=='-' else x
    return t
def an(q):
    if q=='center':return .5,.5
    y,x=q.split('_');H={'left':0,'middle':.5,'right':1}[x];W={'top':0,'bottom':1}.get(y)
    return (H,W) if W is not None else ({'left':0,'right':1}[y],.5)
def tex(t):
    for q in(P+'/'+t,V+t):
        q=q if q.endswith('.png') else q+'.png'
        if os.path.exists(q):
            i=Image.open(q).convert('RGBA');j=q[:-3]+'json';ns=load(j) if os.path.exists(j) else {};return i,ns
    print('aviso: sem textura',t)
def desenha(t,w,h):
    r=tex(t)
    if not r:return
    i,ns=r;w=max(1,round(w));h=max(1,round(h));s=ns.get('nineslice_size')
    if not s:return i.resize((w,h),0)
    s=s if isinstance(s,list) else [s]*4;bw,bh=ns.get('base_size',i.size);f=i.width/bw
    l,tp,r_,b=[int(q*f) for q in s];L,TP,R_,B_=[int(q*S) for q in s];o=Image.new('RGBA',(w,h))
    for x0,x1,X0,X1 in((0,l,0,L),(l,i.width-r_,L,w-R_),(i.width-r_,i.width,w-R_,w)):
        for y0,y1,Y0,Y1 in((0,tp,0,TP),(tp,i.height-b,TP,h-B_),(i.height-b,i.height,h-B_,h)):
            if x1>x0 and y1>y0 and X1>X0 and Y1>Y0:o.paste(i.crop((x0,y0,x1,y1)).resize((X1-X0,Y1-Y0),0),(X0,Y0))
    return o
def ev(v,vars):
    if isinstance(v,list):return [ev(q,vars) for q in v]
    if not isinstance(v,str):return v
    for _ in range(5):
        if v.startswith('$') and v in vars:
            v=vars[v]
            if not isinstance(v,str):return v
        else:break
    if v.startswith('(') and '$' in v:
        e=re.sub(r'\$[\w|]+',lambda m:repr(vars.get(m[0],False)),v)
        try:return eval(e.replace(' = ',' == '),{'__builtins__':{}})
        except Exception:return v
    return v
pos={};draw=[];itens=dict(x.split('=') for x in a.itens);textos=dict(x.split('=',1) for x in a.textos);listas=dict(x.split('=') for x in a.listas);parcial=dict(x.split('=') for x in a.parcial);vez={};grades=dict(x.split('=') for x in a.grades)
FT=Image.open('/home/user/good-mornig-craft-new-day/vanilla/1.21.1/textures/font/ascii.png').convert('RGBA');FT=FT.resize((128,128),0)
def letra(c):
    c=ord(c);g=FT.crop((c%16*8,c//16*8,c%16*8+8,c//16*8+8));b=g.getbbox();return g.crop((0,0,b[2] if b else 3,8))
def frase(s,cor,sombra):
    gs=[letra(c) for c in s];o=Image.new('RGBA',(sum(g.width+1 for g in gs)+1,9))
    for q,k in ([(1,.25)] if sombra else [])+[(0,1)]:
        x=q
        for g in gs:o.paste(tuple(int(255*v*k) for v in cor[:3])+(255,),(x,q),g.split()[3]);x+=g.width+1
    return o.resize((o.width*S,o.height*S),0)
GL=load(V+'ui/_global_variables.json')
def prox(n,v):
    l=v.split(',');k=vez[n]=vez.get(n,-1)+1;return l[k%len(l)]
PULA={'item_button_ref','bundle_slot_panel','gamepad_cursor','inventory_selected_icon_button','inventory_take_progress_icon_button','durability_bar','storage_bar','item_selected_image','container_item_lock_overlay','item_lock_cell_image','cell_image_selected','cell_selected','cell_red','stack_count_label','nodrop_zone'}|set(a.esconder)
def prep(name,e,ns,vars):
    vars=dict(vars)
    for k,v in e.items():
        if k.startswith('$') and not k.endswith('|default'):vars[k]=ev(v,{q:w for q,w in vars.items() if q!=k}) 
    for k,v in e.items():
        if k.endswith('|default'):vars.setdefault(k[:-8],v)
    if name in a.mostrar:vis=True
    else:vis=ev(e.get('ignored',False),vars) is not True and ev(e.get('visible',True),vars) is not False and name not in PULA
    if not vis:return
    kids=[]
    for c in ev(e.get('controls',[]),vars) or []:
        for k,v in c.items():
            n,_,b=k.partition('@');n=str(ev(n,vars));b=str(ev(b,vars)) if b else ''
            q,qn=res(b,ns) if b else ({},ns);r=prep(n,{**q,**v},qn,vars)
            if r:
                if 'grid_position' in {**q,**v} and e.get('type')=='grid':r['e']={**r['e'],'_cel':(*{**q,**v}['grid_position'],*e['grid_dimensions'])};r['pai']=1
                kids.append(r)
    if name in grades:e={**e,'grid_dimensions':[int(q) for q in grades[name].split('x')]}
    if e.get('type')=='grid' and 'grid_dimensions' in e and 'grid_item_template' in e:
        c,r=ev(e['grid_dimensions'],vars);t=ev(e.get('grid_item_template',''),vars);q,qn=res(t.lstrip('@'),ns)
        for i in range(r):
            for j in range(c):
                g=prep(f'{name}[{j},{i}]',{**q,'anchor_from':'top_left','anchor_to':'top_left','_cel':(j,i,c,r)},qn,vars)
                if g:kids.append(g)
    if name in listas and 'factory' in e:
        ct=ev(e['factory']['control_name'],vars).lstrip('@')
        for i in range(int(prox(name,listas[name]))):
            q,qn=res(ct,ns);g=prep(f'{name}#{i}',q,qn,vars)
            if g:kids.append(g)
    return dict(name=name,e=e,vars=vars,kids=kids)
def size(n,W,H,fill=(0,0)):
    e,v=n['e'],n['vars'];s=ev(e.get('size',['100%','100%']),v);s=s if isinstance(s,list) else ['100%','100%'];s=['100%c' if q=='default' and e.get('type')=='stack_panel' else q for q in s];s=[10 if q=='default' and e.get('type')=='label' and i else q for i,q in enumerate(s)];c=[0,0];m=[0,0]
    if '%c' in str(s):
        ks=[size(k,W,H) for k in n['kids']];o=e.get('orientation','vertical') if e.get('type')=='stack_panel' else None
        for i in(0,1):
            q=[k[i] for k in ks] or [0];m[i]=max(q);c[i]=sum(q) if o==('horizontal','vertical')[i] else max(q)
    return num(s[0],W,c[0],m[0],fill[0]),num(s[1],H,c[1],m[1],fill[1])
def walk(n,box,z,fixo=None,tam=None):
    e,v,name=n['e'],n['vars'],n['name'];X,Y,W,H=box;w,h=tam or size(n,W,H);o=ev(e.get('offset',[0,0]),v);o=o if isinstance(o,list) else [0,0];o=[num(o[0],W),num(o[1],H)]
    if fixo:x,y=fixo;x+=o[0];y+=o[1]
    else:
        f=an(ev(e.get('anchor_from','center'),v));t=an(ev(e.get('anchor_to','center'),v));x=X+W*f[0]-w*t[0]+o[0];y=Y+H*f[1]-h*t[1]+o[1]
    if '_cel' in e:
        if n.get('pai'):W2,H2=W/e['_cel'][2],H/e['_cel'][3];w,h=tam or size(n,W2,H2);x=X+(W2-w)/2+o[0];y=Y+(H2-h)/2+o[1]
        x+=e['_cel'][0]*W/e['_cel'][2];y+=e['_cel'][1]*H/e['_cel'][3]
    l=ev(e.get('layer',0),v);z+=l if isinstance(l,int) else 0;pos.setdefault(name,(x/S,y/S,w/S,h/S))
    if e.get('type')=='image':
        t=ev(e.get('texture',''),v)
        if isinstance(t,str) and t and not t.startswith(('$','#')):
            i=desenha(t,w,h)
            if i:
                al=ev(e.get('alpha',1),v)
                if isinstance(al,(int,float)) and al<1:i.putalpha(i.split()[3].point(lambda q:int(q*al)))
                X0,Y0=x,y
                if name in parcial:
                    p=float(parcial[name]);d=e.get('clip_direction')
                    if d=='left':i=i.crop((0,0,int(i.width*p),i.height))
                    elif d=='up':i=i.crop((0,0,i.width,int(i.height*p)))
                    elif d=='down':k=int(i.height*(1-p));i=i.crop((0,k,i.width,i.height));Y0+=k
                draw.append((z,len(draw),i,X0,Y0))
    if e.get('type')=='label' and name in textos:
        c=ev(e.get('color',[1,1,1]),{**GL,**v});i=frase(prox(name,textos[name]),c,e.get('shadow'));f=an(ev(e.get('anchor_from','center'),v));t=an(ev(e.get('anchor_to','center'),v));ww,hh=i.width-S,10*S
        if not isinstance(e.get('size'),list):x=X+W*f[0]-ww*t[0]+o[0];y=Y+H*f[1]-hh*t[1]+o[1]
        if 'min_size' in e:x=X+2*S
        draw.append((z+(200 if 'troca' in name else 0),len(draw),i,x,y))
    if name in itens and (itn:=prox(name,itens[name]))!='-':
        i=Image.open('/home/user/good-mornig-craft-new-day/assets/minecraft/textures/item/'+itn+'.png').convert('RGBA').crop((0,0,16,16)).resize((16*S,16*S),0);draw.append((z+90,len(draw),i,x+w/2-16*S/2,y+h/2-16*S/2))
    if e.get('type')=='stack_panel':
        k=0 if e.get('orientation','vertical')=='horizontal' else 1;tot=[w,h][k];ks=n['kids'];sz=[size(q,w,h) for q in ks]
        fl=[i for i,q in enumerate(ks) if isinstance(ev(q['e'].get('size'),q['vars']),list) and ev(q['e']['size'],q['vars'])[k]=='fill']
        rest=max(0,tot-sum(q[k] for i,q in enumerate(sz) if i not in fl))/max(1,len(fl));p=0
        for i,q in enumerate(ks):
            t=list(sz[i])
            if i in fl:t[k]=rest
            walk(q,(x,y,w,h),z+1,(x+p,y) if k==0 else (x,y+p),t);p+=t[k]
    else:
        for q in n['kids']:walk(q,(x,y,w,h),z+1)
q,ns=res(a.el,'gm')
if not q:sys.exit('ERRO sem elemento '+a.el)
M=40
walk(prep('raiz',{**q,'size':[a.w,a.h],'anchor_from':'top_left','anchor_to':'top_left','offset':[0,0]},ns,dict(x.split('=',1) for x in a.vars)),(M*S,M*S,a.w*S,a.h*S),0)
im=Image.new('RGBA',((a.w+2*M)*S,(a.h+2*M)*S),(120,150,120,255))
for z,_,i,x,y in sorted(draw,key=lambda d:d[:2]):im.alpha_composite(i,(max(0,round(x)),max(0,round(y)))) if x<im.width and y<im.height else None
im.resize((im.width*2,im.height*2),0).save(a.out)
for n in a.posicoes:
    p=pos.get(n);print(n,p and (p[0]-M,p[1]-M,p[2],p[3]))
