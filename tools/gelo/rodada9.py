"""Picole 31: o 16 com a mesma largura, um pixel a menos no cabo e um a mais no corpo, grao leve. Mostra junto os cristais 28 a 30."""
import sys; sys.path[:0]=['tools/gelo']; sys.dont_write_bytecode=True
from rodada8 import *
P31=PICO[:6]+[PICO[5]]+PICO[6:16]+[PICO[17]]
def pic31():
    t=np.zeros((18,18,4)); R=np.random.default_rng(8)
    for j,l in enumerate(P31):
        for i,k in enumerate(l):
            if k!='.': p,L=CO[k]; t[j,i]=[*c_(p,L+R.normal(0,.006)-(.018*(j/11-.5) if k in 'ij' else 0)),255]
    return img(t)
if __name__=='__main__':
    ft=lambda s:ImageFont.truetype(FONTE,s); base=Image.open('/mnt/project-files/gelo/cristal-rodada8.png'); o=Image.new('RGB',(1720,1010),(74,96,112)); o.paste(base,(0,410)); d=ImageDraw.Draw(o); T=lambda x,y,s,f=26:d.text((x,y),s,font=ft(f),fill='white')
    cel=lambda im,x,y,e:(lambda q:o.paste(q,(x,y),q))(im.resize((im.width*e,im.height*e),0)); fundo=lambda x,y,s,c:d.rectangle((x,y,x+s,y+s),fill=c)
    def icone(i,x): fundo(x,80,300,(198,198,198)); cel(i,x+6,86,16); fundo(x+312,80,96,(198,198,198)); cel(i,x+324,92,4); fundo(x+312,186,96,(43,43,43)); cel(i,x+324,198,4)
    i=pic31(); i.save(E_+'freezing-31.png'); T(330,26,'16, o anterior'); icone(ic(PICO),330); T(790,8,'31',48); T(865,26,'um pixel mais alto, cabo um pixel menor'); icone(i,790)
    o.save('/mnt/project-files/gelo/picole-e-cristal-rodada9.png')
