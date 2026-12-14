# -*- coding: utf-8 -*-
"""Vino, paso 9: la comparación F1@0,5 favorece al bosque frente a la logística sin pesos; medido con otras métricas (14-12-2026). Idempotente."""
import json
R="/home/claude/noticias-web/"
A=json.load(open(R+"ayuda.json",encoding="utf-8"))
sec=A["calidad-vino"]["9"]["secciones"]
tit="Qué significa «gana en 100 de 100»"
if not any(b.get("titulo")==tit for s in sec for b in s["bloques"]):
    nuevo={"t":"etq","k":"atencion","titulo":tit,"x":"Esa comparación usa el F1 con umbral 0,5 y la logística sin pesos, justo el tipo de comparación que el paso 8 advierte que depende del umbral. Fuera de Colab, con los mismos datos y otros 100 repartos, medí tres cosas: el AUC del Random Forest supera al de la logística en 100 de 100 repartos (0,853 de media frente a 0,829); con el mejor umbral para cada modelo, el bosque gana en 97 de 100 (F1 medio 0,58 frente a 0,55); y la logística con pesos gana al bosque con umbral 0,5 en 99 de 100 (0,53 frente a 0,48). Conclusión: el bosque ordena mejor los vinos, pero el «100 de 100» del F1 a 0,5 no basta por sí solo. Estas tres cifras no las ha ejecutado nadie en Colab."}
    for s in sec:
        for i,b in enumerate(s["bloques"]):
            if b.get("t")=="etq" and b.get("titulo")=="Cuidado con la diferencia entre colores":
                s["bloques"].insert(i+1,nuevo); break
    json.dump(A,open(R+"ayuda.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
    print("añadido")
