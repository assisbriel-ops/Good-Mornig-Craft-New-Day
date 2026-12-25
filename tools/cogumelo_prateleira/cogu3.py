# Final: 1 com o fundo 6, mais a particula. Rodar na raiz do repo; "salvar" grava em proximas/26.3 e guarda os antigos em alternativos.
import shutil
from cogu2 import *
def particula():
    t=np.full((16,16,4),255.);campo=[(TALO,.92),(ABOB,.95),(ABOB,.78),(ABOB,.42),(ABOB,.64),(ABOB,.46),(ABOB,.38),(ABOB,.46)]
    for y in range(16):
        for x in range(16):
            r,v=campo[min(x,y,15-x,15-y)];t[y,x,:3]=tom(r,v+ruido(x,y,3,3)*.13)
    return t
if __name__=='__main__':
    from PIL import ImageDraw,ImageFont
    pecas={f'shelf_mushroom_stage{s}':baixo('6',s)[1] for s in(0,1)};pecas['shelf_mushroom_particle']=particula()
    lg,tp=ler(P+'poplar_log.png'),ler(P+'poplar_log_top.png');velho={s:ler(('alternativos/' if 'salvar' not in sys.argv and os.path.exists('alternativos/'+P+f'shelf_mushroom_stage{s}.png') else '')+P+f'shelf_mushroom_stage{s}.png') for s in(0,1)}
    for n,t in pecas.items():
        im=Image.fromarray(np.uint8(np.rint(t)));im.save(AQ+f'final-{n}.png')
        if 'salvar' in sys.argv:
            a='alternativos/'+P+n+'.png';os.makedirs(os.path.dirname(a),exist_ok=True)
            if os.path.exists(P+n+'.png') and not os.path.exists(a): shutil.copy(P+n+'.png',a)
            im.save(P+n+'.png')
    F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',28);W,H=430,480
    o=Image.new('RGB',(W*3+40,H+80),(244,238,226));d=ImageDraw.Draw(o)
    def cena(tx,**k):
        c=cubo(lg,tp)+cubo(lg,tp,(0,16,16))
        for s in(0,1): c+=[(f,p+np.array((0,0 if s else 14,0),float),uv,t) for f,p,uv,t in elementos(AQ+f'shelf_mushroom_stage{s}.json',tx[s])]
        return render(c,tam=(W,H),**k)
    novo={s:pecas[f'shelf_mushroom_stage{s}'] for s in(0,1)}
    for i,(n,im) in enumerate((('antes',cena(velho,yaw=-38,pitch=28,esc=13,centro=(6.5,16,14))),('agora',cena(novo,yaw=-38,pitch=28,esc=13,centro=(6.5,16,14))),('agora, por baixo',cena(novo,yaw=-30,pitch=-28,esc=14,centro=(6.5,14,12))))):
        d.text((10+i*(W+10)+W/2,35),n,(60,36,20),F,'mm');o.paste(im,(10+i*(W+10),70))
    q=Image.fromarray(np.uint8(particula())).convert('RGB').resize((96,96),0);o.paste(q,(W*3+20-106+10,H+70-106))
    o.save(AQ+'cogumelo-final.png')
