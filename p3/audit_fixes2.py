# -*- coding: utf-8 -*-
"""Correcciones tras la revisión externa de potencia-central-regresion-simple (13-12-2026). Idempotente."""
import json,glob,re
R="/home/claude/noticias-web/"
NUEVO9=open("/tmp/nuevo9.py",encoding="utf-8").read() if False else None
VIEJO1="Si los puntos siguen la línea, los errores son normales y los rangos de predicción (±1,96 desviaciones) son fiables."
NUEVO1="Si los puntos siguen la línea, los errores se parecen a una campana normal. Es una condición de los rangos de predicción (±1,96 desviaciones), no una garantía: también hace falta que la dispersión sea parecida en todo el rango y que el modelo sea adecuado."
VIEJO2="Decidir si se pueden fiar los intervalos de predicción."
NUEVO2="Comprobar una de las condiciones de los intervalos de predicción. Por sí solo no basta para darlos por buenos."
n=0
for f in glob.glob(R+"*.ipynb")+[R+"ayuda.json",R+"p3/diag_kit.py"]:
    s=open(f,encoding="utf-8").read(); t=s.replace(VIEJO1,NUEVO1).replace(VIEJO2,NUEVO2)
    if t!=s: open(f,"w",encoding="utf-8").write(t); n+=1; print("Q-Q corregido en",f.split("/")[-1])
# ---- central simple: cobertura real, copias entre grupos, límites temporales
CODE9=open(R+"p3/nuevo9.txt",encoding="utf-8").read()
SAL9=open(R+"p3/nuevo9_salida.txt",encoding="utf-8").read()
nbp=R+"potencia-central-regresion-simple.ipynb"
nb=json.load(open(nbp,encoding="utf-8"))
def src(c): return "".join(c["source"])
def setsrc(c,t): c["source"]=t.splitlines(keepends=True)
for c in nb["cells"]:
    s=src(c)
    if c["cell_type"]=="code" and "get_prediction" in s and "Breusch" not in s:
        setsrc(c,s.rstrip("\n")+"\n"+CODE9)
    if c["cell_type"]=="code" and "QUÉ PUEDE HACER" in s and "r2_sin" not in s:
        s=s.replace('n_dup = int(df.duplicated().sum())\n','n_dup = int(df.duplicated().sum())\nvistos = set(zip(X_train["Temperatura"], y_train))                  # parejas (temperatura, potencia) del entrenamiento\ncopia = np.array([(t, p) in vistos for t, p in zip(X_test["Temperatura"], y_test)])   # filas de prueba con copia exacta\nr2_sin = r2_score(y_test[~copia], y_pred[~copia])                  # R² de prueba sin esas filas\n')
        viejo='print("   - Si un dato real se sale mucho de la nube de puntos, revisa el sensor antes de fiarte de la predicción.")'
        nuevo=('print(f"   - En este reparto, {int(copia.sum())} filas de prueba tienen una copia exacta en el entrenamiento. Sin ellas el R² de prueba es {r2_sin:.4f} (con ellas, {r2:.4f}): no inflan la nota de forma apreciable.")\n'
               'print("   - El reparto 80/20 es aleatorio y el conjunto no trae fecha (UCI lo ofrece barajado): no demuestra cómo funcionaría con datos de meses posteriores.")\n'
               'print("   - El rango del 95 % supone errores normales y de dispersión parecida en todo el rango; en el paso 9 se comprueba con datos de prueba.")\n'+viejo)
        assert viejo in s; setsrc(c,s.replace(viejo,nuevo))
json.dump(nb,open(nbp,"w",encoding="utf-8"),ensure_ascii=False,indent=1)
A=json.load(open(R+"ayuda.json",encoding="utf-8")); P=A["potencia-central-regresion-simple"]
def bloques(st):
    for sec in P[st]["secciones"]:
        for b in sec["bloques"]: yield sec,b
for sec,b in bloques("9"):
    if b.get("t")=="code" and "get_prediction" in b["x"] and "Breusch" not in b["x"]: b["x"]=b["x"].rstrip("\n")+"\n"+CODE9
    if b.get("t")=="salida" and "Potencia estimada" in b["x"] and "Breusch" not in b["x"]: b["x"]=b["x"].rstrip("\n")+"\n"+SAL9
    if b.get("t")=="esperado" and not any("95 %" in i[0] and "prueba" in i[0] for i in b["items"]):
        b["items"]+= [["Datos de prueba dentro del rango del 95 %","95.5 %"],["Breusch-Pagan (p)","2.65e-11"]]
ya=any(b.get("k")=="atencion" and "garantiza" in b.get("titulo","") for _,b in bloques("9"))
if not ya:
    for sec,b in bloques("9"):
        if b.get("t")=="esperado":
            i=sec["bloques"].index(b)
            sec["bloques"].insert(i+1,{"t":"etq","k":"atencion","titulo":"Qué garantiza el rango del 95 % y qué no","x":"El rango se calcula con los supuestos de la regresión lineal clásica: errores con forma de campana, dispersión parecida en todo el rango y un modelo adecuado. Aquí no es perfecto: la prueba de Breusch-Pagan da p = 2,65·10⁻¹¹, es decir, hay una señal estadística clara de que la dispersión no es del todo constante (el error típico pasa de 4,8 MW en los grupos fríos a 5,7 MW en uno de los cálidos). Con 7.654 datos esta prueba detecta diferencias pequeñas, así que no invalida el modelo. Por eso se mide también la cobertura real: el 95,5 % de los datos de prueba cae dentro del rango (entre 94,0 % y 97,7 % según el grupo de temperatura). Es una comprobación con estos datos, no una garantía para otra central ni para otro periodo."}); break
for sec,b in bloques("10"):
    if b.get("t")=="code" and "QUÉ PUEDE HACER" in b["x"] and "r2_sin" not in b["x"]:
        x=b["x"].replace('n_dup = int(df.duplicated().sum())\n','n_dup = int(df.duplicated().sum())\nvistos = set(zip(X_train["Temperatura"], y_train))                  # parejas (temperatura, potencia) del entrenamiento\ncopia = np.array([(t, p) in vistos for t, p in zip(X_test["Temperatura"], y_test)])   # filas de prueba con copia exacta\nr2_sin = r2_score(y_test[~copia], y_pred[~copia])                  # R² de prueba sin esas filas\n')
        viejo='print("   - Si un dato real se sale mucho de la nube de puntos, revisa el sensor antes de fiarte de la predicción.")'
        nuevo=('print(f"   - En este reparto, {int(copia.sum())} filas de prueba tienen una copia exacta en el entrenamiento. Sin ellas el R² de prueba es {r2_sin:.4f} (con ellas, {r2:.4f}): no inflan la nota de forma apreciable.")\n'
               'print("   - El reparto 80/20 es aleatorio y el conjunto no trae fecha (UCI lo ofrece barajado): no demuestra cómo funcionaría con datos de meses posteriores.")\n'
               'print("   - El rango del 95 % supone errores normales y de dispersión parecida en todo el rango; en el paso 9 se comprueba con datos de prueba.")\n'+viejo)
        b["x"]=x.replace(viejo,nuevo)
    if b.get("t")=="salida" and "QUÉ PUEDE HACER" in b["x"] and "no inflan" not in b["x"]:
        viejo="   - Si un dato real se sale mucho de la nube de puntos, revisa el sensor antes de fiarte de la predicción."
        nuevo=("   - En este reparto, 18 filas de prueba tienen una copia exacta en el entrenamiento. Sin ellas el R² de prueba es 0.8997 (con ellas, 0.9003): no inflan la nota de forma apreciable.\n"
               "   - El reparto 80/20 es aleatorio y el conjunto no trae fecha (UCI lo ofrece barajado): no demuestra cómo funcionaría con datos de meses posteriores.\n"
               "   - El rango del 95 % supone errores normales y de dispersión parecida en todo el rango; en el paso 9 se comprueba con datos de prueba.\n"+viejo)
        b["x"]=b["x"].replace(viejo,nuevo)
json.dump(A,open(R+"ayuda.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print("ok")
