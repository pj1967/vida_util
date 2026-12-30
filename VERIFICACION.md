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
| estado-circuito-hidraulico | Revisadas; 1 frase suavizada | **Sí, en las salidas** (21-12: pasos 5 a 10; 23-12: pasos 2 a 4 e informe final; todo coincide con la guía cifra a cifra; los gráficos no se han comparado) | CSV del repositorio | pasos 2 a 4 e informe |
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

### Segundo hallazgo del 14-12: class_weight="balanced" en Random Forest cambia entre versiones
Con el mismo reparto de planchas de acero (Random Forest, 300 árboles, random_state=0): con scikit-learn 1.9.1 `class_weight="balanced"` da exactitud 78,4 %, F1 macro 0,81 y recall de pastry 78 % (otros_fallos 66 %); con la 1.6.1 da 80,7 %, F1 0,83 y recall de pastry 50 % (otros_fallos 86 %). Sin pesos coincide (79,7 %, 0,805). La guía de planchas (paso 8: «los pesos ayudan a las clases pequeñas», pastry 50→81 %, otros 84→67 %) se escribió con la 1.9.1; con la versión que parece usar Colab el efecto casi desaparece.
- Pendiente de confirmar con la versión exacta de Colab y con la salida del paso 8 de planchas en Colab. No cambiar el texto hasta entonces.
- Semiconductores, paso 8, con la 1.6.1: Random Forest AUC 0,511 (guía 0,490) y Gradient Boosting 0,614 (guía 0,597); mismo origen probable.

## Entorno de verificación igual al de Colab (14-12-2026)
Colab de Pedro: scikit-learn 1.6.1, numpy 2.4.6, pandas 2.2.3 (comprobado por él). Entorno local equivalente: `python3 -m venv /tmp/vcolab && /tmp/vcolab/bin/pip install scikit-learn==1.6.1 numpy==2.4.6 pandas==2.2.3 matplotlib scipy statsmodels`. Con él se ejecutan los cuadernos del repositorio y se comparan con la guía (`/tmp/runnb.py`, `/tmp/cmp16.py`).
- **fallo-maquina**: corregidas las cifras del Gradient Boosting (ver arriba).
- **fallos-planchas-acero**: con `class_weight="balanced"` el efecto de los pesos casi desaparece con la 1.6.1 (F1 0,81→0,82, pastry 50→50, otros_fallos 84→87); el texto, el test, los ejercicios, la ficha y la imagen del paso 8 ya lo reflejan, con aviso de que con la 1.9 el efecto era mayor. Paso 9: 71,4→71,5. Paso 10: probabilidades 65/12/9/7 %.
- **fallos-semiconductores**: paso 8 con Random Forest AUC 0,511 y Gradient Boosting 0,614.
- **calidad-vino**: sin diferencias con el entorno de Colab.
- **estado-circuito-hidraulico**: con la 1.6.1 la validación por configuraciones da válvula 69,3 % (antes 73,8), bomba 99,4 % (99,6), acumulador 77,9 % (78,3); paso 9: estables 71,8 % (77,0), inestables 68,0 % (72,1). Texto, tablas, tests, ficha e imágenes actualizados (`p3/audit_fixes10.py`, `p3/propaga.py`).
- **enfriador-hidraulico-binario**: Random Forest 99,2 % con 10 falsas alarmas y 7 no detectados (antes 99,3 %, 8 y 7).
- **ruido-perfil-aerodinamico** (pasos 7 a 9): árbol sin límite RMSE 2,424 y R² 0,883 (antes 2,312 y 0,893); validación por configuración del Random Forest 2,792 ± 0,470 (antes 2,722 ± 0,616); importancias y tramos con cambios de milésimas; la cifra «unos 2,7 dB» pasa a «unos 2,8 dB». Cambios por la versión de scikit-learn (árboles).
- **emisiones-turbina-gas**: paso 6 (submuestra 0,5: 10,76 y 10,64; 125 árboles) y paso 9 (AT 5,12). El resto coincide.
- **bateria-nasa**: coincide salvo los grados 6, 7 y 8 del paso 7. Con numpy 2.4.6 el RMSE futuro del grado 8 es 2,025 Ah (con otra versión salía 18,99). Son cifras inestables por mal condicionamiento; **conviene que Pedro ejecute el paso 7 en Colab para confirmarlas**.
- **demanda-electrica** y **motor-nasa**: no se pudieron ejecutar aquí (demanda necesita `holidays` y `!pip`; motor necesita los datos de la NASA, que no están en el repositorio).
- Pendiente de comparar: actividad-movil, linea-base-anomalias e iris (ejecuciones lentas en curso).

### 15-12-2026 · Actividad del móvil y línea base de anomalías (entorno de Colab: scikit-learn 1.6.1, numpy 2.4.6, pandas 2.2.3)
- Actividad del móvil: Gradient Boosting 90,6 % / 0,904 (paso 5); por personas 92,7 %, diferencia 6,1 pt (paso 7); mínima 73,8 %, máxima 99,4 %, 12 de 30 por debajo del 90 % y 11 de 30 por encima del 95 % (paso 8); curva de aprendizaje 75,7 / 84,6 / 84,0 / 89,3 / 87,6 / 90,6 %, sensores 87,4 / 76,0 / 90,6 % (paso 9). Random Forest y logística sin cambios. El texto fijo del informe (paso 10) pasa a 73,8 % - 99,4 %.
- Línea base de anomalías: clasificador de cuatro estados por archivos 89,6 % (antes 91,5 %); al azar 99,5 % igual.
- Iris: todo igual. Demanda y motor NASA: aún no se pueden ejecutar aquí (necesitan `holidays` y los datos de la NASA).
- Los generadores `p3/genc*`/`feedsc*` de estos dos proyectos solo se actualizaron en la cifra de anomalías; la fuente válida es `ayuda.json`.

### 15-12-2026 · Confirmado en Colab por Pedro
- Batería NASA, paso 7 (grados 1 a 8): tabla idéntica a la guía, incluidos los grados 7 y 8 que dependían de la versión de numpy.
- Planchas de acero, paso 8: RF sin pesos 79,7 % / F1 0,81; con pesos 80,5 % / 0,82; recall pastry 50 %, otros_fallos 87 %, bumps 68 %. Coincide con la guía corregida (con scikit-learn 1.9 pastry salía 81 %).
- Pendiente de confirmar en Colab: semiconductores y circuito (paso 8), enfriador, ruido, turbina, actividad y anomalías. Sin poder ejecutar aquí: demanda y motor NASA.

### 15-12-2026 · Segunda tanda confirmada en Colab por Pedro
- Circuito hidráulico, paso 8: línea base / al azar / por configuraciones: enfriador 66,4/99,9/99,2; válvula 51,0/98,5/69,3 (29,2 pt); bomba 55,4/99,8/99,4; acumulador 72,8/99,5/77,9 (21,5 pt). Idéntico a la guía.
- Semiconductores, paso 8: logística 0,596 / 0,620 (20 mejores), RF 0,511, GB 0,614, azar 0,500. Idéntico a la guía.
- Seis proyectos seguidos coinciden con el entorno de verificación (vino, máquina, batería, planchas, circuito, semiconductores). Eso apoya, sin probarlo, que enfriador, ruido, turbina, actividad y anomalías también coinciden.

### 15-12-2026 · Versión de librerías en los cuadernos (decidido con Pedro)
- No se fija `pip install`: fijar numpy o pandas distintos de los que Colab ya tiene cargados suele pedir reiniciar el entorno (no probado aquí) y, hoy, no aporta nada porque Colab ya trae 1.6.1 / 2.4.6 / 2.2.3.
- En su lugar, 14 cuadernos llevan tras el título una celda que compara las versiones con las de la guía y avisa si difieren. La ficha de cada uno anota la versión en «Reproducibilidad».
- Aviso: con esa celda nueva los índices de celda de los cuadernos se desplazan +2 (afecta a los scripts de regeneración de imágenes de `/tmp`, no a la web).
- Criterio acordado: enfriador, ruido, turbina, actividad y anomalías constan como «verificados con entorno equivalente», no «confirmados en Colab».

### 16-12-2026 · Nuevo: mlp-digitos (redes neuronales, básico)
- Datos: copia de scikit-learn (load_digits) del conjunto de prueba de la UCI nº 80, 1.797 imágenes; licencia CC BY 4.0 comprobada en la ficha de la UCI (WebFetch, copia del 14-12-2026), DOI 10.24432/C50P49.
- Cifras de scikit-learn (logística 95,8 %, Random Forest 96,7 %, vecinos k=3 98,6 %, SVM 99,2 %, más frecuente 10,0 %): idénticas con scikit-learn 1.9.1 y con 1.6.1 (entorno de Colab).
- Cifras de las redes: rangos de 6 semillas (0 a 5) con Keras 3.16 / TensorFlow 2.22 en el entorno de verificación; la semilla 0 se reproduce exactamente al repetirla. Pendiente de confirmar en Colab (la versión de Keras puede dar otras décimas): por eso la guía y los tests usan rangos.
- Hallazgos que cambiaron el guion: escalar no cambia el resultado de forma medible (los rangos se solapan); la parada temprana casi no actúa (3 de 6 ejecuciones llegan a 200 épocas); la SVM y los vecinos igualan o superan a todas las redes; con ruido al azar la red contesta con 100 % de confianza en las 6 ejecuciones.
- Ejercicios medidos con 3 semillas: 20 épocas fijas (95,3 a 96,7 %) frente a parada temprana (97,5 a 98,1 %); Dropout 0,3 (entrenamiento 98,9 %, prueba 97,5 a 98,3 %). Sin medir: otro k o C, ruido en el entrenamiento, conjunto completo por personas.
- Límite sin medir: el reparto al azar puede poner a la misma persona en entrenamiento y en prueba; el conjunto no trae identificador de persona.
- Colab: por ejecutar. Pedir a Pedro las salidas de los pasos 5 a 10.

### 16-12-2026 · mlp-digitos: confirmado en Colab por Pedro (pasos 5 a 10)
- Idéntico: los cinco modelos de scikit-learn (10,0 / 95,8 / 96,7 / 98,6 / 99,2 %), los 4.810 parámetros, las exactitudes por tamaño en el orden de magnitud esperado y 8 fallos de 360.
- Dentro de los rangos de las 6 semillas: sin escalar 96,4 %, entre 0 y 1 97,5 %, estandarizada 97,5 %, parada temprana 97,8 %, validación 95,4 %, ruido: dígito 2 con 100 % de confianza.
- Fuera de rango por una época: la parada llegó a la época 139 (mejor 129); el rango medido era 140 a 200. La guía pasa a «entre 139 y 200 (7 ejecuciones)».
- Los cuatro tamaños dieron 97,8 % en Colab, lo que refuerza que no se distinguen entre sí.

## mlp-circuito-hidraulico (16-12-2026)
- Redes: Keras 3.16 / TensorFlow 2.22 (CPU) en el entorno equivalente a Colab (scikit-learn 1.6.1, numpy 2.4.6, pandas 2.2.3). Semilla 0 = salida de la guía; semillas 0-3 medidas en un entorno con scikit-learn 1.9.1 (solo cambia el resultado de los modelos de scikit-learn, no el escalador ni GroupKFold): rangos de las redes de esas 4 ejecuciones.
- Hallazgo: las cifras de la logística y del Random Forest dependen de la versión de scikit-learn (RF válvula 73,5 % con 1.9.1 y 69,9 % con 1.6.1). Las cifras de la guía son las de 1.6.1.
- Hallazgo: un único reparto de 29 configuraciones de prueba daba resultados muy inestables (válvula 37-82 %); por eso se usa validación cruzada por configuraciones. Con cinco repartos distintos de las configuraciones, la logística da válvula 57,5-72,6 % y acumulador 74,8-84,4 %.
- La ficha de la UCI nº 447 no indica licencia (consultado el 16-12-2026 en la API de la UCI): se cita a los autores y la licencia queda como no verificada.
- Pendiente: confirmación en Colab (pasos 5-10).

## lstm-vida-util (17-12-2026)
- Entorno equivalente a Colab (scikit-learn 1.6.1, numpy 2.4.6, pandas 2.2.3) con Keras 3.16 / TensorFlow 2.22 (CPU). Semilla 0 = salida de la guía; semillas 0-4 para los rangos de la LSTM y del control sin memoria (paso 9); semillas 0-4 también en los pasos 7 y 8.
- Resultado clave: una red sin memoria con las mismas 30 lecturas rinde parecido a la LSTM (13,63-14,78 frente a 13,47-15,08 de RMSE); la ventaja sobre el Random Forest con la misma ventana queda fuera del ruido en 1 de 5 semillas (LSTM) y 3 de 5 (sin memoria). Lo que ayuda es mirar 30 ciclos: el bosque pasa de 19,97 a 16,54 al pasar de 10 a 30.
- El bosque depende de la versión de scikit-learn (19,97 con 1.6.1).
- Descubierto durante la revisión: el intervalo por bootstrap calculado solo con la semilla 0 (la mejor de las cinco) favorecía a la LSTM; se calcula con cada semilla.
- La ficha de la NASA (catalog.data.gov, consultada el 17-12-2026) no indica licencia; pide citar a Saxena, Goebel, Simon y Eklund (2008).
- Pendiente: confirmación en Colab (pasos 6-10).

### lstm-vida-util — confirmación en Colab (17-12-2026)
- Confirmados con la salida de Colab: paso 6 (tabla de bosques: 41,94 / 20,58 / 19,97 / 16,54, idéntica), paso 7, paso 8 y paso 10. Paso 9 (tabla por semillas): pendiente de pegar.
- Diferencias frente a mis pruebas (red dependiente de semilla y entorno) y ya reflejadas en la guía como rangos: épocas 18–28 (Colab 28), mejor época 10–20 (Colab 20), error de validación mínimo 148–179 (Colab 178,8), RMSE sin parar 15,54–17,95 (Colab 17,16), motores con predicción tarde 57–67 % (Colab 57 %), RMSE LSTM semilla 0: 13,47 mío / 13,69 Colab.
- Intervalo frente al bosque de 30 ciclos: la LSTM queda fuera del ruido en 1 de 5 semillas (mis pruebas) y en 2 de 5 (Colab); la red sin memoria, en 3 de 5 en ambos. Frente al bosque de 10: 6,3 (2,2–10,2) en Colab y 6,5 (3,3–9,9) mío.
- Paso 9 confirmado en Colab (17-12-2026): LSTM ventana 30: 13,69 / 14,63 / 15,31 / 13,97 / 13,57; red sin memoria: 14,59 / 14,87 / 13,11 / 13,71 / 13,67; LSTM ventana 20: 15,56 / 17,20 / 16,61; ventana 10: 17,46 / 17,66 / 17,85. Rangos de la guía = unión de mis pruebas y Colab (LSTM 13,47–15,31; sin memoria 13,11–14,87; w20 15,56–17,67; w10 17,46–18,26). En Colab la LSTM gana a la red sin memoria en 3 de 5 semillas; medias 14,23 y 13,99.

### lstm-vida-util: tercera ejecución en Colab (26-12-2026, Keras 3.15.1)
- Idénticos a las anteriores: pasos 2, 3, 4 y 6 (41,94 / 20,58 / 19,97 / 16,54), red sin memoria fuera del ruido en 3 de 5 semillas, 6,3 (2,2 a 10,2) frente al bosque de 10 ciclos, LSTM fuera del ruido en 2 de 5 semillas.
- Las redes NO se repiten entre sesiones de Colab: LSTM semilla 0 = 13,72 (antes 13,69 en Colab y 13,47 mío); «60 épocas sin parar» = 15,77 (antes 17,16 y 17,07); motor 34 estimado = 3 ciclos (antes 2 en Colab y 10 mío).
- Fuera de los rangos publicados en la guía: motores con predicción tarde 56 % (guía 57–67 %); ventaja de la LSTM sobre el bosque de 30 ciclos hasta 3,2 (guía 1,2 a 3,1); RMSE de la LSTM con cinco semillas desde 13,3 (guía 13,47–15,31; el informe da una sola decimal, hace falta el paso 9 de esta ejecución para el valor exacto).
- Paso 9 de esta ejecución: LSTM ventana 30 = 13,72 / 14,76 / 14,93 / 14,00 / 13,33; red sin memoria = 14,59 / 14,87 / 13,11 / 13,71 / 13,67 (idéntica a la del 17-12: el MLP se repite entre sesiones, la LSTM no); ventana 20 = 15,51 / 17,20 / 16,62; ventana 10 = 17,46 / 17,66 / 17,85 (idéntica a la del 17-12).
- Rangos de la guía ampliados el 26-12-2026 a la unión de los tres entornos: RMSE LSTM 13,33–15,31; ventana 20 de 15,51 a 17,67; predice tarde 56–67 %; ventaja sobre el bosque de 30 ciclos 1,2 a 3,2; MAE 10,16–11,48; semilla 0 en Colab 13,69 o 13,72.
- Pasos 5, 7 y 8 de esta ejecución: paso 5 idéntico (17.731 secuencias; 14.115 de 80 motores para ajustar, 3.616 de 20 para validar); paso 7: 28 épocas, LSTM 13,72 / MAE 10,16 / NASA 313 / tarde 56 %; paso 8: mejor época 20 de 28, sin parar 15,77 / 11,64 / 474 / 57 %, validación mínima 181,9 y final 245,2. Dentro de los rangos: épocas 18–28, mejor época 10–20, RMSE sin parar. Fuera y ampliados: validación mínima 148–182 (antes 148–179) y validación al final 245–268 (antes 246–268).
- Con esto los pasos 2–10 de lstm-vida-util están comparados con tres entornos; los rangos de la guía son la unión de los tres. Decisión: no se reescribe el enfoque de rangos en los demás proyectos de redes; si una sesión nueva se sale, se amplía el rango y se anota aquí con la fecha.

## autoencoder-hidraulico (18-12-2026)
- Medido en mi entorno (python 3.13, scikit-learn 1.6.1, numpy 2.4.6, pandas 2.2.3, keras 3.16.0), semillas 0, 1 y 2. Pasos 2–10 reproducibles; todas las cifras de la guía salen de `p3/salidas_nn5.json`. Los pasos 5, 7, 8, 9 y 10 se repitieron dos veces con salidas idénticas (determinista con semilla).
- Correcciones antes de entregar: (1) la parada temprana no se activaba con 100 épocas (la validación seguía bajando), por lo que el paso 8 pasó a comparar 20/100/300 épocas; (2) el informe atribuía al autoencoder lo que lograban PCA y Mahalanobis; ahora nombra el mejor detector de cada componente; (3) la causa del umbral del 21,5 % de falsas alarmas se presenta como explicación probable no comprobada.
- Resultado principal: el autoencoder no supera en más de 0,01 al mejor detector sencillo en ningún componente; en la válvula queda por debajo del azar (0,42–0,48). No se ha investigado el motivo.
- Colab pasos 2–10 comparados el 19-12-2026.
- Colab (18 y 19-12-2026, pasos 2–10): pasos 2, 3, 4 y 5 idénticos a mis pruebas. Redes distintas por entorno (la misma semilla da otros resultados): paso 7 p95 detecta 88,8 % con 22,3 % de falsas alarmas (mío 90,0/21,5); p99 22,6/10,4 (mío 26,8/4,0); trampa 99,4/24,5 (mío 99,2/13,0). Paso 8 AUC 20/100/300 épocas: 0,792/0,855/0,934 (mío 0,803/0,931/0,934). Paso 9 autoencoder por semilla, cuello 8: 0,854/0,931/0,883. Paso 10 autoencoder: 0,998/0,460/0,889/0,713 (rangos 0,44–0,49, 0,85–0,93, 0,70–0,73); detectores sencillos idénticos.
- Corregido tras Colab: la afirmación «de 100 a 300 épocas el AUC apenas cambia» era cierta solo en mi entorno (en Colab 0,855→0,934); los rangos de los pasos 7–10 se ampliaron a la unión de ambos entornos. Las conclusiones principales no cambian: el autoencoder no supera en más de 0,01 al mejor detector sencillo en ningún componente, queda por debajo del azar en la válvula, el PCA supera al autoencoder con cuello 8 y 12, y el percentil 95 da cuatro veces más falsas alarmas de las esperadas.
- Paso 6 confirmado en Colab (19-12-2026): 857 parámetros; AUC del enfriador por ronda 0,99 / 1,0 / 1,0 / 1,0 / 1,0, media 0,998, igual que Mahalanobis. Con esto los pasos 2–10 de autoencoder-hidraulico están comparados con Colab.

## temperatura-series-jena (19-12-2026)
- Datos: jena_climate_2009_2016.csv.zip (servidor de TensorFlow, 420.551 filas) aportado por Pedro; ni el Instituto Max Planck ni TensorFlow indican licencia para los datos (la documentación de la estación dice solo «libremente disponibles»). No se redistribuyen: el cuaderno los descarga.
- Medido en mi entorno (python 3.13, scikit-learn 1.6.1, numpy 2.4.6, pandas 2.2.3, keras 3.16.0), semillas 0, 1 y 2; todas las cifras de la guía salen de `p3/salidas_nn6.json` y el paso 10 se reejecutó con salidas idénticas en lo determinista. Auditoría: 327 filas repetidas, 18/20 filas con -9999 (13-7-2015, 3 horas), reloj retrocede 2 veces, 5 huecos (el mayor, 3 días 2 h 20 min).
- Resultado: persistencia 2,468 °C, regresión lineal 2,228, árboles 2,231, MLP 2,368–2,416 (no mejora a la lineal), GRU 2,110–2,125; ventaja GRU frente a lineal +0,10 a +0,12 °C con intervalo por bloques de una semana por encima de 0 en 3 de 3 semillas; GRU gana en 10 de 12 meses; ventanas de 24/48/96 horas: 2,08–2,13 sin diferencia clara.
- Corrección antes de entregar: la tabla final agregaba mal el MLP y la GRU (media de predicciones, no de métricas); ahora es la media de las métricas de cada semilla.
- Colab (19-12-2026), pasos 2–10 comparados: auditoría, limpieza, correlaciones, ventanas y reparto, y las líneas base (persistencia 2,468, Ridge 2,228, árboles 2,231) salen idénticos. Redes (misma semilla, otro entorno): MLP 2,340/2,419/2,429 (media 2,396) frente a 2,368/2,398/2,416 (mi entorno); GRU 2,109/2,112/2,096 (media 2,106, RMSE 2,720) frente a 2,110/2,125/2,111 (2,115). Ventaja GRU sobre la lineal en Colab +0,118/+0,116/+0,132 con intervalos por encima de 0 en 3 de 3 semillas (mi entorno: 3 de 3). Meses: la lineal gana en marzo (1,62 frente a 1,65) y abril (2,09 frente a 2,26); GRU gana en 10 de 12 en ambos. Ventanas 24/48/96 h: 2,104–2,141 / 2,109–2,125 / 2,082–2,118 en la unión de ambos entornos. Guía y ficha actualizadas a los rangos de la unión (GRU 2,10–2,13; MLP 2,34–2,43; ventaja 0,10–0,13 °C).
- Sigue sin comprobar: causa de las filas repetidas (hipótesis), licencia de los datos (no indicada por la fuente), otros años u horizontes distintos de 24 h.

## cnn-defectos-acero (19-12-2026) · construido; resultados de Colab pegados por Pedro (bosque con HOG 90,2 %; CNN sin aumento 92,5 %, con aumento 93,2 %; 357 imágenes de prueba)
- Datos: NEU-CLS (figshare, copia de Weilin Cao; autores originales Kechen Song y Yunhui Yan). Licencia CC BY 4.0 leída en la ficha de figshare por Pedro. La web de los autores no indica licencia formal y solo pide citar: la redistribución depende de que quien subió la copia pudiera licenciarla. Riesgo conocido; El zip original (27.316.154 bytes, 26,05 MiB como en figshare) superaba el límite de 25 MB de la subida por navegador de GitHub, así que se aloja en dos partes por clase (neu-cls-parte1.zip 15,5 MB con crazing, inclusion y patches; neu-cls-parte2.zip 12,0 MB con el resto). Comprobado por md5 que las 3.600 imágenes y etiquetas son idénticas a las del original; se omiten solo 2 archivos labels.cache. Con las partes, los pasos prep a 6 dan salidas idénticas a la ejecución anterior. Para no alojar los datos basta cambiar BASE en el paso 2.
- Auditoría medida: 1.800 imágenes 200×200, 300 por clase; 1 pareja idéntica (patches_101 / patches_105); 11 imágenes con otra casi idéntica (distancia < 0,02 en miniatura 20×20); 123 imágenes con alguna caja de otra clase en las etiquetas (causa sin comprobar); el «valid» del zip son 30 imágenes (5 por clase), inútil para medir.
- Reparto: StratifiedGroupKFold(5) por grupos de casi idénticas; entrenamiento 1.239, validación 204, prueba 357 (58–61 por clase); assert de que ningún grupo está en dos conjuntos.
- Resultados (mi entorno; Keras 3.16, sklearn 1.6.1; dos ejecuciones completas dieron salidas idénticas, salvo el informe, que cambió a propósito): mayoría 16,2 %; logística píxeles 40,3 %; bosque píxeles 73,1 %; logística HOG 80,4 %; bosque HOG 90,2 %; CNN sin aumento 89,9/95,0/93,6 (media 92,8 %); CNN con aumento 91,9/92,7/95,5 (media 93,4 %; 25.574 pesos). Brillo y contraste solos: 68,3 %.
- Ventaja CNN − bosque con HOG: +1,7 / +2,5 / +5,3 puntos, fuera del ruido en 1 de 3 semillas; cinco repartos, una semilla: bosque 88,8 % de media, CNN 92,9 %, la CNN gana en 5 de 5.
- Iluminación (prueba modificada): bosque HOG 90,2 / 90,2 / 77,6 / 84,3 % y CNN 77,6 / 91,9 / 75,4 / 61,9 % para brillo ×0,7 / sin cambio / ×1,3 / +0,15. No se ha investigado por qué ×1,3 perjudica al bosque (hipótesis: saturación; sin comprobar).
- Sin comprobar: Colab (pendiente), causa del brillo distinto por clase, cajas de otra clase, otras semillas/repartos para el aumento de datos, ejercicios a–d del informe (marcados «no medido»).
- Colab (20-12-2026), pasos 2–10 comparados con mi entorno. Idénticos: pasos 2, 3, 4 y 6 (1.800 imágenes, 11 casi idénticas, 123 cajas de otra clase, 1.793 grupos, 1.239/204/357, brillo 68,3 %, bosque HOG 90,2 %). Paso 5: logística con píxeles 40,1 % (mi entorno 40,3 %). Redes (misma semilla, otro entorno): CNN con aumento 95,0/90,2/94,4 % (épocas 100/51/58; media 93,2 %) frente a 91,9/92,7/95,5 % (62/55/91; 93,4 %); sin aumento 94,1/90,5/93,0 % (media 92,5 %) frente a 89,9/95,0/93,6 % (92,8 %). Ventaja sobre el bosque HOG en Colab +4,8/0,0/+4,2 (fuera del ruido en 2 de 3; en mi entorno 1 de 3); cinco repartos: CNN 94,6 % de media frente a 92,9 % mío, gana en 5 de 5 en ambos. Superficies picadas 49 de 58 (mío 44). Brillo (bosque / CNN): ×0,7 90,2/77,9; sin cambio 90,2/95,0; ×1,3 77,6/81,0; +0,15 84,3/68,1 (mío CNN 77,6/91,9/75,4/61,9). Guía y ficha con los rangos de la unión de ambos entornos.
- Matiz que sale de Colab: con ×1,3 la CNN y el bosque quedan parecidos; la CNN pierde más solo con ×0,7 y +0,15 (la guía ya lo dice así). En Colab una red llegó al tope de 100 épocas sin parada temprana; no se ha comprobado si más épocas mejoran. La misma semilla da hasta 5 puntos de diferencia entre entornos, así que ninguna comparación con una sola semilla es fiable.

## cnn-espectrogramas-rodamientos (20-12-2026) · construido; pendiente de Colab
- Datos: CWRU Bearing Data Center, 40 archivos .mat (sensor del lado del motor). CWRU no indica licencia ni condiciones de uso en las páginas revisadas (09/12/2026): no se redistribuye ningún dato; el cuaderno descarga los .mat de su web. El `.npz` de ventanas que generó Pedro con `preparar-espectrogramas-rodamientos.ipynb` se usó solo para ejecutar en mi entorno (md5 comprobado) y no va al repositorio.
- Auditoría medida: 2.421 ventanas de 2.048 muestras, sin valores perdidos, rango ±6,65; normal 296 (4 archivos: 119 con 0 hp y 59 con cada otra carga); cada fallo 177-178 por carga (12 archivos por fallo); de 59 a 119 ventanas por archivo; recuentos idénticos a rodamientos-cwru.csv.
- Reparto: una carga entera fuera como prueba (0, 1, 2 o 3 hp), la carga siguiente como validación y las otras dos como entrenamiento; assert de que ningún archivo está en dos conjuntos.
- Resultados (mi entorno; sklearn 1.6.1, numpy 2.4.6, Keras 3.16; tres ejecuciones completas dieron salidas idénticas, salvo el informe y la posición de las leyendas, que cambiaron a propósito): clase más común 29,3 % de media; logística 12 medidas 91,5 % (peor carga 72,9 %); bosque 12 medidas 92,7 % (75,5 %); bosque con el espectrograma 95,0 % (80,2 %); CNN, media de 3 semillas, 96,3 % (90,5 %).
- La CNN supera al mejor bosque solo con 0 hp (+10,3 puntos); con 1, 2 y 3 hp pierde (-3,9, -0,5, -0,7). La diferencia de medias (+1,3) viene entera de la carga de 0 hp. La guía y el informe lo dicen así (la primera versión del informe decía «la red aporta +1,3 puntos», que se corrigió).
- Trampa medida: con ventanas al azar, bosque 99,4 % (12 medidas) y 99,8 % (espectrograma); 40 de 40 archivos están en entrenamiento y prueba.
- Nivel de vibración: un bosque con solo el RMS acierta 78,5 % de media; al restar a cada espectrograma su nivel medio, la CNN baja del 96,3 % al 89,7 % y el bosque del 95,0 % al 94,2 %. No se ha investigado por qué baja tanto con 0 y 3 hp (la parada temprana corta pronto con 3 hp sin nivel, 13-18 épocas).
- Archivos con al menos el 90 % de sus ventanas bien (de 40): bosque con el espectrograma 38, CNN (semilla 0) 35, bosque con 12 medidas 35. Con 0 hp el bosque con el espectrograma no acierta ninguna de las 119 ventanas normales (un solo archivo, el 97); la CNN las acierta todas pero confunde 26 de pista interior con pista exterior y 13 de bola con pista exterior.
- Auditoría de cifras (audit_cifras.py): una sola alerta, «unos 25.500» pesos en una respuesta de test (valor exacto 25.508, redondeo declarado).
- Sin comprobar: Colab (pendiente; las redes difieren de un entorno a otro, los rangos finales serán la unión), causa de la dependencia del nivel, por qué falla el normal con 0 hp en el bosque del espectrograma, otros diámetros de defecto como prueba, otros tamaños de ventana, sensor del ventilador, ejercicios a–d del informe (marcados «no medido»).

- 21-12-2026, estado-circuito-hidraulico en Colab, pasos 5 a 10: las seis salidas (exactitud, falsas alarmas y no detectados por componente; sensores más usados; estados de válvula, bomba y acumulador con recall; validación al azar frente a por configuraciones; estables frente a inestables y curva por número de configuraciones; ciclo nº 1500) coinciden con la guía sin ninguna diferencia, incluidas las desviaciones del paso 9. Esto NO es el proyecto mlp-circuito-hidraulico (red neuronal), que sigue pendiente de Colab en los pasos 5 a 10.

## mlp-circuito-hidraulico: Colab pasos 5 a 10 (21-12-2026)
- Idénticos a la guía: línea base, regresión logística y Random Forest (paso 5: mismas exactitudes, falsas alarmas y no detectados, incluido el bosque del acumulador 240 / 249), resumen de la red (1.172 parámetros) y las medias de la línea base (61,4 %), la logística (87,2 %) y el bosque (86,6 %).
- Redes (una ejecución en Colab frente a la de la guía): sin escalar 60,1 % de media (guía 62,5 %; enfriador 91,5, válvula 43,1, bomba 54,8, acumulador 51,1 %); escalada 85,0 % (85,7 %; válvula 61,6, acumulador 79,7 %); parada temprana 86,8 % (86,1 %; mejor época 297 de 300; error de ajuste 0,0635 y de validación 0,1814); tamaños 82,4 / 85,0 / 87,2 % (82,8 / 85,7 / 88,0); válvula por configuraciones / al azar 61,6 / 80,8 % (67,9 / 81,0); acumulador 79,7 / 90,9 % (76,8 / 90,4); ciclo de ejemplo: válvula 78,5 % (81,2) y acumulador 0,1 % (0,0).
- Frente a los rangos de mis 5 ejecuciones, quedaban fuera: sin escalar media 60,1 (rango 62,5-77,5), válvula 43,1 y acumulador 51,1; escalada: válvula 61,6 (65,3-69,8) y acumulador 79,7 (72,5-77,0); red pequeña 82,4 (82,6-84,0); válvula por configuraciones 61,6 y al azar 80,8 (81,0-82,3). Los rangos de la guía y de la ficha se han ampliado a la unión de 6 ejecuciones.
- El orden cambia una décima: en Colab la red con parada temprana (86,8 %) supera al bosque (86,6 %) pero no a la logística (87,2 %); la conclusión («no supera de forma consistente») se mantiene.
- Colab, pasos 2 a 4 (21-12-2026): idénticos a la guía, cifra a cifra (2.205 ciclos, 17 sensores, 144 configuraciones, porcentajes de degradados 66,4 / 49,0 / 44,6 / 72,8 %, medias y desviaciones de los 17 sensores, 0 filas repetidas, las cinco rondas con 437-446 ciclos de prueba y 22, 23, 23, 38 y 38 configuraciones). No se han comparado los gráficos.
- Colab, informe final (21-12-2026): mismas frases que la guía con las cifras de la ejecución de Colab (red con parada temprana 86,8 %, enfriador 99,9 %, bomba 98,3 %, válvula 73,3 %, acumulador 75,6 %; sin escalar 60,1 % y bomba 54,8 %); los límites con la logística y cinco repartos (válvula 57,5-72,6 %, acumulador 74,8-84,4 %) coinciden. Los rangos escritos a mano en los ejercicios a, b, c y d se han ampliado a 6 ejecuciones (84,7-86,5 %; válvula 62-70 % frente a 81-82 %; acumulador 72-80 % frente a 90-92 %; red de 8 neuronas 82,4-84,0 %; válvula 62-74 %), también en el cuaderno.
- Sin comprobar: ejercicios del informe (medidos solo en mi entorno); gráficos en Colab.

## cnn-espectrogramas-rodamientos — comparación con Colab (22-12-2026)
- Entorno Colab: scikit-learn 1.6.1, numpy 2.4.6, pandas 2.2.3, Keras 3.x. Pasos 2–10 e informe ejecutados y comparados.
- **Idéntico en ambos entornos (modelos clásicos):** auditoría, reparto, línea base, logística, bosque con 12 medidas, bosque con espectrograma, bosque sin nivel, reparto aleatorio, solo RMS, ficheros por modelo clásico.
- **Distinto (redes, como era de esperar):** CNN por carga (mi entorno 90,5/95,9/99,5/99,3 → media 96,3 %; Colab 93,0/97,2/99,7/97,4 → media 96,8 %); F1 macro 0,967 frente a 0,972; ficheros con ≥ 90 % de ventanas bien: 35 frente a 37 de 40; épocas 19–59.
- **Hallazgo que corrige la guía:** al quitar el nivel de vibración la CNN cae con 0 hp en los dos entornos (90,5→79,8 y 93,0→80,3), pero con 3 hp no es estable (99,3→79,9 en el mío; 97,4→96,4 en Colab). La media baja de 96,3–96,8 a 89,7–94,0 %. La guía afirma la dependencia solo para 0 hp y marca 3 hp como inestable.
- Las confusiones de la carga 0 hp dependen de la semilla y del entorno; la guía lo dice. La CNN gana al mejor bosque en 1 de 4 cargas en ambos; la ventaja media (+1,3 a +1,8) viene de 0 hp.
- Rangos de la guía = unión de ambos entornos. Línea del informe sobre el nivel reescrita con valores calculados. Auditoría de cifras: solo alertas por cifras del Colab y «unos 25.500» (exacto: 25.508).
- Pendiente: nada de este proyecto. Los datos CWRU no se redistribuyen (sin licencia declarada).

## estado-circuito-hidraulico: Colab pasos 2 a 4 e informe final (23-12-2026)
- Idénticos a la guía, cifra a cifra: forma de la tabla (2.205 × 22, 17 sensores), 0 vacíos y 0 repetidas, recuento de estados de los cuatro componentes, porcentajes de degradados (66,4 / 49,0 / 44,6 / 72,8 %), 144 configuraciones, 756 ciclos estables y 1.449 inestables; tres sensores más correlacionados por componente (CE 0,96; SE 0,24; SE 0,48; EPS1 0,32) y PS1 según estado de la válvula (161,41 / 161,21 / 161,24 / 159,72); reparto 1.666 ciclos de 115 configuraciones frente a 539 de 29, sin repetir; líneas base 84,8 / 37,1 / 71,2 / 77,4 %.
- Informe final igual que la guía: 80,3 % frente a 37,1 %, recall 85 %, 1,4 % en el estado 90 de la válvula, 54 de 106 errores, entrenamiento 100,0 % frente a 80,3 %, 0,19 % por caso. Son modelos clásicos, sin diferencia entre entornos.
- Sin comparar: gráficos; ejercicios del informe (los marcados «A comprobar» no tienen cifra propia salvo árbol 49 %, logística 76,1 % y línea base 77,4 %).
- Con esto el proyecto queda verificado en salidas de los pasos 2 a 10 e informe.

## Limpieza de datos: piloto en tres proyectos (23-12-2026) — pendiente de Colab
- Proyectos: potencia-central-regresion-simple (básico), potencia-central-regresion-multiple (medio), fallos-semiconductores (avanzado). Sección «Extra · Limpieza» en el cuaderno (antes del diagnóstico) y en la guía (último apartado del paso 10). No cambia ningún paso 1–10 ni sus cifras.
- Medido en mi entorno con los CSV del repositorio (modelos clásicos: salidas idénticas en cualquier entorno). Cada cifra de la guía se verifica por código contra la salida (`p3/limpieza_guia.py`).
- Básico: 51 repetidas (0,53 %); R² de la prueba 0,8994 con ellas y 0,8983 sin ellas (200 repartos, ±0,0042); 18 de 1.914 filas de prueba con copia en el entrenamiento.
- Medio: 41 repetidas; atípicos 88 (presión) y 12 (humedad); R² 0,9289 / 0,9285 / 0,9289 (con todo / sin repetidas / sin atípicos del entrenamiento), MAE 3,624 / 3,624 / 3,625; escalar no cambia el R² (0,930105).
- Avanzado (471 lotes de prueba, 26 fallos): A 0,596; no escalar 0,463 (−0,133, IC −0,228 a −0,042); rellenar con 0, constantes y preparar con el futuro sin etiquetas no se distinguen del ruido; 20 mejores sensores 0,620 frente a 0,701 si se eligen mirando el futuro (+0,082, IC +0,034 a +0,131).
- Corrección durante el piloto: mi hipótesis inicial («preparar con el futuro infla el resultado») NO se cumplió para medianas y escala sin etiquetas (−0,040, dentro del ruido); la fuga que sí infla es la de elegir sensores con las etiquetas del futuro. El texto está escrito con lo medido.
- Colab (23-12-2026): Pedro ejecutó los tres cuadernos y confirma que las salidas de la sección coinciden con la guía (confirmación de palabra, sin pegar las salidas). Pendiente: opinión de Pedro sobre el formato. Los gráficos no se han añadido.

## Limpieza de datos: calidad-vino (24-12-2026) — confirmado en Colab el 28-12 (1.177 de 6.497 repetidas, 5.320 vinos, F1 del bosque 0,68 con y 0,47 sin repetidas, logística 0,37 y 0,38, 396 de 1.300 con copia: idéntico cifra a cifra)
- Sección «Extra · Limpieza» añadida (cuaderno y guía, paso 10). Medido en mi entorno, 40 repartos estratificados, F1 de la clase «bueno»: Random Forest 0,68 con repetidas y 0,47 sin ellas (+0,21, ruido ±0,03); regresión logística 0,37 y 0,38. Repetidas: 1.177 de 6.497 (18,1 %), quedan 5.320; 396 de 1.300 vinos de la prueba (30,5 %) tienen copia exacta en el entrenamiento (reparto 42, con repetidas).
- Coincide con la medición del 12-12 (bosque 0,47 → 0,68). El proyecto ya quitaba las repetidas en el paso 2; la sección enseña por qué.

## Limpieza de datos: hormigon-cemento y consumo-coche-peso (24-12-2026) — ambos confirmados en Colab el 28-12 (idéntico cifra a cifra; hormigón: 25 repetidas de 1.030, R² 0,2450 con y 0,2356 sin copias, 6 de 206 con copia completa)
- Sección «Extra · Limpieza» en cuaderno y guía (paso 10). Medido en mi entorno con 200 repartos.
- Hormigón: 25 filas copiadas de 1.030 (2,43 %, mirando las 9 columnas); R² 0,2450 (±0,0449) con ellas y 0,2356 (±0,0473) sin ellas (−0,0093, dentro del ruido); 6 de 206 ensayos de la prueba con copia completa en el entrenamiento. En 2 columnas (cemento y resistencia) habría más coincidencias; por eso se miran las 9.
- Coche: 0 copias en la tabla completa (6 coincidencias en las dos columnas del modelo); 6 vacíos en la potencia (columna no usada); R² 0,7737 (±0,0414) con todos y 0,7737 (±0,0406) sin atípicos del entrenamiento; MAE 1,371 / 1,365 L/100 km.
- Estas dos celdas usan las variables `entradas` y `salida` de los pasos anteriores del propio cuaderno; en Colab hay que ejecutar todo de arriba abajo.

## Limpieza de datos: iris-clasificacion y emisiones-turbina-gas (26-12-2026) — iris confirmado en Colab (27-12); emisiones-turbina-gas confirmado en Colab el 28-12 (36.733 filas, 7 repetidas de 2014, 478 humedades fuera de [0, 100], RMSE A 10,50 / 10,08, B 8,30 / 9,56: idéntico cifra a cifra)
- Iris (básico): 1 fila repetida de 150 (flores 101 y 142), 4 atípicos en el ancho del sépalo; acierto de k vecinos (k = 3) 95,0 % (±3,7 %) con la fila y 95,0 % (±3,5 %) sin ella (200 repartos); en el reparto de siempre las dos copias están en el entrenamiento.
- Emisiones (avanzado): 7 filas repetidas (todas de 2014), 478 humedades entre 100 y 100,2 %. RMSE en 2014 / 2015: Ridge (alfa = 100) escalado 10,50 / 10,08; sin escalar 8,30 / 9,56; escala con todos los años 10,53 / 10,09; sin repetidas 10,50 / 10,08; humedad recortada 10,50 / 10,08; Gradient Boosting 10,31 / 11,08 y sin repetidas 10,31 / 11,07. El Ridge sin escalar queda casi igual que la regresión lineal del paso 7 (9,56 frente a 9,58). Solo dos años de examen: sin intervalo.
- Las celdas de emisiones usan PROF, SUB y NARB del paso 6 del propio cuaderno (en Colab: ejecutar todo de arriba abajo); tarda varios minutos por los Gradient Boosting.

## Limpieza de datos, versión corta (26-12-2026)
Proyectos con tabla limpia: bateria-nasa, demanda-electrica, enfriador-hidraulico-binario, estado-circuito-hidraulico, fallo-maquina-clases-desequilibradas, fallos-planchas-acero, ruido-perfil-aerodinamico, actividad-movil, linea-base-anomalias.
- Medido en mi entorno: 0 vacíos, 0 repetidas, 0 constantes y 0 códigos −999 en los nueve. Los atípicos por IQR sí aparecen (de 1 a 61 columnas según el proyecto) y NO se quitan: no se ha medido su efecto.
- Cada cifra de la guía se comprueba por código contra la salida de la ejecución local.
- Colab 26-12-2026: fallos-planchas-acero coincide línea a línea (1941/28/27, 0/0/0/0, 15 de 25 columnas con atípicos, suma_luminosidad 399 filas 20,6 %). Versiones: scikit-learn 1.6.1, numpy 2.4.6, pandas 2.2.3, iguales a las de la guía.
- Colab 26-12-2026: bateria-nasa coincide línea a línea (841/4/4, 0/0/0/0, 3 de 4 columnas con atípicos, duracion_s 23 filas 2,7 %).
- Pendiente de confirmar en Colab (riesgo bajo): los otros siete (demanda-electrica, enfriador-hidraulico-binario, estado-circuito-hidraulico, fallo-maquina-clases-desequilibradas, ruido-perfil-aerodinamico, actividad-movil, linea-base-anomalias).

## motor-nasa: limpieza completa (26-12-2026)
- Medido en mi entorno (scikit-learn 1.6.1), 100 motores de prueba, RF con 3 semillas, intervalo del 95 % remuestreando motores: quitar constantes, no escalar y escalar con la prueba no cambian nada (RF 19,64; lineal 20,37). Escala propia de cada motor: RF 47,56 (+27,92; IC +21,99 a +33,59), lineal 39,48.
- La causa de la caída con la escala por motor es una hipótesis razonada, NO medida; así consta en la guía. Los atípicos no se han medido.
- Cada cifra de la guía se comprueba por código contra la salida local.
- Pendiente: que Pedro ejecute la celda en Colab (tarda 6-8 min) y compare.

## lstm-vida-util: limpieza, fuga entre ventanas (26-12-2026)
- Medido en mi entorno (scikit-learn 1.6.1, numpy 2.4.6, pandas 2.2.3, keras 3.16.0), 3 semillas. Tabla original: 0 vacíos, 0 repetidas, 100 de 100 motores sin huecos, 6 constantes.
- Validación por motores enteros: RMSE de validación 12,74 (12,18–13,22), de prueba 14,21, 20 épocas, 0 motores en ajuste y validación a la vez. Validación por ventanas al azar: 10,12 (9,14–11,74) en validación, 15,00 en prueba, 58 épocas, 100 motores en las dos partes.
- Lo medido con claridad: la validación al azar es optimista (2,6 ciclos mejor) y el hueco con la prueba pasa de 1,5 a 4,9 ciclos. La diferencia en la prueba (14,21 frente a 15,00) no se distingue del ruido de semilla. La causa de que la parada temprana no se active es una explicación razonada, no comprobada.
- Colab 26-12-2026: calidad de la tabla idéntica (20.631 / 100 motores / 0 / 0 / 100 de 100 / 6 constantes / 0). Reparto por motores: validación 12,85 (12,26–13,49), prueba 14,47, 21 épocas, 0 motores compartidos. Al azar: validación 9,28 (8,66–10,35), prueba 16,57, 60 épocas, 100 motores compartidos. El patrón coincide con el mío (la validación al azar es optimista y la parada temprana no se activa); la diferencia en la prueba fue mayor en Colab (+2,1 frente a +0,8). Texto de la guía ajustado: ya no dice que esa diferencia sea ruido en todos los entornos.

## temperatura-series-jena: limpieza (26-12-2026)
- Medido en mi entorno (scikit-learn 1.6.1, numpy 2.4.6, pandas 2.2.3), con el CSV de Jena aportado por Pedro. Regresión lineal: referencia 2,504 (validación) / 2,228 (prueba), igual que el paso 7. Sin quitar repetidas, sin ordenar y con escala de todos los años: idéntico. Sin cambiar -9999: validación 3,622, prueba 2,228 (el 13-7-2015 cae en la validación). Sin rellenar: 69.687 ventanas y 2,228; rellenando también los huecos largos: 70.057 ventanas y 2,213.
- Reparto al azar (3 semillas): regresión lineal validación 2,385 y 2016 2,231; árboles validación 2,015 y 2016 2,224 (cronológico: 2,433 y 2,231). Solo los árboles resultan optimistas con el reparto al azar (−0,209 frente a +0,203). Con la regresión lineal no. 2016 es un año más fácil que 2015, lo que confunde reparto y año; la explicación (los árboles memorizan vecinas) es razonada, no comprobada.
- No medido con la GRU.
- Pendiente: que Pedro ejecute las celdas en Colab (unos 2 min) y compare; el modelo lineal y los árboles deberían coincidir.
- 26-12-2026 (Colab de Pedro, motor-nasa): dio HTTP 503 «Backend.max_conn reached» al descargar desde GitHub, también en la celda de variantes, que descargaba el fichero de prueba cinco veces. Corregido: ahora se descarga una vez (el entrenamiento se reutiliza de la celda anterior). Salida local idéntica antes y después. Quitados además los avisos de pandas del paso 3. Pendiente: que Pedro ejecute las dos celdas y compare.
- Colab 26-12-2026 (Pedro), motor-nasa, celda de variantes: coincide cifra a cifra con mi ejecución local (lineal 20,37 en las cuatro primeras y 39,48 con escala por motor; RF medio 19,64 / 19,64 / 19,64 / 19,63 / 47,56; diferencias +0,00, −0,00, −0,01 y +27,92 con sus intervalos). Rangos del RF por semilla: 19,49–19,75 en la referencia y 47,45–47,72 con escala por motor. motor-nasa verificado en Colab.
- Colab 26-12-2026 (Pedro), iris-clasificacion, sección de limpieza: coincide con la guía (1 repetida de 150 (0,67 %), flores 101 y 142, 4 atípicos en sepalo_ancho, 95,0 % (±3,7 %) con y 95,0 % (±3,5 %) sin, −0,05 puntos, copias en entrenamiento y entrenamiento). iris-clasificacion verificado en Colab.
- Colab 26-12-2026 (Pedro), temperatura-series-jena, primera celda: coincide con mi ejecución (referencia 2,504/2,228; sin repetidas y sin ordenar idénticas; sin cambiar -9999 3,622; sin rellenar 69.687 ventanas 2,507/2,228; rellenando los largos 70.057 y 2,213) salvo «escala con todos los años»: 2,503 en Colab frente a 2,504 mío (cuarta cifra; avisos LinAlgWarning de matriz mal condicionada, que también salen aquí). Segunda celda (reparto al azar con regresión lineal y árboles): salida NO recibida todavía.
- Colab 26-12-2026 (Pedro), temperatura-series-jena, segunda celda: coincide cifra a cifra con mi ejecución (lineal cronológico 2,504/2,228/+0,276; lineal al azar 2,385/2,231/+0,154; árboles cronológico 2,433/2,231/+0,203; árboles al azar 2,015/2,224/−0,209). temperatura-series-jena verificado en Colab con regresión lineal y árboles; la GRU no se ha medido.

## mlp-potencia-central: limpieza (27-12-2026)
- Medido en mi entorno (keras 3.x, scikit-learn 1.6.1), red (64,32) con parada temprana, 3 semillas, la prueba fija (1.914 filas) y solo cambia el entrenamiento. Referencia RMSE 3,832 (3,800–3,881), R² 0,9494; sin repetidas ni copias de la prueba 3,875 (3,858–3,893); sin atípicos con límites del entrenamiento 3,822 (3,793–3,857); escala con todos los datos 3,867 (3,808–3,901). Ninguna variante se distingue del ruido de semilla.
- Tabla original: 0 vacíos, 41 repetidas de 9.568 (0,43 %), 0 constantes, 88 atípicos en presión, 12 en humedad (100 filas); 14 filas de prueba con copia en el entrenamiento.
- Corregido durante el trabajo: la primera versión quitaba filas ANTES del reparto y cambiaba también la prueba, lo que daba una diferencia aparente (3,832 frente a 4,010) debida a comparar pruebas distintas, no a la limpieza. Se descartó y se rehízo con la prueba fija.
- El tope de 0,014 MW para el efecto de las 14 copias es un cálculo aproximado, no una medida.
- Pendiente: Colab (unos 15-20 min); las redes cambian entre sesiones, se compara el patrón.
- Colab 27-12-2026 (Pedro), mlp-potencia-central: tabla de calidad idéntica (9.568, 0 vacíos, 41 repetidas, 88 y 12 atípicos, 100 filas). Variantes: referencia 3,839 (3,786–3,912); sin repetidas ni copias 3,830 (3,817–3,845); sin atípicos 3,933 (3,862–4,025); escala con todos 3,838 (3,803–3,880). Misma conclusión (ninguna variante se distingue), pero el signo del efecto de quitar atípicos cambió respecto a mi entorno (−0,010 frente a +0,094): señal de ruido. Texto y rangos de la guía ampliados. Pasos 2–8 del cuaderno coinciden con la guía (RMSE de la red final 3,79, dentro de su rango 3,79–3,89; épocas 356, el número de épocas ya se explica como variable).

## mlp-digitos: limpieza (27-12-2026)
- Medido en mi entorno (keras 3.x, scikit-learn 1.6.1): 1.797 imágenes, 0 vacíos, 0 repetidas, 3 píxeles siempre 0 (posiciones 0, 32 y 39), 0 de 360 imágenes de prueba con copia exacta en el entrenamiento; distancia a la vecina más parecida: mínima 8,6, mediana 16,5, máxima 28,1.
- Red del paso 7 con 5 semillas: 97,1 % (96,7–98,1) con los 64 píxeles y 97,3 % (96,9–97,8) sin los 3 constantes (+0,17 puntos, menos de una imagen de prueba). No se distingue.
- Límite declarado en la guía: los datos no traen el escritor de cada dígito; no se puede comprobar si la misma persona aparece en entrenamiento y prueba. No medido.
- Pendiente: Colab (menos de 2 min); el recuento debe coincidir exacto, la exactitud puede variar unas décimas.
- Colab 27-12-2026 (Pedro), mlp-digitos: recuento idéntico (1.797 imágenes, 0 vacíos, 0 repetidas, 3 píxeles en 0, 0 de 360 con copia, distancias 8,6 / 16,5 / 28,1). Exactitud con 64 píxeles 97,6 % (97,2–98,1) y sin los 3 constantes 97,2 % (96,7–97,5), diferencia −0,39 (en mi entorno +0,17): el signo cambia, rangos solapados, no se distingue. Guía actualizada con las dos sesiones. mlp-digitos verificado en Colab.

## Limpieza de datos · mlp-circuito-hidraulico y autoencoder-hidraulico (versión corta) · 27-12
- Misma tabla (enfriador-hidraulico.csv): 2205 filas, 22 columnas; 0 vacíos, 0 repetidas, 0 constantes; 8 de 21 columnas con atípicos (la que más PS4_media, 532 filas, 24,1 %); 0 códigos «sin dato».
- Nota en la guía: lo que importa aquí es el reparto (por configuración del banco frente a azar), no la tabla.
- Medido en mi entorno; pendiente de confirmar en Colab (una celda de recuento, solo requiere `URL`).

## Limpieza de datos · cnn-defectos-acero (versión media) · 27-12
- El cuaderno ya audita en el paso 2 (1 pareja idéntica, 11 casi copias, 123 imágenes con caja de otra clase) y agrupa en el paso 3. La celda nueva mide cuánto pesa esa decisión.
- Casi copias según el umbral de distancia: 0,005 → 2; 0,01 → 2; 0,02 → 11 (0,6 %); 0,05 → 77 (4,3 %); 0,1 → 223 (12,4 %). 1.793 grupos, el mayor de 4 imágenes, ninguno con clases mezcladas.
- Bosque con HOG, 5 repartos × 3 semillas: por grupos 88,8 / 89,2 / 89,9 % (media 89,3 %); al azar 89,4 / 89,8 / 89,2 % (media 89,5 %). Al azar caen en prueba 7, 9 y 11 imágenes con casi copia en el entrenamiento; por grupos 0. No se distingue.
- Límites declarados: umbral 0,02 no probado con otros; la CNN no se repitió con reparto al azar.
- Confirmado en Colab por Pedro (27-12; scikit-image 0.25.2, keras 3.15.1): recuentos y exactitudes idénticos cifra a cifra.

## Limpieza de datos · cnn-espectrogramas-rodamientos (versión avanzada) · 27-12
- Medido con las mismas 2.421 ventanas del cuaderno (fichero cwru-ventanas.npz de Pedro; los datos de CWRU no se redistribuyen).
- Hallazgo: 118 ventanas repetidas en 59 grupos; son las 59 ventanas del archivo 98 (normal, 1 hp) y las 59 del 99 (normal, 2 hp), idénticas una a una. En las cargas de prueba de 1 y 2 hp, las 59 ventanas normales tienen copia exacta en el entrenamiento. No se ha comprobado si la repetición viene de los archivos originales o de la lectura.
- Efecto con bosque y 12 medidas (3 semillas): ninguno. Normal acertado 22 / 100 / 100 / 100 % (cargas 0 a 3 hp) con y sin copias; exactitud 75,7 / 99,8 / 99,5 / 96,3 %.
- Lo importante: la exactitud media (92,8 %) esconde la clase normal, de 22 % a 100 % según la carga; normal = 296 ventanas, 4 archivos.
- Decisiones (entrenamiento sin copias): bosque sin pesos 92,8 % / F1 0,917 / normal 81 %; con más peso a la rara 93,9 % / 0,936 / 86 % (rangos entre semillas 92,7–93,0 y 93,9–94,0). Logística escalando 91,5 % / 0,887 / normal 75 % (0 % a 100 %); sin escalar 91,8 % / 0,929 / 100 % en las cuatro cargas. La diferencia de escalar no se explica con estos datos.
- No medido: la CNN con y sin copias (su validación en 1 hp es la carga de 2 hp, con las copias). Confirmado en Colab por Pedro (27-12; keras 3.15.1): recuentos y porcentajes idénticos cifra a cifra.

## Grietas en hormigón (Özgenel) · 27-12
- Mendeley Data bloqueado desde mi entorno: no he podido auditar el conjunto. Preparado `auditoria-grietas.ipynb` (probado solo con datos falsos): nombres de archivo, copias exactas, casi copias en miniatura y acierto del vecino más cercano con reparto al azar frente a por bloques de archivos.
- Criterio para aceptar el proyecto: licencia declarada abierta, origen único, fuga auditable y que el problema no sea trivial sin red. Sin resultado todavía.

## Proyecto de visión pendiente (plantas / incendios / grietas) · 27-28/12
- Wildfire Dataset (Zenodo): descartado (clase = origen, casi copias, derechos).
- PlantVillage: sin licencia declarada en el repositorio de GitHub ni en el catálogo de TensorFlow; la fuente original ya no está disponible. No se construye mientras no aparezca una licencia clara.
- Grietas en hormigón de Özgenel (Mendeley, CC BY 4.0): 40.000 recortes de 227x227; 3.117 archivos son copias exactas (1.519 grupos, ninguno entre clases); el 31,3 % tiene una casi copia (grupos de hasta 5-7, sin mezcla de clases); nombres solo numéricos (9.379 con forma N_N, sin explicar). Con muestra de 5.000 recortes de 64x64 en grupos: bosque con HOG 98,6 % por grupos y 98,8 % al azar; CNN pequeña 99,2 % y 99,1 % (1 reparto, 2 semillas). Conclusión: copias reales pero sin efecto, y problema casi resuelto sin red; poco valor como proyecto de CNN.
- SDNET2018 (Utah State, CC BY 4.0; 56.092 recortes de 256x256 de 230 fotos; 15 % con grieta): aparcado. La descarga automática da 403 con redirección; la subida manual a Colab llegó cortada (30 y 88 MB de unos 504 MB). `auditoria-sdnet.ipynb` preparado, probado solo con datos falsos; la estructura de nombres y la agrupación por foto no se han podido comprobar.

## Libros de ayuda de regresión lineal (30-dic-2026)
- Sustituyen a los PDF «Módulo 1» (submódulos 1.1–1.9, tres niveles), que se retiran. Tres libros independientes, escritos para leerse desde cero sin consultar otro: Libro 1 Básico (76 págs.), Libro 2 Medio (64 págs.), Libro 3 Avanzado (103 págs.), con ejercicios con solución y test en cada uno.
- Todo el código de los libros se ejecutó en el entorno de trabajo (scikit-learn 1.6.1, pandas 2.2.3, numpy 2.6.0, statsmodels 0.15.0) y las cifras impresas salen de esas ejecuciones. No se ha probado en Colab ni lo ha leído ningún principiante: pendiente.
- Libro 3: la interacción especie × variable en el caso de los pingüinos da veredicto mixto (la favorecen el contraste F y el AIC; no el BIC ni la validación cruzada) y el libro lo dice así. El descenso del gradiente se explica solo para la recta; el resto de modelos queda para el bloque de redes.
- Los 69 enlaces «Ayuda en el libro» de los tres proyectos de regresión (potencia-central-regresion-simple, consumo-coche-peso, hormigon-cemento) apuntan ahora a capítulos y páginas de estos libros; se comprobó que cada página existe y que cada título coincide con el índice del libro.
