"""Simula as telas: junta o Bedrock original (pasta em argv[1]) com o pacote e desenha. Não é o jogo."""
import json,re,sys,os,copy
from PIL import Image,ImageDraw,ImageFont
V=sys.argv[1]; H=os.path.dirname(os.path.abspath(__file__)); P=os.path.dirname(H)+'/pacote'; REPO='/home/user/good-mornig-craft-new-day/'
def load(p):
    t=re.sub(r'("(?:\\.|[^"\\])*")|//[^\n]*|/\*.*?\*/',lambda m:m.group(1) or '',open(p,encoding='utf-8-sig').read(),flags=re.S)
    return json.loads(re.sub(r',(\s*[}\]])',r'\1',t))
D={}
for f in('ui_common','chest_screen','redstone_screen'):
    j=load(f'{V}/{f}.json'); ns=j.pop('namespace'); D[ns]={k.partition('@')[0]:[k.partition('@')[2],v] for k,v in j.items()}
def child(v,n):
    for c in v.get('controls',[]):
        for k in c:
            if k.split('@')[0]==n:return c[k]
    raise SystemExit('caminho inexistente: '+n)
D['gm']={}
for f in('gm_base','chest_screen','redstone_screen'):
    o=load(f'{P}/ui/{f}.json'); F=D[o.pop('namespace')]
    for k,v in o.items():
        n,_,b=k.partition('@'); ps=n.split('/')
        if ps[0] not in F: assert len(ps)==1,k; F[n]=[b,v]; continue
        t=F[ps[0]][1]
        for p in ps[1:]:t=child(t,p)
        for a,x in v.items():
            if a=='modifications':
                for m in x:t[m['array_name']]+=m['value']
            else:t[a]=x
print('todos os caminhos existem')
def res(ref,ns):
    n2,n=ref.split('.') if '.' in ref else (ns,ref)
    if n2 not in D or n not in D[n2]: return None,ns
    b,v=D[n2][n]; r={}
    if b and '$' not in b: r=dict(res(b,n2)[0] or {})
    # um valor definido por quem herda vence o padrão herdado
    r.update(v); return r,n2
def num(s,par):
    if isinstance(s,(int,float)):return s
    t=0
    for m in re.finditer(r'([+-]?)\s*([\d.]+)(%|px)?',s):
        x=float(m[2]); x=x/100*par if m[3]=='%' else x; t+=-x if m[1]=='-' else x
    return t
X={'left':0,'middle':.5,'right':1}; Y={'top':0,'bottom':1}
def an(a):
    if a=='center':return .5,.5
    p,q=a.split('_')
    return (X[q],Y[p]) if p in Y else (X[p],.5)
FT=Image.open(REPO+'assets/minecraft/textures/font/ascii.png').convert('RGBA'); FV=Image.open(REPO+'vanilla/1.21.1/textures/font/ascii.png').convert('RGBA')
def texto(s,cor):
    o=Image.new('RGBA',(200,10)); x=0
    for ch in s:
        if ch==' ': x+=4; continue
        ac=ch=='ú'; b=ord('u' if ac else ch); q=FT.width//16
        gl=FT.crop((b%16*q,b//16*q,b%16*q+q,b//16*q+q)).resize((8,8),0)
        if ac: gl.putpixel((3,0),(255,)*4); gl.putpixel((2,1),(255,)*4)
        w=gl.getbbox()[2]; o.paste(Image.new('RGBA',(8,8),tuple(cor)+(255,)),(x,1),gl.getchannel('A')); x+=w+1
    return o.crop((0,0,x,10))
S=5; IGN={'bundle_slot_panel','hover','pressed','durability_bar','storage_bar','item_selected_image','gamepad_cursor','inventory_selected_icon_button','inventory_take_progress_icon_button','red_icon','red_hold_icon','flying_item_renderer','item_cell_overlay_ref','item','container_gamepad_helpers','selected_item_details_factory','item_lock_notification_factory','cell_image_selected','item_button_ref'}
class Tela:
    def __init__(s,tela,ns,titulo,itens,off=()):
        s.draw=[]; s.pos={}; s.itens=itens; s.titulo=titulo; s.off=off
        e,_=res(tela,ns); v={k:x for k,x in e.items() if k[0]=='$'}
        v.update({k:x for y in e['variables'] if y['requires']=='$desktop_screen' for k,x in y.items() if k[0]=='$'})
        q,qn=res(v['$screen_content'],ns); 
        s.root=None; s.walk('raiz',q,qn,(0,0,400,300),v,0)
    def walk(s,name,e,ns,box,vs,z):
        vs=dict(vs)
        for k,v in e.items():
            if k[0]=='$' and not k.endswith('|default'):vs[k]=v
        for k,v in e.items():
            if k.endswith('|default'):vs.setdefault(k[:-8],v)
        def g(v):
            n=0
            while isinstance(v,str) and v.startswith('$') and v in vs and n<9:v=vs[v];n+=1
            if isinstance(v,str):
                m=re.fullmatch(r'\(not (\$\w+)\)',v)
                if m:return not g(m[1])
            return v
        if g(e.get('ignored')) is True or g(e.get('visible',True)) is False:return
        X0,Y0,W,H0=box; sz=g(e.get('size',['100%','100%'])); T=None
        if e.get('type')=='label':
            if g(e.get('text'))=='$container_title' or e.get('text')=='$container_title':
                c=g(e.get('color')); c=[77,77,77] if isinstance(c,str) else [round(a*255) for a in c]; T=texto(s.titulo,c); sz=list(T.size)
            else:return
        w,h=num(sz[0],W),num(sz[1],H0); f=an(e.get('anchor_from','center')); t=an(e.get('anchor_to','center')); of=g(e.get('offset',[0,0]))
        assert not isinstance(of,str),(name,of)
        x=X0+W*f[0]-w*t[0]+num(of[0],W); y=Y0+H0*f[1]-h*t[1]+num(of[1],H0); z+=e.get('layer',0) if isinstance(e.get('layer',0),int) else 0
        if name=='root_panel': s.root=(x,y,w,h)
        if s.root: s.pos.setdefault(name,(x-s.root[0],y-s.root[1],w,h))
        if T:s.draw.append((z,len(s.draw),T,x,y,w,h))
        if e.get('type')=='image':
            tx=g(e.get('texture',''))
            if name=='redstone_wire_line':tx='textures/ui/redstone_arrow_powered'
            for q in(f'{P}/{tx}.png',f'{H}/para-a-base/{tx.split("/")[-1]}.png',f'{V}/{tx.split("/")[-1]}.png'):
                if os.path.exists(q):s.draw.append((z,len(s.draw),Image.open(q).convert('RGBA'),x,y,w,h));break
            else:
                if 'lock' not in name:print('sem textura:',name,tx)
        if name in s.itens:s.draw.append((z+30,len(s.draw),s.itens[name],x+w/2-8,y+h/2-8,16,16))
        if e.get('type')=='grid':
            c,r=g(e['grid_dimensions']); q,qn=res(g(e['grid_item_template']),ns)
            for a in range(r):
                for b in range(c):s.walk(f'{name}[{b},{a}]',{**q,**{'anchor_from':'top_left','anchor_to':'top_left','offset':[b*w/c,a*h/r]}},qn,(x,y,w,h),vs,z)
        for c in e.get('controls',[]):
            for k,v in c.items():
                n,_,b=k.partition('@'); n=g(n); b=g(b)
                if n in IGN:continue
                m=re.match(r'disabled_slot_(\d)',n)
                if m and int(m[1]) not in s.off:continue
                q,qn=res(b,ns) if b else ({},ns)
                if q is None:print('sem definição:',n,b);continue
                s.walk(n,{**q,**v},qn,(x,y,w,h),vs,z+1)
    def img(s,topo=8):
        rx,ry,w,h=s.root; o=Image.new('RGBA',(176*S,round(h+topo+1)*S))
        for z,_,i,x,y,iw,ih in sorted(s.draw,key=lambda d:d[:2]):
            o.alpha_composite(i.resize((round(iw*S),round(ih*S)),0),(max(0,round((x-rx)*S)),max(0,round((y-ry+topo)*S))))
        return o
def it(n):
    for d in('item','block'):
        q=f'{REPO}assets/minecraft/textures/{d}/{n}.png'
        if os.path.exists(q):
            i=Image.open(q).convert('RGBA'); return i.crop((0,0,i.width,i.width)).resize((16,16),0)
    raise SystemExit('item? '+n)
B={'gm_barra[0,0]':'iron_sword','gm_barra[1,0]':'iron_pickaxe','gm_barra[4,0]':'bread','gm_inventario[3,0]':'carrot','gm_inventario[6,1]':'apple'}
def I(**k): return {a:it(b) for a,b in {**B,**k.pop('m',{})}.items()}
sg,lg,rg='small_chest_grid','large_chest_grid','redstone_input_grid'
TELAS=[('Baú','small_chest_screen','chest',{sg+'[0,0]':'diamond',sg+'[4,1]':'gold_ingot',sg+'[8,2]':'emerald'}),
('Baú Grande','large_chest_screen','chest',{lg+'[0,0]':'diamond',lg+'[4,3]':'gold_ingot',lg+'[8,5]':'emerald'}),
('Barril','barrel_screen','chest',{sg+'[1,0]':'wheat',sg+'[2,0]':'potato',sg+'[7,2]':'egg'}),
('Caixa de Shulker','shulker_box_screen','chest',{sg+'[0,0]':'ender_pearl',sg+'[4,1]':'shulker_shell',sg+'[8,2]':'chorus_fruit'}),
('Funil','hopper_screen','redstone',{rg+'[0,0]':'coal',rg+'[4,0]':'raw_iron'}),
('Ejetor','dispenser_screen','redstone',{rg+'[0,0]':'arrow',rg+'[1,1]':'fire_charge',rg+'[2,2]':'snowball'}),
('Liberador','dropper_screen','redstone',{rg+'[1,1]':'redstone',rg+'[2,0]':'slime_ball'}),
('Fabricador','crafter_screen','redstone',{'crafter_input_grid[0,0]':'iron_ingot','crafter_input_grid[2,0]':'iron_ingot','crafter_input_grid[1,1]':'iron_ingot','output_slot':'bucket'})]
ims=[]; os.makedirs(os.path.dirname(H)+'/previas',exist_ok=True)
for n,t,ns,m in TELAS:
    T=Tela(t,ns,n,I(m=m),off=(3,5,6,7,8) if n=='Fabricador' else ())
    print(n,T.root[2:],{k:T.pos.get(k) for k in(sg,lg,rg,'crafter_input_grid','crafter_output','redstone_wire_line','gm_inventario','gm_barra','close','compact_close') if k in T.pos})
    ims.append((n,T.img())); T.img().save(f'{os.path.dirname(H)}/previas/{t}.png')
# prancha
fo=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',34)
G=60; CW=176*S+G; linhas=[ims[:4],ims[4:]]; hs=[max(i.height for _,i in l)+110 for l in linhas]
o=Image.new('RGB',(CW*4+G,sum(hs)+30),(74,84,92)); d=ImageDraw.Draw(o); y=25
for l,h in zip(linhas,hs):
    for c,(n,i) in enumerate(l):
        x=G+c*CW; d.text((x,y),n,font=fo,fill='white'); o.paste(i,(x,y+45),i)
    y+=h
o.save(H+'/armazenamento-previa.png')
