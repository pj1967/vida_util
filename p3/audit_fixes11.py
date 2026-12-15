# -*- coding: utf-8 -*-
"""Ruido, turbina y batería con las cifras del entorno de Colab (scikit-learn 1.6.1, numpy 2.4.6). 15-12-2026. Idempotente (usa /tmp/runC_*.json)."""
import sys,json
sys.path.insert(0,"/home/claude/noticias-web/p3")
import propaga as P
R="/home/claude/noticias-web/"
def A_(): return json.load(open(R+"ayuda.json",encoding="utf-8"))
def guarda(A): json.dump(A,open(R+"ayuda.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
def salida(A,nom,st,clave=None):
    return "\n".join((b.get("x") or "") for sec in A[nom][st]["secciones"] for b in sec["bloques"] if b.get("t")=="salida" and (clave is None or clave in (b.get("x") or "")))
def run(nom,c): return dict(json.load(open(f"/tmp/runC_{nom}.json")))[c].rstrip("\n")
def cambia_bloque(A,nom,st,viejo,nuevo):
    for sec in A[nom][st]["secciones"]:
        for b in sec["bloques"]:
            if b.get("t")=="salida" and (b.get("x") or "").strip()==viejo.strip(): b["x"]=nuevo
MAPAS={}
def tarea(nom,st,cell,extra=None):
    A=A_(); viejo=salida(A,nom,st)
    nuevo=run(nom,cell)
    # el bloque de salida de la guía puede ser la concatenación de varios: sólo actuamos si coincide con el primero
    bloques=[b["x"] for sec in A[nom][st]["secciones"] for b in sec["bloques"] if b.get("t")=="salida" and (b.get("x") or "").strip().splitlines()[:1]==nuevo.strip().splitlines()[:1]]
    if not bloques: print("sin bloque comparable",nom,st); return
    bviejo=bloques[0]
    if bviejo.strip()==nuevo.strip(): print("ya aplicado",nom,st); return
    mp=P.pares(bviejo,nuevo)
    if extra: mp.update(extra)
    A[nom][st]=P.walk(A[nom][st],mp)
    cambia_bloque(A,nom,st,P.aplica_texto(bviejo,mp),nuevo)   # el bloque, tal cual sale en Colab
    guarda(A); MAPAS.setdefault(nom,{}).update(mp); print(nom,st,mp)
# ---- ruido ----
tarea("ruido-perfil-aerodinamico","7",13); tarea("ruido-perfil-aerodinamico","8",15); tarea("ruido-perfil-aerodinamico","9",17)
A=A_(); A["ruido-perfil-aerodinamico"]["10"]=P.walk(A["ruido-perfil-aerodinamico"]["10"],{"7.09":"7.07"}); guarda(A); MAPAS.setdefault("ruido-perfil-aerodinamico",{})["7.09"]="7.07"
# ---- turbina ----
tarea("emisiones-turbina-gas","6",11,{"290":"125"}); tarea("emisiones-turbina-gas","9",17)
# ---- batería (grados altos: dependen de la versión de numpy) ----
A=A_(); B=A["bateria-nasa"]["7"]
sec=B["secciones"][0]
t=sec["bloques"][1]
if t["filas"][7][2]!="2,0250":
    t["filas"][5][3]="0,0052"; t["filas"][6]=["7","0,0055","0,3726","0,0050","589"]; t["filas"][7]=["8","0,0055","2,0250","0,0050","585"]
    sec["bloques"][2]["x"]=sec["bloques"][2]["x"].replace("el 8 casi 19 Ah, más que el rango entero de capacidades","el 8 unos 2 Ah, varias veces el rango entero de capacidades")+" Los errores de los grados 7 y 8 dependen de la versión de numpy (con otra versión salían 5,9 Ah y 19 Ah): lo que no cambia es que se disparan."
    for s in B["secciones"]:
        for b in s["bloques"]:
            if b.get("t")=="esperado":
                for it in b["items"]:
                    if it[0]=="RMSE futuro del grado 8": it[1]="2,0250 Ah"
            if b.get("t")=="salida" and "Grado  R² entren." in (b.get("x") or ""): b["x"]=run("bateria-nasa",14)
    q=B["test"]["preguntas"]
    q[1].update(q="¿Qué grado tiene el menor error en entrenamiento?",ok="El 6, el 7 y el 8 empatan (0,0055 Ah)",mal=["El 1","El 3","El 4"],exp="A partir del 6 ya no baja más.")
    q[2]["exp"]="2,03 Ah en el grado 8."
    guarda(A); print("batería 7 corregida")
else: print("ya aplicado batería 7")
# ---- fichas (feeds.json) ----
F=json.load(open(R+"feeds.json",encoding="utf-8"))
for p in F["proyectos"]:
    mp=MAPAS.get(p["id"])
    if mp:
        for k,v in list(p.items()):
            if isinstance(v,str): p[k]=P.aplica_texto(v,mp)
json.dump(F,open(R+"feeds.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print("hecho")
