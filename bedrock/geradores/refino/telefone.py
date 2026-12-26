"""Ajustes dos prints do telefone (26/12). Roda por ultimo; pode repetir. uso: telefone.py PACOTE ORIGINAIS"""
import sys,json,re,glob
P,B=sys.argv[1].rstrip('/')+'/',sys.argv[2].rstrip('/')+'/'
le=lambda f:json.loads(re.sub(r'^\s*//.*$','',open(f,encoding='utf-8-sig').read(),flags=re.M))
def sv(n,d):json.dump(d,open(P+n,'w',encoding='utf-8'),ensure_ascii=False,indent=1);print(n)
# 1. sem isto o jogo guarda a proporcao da imagem: o degrade (1x64) virava um risco no meio do painel
SOLTAS=('gm/celular/degrade','gm/celular/fio','gm/celular/po_vazio','gm/aldeao/experience_bar_background','gm/aldeao/experience_bar_result','gm/aldeao/experience_bar_current')
def anda(e):
    n=0
    if isinstance(e,dict):
        if str(e.get('texture',''))[12:] in SOLTAS and e.get('keep_ratio') is not False:e['keep_ratio']=False;n=1
        return n+sum(anda(v) for v in e.values())
    return sum(map(anda,e)) if isinstance(e,list) else 0
for f in sorted(glob.glob(P+'ui/*.json')):
    d=le(f)
    if anda(d):sv(f[len(P):],d)
# 2. nestas telas o escurecido do mundo passava por cima do nosso fundo: a tela sobe de camada
for n,t in(('brewing_stand_screen','brewing_stand_screen'),('anvil_screen','anvil_screen'),('enchanting_screen','enchanting_screen'),('grindstone_screen','grindstone_screen'),('beacon_screen','beacon_screen'),('horse_screen','horse_screen')):
    d=le(P+f'ui/{n}.json');d.setdefault(t,{})['$safezone_screen_matrix_layer']=8;sv(f'ui/{n}.json',d)
# 3. barra de rolagem fina no tear e no cortador
for n in('loom_screen_pocket','stonecutter_screen_pocket'):
    d=le(P+f'ui/{n}.json');d['pattern_scroll_panel']['$scroll_box_size']=[4,'100%']
    if n[0]=='l':
        s=json.dumps(d);k=s.replace('"text": "container.loom", "color": [1, 1, 1]','"text": "container.loom", "color": [0.3, 0.3, 0.3]');assert k!=s or '0.3, 0.3, 0.3' in s;d=json.loads(k)
    sv(f'ui/{n}.json',d)
# 4. lamina do cortador e hastes do suporte de pocoes: o jogo aplica nelas a sombra de canto inteira (0,2); expoente perto de 0 desliga
d=le(P+'blocks.json');o=le(B+'blocks.json')
for k in('brewing_stand','stonecutter_block'):d[k]={**o[k],'ambient_occlusion_exponent':0.01}
sv('blocks.json',d)
