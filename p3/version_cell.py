# -*- coding: utf-8 -*-
"""Añade a 14 cuadernos una celda que compara las versiones de las librerías con las de la guía, y anota la versión en la ficha. Idempotente."""
import json,uuid,glob
R="/home/claude/noticias-web/"
MARCA="Versiones de las librerías"
MD=("### Versiones de las librerías\n"
    "Las cifras de la guía se obtuvieron con scikit-learn 1.6.1, numpy 2.4.6 y pandas 2.2.3, las que traía Colab en diciembre de 2026. "
    "Si tu entorno trae otras, algunas cifras pueden cambiar unas décimas, sobre todo en árboles, boosting y redes. "
    "No hace falta instalar nada: esta celda solo compara.")
CODE=('import importlib.metadata as md\n'
      'ESPERADAS = {"scikit-learn": "1.6.1", "numpy": "2.4.6", "pandas": "2.2.3"}\n'
      'for nombre, esperada in ESPERADAS.items():\n'
      '    try:\n'
      '        v = md.version(nombre)\n'
      '    except md.PackageNotFoundError:\n'
      '        v = "no instalada"\n'
      '    estado = "igual" if v == esperada else "distinta: las cifras pueden variar unas décimas"\n'
      '    print(f"{nombre:13s} tu versión: {v:12s} guía: {esperada:8s} {estado}")')
def celda(tipo,txt):
    c={"cell_type":tipo,"metadata":{},"source":txt.splitlines(True),"id":uuid.uuid4().hex[:8]}
    if tipo=="code": c.update({"execution_count":None,"outputs":[]})
    return c
NB=["actividad-movil","bateria-nasa","calidad-vino","consumo-coche-peso","emisiones-turbina-gas","enfriador-hidraulico-binario","estado-circuito-hidraulico","fallo-maquina-clases-desequilibradas","fallos-planchas-acero","fallos-semiconductores","linea-base-anomalias","mlp-potencia-central","motor-nasa","ruido-perfil-aerodinamico"]
for n in NB:
    p=R+n+".ipynb"; nb=json.load(open(p,encoding="utf-8"))
    if any(MARCA in "".join(c["source"]) for c in nb["cells"][:4]): print("ya",n); continue
    nb["cells"][1:1]=[celda("markdown",MD),celda("code",CODE)]
    json.dump(nb,open(p,"w",encoding="utf-8"),ensure_ascii=False,indent=1); print("añadida",n)
F=json.load(open(R+"feeds.json",encoding="utf-8"))
NOTA="Cifras verificadas con scikit-learn 1.6.1, numpy 2.4.6 y pandas 2.2.3 (diciembre de 2026); el cuaderno compara tus versiones."
ids={"bateria-nasa":"bateria-nasa-capacidad"}
for p in F["proyectos"]:
    base=[k for k in NB if k==p["id"] or ids.get(k)==p["id"]]
    if not base: continue
    for pt in p["validacion"]["puntos"]:
        if pt["k"]=="reproducibilidad" and NOTA not in pt["n"]:
            pt["n"]=(pt["n"]+" " if pt["n"] else "")+NOTA
json.dump(F,open(R+"feeds.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print("fichas ok")
