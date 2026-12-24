"""Botoes da GM no Bedrock: gera para-a-base/ a partir da arte Java 1.21.1 do repo.
uso: python3 montar.py /caminho/do/repo   (toda cor vem de pixel da GM)"""
import json,os,sys
from PIL import Image,ImageDraw
G=sys.argv[1]+'/assets/minecraft/textures/gui/sprites/'
O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'para-a-base');T=O+'/textures/ui/'
os.makedirs(T,exist_ok=True);os.makedirs(O+'/ui',exist_ok=True)
def g(n):
    a=Image.open(G+n+'.png').convert('RGBA')
    o=Image.new('RGBA',a.size);o.paste(a,(0,0),a.getchannel('A').point(lambda v:255*(v>0)));return o
def sv(i,n,nine=None,base=None):
    i.save(T+n+'.png')
    if nine:json.dump({'nineslice_size':nine,'base_size':list(base or i.size)},open(T+n+'.json','w'),indent=2)
def nove(i,w,h,b=4):
    """encolhe sem amassar os cantos"""
    o=Image.new('RGBA',(w,h));W,H=i.size
    for x0,x1,X0,X1 in((0,b,0,b),(b,W-b,b,w-b),(W-b,W,w-b,w)):
        for y0,y1,Y0,Y1 in((0,b,0,b),(b,H-b,b,h-b),(H-b,H,h-b,h)):
            if X1>X0 and Y1>Y0:o.paste(i.crop((x0,y0,x1,y1)).resize((X1-X0,Y1-Y0),0),(X0,Y0))
    return o
def vira(i):return i.transpose(Image.FLIP_TOP_BOTTOM)
def limpa(i):
    """tira as pontinhas do canto que passam da madeira (o Bedrock ja deixa 1 px de folga)"""
    return i.crop((1,1,i.width-1,i.height-1))
B=limpa(g('widget/button'));L=limpa(g('widget/button_highlighted'));D=limpa(g('widget/button_disabled'))
S=g('widget/slider');SF=g('widget/slider_highlighted')
# --- botoes claros (madeira)
for n,i in {'button_borderless_light':B,'button_borderless_lighthover':L,'button_borderless_lightpressed':vira(L),
 'button_borderless_lightpressednohover':vira(L),'disabledButtonNoBorder':D,'disabledButton':D,
 'NormalButtonNoStroke':B,'NormalButtonStroke':B,'NormalButtonThin':B,'NormalButtonThinStroke':B,'normal_stroke_button':B,
 'classic-button':B,'classic-button-hover':L,'classic-button-pressed':vira(L)}.items():sv(i,n,3)
# --- botoes escuros (lousa)
for n,i in {'button_borderless_dark':S,'button_borderless_darkhover':SF,'button_borderless_darkpressed':vira(SF),
 'button_borderless_darkpressednohover':vira(SF),'dropdown_background':SF}.items():sv(i,n,2)
# --- barra deslizante
H,HL=g('widget/slider_handle'),g('widget/slider_handle_highlighted')
sv(H,'slider_button_default',3);sv(HL,'slider_button_hover',3);sv(vira(HL),'slider_button_indent',3)
sv(nove(D,8,18,3),'slider_button_locked',3)
meio=lambda i:i.crop((20,4,180,14))
sv(S.crop((2,2,198,18)),'slider_background',1);sv(S.crop((2,2,198,18)),'slider_background_hover',1)
sv(meio(B),'slider_progress',1);sv(meio(L),'slider_progress_hover',1)
for n,i in {'slider_step_background':SF.crop((40,0,42,1)).resize((2,6)),'slider_step_background_hover':SF.crop((40,0,42,1)).resize((2,6)),
 'slider_step_progress':L.crop((40,3,42,9)),'slider_step_progress_hover':B.crop((40,3,42,9))}.items():sv(i,n)
for n in('slider_step_background','slider_step_background_hover','slider_step_progress','slider_step_progress_hover'):
    json.dump({'nineslice_size':0,'base_size':[2,6]},open(T+n+'.json','w'),indent=2)
# --- caixas de marcar
c,cf,k,kf=[g('widget/'+n) for n in('checkbox','checkbox_highlighted','checkbox_selected','checkbox_selected_highlighted')]
def apaga(i):
    o=i.convert('L').convert('RGBA');o.putalpha(i.getchannel('A'));return o
for n,i in {'checkbox_space':c,'checkbox_spaceHover':cf,'checkbox_check':k,'checkbox_checkHover':kf,
 'checkbox_spaceDisabled':apaga(c),'checkbox_checkDisabled':apaga(k),'checkbox_space_locked':apaga(c),'checkbox_check_locked':apaga(k)}.items():sv(i,n)
# --- bolinha de escolher: lousa redonda com madeira dentro
def redondo(i,r=None):
    m=Image.new('L',(80,80));ImageDraw.Draw(m).ellipse((0,0,79,79),fill=255);m=m.resize(i.size,Image.BOX).point(lambda v:255*(v>127))
    o=Image.new('RGBA',i.size);o.paste(i,(0,0),m);return o
def bola(fundo,madeira=None,foco=False):
    o=redondo(fundo)
    if foco:
        a=redondo(Image.new('RGBA',(20,20),SF.getpixel((30,0))));d=redondo(fundo.crop((1,1,19,19)));a.paste(d,(1,1),d);o=a
    if madeira:
        m=redondo(madeira.crop((60,3,70,13)));o.paste(m,(5,5),m)
    return o
liso=S.crop((60,0,80,20))
R={'off':bola(liso),'off_hover':bola(liso,foco=True),'on':bola(liso,L),'on_hover':bola(liso,L,True)}
for q,i in R.items():sv(i,'radio_'+q)
sv(R['on'],'radiobox_filled');sv(R['off'],'radiobox_unfilled');sv(R['on'],'radio_checked_dark')
for n,i in {'checkbox_filled':R['on'],'checkbox_filled_hover':R['on_hover'],'checkbox_filled_disabled':bola(liso,D)}.items():sv(i,n)
# --- chaves liga/desliga
V=Image.new('RGBA',(20,20))
for x in range(20):
    for y in range(20):
        p=k.getpixel((x,y))
        if p!=c.getpixel((x,y)):V.putpixel((x,y),p)
V=V.crop(V.getbbox())
def chave(w,h,on,foco):
    t=nove(SF if foco else S,w,h,2);b=nove(L if foco else B,w//2-1,h,3)
    m=w//4;t.paste(Image.new('RGBA',(m,h)),(w-m if on else 0,0));t.alpha_composite(b,((w-w//2+1) if on else 0,0))
    if on:t.alpha_composite(V,((w-w//2+1-V.width)//2,(h-V.height)//2))
    return t
for q,on in(('on',1),('off',0)):
    sv(chave(30,16,on,0),'toggle_'+q);sv(chave(30,16,on,1),f'toggle_{q}_hover')
sv(chave(38,20,1,0),'common-classic_toggle_checked_state',4);sv(chave(38,20,0,0),'common-classic_toggle_unchecked_state',4)
# --- fechar
X,XF=g('widget/cross_button'),g('widget/cross_button_highlighted')
def em(i,w,h):
    o=Image.new('RGBA',(w,h));o.alpha_composite(i,((w-i.width)//2,(h-i.height)//2));return o
for s in('','_light'):
    sv(em(X,15,15),'close_button_default'+s);sv(em(XF,15,15),'close_button_hover'+s);sv(em(XF,15,15),'close_button_pressed'+s)
def xis(i,ref):
    o=Image.new('RGBA',(14,14))
    for x in range(14):
        for y in range(14):
            r,q,b,a=i.getpixel((x,y))
            if a and r>120 and q<75 and b<75:o.putpixel((x,y),(r,q,b,a))
    return o.crop(o.getbbox())
x=xis(X,0);print('xis',x.size)
for q in('default','hover','pressed'):
    f=Image.new('RGBA',(15,7)) if q=='default' else nove(L,15,7,2);sv(em(x if x.height<=7 else x.crop((0,(x.height-7)//2,x.width,(x.height-7)//2+7)),15,7) if q=='default' else Image.alpha_composite(f,em(x.crop((0,(x.height-7)//2,x.width,(x.height-7)//2+7)) if x.height>7 else x,15,7)),f'close_button_{q}_compact')
for q,i in(('default',X),('pressed',XF)):sv(em(i,18,18),'legacy_pocket_close_button_'+q,1)
# --- rolagem
P=g('widget/scroller');sv(P,'ScrollHandle',2);sv(P,'ScrollBox',2)
for n in('touchScrollBox','newTouchScrollBox'):sv(P,n,2)
F=g('widget/scroller_background');sv(F.crop(F.getbbox()).crop((0,0,1,1)),'ScrollRail',1)
json.dump({'nineslice_size':0,'base_size':[1,1]},open(T+'ScrollRail.json','w'),indent=2)
sv(S.crop((2,2,8,8)),'ScrollGutterWithBG',1)
# --- farol
for a,b in(('default','button'),('hover','button_highlighted'),('locked','button_disabled'),('pressed','button_selected')):
    sv(g('container/beacon/'+b),'beacon_button_'+a)
json.dump({'nineslice_size':3,'base_size':[22,22]},open(T+'beacon_button_locked.json','w'),indent=2)
sv(g('container/beacon/button'),'beacon_default_button_pocket',3);sv(g('container/beacon/button_selected'),'beacon_selected_button_pocket',3)
# --- abas
def acesa(u,s,cx):
    """aba apagada com o circulo aceso"""
    m=Image.new('L',u.size);ImageDraw.Draw(m).ellipse(cx,fill=255);o=u.copy();o.paste(s,(0,0),m);return o
def aba(nome,u,s,suf,cx):
    sv(u,nome+'Back'+suf,4);sv(acesa(u,s,cx),nome+'Back'+suf+'Hover',4);sv(s,nome+'Front'+suf,4);sv(s,nome+'Front'+suf+'Hover',4)
C='container/creative_inventory/tab_top_'
for suf,n in(('LeftMost','1'),('','2'),('RightMost','7')):aba('TabTop',g(C+'unselected_'+n),g(C+'selected_'+n),suf,(5,8,20,23))
for lado in('Left','Right'):
    for suf,n in(('TopMost','top'),('','middle'),('BottomMost','bottom')):
        q=f'advancements/tab_{lado.lower()}_{n}';aba('Tab'+lado,g(q),g(q+'_selected'),suf,(8,5,23,22) if lado=='Left' else (7,5,22,22))
# --- textos e bordas (JSON UI): so o que muda
def cor(p):return [round(v/255,3) for v in p[:3]]
W=[1.0,1.0,1.0];cz=[0.88,0.88,0.88]
b=g('widget/button');E=cor(min((b.getpixel((x,y)) for x in range(200) for y in range(20) if b.getpixel((x,y))[3]),key=lambda p:sum(p[:3])))
print('texto escuro',E)
esc={'$text_color':E,'$secondary_text_color':E,'$glyph_color':E}
sem={'$border_visible':False}
bt={'namespace':'common_buttons',
 'new_ui_binding_button_label':{'$gm_sombra|default':False,'shadow':'$gm_sombra'},
 'light_text_button':{'$default_text_color|default':W,'$hover_text_color|default':E,'$pressed_text_color|default':E,'$locked_text_color|default':cz},
 'light_text_button/default':{**sem,'$gm_sombra':True},
 'light_text_button/hover':{**sem,'$secondary_text_color':E},
 'light_text_button/pressed':{**sem,'$secondary_text_color':E},
 'light_text_button/locked':{**sem,'$gm_sombra':True}}
for q in('light_content_button','light_content_button_control_content'):
    bt[q]={'$default_text_color|default':W}
    bt[q+'/default']={'$glyph_color':W,**sem}
    for e in('hover','pressed'):bt[f'{q}/{e}']={**esc,**sem}
    bt[q+'/locked']={'$text_color':cz,**sem}
tg={'namespace':'common_toggles'}
for q in('light_template_toggle','light_ui_toggle_collection'):
    tg[q]={'$default_text_color|default':W,'$hover_text_color|default':E,'$default_checked_text_color|default':E,'$hover_checked_text_color|default':E,
     '$default_glyph_color|default':W,'$hover_glyph_color|default':E,'$default_checked_glyph_color|default':E,'$hover_checked_glyph_color|default':E,
     '$default_border_visible|default':False,'$hover_border_visible|default':False}
tb={'namespace':'common_tabs','base_tab':{f'${a}_text_color':E for a in('unchecked','unchecked_hover','unchecked_locked','unchecked_locked_hover','checked','checked_hover','checked_locked','checked_locked_hover')}}
for n,j in(('buttons',bt),('toggles',tg),('tabs',tb)):json.dump(j,open(f'{O}/ui/ui_template_{n}.json','w'),indent=2,ensure_ascii=False)
print(len(os.listdir(T)),'arquivos')
