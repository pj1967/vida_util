# -*- coding: utf-8 -*-
"""Hormigón: ejercicio b) con el recuento del cuaderno (2 columnas: 40 repetidas). 14-12-2026. Idempotente."""
import glob
R="/home/claude/noticias-web/"
CAMBIOS=[
 ("Con 1.005 ensayos distintos el R² baja de 0,25 a 0,21 y el MAE sube de 11,6 a 12,4 MPa: cambio dentro de la variación entre repartos (R² de 0,17 a 0,32 según la semilla)",
  "Con las dos columnas del cuaderno hay 40 filas repetidas; al quitarlas quedan 990 ensayos y el R² baja de 0,25 a 0,20 y el MAE sube de 11,6 a 12,2 MPa: cambio dentro de la variación entre repartos (R² de 0,17 a 0,32 según la semilla). Con la tabla completa de 8 variables las repetidas son 25"),
]
for f in glob.glob(R+"*.ipynb")+[R+"ayuda.json",R+"p3/informe10_txt.py"]:
    s=open(f,encoding="utf-8").read(); t=s
    for a,b in CAMBIOS:
        if b not in t: t=t.replace(a,b)
    if t!=s: open(f,"w",encoding="utf-8").write(t); print("corregido",f.split("/")[-1])
