# Verificación de proyectos (auditoría del 13-12-2026)

Qué significa cada columna:
- **Cifras de la guía**: cada número de la guía se comparó con la salida del cuaderno ejecutado aquí (scripts `p3/audit_cifras.py` y `p3/audit_fixes.py`).
- **Colab**: el cuaderno se ejecutó en Colab y la salida se comparó con la guía. Hoy solo `mlp-potencia-central`.
- **Licencia**: ficha de origen revisada. Pendiente = no revisada o sin licencia indicada.

| Proyecto | Cifras de la guía | Colab | Datos desde | Prioridad en Colab |
|---|---|---|---|---|
| potencia-central-regresion-simple | Revisadas; correcciones tras revisión externa (Q-Q, cobertura, copias, fecha) | **Sí** (2 ejecuciones, 13-12; pasos 9 y 10 nuevos incluidos, coinciden con la guía) | UCI (ucimlrepo) | hecho |
| potencia-central-regresion-multiple | Revisadas; 1 matiz añadido (orden) | **Casi** (13-12: pasos 5 a 10 coinciden con la guía; falta el diagnóstico completo) | UCI (ucimlrepo) | falta el diagnóstico |
| consumo-coche-peso | Revisadas; 1 etiqueta corregida; ejercicios medidos | **Casi** (14-12: pasos 5 a 10 coinciden con la guía; falta el diagnóstico completo; la descarga de UCI funcionó) | UCI (ucimlrepo) | falta el diagnóstico |
| hormigon-cemento | Revisadas; 1 frase suavizada; ejercicio b) corregido con el recuento del cuaderno (40 repetidas en 2 columnas, 990 ensayos; 25 en la tabla completa) | **Casi** (14-12: pasos 5 a 10 coinciden con la guía, cobertura 97,6 %; falta el diagnóstico completo) | UCI (ucimlrepo) | falta el diagnóstico |
| calidad-vino | Revisadas; comparación F1/AUC comprobada en 30 y 100 repartos; paso 9 aclarado (F1 a 0,5 depende del umbral) | **Casi** (14-12: pasos 5 a 10 coinciden con la guía, sin diferencias ni siquiera en el Random Forest; falta el diagnóstico y los pasos 1 a 4; las 3 cifras nuevas del paso 9 no se han ejecutado en Colab) | CSV del repositorio | falta el diagnóstico |
| fallo-maquina-clases-desequilibradas | Revisadas; ejercicios medidos; cifras del Gradient Boosting corregidas a las de Colab (AP 0,913, precisión 98,2 %, máquina nueva 39 %) y 3 imágenes regeneradas | **Casi** (14-12: pasos 5 a 10 coinciden salvo esas cifras, ya corregidas; falta el informe del paso 10 y el diagnóstico) | CSV del repositorio | falta informe y diagnóstico |
| fallos-planchas-acero | Revisadas | No | CSV del repositorio | 2 (SVM y árboles) |
| actividad-movil | Revisadas; la curva 76 %→90,5 % no se recalculó | No | CSV del repositorio | 2 |
| fallos-semiconductores | Revisadas; 1 frase suavizada | No | CSV del repositorio | 2 |
| linea-base-anomalias | Revisadas | No | CSV del repositorio | 2 (Isolation Forest) |
| estado-circuito-hidraulico | Revisadas; 1 frase suavizada | No | CSV del repositorio | 3 |
| enfriador-hidraulico-binario | Revisadas | No | CSV del repositorio | 3 |
| iris-clasificacion | Revisadas | No | CSV del repositorio | 3 |
| bateria-nasa, demanda-electrica, ruido-perfil-aerodinamico, emisiones-turbina-gas, motor-nasa | Revisadas | No | CSV del repositorio | 3 (modelos deterministas) |
| mlp-potencia-central | Rangos de 6 ejecuciones | **Sí** (1 ejecución) | CSV del repositorio | hecho |

## Lo que no está verificado
- Ningún cuaderno salvo `mlp-potencia-central` se ha ejecutado en Colab.
- Las 12 preguntas por paso (unas 2.400) las escribí yo y no las ha revisado nadie más.
- Cifras que vienen de documentación externa y se escribieron de memoria: años y autores de los conjuntos, "2006–2011" de la central, números de ficha de UCI.
- Licencias: ver `licencias_datos.py`; CWRU y planchas no indican licencia, y UCI HAR (actividad móvil) dice CC BY pero su README prohíbe el uso comercial.
- Los textos de "límites propios" y los ejercicios sin cifra se reutilizaron de textos anteriores.

## Ejercicios del paso 10 (auditoría del 13-12-2026)
- **Medidos con los datos y corregidos:** central simple, central múltiple, consumo del coche y hormigón (resultado de cada ejercicio comprobado).
- **Medidos en la propia guía:** vino (pesos de clase, AUC del bosque frente a 0,817).
- **Sin medir:** el resto (unos 60 ejercicios). Todas las tablas llevan ahora el aviso «tras la flecha va lo que cabe esperar y solo las cifras están medidas». Pendiente medirlos por familias.
- **Clasificación medida el 14-12:** iris, enfriador, fallo de máquina y planchas (resultado de cada ejercicio comprobado y corregido). Circuito hidráulico: dos ejercicios pasan a «a comprobar» porque la tabla solo trae medias.
- **Sin medir todavía:** semiconductores, actividad móvil, línea base de anomalías y la familia de regresión restante (batería, ruido, motor, demanda, turbina).


## Hallazgo del 14-12: versión de scikit-learn
Mi entorno usa scikit-learn 1.9.1 y Colab da resultados que coinciden con la 1.6.1 (comprobado: el Gradient Boosting de fallo-maquina da en 1.6.1 AP 0,913, precisión 98,2 % y probabilidad 39 %, igual que Colab; en 1.9.1 da 0,917, 100 % y 64 %). Los modelos de árboles con refuerzo (HistGradientBoosting) son los más sensibles; regresión lineal, logística y Random Forest han coincidido siempre.
- Pendiente: que Pedro imprima la versión exacta de Colab (`import sklearn; print(sklearn.__version__)`) para fijar un entorno idéntico y regenerar con él.
- Proyectos con HistGradientBoosting a revisar: planchas de acero, actividad del móvil, semiconductores, anomalías (Isolation Forest/SVM), según el caso.
