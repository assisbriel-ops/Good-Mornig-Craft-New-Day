def caixa(u,v,w,h,d): return dict(frente=(u+d,v+d,w,h), dir=(u,v+d,d,h), esq=(u+d+w,v+d,d,h), costas=(u+2*d+w,v+d,w,h), topo=(u+d,v,w,d))
FC=dict(cab=caixa(0,0,8,5,10), corpo=caixa(0,15,8,6,6), bracoD=caixa(36,16,3,10,4), bracoE=caixa(50,16,3,10,4), pernaD=caixa(0,27,4,5,4), pernaE=caixa(16,27,4,5,4))
def vista(lista,arq,E=12):
    cols=[]
    for nome,out in lista:
        def F(n,f): u,v,w,h=FC[n][f]; return g._img(out[v:v+h,u:u+w])
        fr=Image.new('RGBA',(14,16)); fr.paste(F('cab','frente'),(3,0)); fr.paste(F('corpo','frente'),(3,5))
        fr.paste(F('bracoD','frente'),(0,5)); fr.paste(F('bracoE','frente'),(11,5)); fr.paste(F('pernaD','frente'),(3,11)); fr.paste(F('pernaE','frente'),(7,11))
        la=Image.new('RGBA',(10,16)); la.paste(F('cab','dir'),(0,0)); la.paste(F('corpo','dir'),(2,5)); la.paste(F('pernaD','dir'),(3,11)); la.paste(F('bracoD','dir'),(3,5))
        cols.append((nome,fr.resize((14*E,16*E),Image.NEAREST),la.resize((10*E,16*E),Image.NEAREST)))
    W=Image.new('RGB',(len(cols)*(24*E+80)+20,16*E+70),(150,190,230)); d=ImageDraw.Draw(W)
    for i,(n,fr,la) in enumerate(cols):
        x=20+i*(24*E+80); W.paste(fr,(x,50),fr); W.paste(la,(x+14*E+30,50),la); d.text((x,10),n,fill='black',font=g._f(26))
    W.save(arq)
