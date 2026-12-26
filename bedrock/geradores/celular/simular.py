"""Simula telas do perfil Pocket (celular) do Bedrock com pacote/ + celular/para-a-base/ por cima do original.
Uso como modulo: Sim(base=True/False).tela('furnace_pocket.furnace_panel', 480, 216, itens={...}, esconder={...}, mostrar={...}, vars={...})
Nao avalia bindings: esconder/mostrar escolhem a aba ou o estado. ERRO se um caminho do pacote nao existir no original."""
import json,re,sys,os,glob,subprocess,copy
from PIL import Image
AQUI=os.path.dirname(os.path.abspath(__file__));B=os.path.dirname(AQUI);PAC=B+'/pacote';CEL=AQUI+'/para-a-base';JUN=AQUI+'/juntar'
REPO='/home/user/good-mornig-craft-new-day/assets/minecraft/textures/'
R='/tmp/bedrock-samples';V=R+'/resource_pack';S=2
if not os.path.isdir(V+'/textures/ui'):
    subprocess.run(['git','clone','-q','--depth','1','--filter=blob:none','--sparse','https://github.com/Mojang/bedrock-samples',R],check=True)
    subprocess.run(['git','-C',R,'sparse-checkout','set','resource_pack/ui','resource_pack/textures/ui'],check=True)
def load(p):
    t=open(p,encoding='utf-8-sig').read()
    t=re.sub(r'("(?:\\.|[^"\\])*")|//[^\n]*|/\*.*?\*/',lambda m:m.group(1) or '',t,flags=re.S)
    return json.loads(re.sub(r',(\s*[}\]])',r'\1',t))
class Erro(Exception):pass
TXT={'container.inventory':'Inventário','chestScreen.header.player':'Inventário','container.repair':'Consertar e nomear','container.repairAndDisenchant':'Consertar e desencantar',
 'tile.anvil.name':'Bigorna','tile.grindstone.name':'Rebolo','furnaceScreen.input':'Entrada','furnaceScreen.fuel':'Combustível','furnaceScreen.result':'Resultado','container.crafting':'Fabricação',
 'craftingScreen.tab.armor':'Armadura','tile.beacon.primary':'Poder principal','tile.beacon.secondary':'Poder secundário','container.beacon':'Farol','container.loom':'Tear','container.stonecutter':'Cortador','container.stonecutter_block':'Cortador',
 'container.smithing_table.upgrade':'Melhorar equipamento','container.cartography_table':'Cartografia','itemGroup.name.banner_pattern':'Desenhos','map.name':'Nome','trade.trade':'Trocar','trade.question':'?','tile.cartography_table.name':'Mesa de cartografia'}
fonte=Image.open(REPO+'font/ascii.png').convert('RGBA');CP='ÀÁÂÈÊËÍÓÔÕÚßãõğİıŒœŞşŴŵžȇ§      '+''.join(map(chr,range(32,127)))+' '+'ÇüéâäàåçêëèïîìÄÅÉæÆôöòûùÿÖÜø£Ø×ƒáíóúñÑªº¿®¬½¼¡«»'
def texto(s,cor):
    c=fonte.width//16;k=max(1,c//8);o=Image.new('RGBA',(max(1,len(s)*c),c));x=0
    import unicodedata
    for ch in s:
        d=unicodedata.normalize('NFD',ch);marca=d[1:];ch=d[0];x0=x
        i=CP.find(ch);i=i if i>=0 else 63;g=fonte.crop((i%16*c,i//16*c,i%16*c+c,i//16*c+c));b=g.getbbox()
        if ch==' ':x+=4*k;continue
        if b:
            o.paste(g,(x,0));x+=b[2]+k
            for px,py in {'\u0301':[(2,1),(3,0)],'\u0303':[(1,1),(2,0),(3,1),(4,0)],'\u0302':[(1,1),(2,0),(3,1)],'\u0327':[(2,7)],'\u0300':[(2,1),(1,0)]}.get(marca,[]):
                o.paste((255,255,255,255),(x0+px*k,py*k,x0+px*k+k,py*k+k))
    o=o.crop((0,0,max(1,x),c));a=o.split()[3];f=Image.new('RGBA',o.size,tuple(int(q*255) for q in cor[:3])+(255,));f.putalpha(a)
    return f.resize((max(1,f.width*8*S//c),8*S),0)
def an(q):
    if q=='center':return .5,.5
    y,x=q.split('_');Q={'left':0,'middle':.5,'right':1}[x];W={'top':0,'bottom':1}.get(y)
    return (Q,W) if W is not None else ({'left':0,'right':1}[y],.5)
def child(v,name,k):
    for c in v.get('controls',[]):
        for q in c:
            if q.split('@')[0]==name:return c[q]
    raise Erro('caminho inexistente no original: '+k)
def mod(v,ms,k):
    for m in ms:
        L=v.setdefault(m['array_name'],[]);op=m['operation'];val=m.get('value',[]);val=val if isinstance(val,list) else [val]
        i=next((i for i,c in enumerate(L) if any(q.split('@')[0]==m.get('control_name') for q in c)),None)
        if 'control_name' in m and i is None:raise Erro(f'{k}: sem controle {m["control_name"]}')
        if op=='insert_back':L+=val
        elif op=='insert_front':L[:0]=val
        elif op=='insert_after':L[i+1:i+1]=val
        elif op=='insert_before':L[i:i]=val
        elif op=='remove':del L[i]
        elif op=='replace':L[i:i+1]=val
        else:raise Erro('operacao '+op)
class Sim:
    def __init__(s,pacotes=(PAC,CEL,JUN)):
        s.ps=pacotes;s.D={};s.avisos=set()
        for f in glob.glob(V+'/ui/*.json'):
            if os.path.basename(f).startswith('_'):continue
            j=load(f);ns=j.pop('namespace',None)
            if ns:
                for k,v in j.items():n,_,b=k.partition('@');s.D.setdefault(ns,{})[n]=[b,v]
        s.G=load(V+'/ui/_global_variables.json');[s.G.update(load(p+'/ui/_global_variables.json')) for p in pacotes if os.path.exists(p+'/ui/_global_variables.json')];s.G.update({'$pocket_screen':True,'$desktop_screen':False,'$is_pocket':True,'$touch':True})
        for P in pacotes:
            for f in sorted(glob.glob(P+'/ui/*.json')):
                if os.path.basename(f).startswith('_'):continue
                j=load(f);ns=j.pop('namespace');F=s.D.setdefault(ns,{})
                for k,v in j.items():
                    n,_,b=k.partition('@');ps=n.split('/')
                    if ps[0] in F:
                        t=F[ps[0]][1]
                        for p in ps[1:]:t=child(t,p,f'{ns}.{k}')
                        mod(t,copy.deepcopy(v.get('modifications',[])),f'{ns}.{k}');t.update({x:y for x,y in copy.deepcopy(v).items() if x!='modifications'})
                    elif len(ps)>1:raise Erro(f'elemento inexistente: {ns}.{k}')
                    else:F[n]=[b,copy.deepcopy(v)]
    def res(s,ref,ns):
        if '$' in ref:return {},ns
        n2,n=ref.split('.',1) if '.' in ref else (ns,ref)
        if n not in s.D.get(n2,{}):
            s.avisos.add('sem elemento '+ref+' em '+ns);return {},ns
        b,v=s.D[n2][n];r=dict(s.res(b,n2)[0]) if b and b not in(n,n2+"."+n) else {}
        r.update(v);return r,n2
    def tex(s,t):
        for P in list(s.ps)[::-1]+[V]:
            q=P+'/'+t;q=q if q.endswith('.png') else q+'.png'
            if os.path.exists(q):
                j=q[:-3]+'json';return Image.open(q).convert('RGBA'),load(j) if os.path.exists(j) else {}
        s.avisos.add('sem textura '+t)
    def desenha(s,t,w,h,e):
        r=s.tex(t)
        if not r:return
        i,ns=r;w=max(1,round(w));h=max(1,round(h))
        if isinstance(e.get('uv_size'),list):i=i.crop((0,0,*e['uv_size']))
        q=ns.get('nineslice_size')
        if not q:
            if e.get('tiled') in(True,'x','y'):
                b=i.resize((i.width*S,i.height*S),0);o=Image.new('RGBA',(w,h))
                for x in range(0,w,b.width):
                    for y in range(0,h,b.height):o.paste(b,(x,y))
                return o
            if e.get('keep_ratio',True) is not False and i.width*h!=i.height*w:   # o jogo guarda a proporcao da imagem e centra
                k=min(w/i.width,h/i.height);a,b=max(1,round(i.width*k)),max(1,round(i.height*k));o=Image.new('RGBA',(w,h));o.paste(i.resize((a,b),0),((w-a)//2,(h-b)//2));return o
            return i.resize((w,h),0)
        q=q if isinstance(q,list) else [q]*4;bw,bh=ns.get('base_size',i.size);f=i.width/bw
        l,tp,r_,b=[int(a*f) for a in q];L,TP,R_,B_=[int(a*S) for a in q];o=Image.new('RGBA',(w,h))
        for x0,x1,X0,X1 in((0,l,0,L),(l,i.width-r_,L,w-R_),(i.width-r_,i.width,w-R_,w)):
            for y0,y1,Y0,Y1 in((0,tp,0,TP),(tp,i.height-b,TP,h-B_),(i.height-b,i.height,h-B_,h)):
                if x1>x0 and y1>y0 and X1>X0 and Y1>Y0:o.paste(i.crop((x0,y0,x1,y1)).resize((X1-X0,Y1-Y0),0),(X0,Y0))
        return o
    def ev(s,v,vs):
        if isinstance(v,list):return [s.ev(q,vs) for q in v]
        if not isinstance(v,str):return v
        for _ in range(6):
            if v.startswith('$') and v in vs and vs[v]!=v:
                v=vs[v]
                if isinstance(v,list):return [s.ev(q,vs) for q in v]
                if not isinstance(v,str):return v
            else:break
        if v.startswith('(') and '$' in v and '#' not in v:
            e=re.sub(r'\$[\w|]+',lambda m:repr(vs.get(m[0],False)),v)
            try:return eval(e.replace(' = ',' == '),{'__builtins__':{}})
            except Exception:return v
        return v
    PULA={'item_button_ref','bundle_slot_panel','gamepad_cursor','inventory_selected_icon_button','hold_icon','red_icon','red_hold_icon','inventory_take_progress_icon_button','durability_bar','storage_bar','item_selected_image','container_item_lock_overlay','item_lock_cell_image','cell_image_selected','cell_selected','cell_red','cell_image_red','stack_count_label','nodrop_zone','hover','pressed','item_renderer','screen_background','selected_item_details_factory','item_lock_notification_factory','flying_item_renderer','toast_screen_content','left_gamepad_panel','right_gamepad_panel','container_gamepad_helpers','container_gamepad_helpers_pocket','gamepad_helpers','tabs_left_gamepad_helpers','highlight','white_border','locked','cell_overlay_locked','tab_loading','cross_out','cross_out_icon'}
    def prep(s,name,e,ns,vs,prof=0):
        if prof>60:return
        vs=dict(vs)
        for k,v in e.items():
            if k.startswith('$') and not k.endswith('|default'):vs[k]=s.ev(v,{q:w for q,w in vs.items() if q!=k})
        for k,v in e.items():
            if k.endswith('|default'):vs.setdefault(k[:-8],v)
        va=e.get('variables')
        if isinstance(va,list):
            for g in va:
                if s.ev(g.get('requires'),vs) is True:
                    for k,v in g.items():
                        if k.startswith('$'):vs[k.replace('|default','')]=s.ev(v,vs)
        if name in s.mostrar:vis=True
        else:vis=s.ev(e.get('ignored',False),vs) is not True and s.ev(e.get('visible',True),vs) is not False and name not in s.PULA and name not in s.esconder
        if not vis:return
        kids=[]
        for c in s.ev(e.get('controls',[]),vs) or []:
            for k,v in c.items():
                n,_,b=k.partition('@');n=str(s.ev(n,vs));b=str(s.ev(b,vs)) if b else ''
                q,qn=s.res(b,ns) if b else ({},ns);r=s.prep(n,{**q,**v},qn if not v.get('controls') else ns if not b else qn,vs,prof+1)
                if r:kids.append(r)
        fb=s.ev(e.get('factory'),vs)
        for i in range(s.totais.get(name,0) if isinstance(fb,dict) and 'control_name' in fb else 0):
            q,qn=s.res(s.ev(fb['control_name'],vs),ns);r=s.prep(f'linha{i}',q,qn,vs,prof+1)
            if r:kids.append(r)
        return dict(name=name,e=e,vars=vs,kids=kids,ns=ns,prof=prof)
    def num(s,q,par,c,cm,fill,out=None):
        if isinstance(q,(int,float)):return q*S
        if q=='fill':return fill
        if q=='default':return par
        t=0
        for m in re.finditer(r'([+-]?)\s*([\d.]+)\s*(%cm|%c|%x|%y|%sm|%|px)?',str(q)):
            x=float(m[2]);u=m[3];x=x/100*(cm if u=='%cm' else c if u=='%c' else (out or 0) if u in('%x','%y') else par) if u and u[0]=='%' else x*S;t+=-x if m[1]=='-' else x
        return t
    def rot(s,n):
        e,v=n['e'],n['vars'];t=s.ev(e.get('text',''),v);t=s.nomes.get(n['name'],t)
        if not isinstance(t,str) or t.startswith(('#','$')):return None
        cor=s.ev(e.get('color',[1,1,1]),v);cor=cor if isinstance(cor,list) else [1,1,1]
        return texto(TXT.get(t,t),cor) if t else None
    def size(s,n,W,H,fill=(0,0)):
        e,v=n['e'],n['vars'];z=s.ev(e.get('size',['100%','100%'] if e.get('type')!='label' else ['default','default']),v);z=z if isinstance(z,list) else ['100%','100%'];c=[0,0];m=[0,0]
        if e.get('type')=='stack_panel':z=['100%c' if q=='default' else q for q in z]
        if e.get('type')=='grid' and 'maximum_grid_items' in str(e) or e.get('type')=='grid' and 'grid_dimensions' not in e:
            if z[1] in('default','100%c'):
                w=s.num(z[0],W,0,0,W);g=s.molde(n);a=s.size(g,w,H) if g else (28*S,28*S);cols=max(1,int(w//a[0]));t=s.total(n);return w,-(-t//cols)*a[1]
        if e.get('type')=='grid' and 'size' not in e and isinstance(e.get('grid_dimensions'),list):
            g=s.molde(n)
            if g:a=s.size(g,W,H);return a[0]*e['grid_dimensions'][0],a[1]*e['grid_dimensions'][1]
        if '%c' in str(z) or '%sm' in str(z):
            ks=[s.size(k,W,H) for k in n['kids']];o=e.get('orientation','vertical') if e.get('type')=='stack_panel' else None
            for i in(0,1):
                q=[k[i] for k in ks] or [0];m[i]=max(q);c[i]=sum(q) if o==('horizontal','vertical')[i] else max(q)
        if e.get('type')=='label':
            i=s.rot(n);d=(i.width,i.height+2*S) if i else (0,10*S);z=[d[k]/S if z[k]=='default' else z[k] for k in(0,1)]
        w=s.num(z[0],W,c[0],m[0],fill[0]) if '%y' not in str(z[0]) else None;h=s.num(z[1],H,c[1],m[1],fill[1],w)
        if w is None:w=s.num(z[0],W,c[0],m[0],fill[0],h)
        for lim,f in(('min_size',max),('max_size',min)):
            q=s.ev(e.get(lim),v)
            if isinstance(q,list):
                if q[0]!='default':w=f(w,s.num(q[0],W,c[0],m[0],w))
                if q[1]!='default':h=f(h,s.num(q[1],H,c[1],m[1],h))
        return w,h
    def total(s,n):
        t=s.ev(n['e'].get('maximum_grid_items'),n['vars']);col=s.ev(n['e'].get('collection_name'),n['vars'])
        if isinstance(t,int):return t
        return s.totais.get(col,{'inventory_items':27,'hotbar_items':9,'combined_hotbar_and_inventory_items':36,'container_items':27}.get(col,40))
    def molde(s,n):
        t=s.ev(n['e'].get('grid_item_template',''),n['vars']);q,qn=s.res(t,n['ns']) if t else ({},n['ns'])
        return s.prep('celula',q,qn,n['vars'],n['prof']+1) if q else None
    def walk(s,n,box,z,fixo=None,tam=None,corte=None,idx=0):
        e,v,name=n['e'],n['vars'],n['name'];X,Y,W,H=box;w,h=tam or s.size(n,W,H,(W,H));o=s.ev(e.get('offset',[0,0]),v);o=o if isinstance(o,list) else [0,0];o=[s.num(o[0],W,0,0,0),s.num(o[1],H,0,0,0)]
        if fixo:x,y=fixo;x+=o[0];y+=o[1]
        else:
            f=an(s.ev(e.get('anchor_from','center'),v));t=an(s.ev(e.get('anchor_to','center'),v));x=X+W*f[0]-w*t[0]+o[0];y=Y+H*f[1]-h*t[1]+o[1]
        l=s.ev(e.get('layer',0),v);z+=l if isinstance(l,(int,float)) else 0;s.pos.setdefault(name,(x/S,y/S,w/S,h/S))
        ty=e.get('type')
        def poe(i,dx,dy,zz=0):
            dx,dy=round(dx),round(dy)
            if corte:
                a=max(dx,round(corte[0]));b=max(dy,round(corte[1]));c=min(dx+i.width,round(corte[2]));d=min(dy+i.height,round(corte[3]))
                if c<=a or d<=b:return
                i=i.crop((a-dx,b-dy,c-dx,d-dy));dx,dy=a,b
            s.draw.append((z+zz,len(s.draw),i,dx,dy))
        if s.ev(e.get('clips_children'),v) is True:
            c=(x,y,x+w,y+h);corte=c if not corte else (max(c[0],corte[0]),max(c[1],corte[1]),min(c[2],corte[2]),min(c[3],corte[3]))
        if ty=='image':
            t=s.trocas.get(name) or s.ev(e.get('texture',''),v)
            if isinstance(t,str) and t and not t.startswith(('$','#')):
                i=s.desenha(t,w,h,e)
                if i:
                    al=s.ev(e.get('alpha',1),v);c=s.ev(e.get('color'),v)
                    if isinstance(c,list):
                        ch=i.split();i=Image.merge('RGBA',[a.point(lambda q,k=k:int(q*k)) for a,k in zip(ch[:3],c)]+[ch[3]])
                    if isinstance(al,(int,float)) and al<1:i.putalpha(i.split()[3].point(lambda q:int(q*al)))
                    r=s.clip.get(name)
                    if r is not None:
                        d=s.ev(e.get('clip_direction','left'),v);k=Image.new('L',i.size,0);a,b=i.size
                        k.paste(255,{'left':(0,0,int(a*r),b),'right':(int(a*(1-r)),0,a,b),'up':(0,int(b*(1-r)),a,b),'down':(0,0,a,int(b*r))}.get(d,(0,0,a,b)));p=Image.new('RGBA',i.size);p.paste(i,(0,0),k);i=p
                    poe(i,x,y)
        elif ty=='label':
            i=s.rot(n)
            if i:
                al=s.ev(e.get('text_alignment','center' if not tam else 'left'),v);dx=0 if al=='left' else (w-i.width)/2 if al=='center' else w-i.width
                if s.ev(e.get('shadow'),v) is True:
                    k=i.copy();k=Image.merge('RGBA',[q.point(lambda p:p//4) for q in k.split()[:3]]+[k.split()[3]]);poe(k,x+dx+S,y+S*2)
                poe(i,x+dx,y+S,.5)
        col=s.ev(v.get('$item_collection_name'),v);base=name.split('[')[0]
        def item(nome,tw,zz=90):
            p=nome if os.path.exists(nome) else REPO+('item/'+nome if '/' not in nome else nome)+'.png'
            if not os.path.exists(p):s.avisos.add('sem item '+nome);return
            i=Image.open(p).convert('RGBA');i=i.crop((0,0,i.width,i.width)).resize((int(tw),int(tw)),0);poe(i,x+w/2-tw/2,y+h/2-tw/2,zz)
        if name in s.itens and not isinstance(s.itens[name],dict):item(s.itens[name],16*S if w<24*S or w>40*S else 24*S,8 if 'icon' in name else 90)
        elif n.get('cel') is not None and isinstance(s.itens.get(col),dict) and n['cel'] in s.itens[col]:item(s.itens[col][n['cel']],24*S if w>=27*S else 16*S)
        elif e.get('_1')is None and base in s.itens and isinstance(s.itens[base],dict):pass
        if ty=='stack_panel':
            k=0 if s.ev(e.get('orientation','vertical'),v)=='horizontal' else 1;ks=n['kids'];sz=[s.size(q,w,h) for q in ks]
            fl=[i for i,q in enumerate(ks) if isinstance(s.ev(q['e'].get('size'),q['vars']),list) and s.ev(q['e']['size'],q['vars'])[k]=='fill']
            tot=[w,h][k];rest=max(0,tot-sum(q[k] for i,q in enumerate(sz) if i not in fl))/max(1,len(fl));p=0
            for i,q in enumerate(ks):
                t=list(sz[i])
                if i in fl:t[k]=rest;t[1-k]=s.size(q,w,h,(w,h))[1-k]
                af=an(s.ev(q['e'].get('anchor_from','center'),q['vars']));out=([w,h][1-k]-t[1-k])*(.5 if True else 0)
                s.walk(q,(x,y,w,h),z,(x+p,y+out) if k==0 else (x+out,y+p),t,corte);p+=t[k]
        elif ty=='grid':
            g=None;gd=s.ev(e.get('grid_dimensions'),v)
            if name in s.grades:gd=s.grades[name]
            gd=gd if isinstance(gd,list) else None
            fixos={tuple(q['e']['grid_position']):q for q in n['kids'] if 'grid_position' in q['e']}
            if fixos and gd:
                for (a,b),q in fixos.items():
                    q['cel']=b*gd[0]+a;cw,ch=w/gd[0],h/gd[1];zz=s.size(q,w,h) if 'size' in q['e'] and '%' in str(q['e']['size']) and str(q['e']['size'])!="['100%', '100%']" else s.size(q,cw,ch)
                    bx=(x+a*cw,y+b*ch,cw,ch)
                    if 'size' in q['e'] and zz[0]>cw:bx=(x+a*cw,y+b*ch,*zz)
                    s.walk(q,bx,z,None,zz,corte)
            else:
                g=s.molde(n)
                if g:
                    a=s.size(g,w,h)
                    if gd:c,r=gd;cw,ch=w/c,h/r
                    else:c=max(1,int(w//a[0]));r=-(-s.total(n)//c);cw,ch=a
                    for i in range(c*r if gd else min(c*r,s.total(n))):
                        if 'gm_max' in s.totais and i>=s.totais['gm_max']:break
                        g['cel']=i;s.walk(g,(x+i%c*cw,y+i//c*ch,cw,ch),z,(x+i%c*cw,y+i//c*ch),s.size(g,cw,ch),corte)
        else:
            for q in n['kids']:
                if 'cel' in n:q['cel']=n['cel']
                s.walk(q,(x,y,w,h),z,None,None,corte)
    def tela(s,el,W=480,H=216,itens={},esconder=(),mostrar=(),vars={},clip={},trocas={},totais={},nomes={},grades={},fundo=None,inverte=False):
        s.itens,s.esconder,s.mostrar,s.clip,s.trocas,s.totais,s.nomes,s.grades=itens,set(esconder),set(mostrar),clip,trocas,totais,nomes,grades;s.pos={};s.draw=[]
        q,ns=s.res(el,'common')
        if not q:raise Erro('sem elemento '+el)
        s.walk(s.prep('raiz',{**q,'size':[W,H],'anchor_from':'top_left','anchor_to':'top_left','offset':[0,0]},ns,{**s.G,**vars}),(0,0,W*S,H*S),0)
        im=fundo.copy() if fundo else Image.new('RGBA',(W*S,H*S),(96,120,92,255))
        for z,_,i,x,y in sorted(s.draw,key=lambda d:(d[0],-d[1] if inverte else d[1])):
            if x<im.width and y<im.height and x+i.width>0 and y+i.height>0:
                if x<0 or y<0:i=i.crop((max(0,-x),max(0,-y),i.width,i.height));x=max(0,x);y=max(0,y)
                im.alpha_composite(i,(x,y))
        return im
