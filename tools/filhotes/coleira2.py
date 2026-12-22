import coleira
from coleira import *
def lenco28(p,f):                                       # o 26 sem o no das costas
    x,y,z=p; return None if f==3 and z>-5 else lenco(p,f)
B28=BL.copy(); B28[12,7:11]=0                           # filhote: so a faixa reta nas costas
A28=ad(lenco28)
if __name__=='__main__':
    F=lambda t:ImageFont.truetype(FONTE,t); o=Image.new('RGB',(1500,800),(136,158,104)); d=ImageDraw.Draw(o)
    d.text((20,12),'28',font=F(44),fill='white'); d.text((95,28),'lencinho xadrez, sem o nó nas costas',font=F(24),fill='white')
    salvar(A28,OUT+'coleira-28-adulto.png'); salvar(B28,OUT+'coleira-28-filhote.png')
    cola=lambda m,cx,base:o.paste(m,(int(cx-m.width/2),int(base-m.height)),m)
    for k,(r,rb,cor) in enumerate((('white','cat_white_baby','vermelho'),('british_shorthair','cat_british_shorthair_baby','amarelo'),('red','cat_red_baby','ciano'))):
        x=k*500; ga=veste_c(abrir(A+r+'.png'),A28,cor); gb=veste_c(abrir('proximas/26.1/'+A+rb+'.png'),B28,cor)
        cola(render(ga,GATO,215,34,14),x+165,390); cola(render(gb,GATINHO,215,34,15),x+405,390)
        cola(render(ga,GATO,38,16,12),x+160,600); cola(render(gb,GATINHO,38,16,12),x+400,600)
        cola(render(ga,GATO,0,8,11),x+60,780); cola(render(ga,GATO,90,10,8),x+215,780); cola(render(gb,GATINHO,0,8,11),x+345,780); cola(render(gb,GATINHO,90,10,9),x+440,780)
    o.save(OUT+'coleira-28.png')
