# -*- coding: utf-8 -*-
"""Propaga a la guía los cambios numéricos entre la salida antigua de un paso y la nueva (entorno de Colab). Uso: propaga(nombre, paso, salida_nueva)."""
import json,re,difflib
R="/home/claude/noticias-web/"
NUM=re.compile(r"-?\d+[.,]\d+|-?\d+")
def pares(old,new):
    mp={}
    a=old.splitlines();b=new.splitlines()
    sm=difflib.SequenceMatcher(None,a,b)
    for tag,i1,i2,j1,j2 in sm.get_opcodes():
        if tag!="replace" or (i2-i1)!=(j2-j1): continue
        for la,lb in zip(a[i1:i2],b[j1:j2]):
            ta,tb=NUM.findall(la),NUM.findall(lb)
            if len(ta)!=len(tb): continue
            for x,y in zip(ta,tb):
                if x!=y and len(re.sub(r'\D','',x))>=3: mp[x]=y
    return mp
def variantes(x,y):
    """(texto antiguo, texto nuevo) en formato punto y coma, con y sin %, sólo decimales."""
    out=[]
    if "." not in x: return out
    xc,yc=x.replace(".",","),y.replace(".",",")
    out+= [(x,y),(xc,yc)]
    return out
def aplica_texto(t,mp):
    for x,y in mp.items():
        for a,b in variantes(x,y):
            t=re.sub(r"(?<![\d.,])"+re.escape(a)+r"(?![\d])",b,t)
    return t
def walk(x,mp):
    if isinstance(x,str): return aplica_texto(x,mp)
    if isinstance(x,list): return [walk(i,mp) for i in x]
    if isinstance(x,dict): return {k:walk(v,mp) for k,v in x.items()}
    return x
def propaga(nom,paso,old,new,extra=None,escribir=True):
    mp=pares(old,new)
    if extra: mp.update(extra)
    A=json.load(open(R+"ayuda.json",encoding="utf-8"))
    if not escribir: return mp,A
    antes=json.dumps(A[nom][paso],ensure_ascii=False)
    A[nom][paso]=walk(A[nom][paso],mp)
    json.dump(A,open(R+"ayuda.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
    return mp, antes!=json.dumps(A[nom][paso],ensure_ascii=False)
