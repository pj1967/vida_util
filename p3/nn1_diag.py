import sys,os,json,io,contextlib; sys.path.insert(0,"/home/claude/noticias-web/p3")
import mknn1, diag_prueba, informe10, informe10_txt
import numpy as np, pandas as pd
sal,ns=mknn1.ejecuta()
n,o,ns=diag_prueba.corre("mlp-potencia-central",ns=ns); print("figuras",len(n)); print(o[-1500:])
T=informe10_txt.T["mlp-potencia-central"]
os.makedirs("/tmp/inf10",exist_ok=True)
code=informe10.codigo("mlp-potencia-central",T)
buf=io.StringIO()
with contextlib.redirect_stdout(buf): exec(code,ns)
json.dump({"code":code,"salida":buf.getvalue().rstrip()},open("/tmp/inf10/mlp-potencia-central.json","w",encoding="utf-8"),ensure_ascii=False)
print(buf.getvalue())
