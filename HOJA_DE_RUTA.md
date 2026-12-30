# Mente Máquina · Hoja de ruta

Estado a 8 de diciembre de 2026. Lema de trabajo: **Comprender · Experimentar · Construir**.
Regla de oro: pocas cosas, muy bien hechas. No se abre un frente nuevo sin cerrar el anterior.

## Fase 0 · Cerrar lo que está a medias (ahora)

| Qué | Estado |
|---|---|
| Regresión: 9 proyectos con guía, validación y explicaciones | Hecho. Faltan gráficos de la plantilla nueva en batería, demanda y otros de nivel medio |
| Clasificación básico: iris, vino, enfriador | Hecho, con gráficos |
| Clasificación medio: circuito hidráulico | Hecho, con gráficos |
| Clasificación medio: fallo de máquina (AI4I) | En curso (cuaderno y 15 gráficos listos; falta guía y ficha) |
| Clasificación medio: planchas de acero | Pendiente |
| Clasificación avanzado: semiconductores | Hecho, con gráficos |
| Clasificación avanzado: actividad móvil | Pendiente (datos listos) |
| Clasificación avanzado: anomalías (CWRU) | Pendiente (faltan datos) |
| Auditoría: versiones de librerías, «qué faltaría para usarlo en real», fuentes y licencias, filas repetidas | Pendiente |
| PDF unificado de regresión y revisión de licencias.json | Pendiente |
| Banco de «Tú contra la IA»: ampliar los casos de clasificación (hay 22 casos de regresión) | Alternar con proyectos |

**Plantilla de proyecto (desde ahora, en todos):** 10 pasos, gráficos en cada paso con su tabla «qué se ve / cómo se lee / si sale bien / si sale mal / para qué sirve», sección de validación y rigor, y línea base.

## Fase 1 · Fiabilidad (auditoría completa)
Sello visible de fiabilidad en cada proyecto: datos, validación, métricas, limitaciones, reproducibilidad. Se cierra al terminar la Fase 0.

## Fase 2 · Laboratorio de experimentación
Primera versión con tres experiencias, con cálculos reales:
1. Regresión frente a Random Forest.
2. Introducir valores nuevos y ver la predicción.
3. Modificar parámetros (profundidad, vecinos, proporción entrenamiento/prueba) y ver MAE, RMSE y gráficos.

«Tú contra la IA» queda dentro como una modalidad.

## Fase 3 · Asistente técnico contextual
1. Versión 0: botón en cada proyecto que prepara una consulta con el contexto real (resultados, límites, código) para llevarla a un asistente.
2. Versión 1: integrado, solo cuando la base de proyectos sea fiable y se resuelvan coste, abuso y privacidad.
Condición: explica resultados reales, no inventa.

## Fase 4 · Proyectos integradores
1. Mantenimiento inteligente de motores (motor NASA + circuito hidráulico + semiconductores + AI4I).
2. Gestión energética inteligente (demanda + batería).
3. Después: gemelo digital, robot móvil, dron de inspección.

## Fase 5 · Biblioteca técnica
Módulos PDF por materia, con teoría, ejemplos, ejercicios y soluciones, enlazados con los proyectos. Se avanza a medida que llegan los apuntes.

## Fase 6 · Seguimiento y competencias
Registro opcional, ránking y competencias demostrables (analizar, entrenar, comparar con una referencia, detectar errores de validación, justificar). Al final, cuando haya suficientes actividades evaluables.

## Especialidades transversales
Se abren solo con fundamentos, ruta y al menos un proyecto útil.

| Especialidad | Cuándo |
|---|---|
| Energía | Casi lista: demanda eléctrica, batería, central |
| Industria 4.0 | Casi lista: circuito hidráulico, AI4I, semiconductores |
| Visión artificial | Primera nueva (tras cerrar clasificación) |
| Gemelos digitales | Tras laboratorio e integrador 1 |
| Drones | Después de visión artificial |
| Simulación | Al final |

## Añadido el 8-12-2026
- **Cómo elegir el mejor modelo (generalización):** guía transversal (80/20, validación cruzada, entrenamiento/validación/prueba, qué métrica mirar, parámetros que ajustar, sin tocar la prueba). Se enlaza desde cada proyecto y se aplica en los de regresión: básico 80/20; medio, validación cruzada y GridSearch; avanzado, tres conjuntos. Va en Biblioteca/Fundamentos y como experiencia del laboratorio («¿Te fías del R² de entrenamiento?»), no en «Tú contra la IA».
- **Regresión simple:** frase didáctica «la regresión lineal es la mejor primera herramienta, no necesariamente la mejor respuesta final», y secuencia lineal → múltiple → polinómica → Ridge/Lasso → árboles → redes.
- **Menú:** Tendencias, Resúmenes y Archivo pasan dentro del desplegable Noticias (hecho).
- **Logo:** red 2-3-1 con engranaje en el nodo de salida (hecho).
- **Nombre:** mantener «Mente Máquina»; renombrar el repositorio (vida_util → mente-maquina) al cerrar clasificación.
- **Licencias:** README de procedencia por CSV (hecho para 9 conjuntos); pendiente comprobar el resto.

## Añadido el 9-12-2026 (clasificación en «Tú contra la IA», portada y laboratorio)

**Hecho:** juego de clasificación (una ronda de práctica: dibujas una recta, la IA hace la suya y se comparan con puntos de prueba no vistos). 11 casos con datos ya incluidos; 9 más de UCI pendientes de ejecutar `preparar-casos-clasificacion.ipynb` en Colab y subir `clas-uci.zip`. Metadatos en `casos_clasificacion.json`.

**Portada (pendiente, tras los proyectos):**
- Frase emocional bajo el nombre: «Después de años trabajando en mantenimiento aeronáutico y análisis de datos, decidí construir el material que me habría gustado encontrar en español.»
- Mini demo rotativa de «Tú contra la IA» entre el logo y el título, con tres casos que se alternan: regresión, clasificación y redes neuronales (las redes, cuando exista esa familia).

**Laboratorio de pruebas (pendiente, tras los proyectos; hacerlo por fases y evaluar cada una):**
1. Explorar datos: carga CSV/Excel, filas, columnas, tipos, perdidos, duplicados; nube de puntos, histogramas, correlaciones, boxplots.
2. Limpieza elegida por el usuario: perdidos (eliminar, media, mediana, moda, KNN, interpolación), atípicos (ninguno, IQR, Z-score, Isolation Forest), escalado, variables categóricas.
3. Elegir problema: regresión, clasificación, clustering, redes neuronales (luego series temporales y anomalías).
4. División entrenamiento/prueba con deslizador (50/50 a 90/10) y semilla con «probar otra semilla»; modo de división por grupo o por tiempo (necesario para PHM y series).
5. Modelos: lineal, Ridge, Lasso, ElasticNet, polinómica, Random Forest, boosting, MLP. Tabla R², MAE, RMSE.
6. «Detective del modelo»: comentario automático (mejora pequeña, coste, mejor opción práctica).
7. Validación cruzada con desviación; curva de aprendizaje; residuos; predicción frente a real; importancia de variables; radar (precisión, robustez, velocidad, interpretabilidad, coste).
8. Modo experimento «Romper el modelo» (quitar datos, añadir ruido, atípicos); «Evaluar robustez» repitiendo 100 veces.
9. Ayudante IA lateral con el contexto del experimento (sin inventar).
10. Fase de datos nuevos: línea base trivial, estabilidad entre semillas, avisos de calidad (pocas filas, perdidos, constantes, desequilibrio, posible fuga) y lenguaje prudente en las conclusiones.

**Retos (plan en dos fases):**
- Fase 1: retos cerrados y tabulares, uno de regresión, uno de clasificación y uno de PHM. No alojar sus datos: el usuario los descarga de la plataforma y los carga. Los retos de competición tienen test oculto: reservar un test propio. Ficha de cada reto en la sección Retos (qué se pide, qué funcionó, qué se aprendió, qué falló). PHM: dividir por unidad o motor, no al azar.
- Fase 2: datos nuevos, con criterios en lugar de puntuación de referencia.
- «Probé mi laboratorio contra el reto X» es contenido de credibilidad en sí mismo.

## Añadido el 10-12-2026 (diagnóstico completo en los 9 proyectos de regresión)
- Cada cuaderno de regresión lleva ahora la sección «Extra · Diagnóstico completo» (histogramas con media/mediana/mín/máx, reparto en cuadraditos, recta con sus dos piezas [solo simple], real frente a predicho con banda de tolerancia, residuos, campana de errores, % dentro de tolerancia, Q-Q, error por tramo y tabla de errores entrenamiento/prueba). Las mismas imágenes están en el último paso de evaluación de cada guía (`img--<id>--d<paso>-<n>.png`).
- Código fuente: `p3/diag_kit.py` (gráficos), `p3/diag_insert.py` (inserta en los cuadernos, idempotente), `p3/diag_guia.py` (imágenes y tablas en `ayuda.json`).
- Aviso: si se vuelve a generar un cuaderno con su `mk*.py`, hay que ejecutar otra vez `python3 p3/diag_insert.py` para recuperar la sección.
- Pendiente: los proyectos nuevos de regresión nacen con esta plantilla; añadir la guía «Cómo elegir el mejor modelo».

## Añadido el 10-12-2026 (diagnóstico completo en los 9 proyectos de clasificación y limpieza de repeticiones)
- Cada cuaderno de clasificación lleva la sección «Extra · Diagnóstico completo»: reparto de clases, histogramas por clase con media/mediana/mín/máx, correlación, matriz de confusión entrenamiento y prueba, precisión/recall/F1 por clase, seguridad del modelo, ROC y precisión-recall, umbral (dos clases), errores por clase, curva de aprendizaje (respeta los grupos del proyecto), importancia de variables y tabla de aciertos con línea base. Código: `p3/diag_clas_kit.py`, `p3/diag_clas_insert.py`, `p3/diag_clas_guia.py`.
- Guía: los gráficos cuyo tipo ya se explicó en otro paso aparecen solo con su pie y un aviso, sin repetir «qué se ve / cómo se lee».
- Regresión: quitadas las imágenes estáticas del cuaderno y las explicaciones duplicadas del paso de evaluación; `p3/dedup_guia.py` elimina bloques idénticos repetidos en cualquier sección.

## 10-12-2026 · Revisión de gráficos: niveles y rótulos
- "Error máximo" pasa a "Mayor error absoluto"; con signo: "Error más negativo / más positivo" (error = real − predicho).
- Un único veredicto sobre los residuos por proyecto; quitados los bloques repetidos (residuos, curvatura, abanico).
- Gráficos de diagnóstico por niveles, en la web y en Colab: Esencial (visible), Medio y Avanzado (desplegables `desp`; abiertos según el nivel del proyecto).
- Si se regenera un cuaderno: `diag_insert.py` / `diag_clas_insert.py`; guías: `diag_guia.py` / `diag_clas_guia.py`.

## 11-12-2026 · Informe PDF por proyecto
- `paper.py` genera `docs/paper/<id>.html` (A4, fondo blanco, portada, resumen, índice, capítulos, figuras y tablas numeradas, referencias y procedencia de datos). Botón «Descargar el informe en PDF» en la ficha de cada proyecto (abre el informe y lanza imprimir → Guardar como PDF).
- Incluye todos los gráficos de diagnóstico (desplegables abiertos). Los gráficos interactivos solo aportan su «qué nos dice aquí». El código no va en el cuerpo (está en el cuaderno).
- Limitaciones de Chromium: sin índice con números de página ni notas al pie reales (se usa una sección final de notas y referencias).
- Decisión: ningún gráfico se quita; en la web van en desplegables (Medio y Avanzado) y en Colab están todos, por niveles.

## 12-12-2026 · Paso 10 = informe final en los 18 proyectos de regresión y clasificación
- El paso 10 ya no es «resumen en cinco frases»: calcula con los datos qué puede hacer el modelo, qué no, límites y cuándo no fiarse, y propone ejercicios por nivel (técnica + cómo saber si mejoró).
- Scripts: `p3/informe10.py` (plantillas y cálculo), `p3/informe10_txt.py` (textos por proyecto), `p3/informe10_aplica.py` (cuaderno + guía + feeds), `p3/informe10_test.py` (test del paso).
- Corregido: el pie de tablas (`pie` como texto) se pintaba letra a letra.
- Pendiente al pulir: redes neuronales básico; misma estructura en el paso 10 de los proyectos nuevos.

## 12-12-2026 · Limpieza de datos (para hacer después de las redes neuronales básicas, antes del laboratorio)
Estructura en tres niveles: (1) todos los proyectos: tabla estándar de calidad de datos en el paso 3 (filas, vacíos, repetidas, imposibles, atípicos IQR, constantes, posible fuga); (2) medios: «qué hacemos con lo que encontramos» (quitar, rellenar, transformar o dejar, con motivo); (3) avanzados: sección propia «Limpieza y preparación» comparando con y sin limpieza en la prueba. Sin paso 11 ni botón automático.
Cada caso se explica con: qué es, qué pasa si no se hace, para qué, cuándo, cómo y dónde sale en nuestros proyectos:
- Vacíos (semiconductores: 4,5 %); filas repetidas (central 41, hormigón 25–40, rodamientos 59 ventanas); valores imposibles o códigos centinela (-999); atípicos (IQR; no borrar los físicamente posibles); columnas constantes (semiconductores 116, motor 6); escalas distintas (SVM planchas 49,6 % → 75,1 %; imprescindible en redes neuronales); fuga al limpiar (semiconductores 0,608 frente a 0,492); variable que casi predice la salida (CE en enfriador); orden temporal (demanda, turbina, batería).

### Mediciones reales para la sección de limpieza (12-12-2026, repartos repetidos con distintas semillas)
- Repetidas (central simple, 51 filas, 300 repartos): R² 0,8991 → 0,8985 al quitarlas; solo el 0,84 % de las filas de prueba tiene copia en el entrenamiento. Hormigón (40): 0,244 → 0,231 (ruido ±0,045). Coche (6): 0,687 → 0,682. Conclusión: aquí casi no cambia; enseñar «comprobar antes de asustarse». Con ventanas solapadas (rodamientos) sí importa: 99,5 % al azar frente a 91,5 % por archivos.
- Atípicos (central simple, 100 repartos): quitar ~34 filas del entrenamiento no cambia el R² (0,8996 → 0,8996); la pendiente pasa de −2,171 a −2,180.
- Escalar: regresión lineal igual (0,930); red neuronal 16-8 sin escalar R² 0,910 / MAE 4,06; escalando 0,932 / MAE 3,49 (media de 3 semillas).
- Decisión: NO quitar duplicados en el flujo principal de los proyectos (cambiaría cifras de 10 pasos, laboratorios y casos del juego por una diferencia menor que el ruido); se muestra como experimento «con y sin» en el paso 3.

### Limpieza de datos creciente (decisión 12-12-2026)
- Básico: tabla de calidad (vacíos, repetidas, valores imposibles) + un solo experimento «con y sin»; sin escalado salvo en redes. Duplicados y atípicos como ejercicio, no en el flujo principal.
- Medio: + atípicos con criterio, decidir quitar/rellenar/transformar/dejar, escalado cuando el modelo lo pide, regla de oro (todo lo que aprende de los datos, solo con el entrenamiento).
- Avanzado: sección propia «Limpieza y preparación» con comparación con y sin limpieza medida en la prueba, fuga al limpiar y orden temporal.

### Redes neuronales · mlp-potencia-central · mediciones reales (12-12-2026)
Mismo reparto que el proyecto de regresión múltiple (80/20, random_state=42), Keras, Adam, lote 64, media de 3 semillas, prueba de 1.914 filas.
- Referencias: media RMSE 17,03 MW · lineal R² 0,930, RMSE 4,50, MAE 3,60 · Random Forest R² 0,964, RMSE 3,23, MAE 2,31.
- Red (16,8), 100 épocas: sin escalar R² 0,906 / RMSE 5,23 / MAE 4,23; escalando las entradas 0,933 / 4,42 / 3,50.
- Escalando también la salida (potencia): 0,945 / 3,99 / 3,07. Es el mayor salto y el que más enseña.
- Sin escalar la salida las redes pequeñas fallan: (4) R² -107, (8) -1,79, sin capa oculta -674 (la potencia ronda 450 y la red parte de 0). 10 épocas: R² -51; 30 épocas: 0,23.
- Tamaño (entradas escaladas, 100 épocas): (16,8) 4,42 · (32,16) 4,30 · (64,32) 4,33 RMSE. 300 épocas (16,8): 4,34.
- Parada temprana: (16,8) 4,49 en ~149 épocas · (64,32) 4,26 en ~98 · (64,32,16) 4,36 en ~66.
- Lección: la red bien preparada supera a la lineal pero no al Random Forest (3,99 frente a 3,23). Con 4 variables y 9.568 filas una red no es automáticamente mejor.
- Pendiente de medir para el cuaderno: (64,32) con salida escalada y parada temprana, y curva de aprendizaje (pérdida de entrenamiento y validación por época).

### mlp-potencia-central · variación entre semillas (13-12-2026)
5 semillas (0 a 4), mismo reparto. RMSE en prueba (MW): sin escalar 5,05–5,71 · entradas escaladas 4,28–4,51 (≈ lineal 4,50: no se puede afirmar que la supere) · entradas y salida escaladas 3,98–4,09 · red (64,32) con parada temprana 3,80–3,89 · pequeña (4) 4,16–4,26 · mediana (16,8) 3,88–4,00 (se solapa con la grande).
Épocas con parada temprana: 196–254 (mejor = final − 15). A menos de 5 MW: 82–83 %. Mayor error absoluto: 29,0–30,1 MW. Error medio con signo: −0,13 a +0,26 MW.
Regla para todas las redes: «Comprueba tu resultado» da RANGOS medidos con varias semillas, nunca cifras exactas de una sola ejecución; los tests no preguntan por cifras que dependan de la semilla.

### mlp-potencia-central · primera ejecución real en Colab (13-12-2026)
El cuaderno se ejecuta de principio a fin en Colab sin errores (salidas aportadas por el usuario). Frente a los rangos de 5 semillas locales, 4 valores quedaron fuera: épocas de (64,32) 356 (rango local 196–254), RMSE de (64,32) 3,79 (3,80–3,89), RMSE entradas+salida escaladas 3,95 (3,98–4,09), a menos de 5 MW 83,9 % (82–83). Random Forest: RMSE 3,23 igual, MAE 2,32 (local 2,31). Conclusión: 5 semillas locales subestiman la variación entre entornos; los rangos pasan a basarse en 6 ejecuciones (5 locales + 1 Colab). Orden de modelos y conclusiones cualitativas se mantienen. La regla «mejor época = épocas − 15» se cumple (356 → 341).
Pendiente: la causa de las 356 épocas en Colab (versión de Keras/TF o hardware) no está identificada.

### Auditoría de cifras (13-12-2026)
- Script: `p3/audit_cifras.py` (cifras de la guía frente a las salidas) y `p3/audit_fixes.py` (correcciones; idempotente, reejecutar tras regenerar `ayuda.json`).
- Resultado: no se encontró ninguna cifra inventada. Se corrigieron 8 textos: 2 etiquetas de R² (entrenamiento frente a prueba), 1 de tramos, 1 de orden de variables, 2 de población (398 coches) y 3 afirmaciones causales sin prueba (suavizadas).
- Comprobado fuera del cuaderno: en calidad-vino la logística con pesos gana en F1 al Random Forest en 30 de 30 repartos y el Random Forest gana en AUC en 30 de 30 (con las filas repetidas sin quitar, el F1 del bosque sube de 0,47 a 0,68: ejemplo real de fuga para la sección de limpieza).
- Estado por proyecto y orden de ejecución en Colab: `VERIFICACION.md`.

### Revisión externa de potencia-central-regresion-simple (13-12-2026)
- Primer Colab real de un proyecto de regresión: las cifras de la guía coinciden con la salida (solo difiere el redondeo de la tabla de diagnóstico: 2 decimales en la guía, 3 en Colab).
- Punto 1 (Q-Q): la frase «si los puntos siguen la línea… los rangos son fiables» era incorrecta; estaba en 10 proyectos de regresión (guía, cuadernos y `p3/diag_kit.py`). Corregida con `p3/audit_fixes2.py`.
- Punto 2 (copias entre entrenamiento y prueba): 18 filas verificadas. Sin ellas R² 0,8997 frente a 0,9003; en 200 repartos aleatorios la desviación del R² es 0,0042. No hay inflado apreciable. No se eliminan.
- Punto 3 (sin fecha): confirmado en la ficha de UCI (datos barajados; 6 años, 2006–2011; CC BY 4.0). Añadido a los límites.
- Punto 4 (Breusch-Pagan p = 2,65e-11): reproducido. La señal es real pero pequeña (error típico 4,8–5,7 MW según el grupo) y la cobertura real del rango del 95 % en prueba es 95,5 % (94,0–97,7 % por grupo). Añadido al paso 9 con código y salida.
- Pendiente: la misma comprobación de cobertura en los otros 8 proyectos de regresión.

### potencia-central-regresion-multiple en Colab (13-12-2026)
- Pasos 5 a 10 coinciden con la guía. Ejercicios del paso 10 verificados con los datos: cuadrático de T baja el RMSE por encima de 30 °C de 5,68 a 4,29 MW (MAE 3,60 a 3,44); Ridge con alpha 1 o 10 no cambia nada (VIF máximo 5,98, colinealidad moderada), con alpha 100 el MAE sube a 3,61. Se corrigió «los coeficientes se estabilizan» (era falso) y «coeficientes no fiables» (exagerado). Script: `p3/audit_fixes3.py`.

### Ejercicios del paso 10 medidos (13-12-2026)
- Script `p3/audit_fixes4.py`. Medidos: simple (sin repetidas: R² 0,9003→0,9000; CV5 sd 0,005), coche (potencia: MAE 1,20→1,19 con 392 coches; el logaritmo EMPEORA: MAE 1,25→1,31, la afirmación anterior era falsa), hormigón (agua+edad R² 0,25→0,50; log edad en ≤7 días MAE 12,3→7,6; bosque MAE 7,7→3,9; sin repetidas R² 0,25→0,21 dentro del ruido; «0,17–0,32» son 5 semillas, con CV5 sale 0,18–0,31).
- El resto de ejercicios lleva un aviso de que la columna «Cómo saber si mejoró» no es un resultado medido salvo las cifras. Pendiente medirlos.

### Ejercicios de clasificación medidos (14-12-2026)
- Script `p3/audit_fixes5.py`. Errores encontrados: fallo de máquina (pesos de clase: el recall sube de 7 a 56 de 68 pero las falsas alarmas pasan de 4 a 339; la guía decía «sin disparar las falsas alarmas»), planchas (el SVM ajustado no se acerca al bosque: 75,3 % frente a 79,7 %; el Gradient Boosting no mejora al bosque de forma clara). Confirmados: iris, enfriador (árbol de profundidad 2 = 99,8 %), AP con variables físicas (RF 0,80→0,90), pesos en planchas (F1 macro 0,805→0,837).

### Redes neuronales: avance (16-12-2026)
- Hecho: mlp-potencia-central (básico), mlp-digitos (básico; datos de scikit-learn, 6 semillas, SVM y vecinos como referencias; la red no los supera).
- Siguiente: mlp-circuito-hidraulico (básico), LSTM de vida útil, autoencoder, series de Jena (descarga de Kaggle por Pedro), CNN de espectrogramas, CNN de acero (NEU-CLS, descarga por Pedro), CNN de plantas o incendios (a elegir).

- 16-12-2026: mlp-circuito-hidraulico terminado (validación cruzada por configuraciones, 5 ejecuciones; la red no supera de forma consistente a logística/bosque; la ficha de la UCI nº 447 no indica licencia). Pendiente: Colab pasos 5-10.
- 17-12-2026: lstm-vida-util terminado (la memoria de la LSTM no se distingue de una red sin memoria; lo que ayuda es la ventana de 30 ciclos). Pendiente: Colab pasos 6-10. Siguiente: autoencoder-hidraulico.
- 18-12-2026: autoencoder-hidraulico construido (el autoencoder no supera a Mahalanobis ni al PCA; umbral p95 da 21,5 % de falsas alarmas). Pendiente: Colab pasos 2-10. Siguiente: series de Jena (datos de Kaggle que descarga Pedro).
- 19-12-2026: temperatura-series-jena construido (GRU mejora un 5 % a la regresión lineal; MLP no la mejora). Pendiente: Colab pasos 2-10. Siguiente: CNN de espectrogramas de rodamientos, CNN de acero (NEU-CLS, descarga por Pedro), CNN de plantas o incendios.

### cnn-defectos-acero (19-12-2026)
- Construido con NEU-CLS; la CNN (25.574 pesos) mejora unos 3-4 puntos al bosque con HOG pero cae mucho más con cambios de brillo. Pendiente: ejecutar en Colab y comparar. Siguiente: cnn-espectrogramas-rodamientos (CWRU, convertir .mat a .npz en Colab) y cnn-plantas-incendios (elegir dataset con licencia clara).
- build.py: el enlace de descarga muestra la extensión (ZIP) y el LEEME omite la línea DOI si no hay.
- cnn-defectos-acero verificado en Colab (20-12-2026): mismas conclusiones, rangos actualizados. Siguiente: mlp-circuito-hidraulico pasos 5–10 en Colab, cnn-espectrogramas-rodamientos y cnn-plantas-incendios.

### cnn-espectrogramas-rodamientos (20-12-2026)
- Construido y ejecutado en mi entorno (guía de 10 pasos, 100 preguntas, ficha, licencia SINLIC de CWRU, cuaderno de 25 celdas). Sin datos en el repositorio: el cuaderno descarga los .mat de CWRU.
- Pendiente: Colab pasos 2–10 y actualizar rangos con la unión de entornos; después mlp-circuito-hidraulico pasos 5–10 en Colab y cnn-plantas-incendios (dataset con licencia clara).

- mlp-circuito-hidraulico: Colab pasos 5–10 comparados (21-12-2026); redes distintas dentro de los rangos ampliados a 6 ejecuciones, clásicos idénticos. Pasos 2–10 e informe comparados en Colab; rangos de los ejercicios ampliados a 6 ejecuciones. Siguiente: Colab de cnn-espectrogramas-rodamientos y cnn-plantas-incendios.

- 22-12-2026: cnn-espectrogramas-rodamientos verificado en Colab y ajustado (rangos de unión; dependencia del nivel solo afirmada con 0 hp). Siguiente: cnn-plantas-incendios (dataset con licencia clara), luego limpieza de datos en todos los proyectos.

- 23-12-2026: estado-circuito-hidraulico verificado en Colab (pasos 2–10 e informe). Redes neuronales: solo falta cnn-plantas-incendios.

- 23-12-2026: cnn-plantas-incendios aparcado en «idea». Wildfire Dataset (Zenodo 14218779) auditado y descartado: clase = origen de la foto (737 humo = cámaras fijas de torre; 268 normales = fondos de pantalla/bancos de imágenes de internet), 58 de 100 imágenes de prueba con una casi idéntica fuera de la prueba (dHash ≤ 8 de 256 bits; 171 imágenes con vecino en otro reparto con ≤ 4), derechos de las imágenes de internet no verificables. Pedro borra los 3 volúmenes .rar de la raíz del repositorio. Candidatas: HPWREN FIgLib (+500 secuencias de cámaras fijas, +100 GB, términos de uso HPWREN con atribución; licencia sin leer completa) y PlantDoc (imágenes de internet). Si se retoma: primero cuaderno de exploración que Pedro ejecuta en Colab, y repartir por incendio. Siguiente: limpieza de datos en todos los proyectos.

- 23-12-2026: piloto de limpieza de datos (básico/medio/avanzado) construido: `p3/limpieza_pilot.py` (celdas y ejecución local), `p3/limpieza_guia.py` (guía, con verificación de cifras). Falta Colab y aprobar el formato antes de extender a los otros proyectos.
- 24-12-2026: limpieza de datos en calidad-vino (piloto ampliado). Siguiente: hormigon-cemento y consumo-coche-peso (básicos con hallazgos), después los medios y avanzados con hallazgos.
- 24-12-2026: limpieza de datos añadida a hormigon-cemento y consumo-coche-peso (pendiente de Colab). Quedan los medios y avanzados con hallazgos: emisiones-turbina-gas, motor-nasa, iris, calidad con otros; y versión corta en los que salen limpios.
- 26-12-2026: limpieza de datos añadida a iris-clasificacion y emisiones-turbina-gas (pendiente de Colab). Falta motor-nasa (necesita recargar los datos sin limpiar) y la versión corta en los proyectos sin hallazgos.

- 26-12-2026: limpieza, versión corta, aplicada a 9 proyectos de tabla limpia. Siguiente: motor-nasa (limpieza completa) y después redes/imagen/series.
- 26-12-2026: limpieza completa de motor-nasa (medida). Siguiente: redes, imagen y series.
- 26-12-2026: limpieza de lstm-vida-util (fuga entre ventanas, medida). Siguiente: temperatura-series-jena, mlp-*, cnn-* y autoencoder.
- 26-12-2026: limpieza de temperatura-series-jena (medida con lineal y árboles, no con la GRU). Siguiente: mlp-*, cnn-* y autoencoder.
- 27-12-2026: limpieza de mlp-potencia-central (red, prueba fija, ninguna variante se distingue). Siguiente: mlp-digitos, mlp-circuito-hidraulico, autoencoder-hidraulico, cnn-defectos-acero, cnn-espectrogramas-rodamientos.
- 27-12-2026: limpieza de mlp-digitos (tabla limpia; sin copias; quitar píxeles constantes no cambia nada). Siguiente: mlp-circuito-hidraulico, autoencoder-hidraulico, cnn-defectos-acero, cnn-espectrogramas-rodamientos.

- 27-12 · Limpieza (versión corta) añadida a mlp-circuito-hidraulico y autoencoder-hidraulico. Siguiente: cnn-defectos-acero (duplicados entre entrenamiento y prueba) y cnn-espectrogramas-rodamientos.

- 27-12 · Limpieza (versión media) añadida a cnn-defectos-acero: agrupar las casi copias no cambia la exactitud (89,3 % por grupos frente a 89,5 % al azar). Siguiente: cnn-espectrogramas-rodamientos.
- 27-12 · Limpieza (versión avanzada) en cnn-espectrogramas-rodamientos: hallazgo de 59 ventanas idénticas entre los archivos 98 y 99 (sin efecto en el bosque) y de la clase normal escondida tras la exactitud media. Siguiente: cnn-plantas-incendios (aparcado) y repaso de pendientes de Colab.
- 30-12 · Libros de ayuda de regresión lineal (básico, medio, avanzado) publicados como tres PDF independientes; submódulos 1.1–1.9 retirados. Pendiente: libro de nivel 0, PDF de redes neuronales, proyecto de redes avanzado (señales del móvil con CNN 1D) y casos nuevos de «Tú contra la IA».
