# -*- coding: utf-8 -*-
"""Paso 10 de cada proyecto: informe final (qué puede hacer, qué no, límites, ejercicios). Cifras calculadas con los datos del proyecto."""
import json, sys, io, contextlib, os
sys.path.insert(0, "/home/claude/noticias-web/p3")
RAIZ = "/home/claude/noticias-web"
REG = ["mlp-potencia-central", "consumo-coche-peso", "hormigon-cemento", "potencia-central-regresion-multiple", "bateria-nasa", "demanda-electrica",
       "ruido-perfil-aerodinamico", "motor-nasa", "emisiones-turbina-gas"]
CLA = ["iris-clasificacion", "calidad-vino", "enfriador-hidraulico-binario", "estado-circuito-hidraulico", "fallo-maquina-clases-desequilibradas",
       "fallos-planchas-acero", "actividad-movil", "linea-base-anomalias", "fallos-semiconductores"]

CUERPO_REG = '''
# --- Informe final: qué hace el modelo, qué no hace, sus límites y cómo mejorarlo ---
y_r, p_r = np.asarray(Y_PRU, dtype=float), np.asarray(P_PRU, dtype=float)
err = y_r - p_r
mae_ = float(np.abs(err).mean()); rmse_ = float(np.sqrt((err ** 2).mean()))
r2_ = 1 - (err ** 2).sum() / ((y_r - y_r.mean()) ** 2).sum()
mae_base = float(np.abs(y_r - np.mean(Y_ENT)).mean())          # línea base: predecir siempre la media del entrenamiento
mejora = 100 * (1 - mae_ / mae_base)
TOL = float(f"{mae_:.1g}")                                     # tolerancia = error medio redondeado
dentro = float((np.abs(err) <= TOL).mean() * 100)
peor = float(np.abs(err).max())
rmse_ent = float(np.sqrt(((np.asarray(Y_ENT, dtype=float) - np.asarray(P_ENT, dtype=float)) ** 2).mean()))
ratio = rmse_ / rmse_ent
tabla_in = pd.DataFrame(ENTRADAS)
n_dup = int(pd.concat([tabla_in.reset_index(drop=True), pd.Series(np.asarray(TODA_Y)).rename("_y")], axis=1).duplicated().sum())

print("1. QUÉ PUEDE HACER")
if r2_ >= 0:
    print(f"   - Explicar el {r2_*100:.0f} % de la variación de {OBJETIVO.lower()} en datos de prueba (R² = {r2_:.2f}).")
else:
    print(f"   - Su R² de prueba es {r2_:.2f}: negativo porque los datos de prueba ocupan un tramo estrecho; aquí manda el error medio, no el R².")
print(f"   - Equivocarse de media {mae_:.3g} {UNIDAD}; predecir siempre la media daría {mae_base:.3g} {UNIDAD}: mejora la línea base un {mejora:.0f} %.")
print(f"   - Acertar a menos de {TOL:g} {UNIDAD} en el {dentro:.0f} % de los casos de prueba.")
print()
print("2. QUÉ NO PUEDE HACER")
{NO_PUEDE}
print()
print("3. LÍMITES Y CUÁNDO NO FIARSE")
if tabla_in.shape[1] <= 5:
    for c in tabla_in.columns:
        print(f"   - Datos de «{c}» vistos entre {tabla_in[c].min():.4g} y {tabla_in[c].max():.4g}: fuera de ese rango el modelo extrapola sin garantías.")
else:
    print(f"   - El modelo usa {tabla_in.shape[1]} variables de entrada y solo se ha comprobado dentro de los rangos de cada una vistos en el entrenamiento: con valores fuera de ellos extrapola sin garantías.")
print(f"   - El peor error visto en la prueba fue de {peor:.3g} {UNIDAD} ({peor/mae_:.1f} veces el error medio).")
print(f"   - El error de prueba (RMSE {rmse_:.3g}) es {ratio:.2f} veces el de entrenamiento (RMSE {rmse_ent:.3g}): " + ("se parecen, no hay señal de sobreajuste." if ratio < 1.3 else "el modelo se ajusta mejor al pasado que a datos nuevos."))
print(f"   - Filas repetidas con las variables que usa el modelo: {n_dup}. Con copias, un mismo caso puede estar en entrenamiento y en prueba.")
{LIMITES}
print()
print("4. EJERCICIOS PARA MEJORARLO (mide siempre con los datos de prueba)")
{EJERCICIOS}
'''

CUERPO_CLA = '''
# --- Informe final: qué hace el modelo, qué no hace, sus límites y cómo mejorarlo ---
from collections import Counter
from sklearn.metrics import recall_score
y_c, p_c = np.asarray(Y_PRU), np.asarray(P_PRU)
nombre = (lambda c: str(NOMBRES.get(c, c))) if "NOMBRES" in globals() else (lambda c: str(c))
acc = float((y_c == p_c).mean() * 100)
acc_ent = float((np.asarray(Y_ENT) == np.asarray(P_ENT)).mean() * 100)
cl_, cn_ = np.unique(np.asarray(Y_ENT), return_counts=True)
mayor = cl_[cn_.argmax()]
base = float((y_c == mayor).mean() * 100)                     # línea base: decir siempre la clase más frecuente
rec_c = recall_score(y_c, p_c, labels=list(CLASES), average=None, zero_division=0)
peor_cl = list(CLASES)[int(np.argmin(rec_c))]
fallos = Counter((a, b) for a, b in zip(y_c, p_c) if a != b)
n_dup = int(pd.DataFrame(ENTRADAS).duplicated().sum())

print("1. QUÉ PUEDE HACER")
if acc >= base:
    print(f"   - Acertar el {acc:.1f} % de los casos de prueba; decir siempre «{nombre(mayor)}» acertaría el {base:.1f} %.")
else:
    print(f"   - Su exactitud global ({acc:.1f} %) queda por debajo de decir siempre «{nombre(mayor)}» ({base:.1f} %): con clases muy desiguales la exactitud no es la medida que importa; mira el recall y la precisión de la clase rara.")
print(f"   - Reconocer mejor «{nombre(list(CLASES)[int(np.argmax(rec_c))])}» (recall {rec_c.max()*100:.0f} %).")
if "POSITIVA" in globals():
    pos = POSITIVA; tp = int(((y_c == pos) & (p_c == pos)).sum()); fn = int(((y_c == pos) & (p_c != pos)).sum()); fp = int(((y_c != pos) & (p_c == pos)).sum())
    print(f"   - Con «{nombre(pos)}» como caso a encontrar: detecta {tp} de {tp + fn} ({100*tp/max(tp+fn,1):.0f} %); falsas alarmas: {fp} (precisión {100*tp/max(tp+fp,1):.0f} %).")
print()
print("2. QUÉ NO PUEDE HACER")
{NO_PUEDE}
print()
print("3. LÍMITES Y CUÁNDO NO FIARSE")
print(f"   - Lo que peor reconoce es «{nombre(peor_cl)}»: solo acierta el {rec_c.min()*100:.0f} % de esos casos.")
if fallos:
    (a_, b_), n_ = fallos.most_common(1)[0]
    print(f"   - Su error más repetido: confundir «{nombre(a_)}» con «{nombre(b_)}» ({n_} de {len(y_c) - int((y_c == p_c).sum())} errores).")
dif = acc_ent - acc
print(f"   - Acierto en entrenamiento {acc_ent:.1f} % frente a {acc:.1f} % en prueba: " + ("se parecen." if abs(dif) < 5 else ("el modelo se ajusta mejor a lo que ya vio." if dif > 0 else "en prueba acierta más que en entrenamiento; suele deberse a que la prueba tiene otra proporción de clases.")))
print(f"   - La prueba tiene {len(y_c)} casos: cada uno pesa un {100/len(y_c):.2f} % del resultado.")
print(f"   - Filas repetidas entre las variables de entrada: {n_dup}.")
{LIMITES}
print()
print("4. EJERCICIOS PARA MEJORARLO (mide siempre con los datos de prueba)")
{EJERCICIOS}
'''

def prints(lst, sangria="   - "):
    return "\n".join('print(' + json.dumps(sangria + t, ensure_ascii=False) + ')' for t in lst)

def ejer_prints(rows):
    return "\n".join('print(' + json.dumps(f"   {chr(97+i)}) [{r[0]}] {r[1]} → {r[3]}", ensure_ascii=False) + ')' for i, r in enumerate(rows))

def codigo(pid, T):
    from diag_insert import PROY as PR
    from diag_clas_insert import PROY as PC
    reg = pid in REG
    adapt = (PR[pid]["adapt"] if reg else PC[pid]["adapt"]).strip("\n")
    cuerpo = (CUERPO_REG if reg else CUERPO_CLA).replace("{NO_PUEDE}", prints(T["no"])).replace("{LIMITES}", prints(T["lim"])).replace("{EJERCICIOS}", ejer_prints(T["ej"]))
    cab = "# Reunimos lo que ya calculaste en los pasos anteriores\n" + adapt + "\n"
    return cab + cuerpo

def ejecuta(pid, T):
    if pid in REG:
        import nsreg; ns = nsreg.ns_of(pid)
    else:
        import nsclas; ns = nsclas.ns_of(pid)
    code = codigo(pid, T)
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf): exec(code, ns)
    res = {k: (float(ns[k]) if isinstance(ns.get(k), (int, float)) or hasattr(ns.get(k), "dtype") else None) for k in ("mae_", "mae_base", "mejora", "dentro", "TOL", "peor", "ratio", "acc", "base", "n_dup") if k in ns}
    json.dump({"code": code, "salida": buf.getvalue().rstrip(), "num": res}, open(f"/tmp/inf10/{pid}.json", "w", encoding="utf-8"), ensure_ascii=False)
    return buf.getvalue()
