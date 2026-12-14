# -*- coding: utf-8 -*-
"""Planchas y semiconductores con las cifras del entorno de Colab (scikit-learn 1.6.1, numpy 2.4.6, pandas 2.2.3). 14-12-2026. Idempotente."""
import json,glob,shutil,os
R="/home/claude/noticias-web/"
A=json.load(open(R+"ayuda.json",encoding="utf-8"))
RUN=lambda n,c: dict(json.load(open(f"/tmp/runC_{n}.json")))[c].rstrip("\n")
# ---------------- PLANCHAS ----------------
P=A["fallos-planchas-acero"]
b8=P["8"]["secciones"][0]["bloques"]
b8[1]["filas"][1]=["Con pesos balanceados","80,5 %","0,82"]
rec=[("bumps","69 %","68 %"),("dirtiness","82 %","82 %"),("k_scratch","91 %","91 %"),("otros_fallos","84 %","87 %"),("pastry","50 %","50 %"),("stains","86 %","86 %"),("z_scratch","87 %","87 %")]
b8[2]["filas"]=[list(r) for r in rec]
b8[3]["x"]="Con la versión de scikit-learn que usa Colab (1.6.1), los pesos casi no cambian el resultado: la exactitud sube de 79,7 % a 80,5 % y el F1 macro de 0,81 a 0,82. Pastry se queda en el 50 % y otros_fallos sube del 84 % al 87 %. Cuidado: esta comparación depende de la versión de la librería. Con scikit-learn 1.9 los pesos del bosque se aplican de otra forma y el efecto es mucho mayor (pastry pasa del 50 % al 81 % y otros_fallos baja del 84 % al 67 %)."
b8[4]["x"]="Si el defecto raro es el caro, conviene probar los pesos, pero con tu versión de Colab apenas cambian el resultado. Si importa más no confundir la mezcla «otros_fallos», quizá no. Es una decisión del taller, no del algoritmo."
for s in P["8"]["secciones"]:
    for b in s["bloques"]:
        if b.get("t")=="salida" and "Random Forest            Exactitud" in (b.get("x") or ""): b["x"]=RUN("fallos-planchas-acero",15)
        if b.get("t")=="tabla" and any(r[0]=="Si sale mal" for r in b.get("filas",[])):
            for r in b["filas"]:
                if r[0]=="Si sale mal" and "otros_fallos" in r[1]: r[1]="Si baja mucho una clase grande, el reparto ha cambiado de sitio los errores. Con tu versión de Colab no ocurre: los recalls casi no se mueven."
        if b.get("t")=="leer" and b.get("ver")=="pastry: 50 % → 81 %":
            b["ver"]="pastry: 50 % → 50 %"; b["dice"]="Con tu versión de Colab, los pesos no ayudan a pastry."; b["ojo"]="Con scikit-learn 1.9 sí lo hacen (50 % a 81 %): el resultado depende de la versión de la librería."
        if b.get("t")=="esperado" and any(i[0]=="F1 macro con pesos" for i in b["items"]):
            b["items"]=[["F1 macro con pesos","0,82"],["Recall de pastry con pesos","50 %"],["Recall de otros_fallos con pesos","87 %"]]
T=P["8"]["test"]["preguntas"]
T[0].update(ok="No, de 79,7 % a 80,5 %",exp="Casi igual.")
T[1].update(ok="0,82",mal=["0,81","0,5","1"],exp="Sube poco.")
T[2].update(q="¿Qué clase mejora más con los pesos?",ok="otros_fallos (84 % a 87 %)",mal=["pastry","stains","k_scratch"],exp="Es la única que sube algo.")
T[3].update(q="¿Qué clase baja con los pesos?",ok="bumps (69 % a 68 %)",mal=["pastry","otros_fallos","stains"],exp="Apenas un punto.")
T[8].update(ok="91 %",mal=["50 %","87 %","100 %"],exp="Ya era alto y no cambia.")
# paso 9 y 10
def num(x):
    if isinstance(x,str): return x.replace("71,4 %","71,5 %").replace("71.4%","71.5%").replace("71,4","71,5")
    if isinstance(x,list): return [num(i) for i in x]
    if isinstance(x,dict): return {k:num(v) for k,v in x.items()}
    return x
P["9"]=num(P["9"]); P["10"]=num(P["10"]); 
p10=P["10"]
for s in p10["secciones"]:
    for b in s["bloques"]:
        if b.get("t")=="tabla" and any(r[0]=="otros_fallos" and r[1]=="52 %" for r in b.get("filas",[])):
            for r in b["filas"]:
                if r[0]=="otros_fallos": r[1]="65 %"
                if r[0]=="z_scratch": r[1]="12 %"
                if r[0]=="pastry": r[1]="9 %"
        if b.get("t")=="etq" and "52 %" in (b.get("x") or ""): b["x"]=b["x"].replace("52 %","65 %")
        if b.get("t")=="salida" and "Plancha nueva" in (b.get("x") or ""): b["x"]=RUN("fallos-planchas-acero",19)
        if b.get("t")=="esperado": 
            for it in b["items"]:
                if it[1]=="otros_fallos (52 %)": it[1]="otros_fallos (65 %)"
t10=p10["test"]["preguntas"]
t10[0]["ok"]="otros_fallos, con un 65 %"; t10[1]["exp"]="Un 65 %."
t10[9].update(ok="Poco: el F1 macro, de 0,81 a 0,82",mal=["La exactitud mucho","Mejoró muchísimo todo","El tiempo"],exp="Con tu versión de Colab, poco.")
# ---------------- SEMICONDUCTORES ----------------
S=A["fallos-semiconductores"]
s8=S["8"]["secciones"]
s8[0]["bloques"][1]["filas"][2]=["Random Forest","0,511","0,062"]; s8[0]["bloques"][1]["filas"][3]=["Gradient Boosting","0,614","0,076"]
s8[0]["bloques"][2]["x"]=s8[0]["bloques"][2]["x"].replace("y el Random Forest, el más flexible, queda en 0,490: por debajo de adivinar.","y el Gradient Boosting queda muy cerca (0,614). El Random Forest, el más flexible, queda en 0,511: no mejora a adivinar.")
s8[0]["bloques"][3]["titulo"]="Un AUC de 0,51 es azar"
s8[0]["bloques"][3]["x"]="Con 26 fallos en la prueba, la diferencia entre 0,51 y 0,50 no significa nada. Lo que enseña es que el Random Forest no ha encontrado nada útil."
for b in s8[3]["bloques"]:
    if b.get("t")=="salida" and "Modelo (prueba = futuro)" in (b.get("x") or ""): b["x"]=RUN("fallos-semiconductores",15)
    if b.get("t")=="leer" and (b.get("dice") or "").startswith("AUC 0,490"): b["dice"]="AUC 0,511 y AP 0,062: indistinguible del azar."
for b in s8[4]["bloques"]:
    if b.get("t")=="esperado":
        for it in b["items"]:
            if it[1]=="AUC 0,490": it[1]="AUC 0,511"
            if it[1]=="AUC 0,597": it[1]="AUC 0,614"
Ts=S["8"]["test"]["preguntas"]
Ts[1]["ok"]="0,511"; Ts[2]["ok"]="0,614"; Ts[2]["mal"]=["0,511","0,620","1"]; Ts[4]["q"]="¿Qué significa un AUC de 0,51?"
for sec in P["7"]["secciones"]:
    for b in sec["bloques"]:
        if b.get("t")=="tabla" and b.get("cab") and "precisión prueba" in b["cab"] and b["filas"][3][4]=="0,713": b["filas"][3][4]="0,712"
json.dump(A,open(R+"ayuda.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
# ---------------- Textos comunes (cuadernos, informe, feeds) ----------------
CAMBIOS=[
 ("El F1 macro sube de 0,805 a 0,837 a costa de otros_fallos, cuyo recall baja de 0,84 a 0,67","Con la versión de Colab el F1 macro sube poco, de 0,808 a 0,822, y pastry no mejora (50 %); con scikit-learn 1.9 sube más (de 0,805 a 0,837) a costa de otros_fallos"),
 ("0,797 (GradientBoosting) y 0,814 (HistGradientBoosting) frente a 0,805 del bosque","0,798 (GradientBoosting) y 0,817 (HistGradientBoosting) frente a 0,808 del bosque"),
 ("Validando por bobina, la exactitud baja del 77,5 % al 71,4 %","Validando por bobina, la exactitud baja del 77,5 % al 71,5 %"),
]
for f in glob.glob(R+"*.ipynb")+[R+"p3/informe10_txt.py"]:
    s=open(f,encoding="utf-8").read();t=s
    for a,b in CAMBIOS: t=t.replace(a,b)
    if t!=s: open(f,"w",encoding="utf-8").write(t); print("corregido",os.path.basename(f))
F=json.load(open(R+"feeds.json",encoding="utf-8"))
for p in F["proyectos"]:
    if p["id"]=="fallos-planchas-acero":
        p["resultados"]=p["resultados"].replace("y con pesos de clase el F1 macro sube a 0,84, con pastry de 50 % a 81 % de recall a costa de otros_fallos (84 % a 67 %)","y con pesos de clase el F1 macro sube poco, a 0,82, sin mejorar pastry (50 % de recall); con scikit-learn 1.9 el efecto era mayor, así que depende de la versión de la librería").replace("71,4 %","71,5 %")
        for k,v in list(p.items()):
            if isinstance(v,str) and "71,4" in v: p[k]=v.replace("71,4","71,5")
    if p["id"]=="fallos-semiconductores":
        p["resultados"]=p["resultados"].replace("Random Forest 0,490 y Gradient Boosting 0,597","Random Forest 0,511 y Gradient Boosting 0,614")
json.dump(F,open(R+"feeds.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
for n in ("g8-1","g9-1","g9-2","g10-1"):
    src=f"/tmp/n2-img--fallos-planchas-acero--{n}.png"
    if os.path.exists(src): shutil.copy(src,R+f"img--fallos-planchas-acero--{n}.png")
src="/tmp/n2-img--fallos-semiconductores--g8-1.png"
if os.path.exists(src): shutil.copy(src,R+"img--fallos-semiconductores--g8-1.png")
print("hecho")
