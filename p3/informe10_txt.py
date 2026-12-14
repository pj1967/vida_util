# -*- coding: utf-8 -*-
# no: qué no puede hacer · lim: límites propios del proyecto · ej: (nivel, ejercicio, técnica, cómo saber si mejoró)
T = {}
T["consumo-coche-peso"] = dict(
 no=["Tener en cuenta la potencia, la cilindrada ni el año: solo mira el peso.", "Representar coches actuales: son modelos de 1970 a 1982, sin eléctricos ni motores modernos.", "Dar una predicción precisa para un coche concreto: el intervalo del 95 % es de unos ±3,6 L/100 km."],
 lim=["Con solo 80 coches de prueba, las métricas cambian bastante de un reparto a otro.", "Los coches que gastan mucho más de lo que su peso sugiere forman una cola que la recta no explica."],
 ej=[("Básico", "Predecir con un peso fuera de 732 a 2.331 kg", "Respetar el rango de validez", "La predicción sale, pero sabes que no es fiable"),
     ("Básico", "Repetir el reparto con 5 semillas distintas y anotar el R²", "Sensibilidad al reparto", "Cuánto se mueve el R² entre repartos"),
     ("Intermedio", "Añadir la potencia como segunda variable", "Regresión múltiple", "El MAE de prueba baja poco: de 1,20 a 1,19 L/100 km (con los 392 coches que tienen potencia)"),
     ("Intermedio", "Predecir el logaritmo del consumo", "Transformar la salida", "En L/100 km no ayuda: el MAE sube de 1,25 a 1,31 y el de los coches más pesados, de 1,57 a 1,75 L/100 km"),
     ("Avanzado", "Validación cruzada de 5 trozos", "Validación cruzada", "R² y MAE con su desviación, más honestos que un solo reparto")])
T["hormigon-cemento"] = dict(
 no=["Dimensionar una estructura real: son ensayos de laboratorio de mezclas concretas.", "Usar el agua, la edad ni los aditivos: solo mira el cemento.", "Dar una resistencia fiable: para 300 kg/m³ el rango del 95 % va de unos 8 a 66 MPa."],
 lim=["Con poco cemento (150 kg/m³) el límite inferior del intervalo sale negativo, algo imposible.", "La tabla original tiene 25 filas idénticas que pueden hacer los resultados algo optimistas."],
 ej=[("Básico", "Predecir con 200, 300 y 400 kg/m³ y ver cómo se ensancha el rango", "Intervalo de predicción", "El rango es siempre muy ancho"),
     ("Básico", "Quitar las filas repetidas y repetir", "Limpieza de datos", "Con las dos columnas del cuaderno hay 40 filas repetidas; al quitarlas quedan 990 ensayos y el R² baja de 0,25 a 0,20 y el MAE sube de 11,6 a 12,2 MPa: cambio dentro de la variación entre repartos (R² de 0,17 a 0,32 según la semilla). Con la tabla completa de 8 variables las repetidas son 25"),
     ("Intermedio", "Añadir el agua y la edad", "Regresión múltiple", "El R² de prueba sube de 0,25 a 0,50"),
     ("Intermedio", "Usar el logaritmo de la edad", "Transformar una variable", "El error en los ensayos de 7 días o menos baja (MAE de 12,3 a 7,6 MPa)"),
     ("Avanzado", "Probar un Random Forest", "Modelo no lineal", "El MAE baja de 7,7 a 3,9 MPa respecto a la regresión múltiple de las ocho variables"),
     ("Avanzado", "Validación cruzada de 5 trozos", "Validación cruzada", "El rango del R² con otros repartos: en la recta, de 0,18 a 0,31 con 5 trozos (de 0,17 a 0,32 con 5 semillas)")])
T["potencia-central-regresion-multiple"] = dict(
 no=["Valer para otra central ni para otros regímenes de carga: es una sola planta a plena carga.", "Atribuir a cada variable su efecto aislado sin matices: temperatura y vacío se solapan (r = 0,84, VIF 5,98). El solapamiento es moderado y los coeficientes son estables (con Ridge apenas cambian), pero cada uno mide el efecto con las demás fijas.", "Captar la curvatura: es una recta en cuatro variables."],
 lim=["El error es mayor en los extremos de temperatura (unos 5,7 MW por encima de 30 °C).", "Con la temperatura y el vacío relacionados (r = 0,84), el modelo predice bien; cada coeficiente se lee con las demás variables fijas."],
 ej=[("Básico", "Quitar una variable cada vez y ver cuánto sube el error", "Importancia por eliminación", "La variable cuyo error sube más es la más útil"),
     ("Intermedio", "Añadir un término cuadrático de la temperatura", "Regresión polinómica", "El error por encima de 30 °C baja (RMSE de 5,68 a 4,29 MW) y el MAE total, de 3,60 a 3,44 MW"),
     ("Intermedio", "Probar Ridge", "Regularización", "Con alpha 1 o 10 casi nada cambia (MAE 3,60 y coeficientes casi iguales): la colinealidad es moderada y Ridge no aporta; con alpha 100 el MAE sube a 3,61"),
     ("Avanzado", "Probar Random Forest y Gradient Boosting", "Modelos no lineales", "El MAE de prueba baja respecto a la regresión múltiple"),
     ("Avanzado", "Calcular el VIF de cada variable", "Colinealidad", "Un VIF alto confirma qué variables se solapan"),
     ("Avanzado", "Validación cruzada de 5 trozos", "Validación cruzada", "R² y MAE con su desviación")])
T["bateria-nasa"] = dict(
 no=["Representar una batería en uso real: es un ensayo acelerado de una sola celda.", "Extrapolar lejos: solo se prueban unos pocos ciclos más allá del entrenamiento.", "Demostrar que el polinomio de grado 3 es mejor en general: acertó mejor en esta batería."],
 lim=["Con grados altos las predicciones se disparan (casi 19 Ah con grado 8).", "La licencia del conjunto está por verificar."],
 ej=[("Básico", "Cambiar el umbral de fin de vida y ver cuándo se cruza", "Umbral de decisión", "El ciclo estimado cambia de forma lógica"),
     ("Intermedio", "Probar grados 2, 3 y 4 y comparar el RMSE en el futuro", "Regresión polinómica", "Un grado que baje el error del futuro, no solo el del pasado"),
     ("Intermedio", "Entrenar con menos ciclos y predecir más lejos", "Extrapolación", "Cómo crece el error al alejarte"),
     ("Avanzado", "Polinomio con Ridge", "Regularización", "El error del futuro baja sin que se disparen los grados altos"),
     ("Avanzado", "Repetir con otra batería del mismo conjunto", "Validación con otra unidad", "El mejor grado puede ser distinto"),
     ("Avanzado", "Probar un modelo de series de tiempo", "Series temporales", "Predice mejor el futuro que el polinomio")])
T["demanda-electrica"] = dict(
 no=["Predecir bien los festivos autonómicos ni los puentes: solo usa los festivos nacionales.", "Usar la demanda de días anteriores: no entra en el modelo.", "Probar causas: la relación entre calendario y demanda no demuestra por qué."],
 lim=["La tendencia lineal (unos −5,9 GWh al año) se extrapola a 2023 y 2024 y podría romperse.", "El año 2020, por la pandemia, distorsiona el entrenamiento."],
 ej=[("Básico", "Comparar con repetir la semana anterior", "Línea base estacional", "El modelo debe ganarle con claridad"),
     ("Intermedio", "Añadir la demanda del día anterior", "Variable retardada", "El MAE de prueba baja"),
     ("Intermedio", "Añadir festivos autonómicos y puentes", "Ingeniería de variables", "Mejora el error en festivos (44,4 GWh)"),
     ("Avanzado", "Quitar 2020 del entrenamiento", "Limpieza de un periodo atípico", "El error cambia en 2023 y 2024"),
     ("Avanzado", "Probar Gradient Boosting", "Modelo no lineal", "El RMSE de prueba baja respecto a la regresión"),
     ("Avanzado", "Validación temporal por años", "Validación por tiempo", "El error en cada año de prueba")])
T["ruido-perfil-aerodinamico"] = dict(
 no=["Predecir un perfil realmente nuevo con la misma precisión: por configuración el error sube a unos 2,7 dB.", "Explicar causas físicas: las importancias miden lo que usa el modelo, no por qué.", "Valer para vuelo real: son medidas de túnel de viento."],
 lim=["Solo hay 106 configuraciones distintas, así que el reparto al azar es optimista.", "No se han ajustado los hiperparámetros: la comparación entre bosque y boosting podría cambiar."],
 ej=[("Básico", "Comparar cada modelo con predecir siempre la media", "Línea base", "Todos deben bajar claramente del error de la media"),
     ("Intermedio", "Probar polinomios de grado 2 y 4", "Regresión polinómica", "El RMSE por configuración, no solo al azar"),
     ("Intermedio", "Ajustar n_estimators y max_depth del bosque", "Búsqueda de parámetros", "El RMSE por configuración baja"),
     ("Avanzado", "Ajustar el Gradient Boosting", "Búsqueda con validación cruzada", "Puede igualar o superar al bosque"),
     ("Avanzado", "Quitar la frecuencia y ver cuánto empeora", "Importancia por eliminación", "Cuánto sube el error sin ella"),
     ("Avanzado", "Dibujar la curva de aprendizaje", "Curva de aprendizaje", "Si más configuraciones bajarían el error")])
T["motor-nasa"] = dict(
 no=["Valer para motores reales: los datos son simulados.", "Cubrir otras condiciones de operación o tipos de fallo: solo se usa FD001.", "Evitar el error caro: tiende a ser optimista y se retrasa en 61 de 100 motores."],
 lim=["Seis de los 21 sensores no cambian nunca y no aportan nada.", "No se han ajustado los parámetros del bosque ni probado modelos de series de tiempo."],
 ej=[("Básico", "Cambiar el tope de la RUL (125) a 100 y a 150", "Preparación de la salida", "El RMSE cambia y entiendes por qué"),
     ("Intermedio", "Probar ventanas de 5, 10 y 20 ciclos", "Ventanas de tiempo", "El RMSE en el último ciclo"),
     ("Intermedio", "Ajustar el bosque con validación cruzada por motor", "Búsqueda de parámetros", "El RMSE baja sin mezclar motores entre entrenamiento y validación"),
     ("Avanzado", "Penalizar más el retraso que el adelanto", "Pérdida asimétrica", "La puntuación de la NASA mejora"),
     ("Avanzado", "Probar una red neuronal para series (LSTM)", "Redes neuronales", "Mejora el RMSE (es un proyecto posterior)"),
     ("Avanzado", "Repetir con otros subconjuntos del simulador", "Más condiciones de operación", "Cuánto empeora con condiciones nuevas")])
T["emisiones-turbina-gas"] = dict(
 no=["Predecir bien un año con cambio de régimen: en 2015 ningún modelo supera con claridad a la regresión lineal.", "Dar un rango simétrico: el sesgo de 2015 crece de −3,7 a −14,2 mg/m³.", "Valer para otra turbina: son cinco años de una sola."],
 lim=["El NOx medio cae casi diez puntos en 2014 por causas que el conjunto no explica.", "No se ha probado reentrenar de forma continua ni modelos de series de tiempo."],
 ej=[("Básico", "Comparar cada modelo con predecir siempre la media", "Línea base", "Todos deben ganarle en 2015"),
     ("Intermedio", "Probar Ridge y Lasso con distintos valores de alpha", "Regularización", "El RMSE de 2015, no el del reparto al azar"),
     ("Intermedio", "Usar el logaritmo del CO", "Transformar la salida", "Los errores se reparten mejor"),
     ("Avanzado", "Reentrenar cada trimestre con los datos más recientes", "Reentrenamiento continuo", "El sesgo de 2015 deja de crecer"),
     ("Avanzado", "Ajustar el Gradient Boosting con validación temporal", "Validación por tiempo", "El RMSE de 2015 baja"),
     ("Avanzado", "Probar un modelo de series de tiempo", "Series temporales", "Capta el cambio de régimen")])
T["iris-clasificacion"] = dict(
 no=["Distinguir bien versicolor de virginica: es donde se concentran los errores.", "Reconocer una especie que no ha visto en el entrenamiento.", "Servir de prueba para otros problemas: son 150 flores de una sola fuente."],
 lim=["El resultado depende del reparto de las 150 flores.", "Las diferencias entre valores de k o entre escalar o no son de una o dos flores."],
 ej=[("Básico", "Cambiar k y ver qué pasa con la matriz de confusión", "k vecinos más cercanos", "Qué especies se confunden con cada k"),
     ("Básico", "Repartir con 10 semillas distintas", "Sensibilidad al reparto", "Cuánto se mueve el acierto"),
     ("Intermedio", "Comparar con y sin escalar las medidas", "Escalado", "Con k = 5 sale 93,3 % con escalado y 100 % sin escalar (2 flores de diferencia); en 10 repartos la diferencia nunca pasa de 2 flores"),
     ("Intermedio", "Probar un árbol y una regresión logística", "Otras técnicas", "El árbol (96,7 %) supera y la logística (93,3 %) iguala a los k vecinos con escalado (93,3 %)"),
     ("Avanzado", "Validación cruzada repetida", "Validación cruzada", "Acierto medio con su desviación")])
T["calidad-vino"] = dict(
 no=["Decidir por sí solo qué vino es bueno: la nota de los catadores es subjetiva.", "Evitar las falsas alarmas: con el umbral 0,25 más de la mitad de los avisos serían falsos.", "Valer para vinos de otra región o de otro periodo."],
 lim=["El corte en nota 7 es una decisión nuestra, no del conjunto.", "Hay muy pocos vinos de nota 8 o 9."],
 ej=[("Básico", "Cambiar el umbral y ver la precisión y el recall", "Umbral de decisión", "Entiendes el equilibrio entre aciertos y falsas alarmas"),
     ("Intermedio", "Mover el corte de «bueno» a 6 y a 8", "Definir la clase", "Cómo cambian las clases y el resultado"),
     ("Intermedio", "Probar pesos de clase", "Clases desequilibradas", "El recall de «bueno» sube"),
     ("Avanzado", "Comparar con Random Forest usando el AUC", "Comparación de modelos", "El AUC sube respecto a la logística (0,817)"),
     ("Avanzado", "Dibujar la curva de precisión y recall", "Curvas de decisión", "Eliges el umbral por coste")])
T["enfriador-hidraulico-binario"] = dict(
 no=["Valer en servicio: los fallos se provocaron en un banco de pruebas.", "Funcionar sin el sensor virtual CE: casi mide lo que se quiere predecir.", "Detectar otros fallos distintos del enfriador."],
 lim=["Con 441 ciclos de prueba, un error cambia la exactitud en 0,2 puntos.", "Hay un solo tipo de aceite y una sola máquina."],
 ej=[("Básico", "Quitar CE y CP y repetir", "Importancia por eliminación", "La exactitud sigue alta (árbol 100 %, logística 99,5 % con el reparto del paso 4): qué otros sensores informan"),
     ("Intermedio", "Probar profundidades 2, 3 y 4 del árbol", "Árboles de decisión", "Con profundidad 2, 3 o 4 el árbol acierta lo mismo que sin límite (99,8 %): basta la profundidad 2"),
     ("Intermedio", "Probar la regresión logística", "Otra técnica", "Iguala al árbol: 99,8 % las dos"),
     ("Avanzado", "Validar por configuraciones del banco", "Validación por grupos", "El acierto con configuraciones nuevas"),
     ("Avanzado", "Dar un coste distinto a cada tipo de error", "Coste de errores", "El umbral elegido minimiza el coste")])
T["estado-circuito-hidraulico"] = dict(
 no=["Reconocer bien el estado de la válvula ni del acumulador con configuraciones nuevas: ronda el 77 % y el 76 %.", "Reconocer el estado 90 de la válvula: solo lo acierta en el 1,4 % de sus ciclos.", "Valer en servicio: son fallos provocados en un banco."],
 lim=["Cada ciclo se resume en una media, lo que borra información de la válvula y del acumulador.", "Con 29 configuraciones de prueba, cada componente depende de pocas configuraciones."],
 ej=[("Básico", "Comparar cada componente con su línea base", "Línea base por componente", "Cuáles superan realmente la línea base"),
     ("Intermedio", "Añadir el máximo y la desviación de cada sensor", "Ingeniería de variables", "A comprobar: la tabla solo trae medias, así que el máximo y la desviación habría que calcularlos desde la serie original"),
     ("Intermedio", "Agrupar los estados de la válvula en menos clases", "Simplificar el problema", "El recall de la clase peor sube"),
     ("Avanzado", "Probar Random Forest validando por configuración", "Validación por grupos", "El acierto por configuración, no al azar"),
     ("Avanzado", "Usar la serie completa del ciclo en vez de la media", "Más información por ciclo", "A comprobar: con las medias el árbol llega al 49 % y la logística al 76,1 %, frente al 77,4 % de la línea base")])
T["fallo-maquina-clases-desequilibradas"] = dict(
 no=["Predecir los fallos aleatorios: no hay nada en los datos que los anticipe.", "Garantizar resultados en máquinas reales: los datos son sintéticos y con reglas deterministas.", "Decidir sin conocer el coste de cada error."],
 lim=["La prueba tiene solo 68 fallos, así que cada fallo pesa mucho.", "Los árboles lo tienen fácil porque los fallos siguen reglas físicas."],
 ej=[("Básico", "Cambiar el umbral y ver la precisión y el recall", "Umbral de decisión", "Entiendes el compromiso entre fallos perdidos y falsas alarmas"),
     ("Intermedio", "Probar los pesos de clase y el submuestreo", "Clases desequilibradas", "El recall sube (de 7 a 56 de 68 fallos con pesos, y a 35 con submuestreo 1:5), pero las falsas alarmas también: de 4 a 339 y a 58"),
     ("Intermedio", "Añadir variables físicas calculadas", "Ingeniería de variables", "La precisión media (AP) sube: con la logística de 0,42 a 0,46 y con el Random Forest de 0,80 a 0,90"),
     ("Avanzado", "Fijar un coste por fallo perdido y otro por falsa alarma", "Decisión por coste", "El umbral elegido minimiza el coste total"),
     ("Avanzado", "Calcular el intervalo de la AP con bootstrap", "Incertidumbre", "Un intervalo estrecho tras ajustar el modelo")])
T["fallos-planchas-acero"] = dict(
 no=["Distinguir bien dirtiness y stains: hay solo 11 y 14 planchas en la prueba.", "Separar los defectos que mezcla la clase otros_fallos.", "Valer para otra línea de inspección distinta."],
 lim=["La longitud de cinta, el tipo de acero y la posición describen la bobina más que el defecto y pueden ser atajos.", "Validando por bobina, la exactitud baja del 77,5 % al 71,5 %."],
 ej=[("Básico", "Mirar la matriz de confusión y anotar qué clases se mezclan", "Matriz de confusión", "Sabes qué defectos se confunden"),
     ("Intermedio", "Probar pesos de clase", "Clases desequilibradas", "Con la versión de Colab el F1 macro sube poco, de 0,808 a 0,822, y pastry no mejora (50 %); con scikit-learn 1.9 sube más (de 0,805 a 0,837) a costa de otros_fallos"),
     ("Intermedio", "Quitar las variables de la bobina", "Detectar atajos", "Cuánto cae la exactitud sin ellas"),
     ("Avanzado", "Ajustar C y gamma del SVM con validación cruzada", "Búsqueda de parámetros", "El SVM apenas se mueve (75,1 % a 75,3 %) y sigue lejos del bosque (79,7 %)"),
     ("Avanzado", "Probar Gradient Boosting", "Otro modelo de árboles", "El F1 macro no mejora de forma clara con un reparto: 0,798 (GradientBoosting) y 0,817 (HistGradientBoosting) frente a 0,808 del bosque")])
T["actividad-movil"] = dict(
 no=["Distinguir de pie y sentado con fiabilidad: se confunden por la posición del móvil.", "Valer para otros móviles, otras posiciones u otras personas: son 30 voluntarios con el mismo móvil en la cintura.", "Acertar igual en todas las personas: la exactitud por persona va del 74,5 % al 99,7 %."],
 lim=["La prueba tiene 9 personas: diferencias de uno o dos puntos entre modelos no son concluyentes.", "Las ventanas consecutivas se solapan y se parecen mucho."],
 ej=[("Básico", "Mirar la exactitud de cada persona", "Análisis por persona", "Qué personas fallan más"),
     ("Intermedio", "Usar solo el acelerómetro y solo el giroscopio", "Selección de sensores", "Cuánto aporta cada uno"),
     ("Intermedio", "Entrenar con más y con menos personas", "Curva de aprendizaje", "Si más personas siguen mejorando el resultado"),
     ("Avanzado", "Entrenar un modelo adaptado a cada persona", "Personalización", "Sube la exactitud en las personas difíciles"),
     ("Avanzado", "Probar una red neuronal sobre la señal cruda", "Redes neuronales", "Mejora de pie frente a sentado (es un proyecto posterior)")])
T["linea-base-anomalias"] = dict(
 no=["Decir qué tipo de fallo hay: con un defecto de tamaño nuevo acierta el tipo solo en el 31 al 33 %.", "Fijar un umbral que valga para todo: depende de las cargas vistas al entrenar.", "Valer para una máquina en servicio: son fallos grandes y fabricados a propósito."],
 lim=["Solo hay un archivo sano de prueba (59 ventanas) y tres de entrenamiento.", "Las ventanas del mismo archivo se parecen mucho."],
 ej=[("Básico", "Cambiar el percentil del umbral", "Umbral de decisión", "El compromiso entre falsas alarmas y fallos detectados"),
     ("Intermedio", "Entrenar con sanos de todas las cargas", "Más variedad en el entrenamiento", "Bajan las falsas alarmas con una carga nueva"),
     ("Intermedio", "Usar la curtosis o la energía por bandas", "Otras medidas", "Los detectores se separan mejor"),
     ("Avanzado", "Validar dejando fuera una carga cada vez", "Validación por carga", "Las falsas alarmas con cada carga nueva"),
     ("Avanzado", "Probar un autoencoder", "Red neuronal", "Mejora con cargas nuevas (es un proyecto posterior)")])
T["fallos-semiconductores"] = dict(
 no=["Decidir qué lote fallará: el intervalo del 95 % incluye el azar.", "Mantenerse cuando el proceso cambia: hubo un 22 % de fallos en julio y un 2,9 % en septiembre.", "Explicar qué sensor causa el fallo: los sensores son anónimos."],
 lim=["Solo hay 26 fallos en la prueba.", "Elegir los sensores con todos los datos infla el resultado (0,608 frente a 0,492 bien hecho)."],
 ej=[("Básico", "Probar con 10, 20 y 50 sensores", "Selección de variables", "El AUC con datos futuros"),
     ("Intermedio", "Elegir un umbral según el coste de revisar un lote", "Decisión por coste", "Fallos hallados al revisar el 20 % de lotes (12 de 26 con el modelo)"),
     ("Intermedio", "Probar más regularización en la logística", "Regularización", "El AUC se vuelve más estable"),
     ("Avanzado", "Seleccionar los sensores dentro de cada pliegue", "Evitar la fuga de información", "El AUC no se infla"),
     ("Avanzado", "Probar otras ventanas de entrenamiento y prueba", "Validación temporal", "Si el resultado se mantiene al mover la fecha de corte")])
T["potencia-central-regresion-simple"] = dict(
 no=["Usar la presión, la humedad ni el vacío del escape: solo mira la temperatura.", "Demostrar que la temperatura es la causa: muestra una relación, no una causa única.", "Garantizar nada para otra central: los datos son de una sola."],
 lim=[], ej=[])

T["mlp-potencia-central"] = dict(
 no=["No supera al Random Forest: con cuatro variables y casi diez mil filas un bosque de árboles lo hace mejor (RMSE 3,23 frente a unos 3,8 MW).",
     "No explica por qué predice lo que predice: una red es una caja difícil de leer, sin coeficientes que interpretar.",
     "No se ha comprobado en otra central ni con otros regímenes de carga."],
 lim=["Cada entrenamiento empieza con pesos al azar: con otra semilla las cifras cambian algo, y aquí se usa una sola.",
      "Un dato nuevo hay que escalarlo con las reglas del entrenamiento y devolver la salida a MW; si no, la predicción no tiene sentido."],
 ej=[("Fácil","Repetir con tres semillas distintas","keras.utils.set_random_seed","cuánto varía el RMSE entre semillas"),
     ("Fácil","Probar otro tamaño: (8,4) o (32,16)","Cambiar el argumento de construir()","RMSE en prueba frente a 3,8–3,9 MW, con varias semillas"),
     ("Medio","Cambiar la paciencia de la parada temprana (5 o 30)","EarlyStopping(patience=...)","épocas entrenadas y RMSE"),
     ("Medio","Probar otra activación (tanh)","activation=\"tanh\"","RMSE en prueba"),
     ("Difícil","Añadir dropout o regularización","keras.layers.Dropout","distancia entre entrenamiento y validación"),
     ("Difícil","Comparar con Gradient Boosting","GradientBoostingRegressor","RMSE frente a 3,23 MW del bosque")])
