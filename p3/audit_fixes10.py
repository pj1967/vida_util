# -*- coding: utf-8 -*-
"""Circuito hidráulico y enfriador con las cifras del entorno de Colab (scikit-learn 1.6.1). 14-12-2026. Idempotente (se apoya en las salidas de /tmp/runC_*.json)."""
import sys,json,os
sys.path.insert(0,"/home/claude/noticias-web/p3")
import propaga as P
R="/home/claude/noticias-web/"
def guia(nom,st):
    A=json.load(open(R+"ayuda.json",encoding="utf-8"))[nom][st]
    return "\n".join((b.get("x") or "") for sec in A["secciones"] for b in sec["bloques"] if b.get("t")=="salida")
def cambia_salida(nom,st,nuevo,clave):
    A=json.load(open(R+"ayuda.json",encoding="utf-8"))
    for sec in A[nom][st]["secciones"]:
        for b in sec["bloques"]:
            if b.get("t")=="salida" and clave in (b.get("x") or ""): b["x"]=nuevo
    json.dump(A,open(R+"ayuda.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
TODO=[("estado-circuito-hidraulico","8",15,"valvula "),("estado-circuito-hidraulico","9",17,"ciclos estables"),("enfriador-hidraulico-binario","8",15,"Random Forest")]
MP={}
for nom,st,c,clave in TODO:
    nuevo=dict(json.load(open(f"/tmp/runC_{nom}.json")))[c].rstrip("\n")
    viejo=guia(nom,st)
    if viejo.strip()==nuevo.strip(): print("ya aplicado",nom,st); continue
    mp,_=P.propaga(nom,st,viejo,nuevo)
    MP.setdefault(nom,{}).update(mp)
    # las cifras enteras (p. ej. 8 → 10 falsas alarmas) sólo se arreglan sustituyendo el bloque de salida
    A=json.load(open(R+"ayuda.json",encoding="utf-8"))
    for sec in A[nom][st]["secciones"]:
        for b in sec["bloques"]:
            if b.get("t")=="salida" and (b.get("x") or "").count("\n")>=2 and any(k in b["x"] for k in ("valvula","ciclos estables","Random Forest  ")):
                pass
    print(nom,st,mp)
    # bloque salida completo = salida de Colab
    A=json.load(open(R+"ayuda.json",encoding="utf-8"))
    for sec in A[nom][st]["secciones"]:
        for b in sec["bloques"]:
            if b.get("t")=="salida" and b.get("x","").strip().splitlines()[0:1]==viejo.strip().splitlines()[0:1]: b["x"]=nuevo
    json.dump(A,open(R+"ayuda.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
# ficha del proyecto (feeds.json)
F=json.load(open(R+"feeds.json",encoding="utf-8"))
for p in F["proyectos"]:
    mp=MP.get(p["id"])
    if mp:
        for k,v in list(p.items()):
            if isinstance(v,str): p[k]=P.aplica_texto(v,mp)
json.dump(F,open(R+"feeds.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
import shutil
for pid,imgs in (("estado-circuito-hidraulico",("g8-1","g9-1","g9-2")),("enfriador-hidraulico-binario",("g8-1",))):
    for n in imgs:
        src=f"/tmp/n2-img--{pid}--{n}.png"
        if os.path.exists(src): shutil.copy(src,R+f"img--{pid}--{n}.png"); print("imagen",pid,n)
print("hecho")
