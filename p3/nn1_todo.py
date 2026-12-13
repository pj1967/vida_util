# -*- coding: utf-8 -*-
"""Regenera guía + diagnóstico + informe de mlp-potencia-central (usa /tmp/diag y /tmp/inf10)."""
import json, sys, uuid, subprocess
sys.path.insert(0,"/home/claude/noticias-web/p3")
R="/home/claude/noticias-web"; PID="mlp-potencia-central"
subprocess.run(["python3",R+"/p3/gennn1.py"],check=True)
import diag_guia, diag_insert as di
diag_guia.aplica(PID)
inf=json.load(open("/tmp/inf10/"+PID+".json",encoding="utf-8"))
# guía: bloque «Informe final» al final del Resultado del paso 10
a=json.load(open(R+"/ayuda.json",encoding="utf-8"))
sec=[s for s in a[PID]["10"]["secciones"] if s["titulo"]=="Resultado"][0]
if not any(b.get("x","")=="Informe final: lo que calcula tu código" for b in sec["bloques"]):
    sec["bloques"]+=[{"t":"h","x":"Informe final: lo que calcula tu código"},
      {"t":"code","titulo":"Código Python (celda «Informe final»)","x":inf["code"]},
      {"t":"salida","x":inf["salida"]},
      {"t":"leer","ver":"Los cuatro apartados","leer":"Lee primero «Qué puede hacer» y «Qué no puede hacer», y después los límites.","dice":"Todas las cifras salen de tus datos de prueba: el error medio, el porcentaje de aciertos con tolerancia y el peor error.","ojo":"Las cifras son de esta central y de esta ejecución; con otra semilla cambian un poco."}]
json.dump(a,open(R+"/ayuda.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
# cuaderno: celdas de informe tras el código del paso 10, y diagnóstico al final
nb=json.load(open(R+"/"+PID+".ipynb",encoding="utf-8"))
nb["cells"]=[c for c in nb["cells"] if not c.get("metadata",{}).get("informe-final") and not c.get("metadata",{}).get(di.MARCA)]
def md(t): return {"cell_type":"markdown","id":uuid.uuid4().hex[:8],"metadata":{"informe-final":True},"source":t.splitlines(True)}
def cd(t): return {"cell_type":"code","id":uuid.uuid4().hex[:8],"metadata":{"informe-final":True},"execution_count":None,"outputs":[],"source":t.splitlines(True)}
nb["cells"]+= [md("### Informe final\nQué puede hacer el modelo, qué no, sus límites y cómo mejorarlo, con las cifras de tus datos de prueba."),cd(inf["code"])]
json.dump(nb,open(R+"/"+PID+".ipynb","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print("celdas",di.inserta(PID))
