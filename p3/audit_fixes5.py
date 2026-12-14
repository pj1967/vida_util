# -*- coding: utf-8 -*-
"""Ejercicios de clasificación medidos con los datos (14-12-2026). Idempotente."""
import glob
R="/home/claude/noticias-web/"
CAMBIOS=[
 ("El acierto cambia en una o dos flores","Con k = 5 sale 93,3 % con escalado y 100 % sin escalar (2 flores de diferencia); en 10 repartos la diferencia nunca pasa de 2 flores"),
 ("Alguna iguala o supera a k vecinos","El árbol (96,7 %) supera y la logística (93,3 %) iguala a los k vecinos con escalado (93,3 %)"),
 ("La exactitud sigue alta: qué otros sensores informan","La exactitud sigue alta (árbol 100 %, logística 99,5 % con el reparto del paso 4): qué otros sensores informan"),
 ("Un árbol más simple que acierte casi igual","Con profundidad 2, 3 o 4 el árbol acierta lo mismo que sin límite (99,8 %): basta la profundidad 2"),
 ("Iguala al árbol","Iguala al árbol: 99,8 % las dos"),
 ("El recall sube sin disparar las falsas alarmas","El recall sube (de 7 a 56 de 68 fallos con pesos, y a 35 con submuestreo 1:5), pero las falsas alarmas también: de 4 a 339 y a 58"),
 ("La precisión media (AP) sube","La precisión media (AP) sube: con la logística de 0,42 a 0,46 y con el Random Forest de 0,80 a 0,90"),
 ("El F1 macro sube a costa de otras clases","El F1 macro sube de 0,805 a 0,837 a costa de otros_fallos, cuyo recall baja de 0,84 a 0,67"),
 ("El SVM se acerca al Random Forest","El SVM apenas se mueve (75,1 % a 75,3 %) y sigue lejos del bosque (79,7 %)"),
 ("El F1 macro sube respecto al bosque","El F1 macro no mejora de forma clara con un reparto: 0,797 (GradientBoosting) y 0,814 (HistGradientBoosting) frente a 0,805 del bosque"),
 ("Mejora la válvula o el acumulador","A comprobar: la tabla solo trae medias, así que el máximo y la desviación habría que calcularlos desde la serie original"),
 ("El acumulador supera su línea base","A comprobar: con las medias el árbol llega al 49 % y la logística al 76,1 %, frente al 77,4 % de la línea base"),
]
for f in glob.glob(R+"*.ipynb")+[R+"ayuda.json",R+"p3/informe10_txt.py"]:
    s=open(f,encoding="utf-8").read(); t=s
    for a,b in CAMBIOS:
        if b not in t: t=t.replace(a,b)
    if t!=s: open(f,"w",encoding="utf-8").write(t); print("corregido",f.split("/")[-1])
