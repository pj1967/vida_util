# -*- coding: utf-8 -*-
"""Inserta (de forma idempotente) la sección «Diagnóstico completo» en los 9 cuadernos de regresión."""
import json, sys, uuid
sys.path.insert(0, "/home/claude/noticias-web/p3")
from diag_kit import KIT, FIGS, NIVEL, NIVEL_TXT
RAIZ = "/home/claude/noticias-web"

SIMPLE = '''Y_ENT, P_ENT = y_train, modelo.predict(X_train)      # real y predicho con los datos de ENTRENAMIENTO
Y_PRU, P_PRU = y_test,  modelo.predict(X_test)       # real y predicho con los datos de PRUEBA
OBJETIVO, UNIDAD = "{obj}", "{uni}"                  # qué predecimos y en qué unidad
NOMBRE_X, UNIDAD_X = "{nx}", "{ux}"                  # la variable de entrada
ENTRADAS, TODA_Y = X, y                              # tabla de entradas y columna de salida (todos los registros)
X_ENT_TABLA, X_PRU_TABLA = X_train, X_test
INTERCEPTO, PENDIENTE = float(modelo.intercept_), float(np.ravel(modelo.coef_)[0])   # las dos piezas de la recta'''
PROY = {
 "potencia-central-regresion-simple": dict(recta=True, nivel="básico", adapt=SIMPLE.format(obj="Potencia", uni="MW", nx="Temperatura", ux="°C")),
 "consumo-coche-peso": dict(recta=True, nivel="básico", adapt=SIMPLE.format(obj="Consumo", uni="L/100 km", nx="Peso", ux="kg")),
 "hormigon-cemento": dict(recta=True, nivel="básico", adapt=SIMPLE.format(obj="Resistencia", uni="MPa", nx="Cemento", ux="kg/m³")),
 "potencia-central-regresion-multiple": dict(recta=False, nivel="medio", adapt='''Y_ENT, P_ENT = y_ent, multiple.predict(X_ent)          # real y predicho con ENTRENAMIENTO (regresión múltiple)
Y_PRU, P_PRU = y_prueba, multiple.predict(X_prueba)    # real y predicho con PRUEBA
OBJETIVO, UNIDAD = "Potencia", "MW"
ENTRADAS, TODA_Y = X, y'''),
 "mlp-potencia-central": dict(recta=False, nivel="básico", adapt='''Y_ENT, P_ENT = y_ent, red_c.predict(X_ent_e, verbose=0).ravel() * desv_y + media_y   # entrenamiento: red (64,32), devuelta a MW
Y_PRU, P_PRU = y_prueba, pred_c                                                         # prueba: la misma red
OBJETIVO, UNIDAD = "Potencia", "MW"
ENTRADAS, TODA_Y = X, y'''),
 "bateria-nasa": dict(recta=False, nivel="medio", adapt='''Y_ENT, P_ENT = y_ent, pred_ent                # entrenamiento: los primeros ciclos de la batería
Y_PRU, P_PRU = y_prueba, pred_prueba           # prueba: los ciclos finales (el futuro). Aquí se ve el modelo de la recta; cámbialo por «mod.predict(X_ent / 100)» para ver un polinomio
OBJETIVO, UNIDAD = "Capacidad", "Ah"
ENTRADAS, TODA_Y = X, y'''),
 "demanda-electrica": dict(recta=False, nivel="medio", adapt='''Y_ENT, P_ENT = ent["demanda"], m_final.predict(ent[cols])      # entrenamiento: los años anteriores
Y_PRU, P_PRU = prueba["demanda"], pred                          # prueba: el último año
OBJETIVO, UNIDAD = "Demanda", "GWh"
ENTRADAS, TODA_Y = df[["temperatura"]], df["demanda"]'''),
 "ruido-perfil-aerodinamico": dict(recta=False, nivel="avanzado", adapt='''Y_ENT, P_ENT = y_ent, bosque.predict(X_ent)              # Random Forest: entrenamiento
Y_PRU, P_PRU = y_prueba, bosque.predict(X_prueba)        # Random Forest: prueba
OBJETIVO, UNIDAD = "Ruido", "dB"
ENTRADAS, TODA_Y = X, y'''),
 "motor-nasa": dict(recta=False, nivel="avanzado", adapt='''mod_rf, cols_rf = modelos["Con ventanas (Random Forest)"]
Y_ENT, P_ENT = y_train.clip(upper=TOPE), mod_rf.predict(F_train[cols_rf]).clip(0, TOPE)   # entrenamiento: todos los ciclos
Y_PRU, P_PRU = real, resultados["Con ventanas (Random Forest)"]                              # prueba: el último ciclo de cada motor
OBJETIVO, UNIDAD = "Vida restante (RUL)", "ciclos"
ENTRADAS, TODA_Y = train[utiles], train["rul"]'''),
 "emisiones-turbina-gas": dict(recta=False, nivel="avanzado", adapt='''gb = modelos_finales["Gradient Boosting regularizado"]
Y_ENT, P_ENT = y[trv], gb.predict(X[trv])                # entrenamiento: 2011 a 2014
Y_PRU, P_PRU = y[test], gb.predict(X[test])              # examen final: 2015
OBJETIVO, UNIDAD = "NOx", "mg/m³"
ENTRADAS, TODA_Y = X, y'''),
}
MARCA = "diag-regresion"

def figs_de(pid):
    r = PROY[pid]["recta"]
    return [f for f in FIGS if r or f[0] not in ("g_recta_dos_piezas", "g_entrenamiento_prueba_x")]

def md(t):  return {"cell_type": "markdown", "id": uuid.uuid4().hex[:8], "metadata": {MARCA: True}, "source": t.splitlines(True)}
def code(t): return {"cell_type": "code", "id": uuid.uuid4().hex[:8], "metadata": {MARCA: True}, "execution_count": None, "outputs": [], "source": t.splitlines(True)}

def celdas(pid):
    p = PROY[pid]; L = []
    L.append(md("## Extra · Diagnóstico completo del modelo\n\n"
      "**Qué hacemos:** dibujar **todos los gráficos y números** que sirven para juzgar el modelo con los datos de entrenamiento y de prueba. "
      "Son los mismos que aparecen en la guía de la web.\n\n"
      "**Cómo:** la primera celda dice qué es *real* y qué es *predicho* en este proyecto (es lo único que cambia entre proyectos) y la segunda carga las herramientas de dibujo. "
      "Después cada gráfico va con su explicación: qué se ve, cómo se lee y qué hacer si sale mal.\n\n"
      "**Para elegir la tolerancia:** cambia `TOL = ...` en la celda de la tabla de abajo por la distancia que te importe en tu caso."))
    L.append(code("# Qué es «real» y qué es «predicho» en este proyecto\n" + p["adapt"] + "\nprint('Entrenamiento:', len(Y_ENT), 'registros · Prueba:', len(Y_PRU), 'registros')"))
    L.append(code(KIT))
    fl = figs_de(pid)
    for niv in (1, 2, 3):
        nt, ns_ = NIVEL_TXT[niv]
        L.append(md(f"## Nivel {niv} · {nt}\n*{ns_}.*"))
        for (fn, tit, sub, que, leer, bien, mal, para) in fl:
            if NIVEL.get(fn, 2) != niv: continue
            L.append(md(f"### {tit}\n*{sub}*\n\n**Qué se ve:** {que}\n\n**Cómo se lee:** {leer}\n\n**Si sale bien:** {bien}\n\n**Si sale mal:** {mal}\n\n**Para qué sirve:** {para}"))
            L.append(code(f"{fn}()"))
        if niv == 1:
            L.append(md("### Tabla de errores: entrenamiento y prueba\n*Todas las medidas de error juntas.*\n\n**Cómo se lee:** compara las dos columnas. Si el error de prueba es mucho mayor que el de entrenamiento, el modelo memoriza en vez de aprender. "
                        "El «error medio con signo» debe estar cerca de cero; si no, el modelo se equivoca siempre hacia el mismo lado."))
            L.append(code("# Para cambiar la tolerancia de los gráficos, escribe aquí otro valor (en las unidades de arriba) y vuelve a ejecutar los gráficos:\n# TOL = 5\ntabla = tabla_metricas()"))
    return L

def inserta(pid):
    ruta = f"{RAIZ}/{pid}.ipynb"
    nb = json.load(open(ruta, encoding="utf-8"))
    cs = [c for c in nb["cells"] if not c.get("metadata", {}).get(MARCA)]
    pos = len(cs)
    for i, c in enumerate(cs):
        if c["cell_type"] == "markdown" and "".join(c["source"]).startswith("## Extra · Preparar los datos para la web"): pos = i; break
    nb["cells"] = cs[:pos] + celdas(pid) + cs[pos:]
    json.dump(nb, open(ruta, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return len(nb["cells"])

if __name__ == "__main__":
    for pid in (sys.argv[1:] or PROY): print(pid, inserta(pid))
