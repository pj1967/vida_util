# -*- coding: utf-8 -*-
"""fallo-maquina: cifras del Gradient Boosting como salen en Colab (scikit-learn 1.6.1; con 1.9.1 salían 0,917 / 100 % / 64 %). 14-12-2026. Idempotente."""
import json,shutil
R="/home/claude/noticias-web/";PID="fallo-maquina-clases-desequilibradas"
CAMBIOS=[
 ("0.981   0.917      80%     100.0%","0.981   0.913      80%      98.2%"),
 ("0.917","0.913"),("0,917","0,913"),
 ("100,0 %","98,2 %"),
 ("0,88 y 0,92","0,88 y 0,91"),("Compara 0,43 con 0,92.","Compara 0,43 con 0,91."),
 ("AP con intervalo del 95 %: 0.92","AP con intervalo del 95 %: 0.91"),
 ("precisión media (AP) con intervalo del 95 %: 0.92","precisión media (AP) con intervalo del 95 %: 0.91"),
 ("Precisión media (AP) con intervalo del 95 %: 0.92  (de","Precisión media (AP) con intervalo del 95 %: 0.91  (de"),
 ("El AP vale 0,92 y,","El AP vale 0,91 y,"),("0,92 (0,85 a 0,96)","0,91 (0,85 a 0,96)"),
 ("Probabilidad de fallo según el modelo: 64%","Probabilidad de fallo según el modelo: 39%"),
 ("El modelo da un 64 % de probabilidad de fallo a esta máquina, frente a una media del 3,4 %: es una máquina muy sospechosa.","El modelo da un 39 % de probabilidad de fallo a esta máquina, frente a una media del 3,4 %: unas once veces más, así que es sospechosa. Ojo: esta cifra cambia con la versión de scikit-learn (con la 1.9 salía 64 %), porque el Gradient Boosting reacciona mucho en un caso límite; no la tomes como una medida exacta."),
 ("64 %","39 %"),
]
def aplica(t):
    for a,b in CAMBIOS: t=t.replace(a,b)
    return t
A=json.load(open(R+"ayuda.json",encoding="utf-8"))
ESPECIFICOS=True   # valores sueltos de 0,92 que son el AP del Gradient Boosting (no tocar el 0,922 de la tabla de clases)
a9=A[PID]["9"]; a10=A[PID]["10"]
a9["secciones"][0]["bloques"][1]["filas"][0][1]="0,91"
a9["test"]["preguntas"][0]["ok"]="0,91"
a10["secciones"][5]["bloques"][0]["items"][1][1]="0,91"
def walk(x):
    if isinstance(x,str): return aplica(x)
    if isinstance(x,list): return [walk(i) for i in x]
    if isinstance(x,dict): return {k:walk(v) for k,v in x.items()}
    return x
nuevo=walk(A[PID])
A[PID]=nuevo; json.dump(A,open(R+"ayuda.json","w",encoding="utf-8"),ensure_ascii=False,indent=1); print("ayuda.json corregido")
for g in ("g8-1","g9-1","g10-1"):
    shutil.copy(f"/tmp/nueva-{PID}--{g}.png",R+f"img--{PID}--{g}.png")
print("imágenes sustituidas")
