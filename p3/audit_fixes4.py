# -*- coding: utf-8 -*-
"""Ejercicios medidos con los datos: central simple, coche, hormigón (13-12-2026). Idempotente."""
import glob
R="/home/claude/noticias-web/"
CAMBIOS=[
 ("El R² y el MAE cambian poco o nada","Con 9.527 filas distintas, el R² pasa de 0,9003 a 0,9000 y el MAE se queda en 4,28 MW: casi nada cambia"),
 ("La desviación entre trozos es pequeña","La desviación del R² entre trozos es pequeña (unos 0,005; de 0,889 a 0,903)"),
 ("El MAE de prueba baja respecto a la recta","El MAE de prueba baja poco: de 1,20 a 1,19 L/100 km (con los 392 coches que tienen potencia)"),
 ("Los errores dejan de crecer con el peso","En L/100 km no ayuda: el MAE sube de 1,25 a 1,31 y el de los coches más pesados, de 1,57 a 1,75 L/100 km"),
 ("El R² y el MAE cambian poco","Con 1.005 ensayos distintos el R² baja de 0,25 a 0,21 y el MAE sube de 11,6 a 12,4 MPa: cambio dentro de la variación entre repartos (R² de 0,17 a 0,32 según la semilla)"),
 ("El R² de prueba sube mucho respecto a la recta","El R² de prueba sube de 0,25 a 0,50"),
 ("El ajuste mejora en las edades cortas","El error en los ensayos de 7 días o menos baja (MAE de 12,3 a 7,6 MPa)"),
 ("El MAE baja respecto a la regresión múltiple","El MAE baja de 7,7 a 3,9 MPa respecto a la regresión múltiple de las ocho variables"),
 ("El rango del R² con otros repartos (de 0,17 a 0,32 en la recta)","El rango del R² con otros repartos: en la recta, de 0,18 a 0,31 con 5 trozos (de 0,17 a 0,32 con 5 semillas)"),
]
for f in glob.glob(R+"*.ipynb")+[R+"ayuda.json",R+"p3/informe10_txt.py"]:
    s=open(f,encoding="utf-8").read(); t=s
    for a,b in CAMBIOS:
        if b not in t: t=t.replace(a,b)
    if t!=s: open(f,"w",encoding="utf-8").write(t); print("corregido",f.split("/")[-1])
# ---- Aviso de qué está medido en las tablas de ejercicios (todos los proyectos)
AV=[("4. EJERCICIOS PARA MEJORARLO (mide siempre con los datos de prueba)","4. EJERCICIOS PARA MEJORARLO (mide siempre con los datos de prueba; tras la flecha va lo que cabe esperar y solo las cifras están medidas)"),
    ("Cada ejercicio se mide con los datos de prueba, nunca con los de entrenamiento.","Cada ejercicio se mide con los datos de prueba, nunca con los de entrenamiento. La columna «Cómo saber si mejoró» dice qué cabe esperar o qué criterio usar; solo las cifras que aparecen están medidas con estos datos.")]
for f in glob.glob(R+"*.ipynb")+[R+"ayuda.json",R+"p3/informe10_txt.py"]:
    s=open(f,encoding="utf-8").read(); t=s
    for a,b in AV:
        if b not in t: t=t.replace(a,b)
    if t!=s: open(f,"w",encoding="utf-8").write(t); print("aviso en",f.split("/")[-1])
