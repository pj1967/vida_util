# -*- coding: utf-8 -*-
"""Ejercicios de potencia-central-regresion-multiple verificados con los datos (13-12-2026). Idempotente."""
R="/home/claude/noticias-web/"
CAMBIOS=[("El error de las temperaturas altas baja","El error por encima de 30 °C baja (RMSE de 5,68 a 4,29 MW) y el MAE total, de 3,60 a 3,44 MW"),
 ("Los coeficientes se estabilizan sin empeorar el MAE","Con alpha 1 o 10 casi nada cambia (MAE 3,60 y coeficientes casi iguales): la colinealidad es moderada y Ridge no aporta; con alpha 100 el MAE sube a 3,61"),
 ("Dar coeficientes fiables por separado para la temperatura y el vacío: se solapan (r = 0,84).","Atribuir a cada variable su efecto aislado sin matices: temperatura y vacío se solapan (r = 0,84, VIF 5,98). El solapamiento es moderado y los coeficientes son estables (con Ridge apenas cambian), pero cada uno mide el efecto con las demás fijas."),
 ("Con la temperatura y el vacío tan relacionados, el modelo predice bien aunque cada coeficiente sea menos interpretable.","Con la temperatura y el vacío relacionados (r = 0,84), el modelo predice bien; cada coeficiente se lee con las demás variables fijas.")]
for f in ("potencia-central-regresion-multiple.ipynb","ayuda.json","p3/informe10_txt.py"):
    s=open(R+f,encoding="utf-8").read(); t=s
    for a,b in CAMBIOS: t=t.replace(a,b)
    if t!=s: open(R+f,"w",encoding="utf-8").write(t); print("corregido",f)
