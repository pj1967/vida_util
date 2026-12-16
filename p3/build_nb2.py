# -*- coding: utf-8 -*-
import json,uuid,sys
sys.path.insert(0,"/home/claude/noticias-web/p3")
import mknn2
R="/home/claude/noticias-web/"
def md(t): return {"cell_type":"markdown","id":uuid.uuid4().hex[:8],"metadata":{},"source":t.splitlines(True)}
def cd(t): return {"cell_type":"code","id":uuid.uuid4().hex[:8],"metadata":{},"execution_count":None,"outputs":[],"source":t.splitlines(True)}
VER=("### Versiones de las librerías\nLas cifras de la guía se obtuvieron con scikit-learn 1.6.1, numpy 2.4.6 y pandas 2.2.3, las que traía Colab en diciembre de 2026. "
     "Si tu entorno trae otras, algunas cifras pueden cambiar unas décimas, sobre todo en árboles, boosting y redes. No hace falta instalar nada: esta celda solo compara.")
VERC=('import importlib.metadata as md\nESPERADAS = {"scikit-learn": "1.6.1", "numpy": "2.4.6", "pandas": "2.2.3"}\nfor nombre, esperada in ESPERADAS.items():\n    try:\n        v = md.version(nombre)\n    except md.PackageNotFoundError:\n        v = "no instalada"\n    estado = "igual" if v == esperada else "distinta: las cifras pueden variar unas décimas"\n    print(f"{nombre:13s} tu versión: {v:12s} guía: {esperada:8s} {estado}")')
C=mknn2.CODE
T={"2":"Cargar los dígitos y comprobar que tienen sentido","3":"Explorar: dígitos por clase y dónde hay tinta","4":"Separar entrenamiento, validación y prueba",
   "5":"Puntos de partida: el más frecuente, la logística, el bosque, los vecinos y la SVM","6":"Primera red: 64 píxeles, 64 neuronas y diez probabilidades",
   "7":"¿Hace falta escalar? Medimos tres versiones","8":"La curva de aprendizaje y la parada temprana","9":"Tamaño de la red y diagnóstico: qué dígitos confunde","10":"Conclusiones: comparación final y una imagen de ruido"}
N={"2":"Los dígitos vienen incluidos en scikit-learn: no hay que descargar nada.","7":"Aquí todos los píxeles van de 0 a 16: comprobamos con números si escalar cambia algo.",
   "8":"Los pasos 8 y 9 tardan unos minutos porque entrenan varias redes.","9":"Con otra semilla cambian unas décimas las exactitudes y qué imágenes se fallan."}
cells=[md("# Mi primera red neuronal: dígitos escritos a mano\nProyecto de redes neuronales (nivel básico) de *Mente Máquina*. Datos: Optical Recognition of Handwritten Digits (UCI nº 80; E. Alpaydin y C. Kaynak, 1998), copia incluida en scikit-learn, licencia CC BY 4.0. Ejecuta las celdas de arriba abajo. Tarda unos minutos en total."),
       md(VER),cd(VERC),md("## Preparación"),cd(C["prep"])]
for k in ["2","3","4","5","6","7","8","9","10"]:
    cells+=[md(f"## Paso {k} · {T[k]}"+("\n"+N[k] if k in N else "")),cd(C[k])]
cells+=[md("### Informe final\nQué puede hacer el modelo, qué no, sus límites y cómo mejorarlo, con las cifras de tus datos de prueba."),cd(C["inf"])]
nb={"cells":cells,"metadata":{"kernelspec":{"name":"python3","display_name":"Python 3"},"language_info":{"name":"python"}},"nbformat":4,"nbformat_minor":5}
json.dump(nb,open(R+"mlp-digitos.ipynb","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print("celdas",len(cells))
