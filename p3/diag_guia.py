# -*- coding: utf-8 -*-
"""Añade a la guía web (ayuda.json) los gráficos de diagnóstico de cada proyecto de regresión, por niveles, y copia las imágenes."""
import json, shutil, sys, os
sys.path.insert(0, "/home/claude/noticias-web/p3")
import diag_insert as di
from diag_kit import NIVEL, NIVEL_TXT
RAIZ = "/home/claude/noticias-web"
PASO = {"mlp-potencia-central": "9", "potencia-central-regresion-simple": "8", "consumo-coche-peso": "8", "hormigon-cemento": "8", "potencia-central-regresion-multiple": "9",
        "bateria-nasa": "9", "demanda-electrica": "9", "ruido-perfil-aerodinamico": "9", "motor-nasa": "8", "emisiones-turbina-gas": "9"}
def es(v, d=2):
    s = f"{v:,.{d}f}"; return s.replace(",", "X").replace(".", ",").replace("X", ".")
def num(v):
    if v is None: return ""
    a = abs(v); d = 4 if a < .1 else (3 if a < 10 else (2 if a < 1000 else 0)); return es(v, d)
def aplica(pid, src="/tmp/diag"):
    a = json.load(open(f"{RAIZ}/ayuda.json", encoding="utf-8"))
    k = PASO[pid]; info = json.load(open(f"{src}/{pid}.json", encoding="utf-8")); nivel = di.PROY[pid]["nivel"]
    sec = [s for s in a[pid][k]["secciones"] if s["titulo"] == "Resultado"][0]
    b = [x for x in sec["bloques"] if x.get("gr") != 2]
    # 1) Fuera las imágenes estáticas del cuaderno que este diagnóstico ya muestra y su encabezado
    lim = []; i = 0
    while i < len(b):
        x = b[i]
        if x["t"] == "img" and str(x.get("archivo", "")).startswith("cuaderno-"):
            i += 2 if i + 1 < len(b) and b[i + 1]["t"] == "leer" else 1; continue
        if x["t"] == "h" and x.get("x", "").startswith("Las gráficas que dibuja tu código"): i += 1; continue
        lim.append(x); i += 1
    b = lim
    # 2) Qué se explica ya de forma interactiva en este paso (para no repetir la explicación)
    txt = lambda x: " ".join(str(x.get(c, "")) for c in ("titulo", "x")).lower()
    ya = {"recta": any(x["t"] == "lab" and "recta" in txt(x) for x in b),
          "resid": any(x["t"] == "lab" and ("error" in txt(x) or "residuo" in txt(x)) for x in b),
          "hist": any(x["t"] == "graf" and "error" in txt(x) for x in b)}
    DUP = {"g_entrenamiento_prueba_x": "recta", "g_residuos": "resid", "g_errores_campana": "hist"}
    ABIERTO = {1: True, 2: nivel in ("medio", "avanzado"), 3: nivel == "avanzado"}
    frases = [l for l in info["texto"].split("\n") if l.startswith("El ") and "predicciones" in l]
    grupos = {1: [], 2: [], 3: []}
    for i, f in enumerate(di.figs_de(pid), 1):
        fn, tit, sub, que, leer, bien, mal, para = f
        png = info["mapa"].get(fn)
        if not png: continue
        shutil.copyfile(f"/tmp/diag/{png}", f"{RAIZ}/img--{pid}--d{k}-{i}.png")
        cap = sub + ((" " + " ".join(frases)) if fn == "g_tolerancias" else ""); g = grupos[NIVEL.get(fn, 2)]
        if ya.get(DUP.get(fn)):      # ya está explicado más arriba: solo la imagen, con su pie
            g += [{"t": "h", "x": "📈 " + tit + " (entrenamiento y prueba)", "gr": 2},
                  {"t": "img", "archivo": f"d{k}-{i}.png", "x": cap + " Se explica en el gráfico interactivo de más arriba; aquí se comparan entrenamiento y prueba.", "gr": 2}]
            continue
        g += [{"t": "h", "x": "📈 " + tit, "gr": 2}, {"t": "img", "archivo": f"d{k}-{i}.png", "x": cap, "gr": 2},
              {"t": "tabla", "cab": ["Pregunta", "Respuesta"], "filas": [["Qué se ve", que], ["Cómo se lee", leer], ["Si sale bien", bien], ["Si sale mal", mal], ["Para qué sirve", para]], "gr": 2}]
    t = info["tabla"]; ren = lambda m: m.replace("Error más negativo: el modelo se pasa", "Error más negativo (el modelo se pasa)").replace("Error más positivo: el modelo se queda corto", "Error más positivo (el modelo se queda corto)")
    filas = [[ren(m), num(t["Entrenamiento"][m]), num(t["Prueba"][m])] for m in t["Entrenamiento"]]
    tabla = [{"t": "h", "x": "🧮 Tabla de errores: entrenamiento y prueba", "gr": 2}, {"t": "tabla", "cab": ["Medida", "Entrenamiento", "Prueba"], "filas": filas, "gr": 2},
             {"t": "etq", "k": "sencilla", "titulo": "Cómo leer la tabla", "x": "Compara las dos columnas: si el error de prueba es mucho mayor, el modelo no generaliza. El «error medio con signo» debe estar cerca de cero; si no, el modelo se equivoca siempre hacia el mismo lado. Error = real − predicho: positivo significa que el modelo se queda corto, negativo que se pasa. El «mayor error absoluto» ignora el signo. " + (frases[1] if len(frases) > 1 else ""), "gr": 2}]
    nuevos = [{"t": "h", "x": "📊 Diagnóstico completo: los mismos gráficos que saca el cuaderno de Colab", "gr": 2},
              {"t": "etq", "k": "sencilla", "titulo": "Cómo usar estos gráficos", "x": f"Están ordenados por niveles, como en el cuaderno. Lo esencial está siempre a la vista; el diagnóstico medio y el avanzado están en desplegables para no abrumar{' (en este proyecto de nivel ' + nivel + ' se abren solos)' if nivel != 'básico' else ''}. Todos comparan el entrenamiento (azul) con la prueba (ámbar): si se parecen, el modelo generaliza.", "gr": 2}]
    nuevos += grupos[1] + tabla
    for n in (2, 3):
        if grupos[n]:
            nt, sb = NIVEL_TXT[n]; nuevos.append({"t": "desp", "titulo": f"{nt}", "sub": f"· {sb}", "abierto": ABIERTO[n], "bloques": grupos[n], "gr": 2})
    sec["bloques"] = b + nuevos
    json.dump(a, open(f"{RAIZ}/ayuda.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return len(nuevos)
if __name__ == "__main__":
    for pid in (sys.argv[1:] or PASO):
        print(pid, aplica(pid) if os.path.exists(f"/tmp/diag/{pid}.json") else "sin datos aún")
