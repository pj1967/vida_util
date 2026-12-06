
(function(){
'use strict';
var raiz=document.getElementById('jg'); if(!raiz) return;
var CASOS=[{"id": "pinguinos-aleta-masa", "sector": "Biología", "areas": "ciencia-de-datos", "dif": 1, "titulo": "Pesar pingüinos sin pesarlos", "contexto": "Eres biólogo en la Estación Palmer, en la Antártida. Capturar y pesar a cada pingüino los estresa, así que quieres estimar su masa a partir de una medida fácil: la longitud de la aleta.", "mision": "estimar la masa corporal de tres pingüinos a partir de la longitud de su aleta.", "xn": "Longitud de la aleta", "xq": "la longitud de la aleta", "xu": "mm", "xd": 0, "yn": "Masa corporal", "yq": "la masa corporal", "yu": "g", "yd": 0, "xl": "Longitud de la aleta (mm)", "yl": "Masa corporal (g)", "nota": "Son 342 pingüinos de tres especies mezcladas (Adelia, Barbijo y Papúa); la especie también influye en la masa, por eso la nube es más ancha de lo que cabría esperar.", "fuente": "Palmer Penguins, Gorman, Williams y Fraser (2014), Palmer Station LTER, paquete palmerpenguins", "licencia": "Dominio público (CC0).", "src": "../juego/pinguinos-aleta-masa.json", "n": 342, "r": 0.87}, {"id": "co2-mauna-loa", "sector": "Medio ambiente", "areas": "ciencia-de-datos", "dif": 1, "titulo": "El CO₂ del observatorio de Mauna Loa", "contexto": "Trabajas con la serie de dióxido de carbono atmosférico medida desde 1958 en el observatorio de Mauna Loa (Hawái), la más larga del mundo. Quieres saber a qué ritmo sube y qué valor tenía o tendrá en cada fecha.", "mision": "estimar la concentración de CO₂ para tres fechas distintas.", "xn": "Fecha (año)", "xq": "la fecha (en años)", "xu": "", "xpor": "año", "xd": 1, "yn": "CO₂ atmosférico", "yq": "el CO₂", "yu": "ppm", "yd": 1, "xl": "Fecha (año)", "yl": "CO₂ medio mensual (ppm)", "nota": "Son medias mensuales, 1958 a 2026. Los puntos oscilan un poco alrededor de la tendencia por el ciclo anual de la vegetación. En un pronóstico real no se repartirían los meses al azar entre entrenamiento y prueba; aquí lo hacemos para practicar.", "fuente": "NOAA Global Monitoring Laboratory, Mauna Loa; copia en Datahub (datasets/co2-ppm)", "licencia": "Dominio público (ODC-PDDL).", "src": "../juego/co2-mauna-loa.json", "n": 823, "r": 0.99}, {"id": "temperatura-global-nasa", "sector": "Medio ambiente", "areas": "ciencia-de-datos", "dif": 1, "titulo": "¿Cuánto se calienta la Tierra?", "contexto": "Eres analista climático. La NASA publica cada año la anomalía de la temperatura media global: cuántos grados por encima o por debajo está respecto al promedio de 1951 a 1980. Quieres estimar el calentamiento por década.", "mision": "estimar la anomalía de temperatura de tres años distintos.", "xn": "Año", "xq": "el año", "xu": "", "xpor": "año", "xd": 0, "yn": "Anomalía de temperatura", "yq": "la anomalía de temperatura", "yu": "°C", "yd": 2, "xl": "Año", "yl": "Anomalía de temperatura global (°C)", "nota": "Un dato por año (1880 a 2025). La temperatura varía de un año a otro por causas naturales, por eso los puntos se separan de la tendencia. Con series temporales, el paso del tiempo importa más de lo que enseña una recta simple.", "fuente": "NASA GISS, GISTEMP v4 (anomalía anual), copia en Datahub (datasets/global-temp)", "licencia": "Datos públicos de la NASA (ODC-PDDL en la copia).", "src": "../juego/temperatura-global-nasa.json", "n": 146, "r": 0.87}, {"id": "abulon-diametro-anillos", "sector": "Biología", "areas": "ciencia-de-datos", "dif": 2, "titulo": "La edad de un abulón", "contexto": "Trabajas en una piscifactoría de abulones, unos moluscos marinos. Para saber la edad de uno hay que cortar la concha y contar los anillos al microscopio: lento y caro. Te preguntas si bastaría con medir su diámetro.", "mision": "estimar el número de anillos (edad aproximada) de tres abulones a partir de su diámetro.", "xn": "Diámetro de la concha", "xq": "el diámetro de la concha", "xu": "mm", "xd": 0, "yn": "Anillos de la concha", "yq": "los anillos de la concha", "yu": "anillos", "yd": 0, "xl": "Diámetro de la concha (mm)", "yl": "Anillos de la concha (edad ≈ anillos + 1,5 años)", "nota": "4.177 abulones medidos en Tasmania. La relación es moderada y la dispersión crece con el tamaño: los abulones grandes pueden tener muy distintas edades. Con un solo dato, la predicción tiene un error amplio.", "fuente": "UCI Machine Learning Repository, Abalone (nº 1), Nash, Sellers, Talbot, Cawthorn y Ford, DOI 10.24432/C55C7W", "licencia": "Licencia CC BY 4.0.", "src": "../juego/abulon-diametro-anillos.json", "n": 4177, "r": 0.57}, {"id": "bicicletas-temperatura-alquileres", "sector": "Transporte", "areas": "ciencia-de-datos", "dif": 4, "titulo": "Bicicletas compartidas y temperatura", "contexto": "Gestionas un sistema de bicicletas compartidas en Washington D. C. Quieres saber cuántas bicicletas se alquilan cada hora según la temperatura, para decidir cuántas poner en cada estación.", "mision": "estimar cuántas bicicletas se alquilan en una hora para tres temperaturas distintas.", "xn": "Temperatura", "xq": "la temperatura", "xu": "°C", "xd": 1, "yn": "Alquileres por hora", "yq": "los alquileres por hora", "yu": "bicicletas", "yd": 0, "xl": "Temperatura (°C)", "yl": "Alquileres en una hora (bicicletas)", "nota": "Muestra de 3.000 horas reales de 2011 y 2012 (de 17.379). Hace falta algo de calor para que se alquile más, pero la nube es muy ancha: a la misma temperatura hay horas con 5 alquileres y horas con 500, porque pesan más la hora del día y si es laborable. Con una sola variable, la recta explica poco y el error es grande.", "fuente": "UCI Machine Learning Repository, Bike Sharing Dataset (nº 275), Fanaee-T y Gama (2013), Capital Bikeshare", "licencia": "Licencia CC BY 4.0, según la ficha de UCI.", "src": "../juego/bicicletas-temperatura-alquileres.json", "n": 3000, "r": 0.41}, {"id": "superconductores-elementos-temperatura", "sector": "Materiales e ingeniería", "areas": "ciencia-de-datos,ingenieria-electronica", "dif": 2, "titulo": "Superconductores: ¿más elementos, más temperatura?", "contexto": "Eres investigador de materiales. Un superconductor deja pasar la corriente sin resistencia por debajo de una temperatura crítica, y encontrar materiales con una temperatura alta cambiaría la energía. Te preguntas si los materiales con más elementos químicos en su fórmula tienen una temperatura crítica más alta.", "mision": "estimar la temperatura crítica de tres materiales a partir del número de elementos de su fórmula.", "xn": "Número de elementos", "xq": "el número de elementos", "xu": "", "xpor": "elemento", "xd": 0, "yn": "Temperatura crítica", "yq": "la temperatura crítica", "yu": "K", "yd": 0, "xl": "Número de elementos de la fórmula", "yl": "Temperatura crítica (kelvin)", "nota": "Muestra de 3.000 materiales reales de una base de datos de 21.263. El número de elementos solo toma valores del 1 al 9, así que los puntos forman columnas. Más elementos suele ir con temperaturas más altas, pero cada columna es muy ancha: materiales con los mismos elementos tienen temperaturas críticas muy distintas.", "fuente": "UCI Machine Learning Repository, Superconductivty Data (nº 464), Hamidieh (2018), base de datos SuperCon", "licencia": "Licencia CC BY 4.0, según la ficha de UCI (comprobada en la ficha antes de publicar).", "src": "../juego/superconductores-elementos-temperatura.json", "n": 3000, "r": 0.61}, {"id": "viviendas-california-ingresos-valor", "sector": "Economía y vivienda", "areas": "ciencia-de-datos", "dif": 3, "titulo": "Ingresos y valor de las viviendas en California", "contexto": "Eres analista de un banco en California. Quieres saber si en un barrio con rentas más altas las viviendas valen más, para calcular qué hipoteca es razonable en cada zona.", "mision": "estimar el valor medio de las viviendas de tres barrios a partir del ingreso medio de sus hogares.", "xn": "Ingreso medio del barrio", "xq": "el ingreso medio del barrio", "xu": "decenas de miles de $", "xd": 1, "yn": "Valor medio de la vivienda", "yq": "el valor medio de la vivienda", "yu": "$", "yd": 0, "xl": "Ingreso medio del hogar (decenas de miles de $)", "yl": "Valor medio de la vivienda ($)", "nota": "Muestra de 3.000 barrios del censo de 1990 (de 20.640). Cada punto es un barrio, no una vivienda. Los valores están recortados en 500.000 $, así que hay una fila de puntos arriba a la misma altura. La recta se equivoca en esa zona: nunca estima por encima del tope aunque el ingreso sea muy alto.", "fuente": "Censo de EE. UU. de 1990, Pace y Barry (1997), California Housing, copia incluida en scikit-learn", "licencia": "Datos del censo de EE. UU. (de uso público); la licencia de redistribución de la copia no está especificada, por verificar.", "src": "../juego/viviendas-california-ingresos-valor.json", "n": 3000, "r": 0.67}, {"id": "diabetes-imc-progresion", "sector": "Salud", "areas": "ciencia-de-datos,inteligencia-artificial", "dif": 2, "titulo": "Índice de masa corporal y evolución de la diabetes", "contexto": "Trabajas en una unidad de endocrinología. Quieres saber si el índice de masa corporal de un paciente permite anticipar cómo evolucionará su diabetes durante el año siguiente.", "mision": "estimar la progresión de la enfermedad de tres pacientes a partir de su índice de masa corporal.", "xn": "Índice de masa corporal", "xq": "el índice de masa corporal", "xu": "kg/m²", "xd": 1, "yn": "Progresión de la enfermedad", "yq": "la progresión de la enfermedad", "yu": "puntos", "yd": 0, "xl": "Índice de masa corporal (kg/m²)", "yl": "Progresión de la enfermedad a un año (puntos)", "nota": "442 pacientes con diabetes. La progresión es una medida cuantitativa de cómo avanzó la enfermedad un año después de la primera consulta. A mayor IMC suele haber más progresión, pero la dispersión es muy grande: con un solo dato la predicción tiene un error amplio. Es un ejemplo de lo poco que puede decir una variable sola.", "fuente": "Efron, Hastie, Johnstone y Tibshirani (2004), Least Angle Regression, Annals of Statistics; copia incluida en scikit-learn", "licencia": "Origen académico; la licencia de redistribución de la copia no está especificada, por verificar.", "src": "../juego/diabetes-imc-progresion.json", "n": 442, "r": 0.59}, {"id": "sensor-gas-benceno-respuesta", "sector": "Electrónica y sensores", "areas": "ciencia-de-datos,ingenieria-electronica", "dif": 2, "titulo": "Calibrar un sensor de gas", "contexto": "Eres ingeniero de instrumentación. Un sensor de óxido metálico instalado en una calle de una ciudad italiana no mide directamente la concentración de benceno: da una señal eléctrica. Para calibrarlo comparas su señal con las medidas de un analizador de referencia.", "mision": "estimar la señal del sensor para tres concentraciones de benceno.", "xn": "Benceno (analizador de referencia)", "xq": "el benceno medido por el analizador", "xu": "µg/m³", "xd": 1, "yn": "Señal del sensor", "yq": "la señal del sensor", "yu": "unidades del sensor", "yd": 0, "xl": "Benceno medido por el analizador de referencia (µg/m³)", "yl": "Señal del sensor de óxido metálico (unidades del sensor)", "nota": "Muestra de 3.000 horas reales de 2004 y 2005 (de unas 9.000 válidas), con el sensor junto a una carretera. La relación es muy fuerte, pero no exactamente recta: la señal se curva y sube más despacio con concentraciones altas, así que la recta falla un poco en los extremos. Se han quitado las horas sin medida.", "fuente": "UCI Machine Learning Repository, Air Quality (nº 360), S. De Vito y otros (2008)", "licencia": "Licencia CC BY 4.0, según la ficha de UCI (por confirmar).", "src": "../juego/sensor-gas-benceno-respuesta.json", "n": 3000, "r": 0.98}, {"id": "procesadores-memoria-rendimiento", "sector": "Electrónica y sensores", "areas": "ciencia-de-datos,ingenieria-electronica", "dif": 3, "titulo": "Memoria y rendimiento de un procesador", "contexto": "Eres analista de hardware a finales de los años 80. Los fabricantes publican el rendimiento relativo de cada procesador, y quieres saber si basta con mirar su memoria principal máxima para anticipar cuánto rinde.", "mision": "estimar el rendimiento publicado de tres procesadores a partir de su memoria principal máxima.", "xn": "Memoria principal máxima", "xq": "la memoria principal máxima", "xu": "KB", "xd": 0, "yn": "Rendimiento relativo publicado", "yq": "el rendimiento relativo", "yu": "puntos", "yd": 0, "xl": "Memoria principal máxima (KB)", "yl": "Rendimiento relativo publicado (puntos)", "nota": "209 procesadores reales de los años 70 y 80. La mayoría tiene poca memoria y unos pocos tienen muchísima, así que los puntos se amontonan a la izquierda y alguno se aleja mucho. Esos casos extremos tiran de la recta, que se equivoca en los procesadores más modestos.", "fuente": "UCI Machine Learning Repository, Computer Hardware (nº 29), P. Ein-Dor y J. Feldmesser (1987)", "licencia": "Licencia CC BY 4.0, según la ficha de UCI (por confirmar).", "src": "../juego/procesadores-memoria-rendimiento.json", "n": 209, "r": 0.86}, {"id": "acerera-reactiva-consumo", "sector": "Industria y energía", "areas": "ciencia-de-datos,ingenieria-electronica", "dif": 3, "titulo": "El consumo eléctrico de una acería", "contexto": "Trabajas en el departamento de energía de una pequeña acería de Corea del Sur. La compañía eléctrica factura por la energía consumida, pero también penaliza la energía reactiva. Quieres saber cómo se relacionan.", "mision": "estimar el consumo de energía en tres tramos de 15 minutos a partir de su energía reactiva.", "xn": "Energía reactiva inductiva", "xq": "la energía reactiva", "xu": "kVArh", "xd": 1, "yn": "Consumo de energía", "yq": "el consumo de energía", "yu": "kWh", "yd": 1, "xl": "Energía reactiva inductiva (kVArh)", "yl": "Energía consumida en 15 minutos (kWh)", "nota": "Muestra de 3.000 lecturas reales, de 15 minutos cada una, de 35.040 en total (un año). La relación general es fuerte, pero hay dos regímenes: muchas lecturas con la fábrica casi parada y otras a pleno funcionamiento, y entre ambos la recta no sirve igual de bien.", "fuente": "UCI Machine Learning Repository, Steel Industry Energy Consumption (nº 851), V. E. Sathishkumar y otros (2020)", "licencia": "Licencia CC BY 4.0, según la ficha de UCI (por confirmar).", "src": "../juego/acerera-reactiva-consumo.json", "n": 3000, "r": 0.89}, {"id": "paises-pib-esperanza-vida", "sector": "Salud", "areas": "ciencia-de-datos,inteligencia-artificial", "dif": 3, "titulo": "¿Vive más quien vive en un país más rico?", "contexto": "Trabajas en un organismo de salud pública. Quieres saber si la riqueza de un país permite anticipar cuántos años vive de media su población.", "mision": "estimar la esperanza de vida de tres países a partir de su PIB por habitante.", "xn": "PIB por habitante", "xq": "el PIB por habitante", "xu": "$", "xd": 0, "yn": "Esperanza de vida", "yq": "la esperanza de vida", "yu": "años", "yd": 1, "xl": "PIB por habitante (dólares)", "yl": "Esperanza de vida al nacer (años)", "nota": "142 países, datos de 2007. La relación no es una recta: la esperanza de vida sube muy deprisa en los países pobres cuando mejoran un poco y casi se detiene en los ricos. Con una recta, los países más pobres y los más ricos quedan mal estimados.", "fuente": "Gapminder (datos de 2007, copia incluida en plotly)", "licencia": "Licencia CC BY 4.0 de Gapminder (por confirmar).", "src": "../juego/paises-pib-esperanza-vida.json", "n": 142, "r": 0.68}, {"id": "propinas-cuenta-propina", "sector": "Economía y vivienda", "areas": "ciencia-de-datos", "dif": 2, "titulo": "¿Cuánta propina dejan?", "contexto": "Eres camarero en un restaurante de Estados Unidos y quieres anticipar cuánta propina recibirás según el importe de la cuenta.", "mision": "estimar la propina de tres mesas a partir del importe de su cuenta.", "xn": "Importe de la cuenta", "xq": "el importe de la cuenta", "xu": "$", "xd": 2, "yn": "Propina", "yq": "la propina", "yu": "$", "yd": 2, "xl": "Importe de la cuenta ($)", "yl": "Propina ($)", "nota": "244 mesas atendidas por un mismo camarero durante unos meses. La propina sube con la cuenta, pero cada cliente decide la suya: a la misma cuenta hay propinas muy distintas, y la dispersión crece con el importe.", "fuente": "Bryant y Smith (1995), Practical Data Analysis: Case Studies in Business Statistics; copia incluida en plotly", "licencia": "Origen académico; licencia de redistribución no especificada, por verificar.", "src": "../juego/propinas-cuenta-propina.json", "n": 244, "r": 0.68}, {"id": "hogares-engel-ingreso-alimentacion", "sector": "Economía y vivienda", "areas": "ciencia-de-datos", "dif": 2, "titulo": "Lo que gastan en comer los hogares, según lo que ingresan", "contexto": "Eres estadístico en 1857 y estudias los presupuestos de familias obreras belgas. Quieres saber qué parte del dinero se va en comida cuando la familia gana más.", "mision": "estimar el gasto anual en alimentación de tres hogares a partir de su ingreso anual.", "xn": "Ingreso anual del hogar", "xq": "el ingreso anual", "xu": "francos belgas", "xd": 0, "yn": "Gasto en alimentación", "yq": "el gasto en alimentación", "yu": "francos belgas", "yd": 0, "xl": "Ingreso anual del hogar (francos belgas)", "yl": "Gasto anual en alimentación (francos belgas)", "nota": "235 hogares reales del siglo XIX, los datos con los que Ernst Engel formuló su ley: a más ingresos, se gasta más en comida, pero la proporción baja. La dispersión crece con el ingreso: los hogares ricos gastan en comida cantidades muy variadas.", "fuente": "Ernst Engel (1857), datos históricos incluidos en el paquete statsmodels", "licencia": "Datos históricos de dominio público; el paquete statsmodels usa licencia BSD.", "src": "../juego/hogares-engel-ingreso-alimentacion.json", "n": 235, "r": 0.91}, {"id": "pasajeros-aereos-tiempo", "sector": "Transporte", "areas": "ciencia-de-datos,aeronautica-mantenimiento", "dif": 3, "titulo": "Pasajeros de líneas aéreas, mes a mes", "contexto": "Trabajas en una aerolínea a comienzos de los años 60. Quieres saber cómo ha crecido el número de pasajeros internacionales desde 1949 para planificar cuántos aviones harán falta.", "mision": "estimar los pasajeros de tres fechas distintas.", "xn": "Fecha (año)", "xq": "la fecha (en años)", "xu": "", "xpor": "año", "xd": 1, "yn": "Pasajeros internacionales", "yq": "los pasajeros internacionales", "yu": "miles", "yd": 0, "xl": "Fecha (año)", "yl": "Pasajeros internacionales al mes (miles)", "nota": "144 meses reales, de 1949 a 1960. La tendencia sube, pero no en línea recta: crece cada vez más deprisa, y encima hay un ciclo anual (más pasajeros en verano). Una recta se queda corta al final y estima de más al principio. Pasa lo mismo si se extrapola al futuro.", "fuente": "Box, Jenkins y Reinsel (1976), serie AirPassengers, incluida en R (paquete datasets)", "licencia": "Conjunto clásico incluido en R; licencia por verificar.", "src": "../juego/pasajeros-aereos-tiempo.json", "n": 144, "r": 0.92}, {"id": "geiser-espera-erupcion", "sector": "Medio ambiente", "areas": "ciencia-de-datos", "dif": 2, "titulo": "El géiser Old Faithful", "contexto": "Eres guía del parque de Yellowstone. Los turistas esperan junto al géiser Old Faithful y preguntan cuánto durará la próxima erupción según lo que se ha tardado en llegar.", "mision": "estimar la duración de tres erupciones a partir del tiempo de espera desde la anterior.", "xn": "Tiempo de espera", "xq": "el tiempo de espera", "xu": "min", "xd": 0, "yn": "Duración de la erupción", "yq": "la duración de la erupción", "yu": "min", "yd": 1, "xl": "Tiempo de espera hasta la erupción (min)", "yl": "Duración de la erupción (min)", "nota": "272 erupciones reales. Los puntos forman dos nubes: erupciones cortas y erupciones largas, con poco en medio. La recta pasa entre las dos y acierta menos en cada una por separado que si las conocieras.", "fuente": "A. Azzalini y A. W. Bowman (1990), datos del géiser Old Faithful, incluidos en R (paquete datasets)", "licencia": "Conjunto clásico incluido en R; licencia por verificar.", "src": "../juego/geiser-espera-erupcion.json", "n": 272, "r": 0.9}, {"id": "ozono-temperatura-nueva-york", "sector": "Medio ambiente", "areas": "ciencia-de-datos", "dif": 3, "titulo": "El ozono y el calor en Nueva York", "contexto": "Trabajas en la agencia ambiental de Nueva York. El ozono a nivel del suelo es un contaminante que se forma con el calor y el sol, y quieres saber cuánto sube con la temperatura.", "mision": "estimar el ozono de tres días a partir de su temperatura máxima.", "xn": "Temperatura máxima", "xq": "la temperatura máxima", "xu": "°F", "xd": 0, "yn": "Ozono", "yq": "el ozono", "yu": "ppb", "yd": 0, "xl": "Temperatura máxima (°F)", "yl": "Ozono medio (partes por mil millones)", "nota": "116 días reales, de mayo a septiembre de 1973 (se han quitado los días sin medida). La temperatura está en grados Fahrenheit. El ozono sube más deprisa a partir de cierto calor, así que la relación se curva, y la dispersión crece con la temperatura.", "fuente": "Departamento de Conservación del Estado de Nueva York y Servicio Meteorológico Nacional (1973), airquality, incluido en R (paquete datasets)", "licencia": "Conjunto clásico incluido en R; licencia por verificar.", "src": "../juego/ozono-temperatura-nueva-york.json", "n": 116, "r": 0.7}, {"id": "frenado-velocidad-distancia", "sector": "Transporte", "areas": "ciencia-de-datos", "dif": 3, "titulo": "Cuánto cuesta frenar", "contexto": "Trabajas en seguridad vial. Quieres saber cuánto espacio necesita un coche para detenerse según la velocidad a la que circulaba.", "mision": "estimar la distancia de frenado de tres coches a partir de su velocidad.", "xn": "Velocidad", "xq": "la velocidad", "xu": "mph", "xd": 0, "yn": "Distancia de frenado", "yq": "la distancia de frenado", "yu": "pies", "yd": 0, "xl": "Velocidad (millas por hora)", "yl": "Distancia de frenado (pies)", "nota": "50 pruebas reales de los años 20, con coches de la época. La distancia no crece en línea recta, sino más deprisa (con el cuadrado de la velocidad, por la física del frenado), así que la recta falla a velocidades bajas y altas. Es un caso pequeño: hay pocos datos.", "fuente": "M. Ezekiel (1930), datos de frenado, incluidos en R (paquete datasets, conjunto cars)", "licencia": "Conjunto clásico incluido en R; licencia por verificar.", "src": "../juego/frenado-velocidad-distancia.json", "n": 50, "r": 0.81}, {"id": "diamantes-quilates-precio", "sector": "Economía y vivienda", "areas": "ciencia-de-datos", "dif": 3, "titulo": "Cuánto vale un diamante", "contexto": "Eres tasador en una joyería. Quieres una primera estimación del precio de un diamante a partir de su peso, antes de mirar el color o la pureza.", "mision": "estimar el precio de tres diamantes a partir de su peso en quilates.", "xn": "Peso", "xq": "el peso", "xu": "quilates", "xd": 2, "yn": "Precio", "yq": "el precio", "yu": "$", "yd": 0, "xl": "Peso (quilates)", "yl": "Precio ($)", "nota": "Muestra de 3.000 diamantes (de 53.940). El precio crece con el peso, pero cada vez más deprisa, y la dispersión aumenta: dos diamantes del mismo peso pueden costar muy distinto según su calidad. La recta se equivoca por debajo en los pequeños y se dispersa en los grandes.", "fuente": "Conjunto diamonds, paquete ggplot2 de R (datos de la web de diamantes)", "licencia": "Datos distribuidos con ggplot2; licencia de los datos por verificar.", "src": "../juego/diamantes-quilates-precio.json", "n": 3000, "r": 0.92}, {"id": "rio-nilo-anio-caudal", "sector": "Medio ambiente", "areas": "ciencia-de-datos", "dif": 4, "titulo": "El caudal del Nilo, año a año", "contexto": "Eres hidrólogo y estudias el caudal anual del río Nilo en Asuán desde 1871. Quieres saber si el río lleva cada vez menos agua.", "mision": "estimar el caudal del Nilo para tres años distintos.", "xn": "Año", "xq": "el año", "xu": "", "xpor": "año", "xd": 0, "yn": "Caudal anual", "yq": "el caudal anual", "yu": "10⁸ m³", "yd": 0, "xl": "Año", "yl": "Caudal anual del Nilo en Asuán (10⁸ m³)", "nota": "100 años reales, de 1871 a 1970. En conjunto el caudal baja, pero lo hace de golpe: hay un salto de nivel hacia 1898, que suele atribuirse a las obras de la primera presa de Asuán. Una recta mezcla dos épocas distintas y explica poco.", "fuente": "Cobb (1978), serie del Nilo, incluida en el paquete statsmodels", "licencia": "Datos históricos; el paquete statsmodels usa licencia BSD (por verificar el origen de los datos).", "src": "../juego/rio-nilo-anio-caudal.json", "n": 100, "r": -0.47}], NIVEL='regresion-avanzado', MEDIO=('regresion-avanzado'==='regresion-medio'), AV=('regresion-avanzado'==='regresion-avanzado'), TC=2.0244, CLAVE='mm-juego:'+NIVEL, NP=40, PROY='../proyectos/potencia-central-regresion-simple-paso-';
var ultimo=-1, S=null, cache={};
function $(s,c){return (c||document).querySelector(s);}
function $$(s,c){return Array.prototype.slice.call((c||document).querySelectorAll(s));}
function fmt(v,d){return v.toLocaleString('es-ES',{minimumFractionDigits:d,maximumFractionDigits:d});}
function fs(v){var a=Math.abs(v); if(a===0) return '0'; var d=Math.max(0,Math.min(6,3-Math.floor(Math.log(a)/Math.LN10))); return fmt(v,d);}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
function un(u){return u?' ('+esc(u)+')':'';}
function sp(u){return u?' '+esc(u):'';}
function num(s){var v=parseFloat(String(s).replace(',','.')); return isFinite(v)?v:null;}
function shuffle(a){for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1)),t=a[i];a[i]=a[j];a[j]=t;}return a;}
function cargar(c){
  if(c.D) return Promise.resolve(c.D);
  if(!cache[c.id]) cache[c.id]=new Promise(function(ok,fail){
    function porScript(){var s=document.createElement('script'); s.onload=function(){if(window.MMD&&window.MMD[c.id]) ok(window.MMD[c.id]); else fail(new Error('no'));}; s.onerror=function(){fail(new Error('no'));}; s.src=c.src.replace(/[.]json$/,'.js'); document.head.appendChild(s);}
    if(location.protocol==='file:'){porScript();return;}
    fetch(c.src).then(function(r){if(!r.ok) throw new Error('no'); return r.json();}).then(ok,porScript);
  });
  return cache[c.id];
}
function ols(x,y){
  var n=x.length,mx=0,my=0,i; for(i=0;i<n;i++){mx+=x[i];my+=y[i];} mx/=n; my/=n;
  var sxx=0,sxy=0,syy=0; for(i=0;i<n;i++){sxx+=(x[i]-mx)*(x[i]-mx); sxy+=(x[i]-mx)*(y[i]-my); syy+=(y[i]-my)*(y[i]-my);}
  var m=sxy/sxx,b=my-m*mx,r=sxy/Math.sqrt(sxx*syy); return {m:m,b:b,r:r,r2:r*r,sst:syy,mx:mx,my:my};
}
function evalua(x,y,m,b){var sse=0,i; for(i=0;i<x.length;i++){var e=y[i]-(m*x[i]+b); sse+=e*e;} return {sse:sse,rmse:Math.sqrt(sse/x.length)};}
function ticks(a,b,n){var paso=(b-a)/n,p=Math.pow(10,Math.floor(Math.log(paso)/Math.LN10)),f=paso/p,q=f<1.5?1:f<3?2:f<7?5:10; paso=q*p; var t=[],v=Math.ceil(a/paso)*paso; for(;v<=b+1e-9;v+=paso) t.push(v); return t;}

var CJ=CLAVE+':jugados';
function jugados(){try{return JSON.parse(localStorage.getItem(CJ)||'[]');}catch(e){return [];}}
function marca(id){var j=jugados(); if(j.indexOf(id)<0) j.push(id); try{localStorage.setItem(CJ,JSON.stringify(j));}catch(e){}}
var PLANT=[
 {t:'Horas de estudio y nota del examen',ctx:'Eres profesor y quieres saber cuánto influye el tiempo de estudio en la nota de un examen tipo test.',mis:'estimar la nota de tres alumnos según las horas que estudiaron.',xn:'Horas de estudio',xq:'las horas de estudio',xu:'h',xd:1,yn:'Nota del examen',yq:'la nota del examen',yu:'puntos',yd:1,x0:0.5,x1:12,y0:25,y1:92,xl:'Horas de estudio (h)',yl:'Nota (sobre 100)'},
 {t:'Temperatura y venta de helados',ctx:'Gestionas un quiosco de helados en una playa y quieres prever cuántos venderás según el calor que haga.',mis:'estimar las ventas diarias de tres días según su temperatura máxima.',xn:'Temperatura máxima',xq:'la temperatura máxima',xu:'°C',xd:0,yn:'Helados vendidos',yq:'los helados vendidos',yu:'unidades',yd:0,x0:16,x1:38,y0:40,y1:420,xl:'Temperatura máxima (°C)',yl:'Helados vendidos al día'},
 {t:'Viento y potencia de un aerogenerador',ctx:'Trabajas en un parque eólico y quieres anticipar la potencia que entregará un aerogenerador según el viento.',mis:'estimar la potencia de tres momentos según la velocidad del viento.',xn:'Velocidad del viento',xq:'la velocidad del viento',xu:'m/s',xd:1,yn:'Potencia entregada',yq:'la potencia entregada',yu:'kW',yd:0,x0:3.5,x1:12.5,y0:60,y1:1150,xl:'Velocidad del viento (m/s)',yl:'Potencia (kW)'},
 {t:'Horas de motor y desgaste de un álabe',ctx:'Eres técnico de mantenimiento aeronáutico y mides el desgaste de los álabes de turbina en cada inspección boroscópica.',mis:'estimar el desgaste de tres álabes según las horas de funcionamiento del motor.',xn:'Horas de funcionamiento',xq:'las horas de funcionamiento',xu:'h',xd:0,yn:'Desgaste del borde del álabe',yq:'el desgaste del álabe',yu:'mm',yd:2,x0:300,x1:6000,y0:0.05,y1:0.9,xl:'Horas de funcionamiento (h)',yl:'Desgaste (mm)'},
 {t:'Kilómetros y precio de un coche usado',ctx:'Vendes coches de ocasión y quieres fijar un precio razonable según el kilometraje.',mis:'estimar el precio de tres coches según sus kilómetros.',xn:'Kilometraje',xq:'el kilometraje',xu:'km',xd:0,yn:'Precio',yq:'el precio',yu:'€',yd:0,x0:10000,x1:200000,y0:19000,y1:4500,xl:'Kilometraje (km)',yl:'Precio (€)'},
 {t:'Superficie y precio de una vivienda',ctx:'Trabajas en una inmobiliaria y quieres tasar pisos de un mismo barrio por su tamaño.',mis:'estimar el precio de tres pisos según su superficie.',xn:'Superficie',xq:'la superficie',xu:'m²',xd:0,yn:'Precio',yq:'el precio',yu:'miles de €',yd:0,x0:40,x1:200,y0:95,y1:430,xl:'Superficie (m²)',yl:'Precio (miles de €)'},
 {t:'Minutos de ejercicio y calorías',ctx:'Eres entrenador y registras cuántas calorías gasta un grupo de personas en sesiones de ejercicio moderado.',mis:'estimar las calorías gastadas en tres sesiones según su duración.',xn:'Duración de la sesión',xq:'la duración de la sesión',xu:'min',xd:0,yn:'Calorías gastadas',yq:'las calorías gastadas',yu:'kcal',yd:0,x0:10,x1:90,y0:70,y1:720,xl:'Duración (min)',yl:'Calorías (kcal)'},
 {t:'Días de cultivo y altura de una planta',ctx:'Cultivas tomates en un invernadero y quieres prever su altura según los días desde la siembra.',mis:'estimar la altura de tres plantas según los días de cultivo.',xn:'Días desde la siembra',xq:'los días desde la siembra',xu:'días',xd:0,yn:'Altura de la planta',yq:'la altura de la planta',yu:'cm',yd:0,x0:7,x1:70,y0:4,y1:95,xl:'Días desde la siembra',yl:'Altura (cm)'}
];
function gauss(){var u=1-Math.random(),v=Math.random(); return Math.sqrt(-2*Math.log(u))*Math.cos(2*Math.PI*v);}
function sintetico(){
  var P=PLANT[Math.floor(Math.random()*PLANT.length)], f=0.85+0.3*Math.random(), g=0.9+0.2*Math.random();
  var x0=P.x0*g, x1=P.x1*g, y0=P.y0*f, y1=P.y1*f, r=0.6+0.35*Math.random(), sd=Math.abs(y1-y0)*0.2887*Math.sqrt(1/(r*r)-1);
  var t=[],p=[],i; for(i=0;i<300;i++){var x=x0+(x1-x0)*Math.random(); t.push(Math.round(x*100)/100); p.push(Math.round((y0+(y1-y0)*(x-x0)/(x1-x0)+sd*gauss())*1000)/1000);}
  var c={}; for(var k in P) c[k]=P[k]; c.id='sint-'+Date.now(); c.sint=true; c.titulo=P.t; c.contexto=P.ctx; c.mision=P.mis;
  c.D={t:t,p:p}; c.nota='Datos sintéticos generados por el juego para este caso: sus valores son inventados, aunque verosímiles. Sirven para practicar cuando ya has resuelto todos los casos reales de este nivel.';
  c.fuente='Generador de Mente Máquina'; c.licencia='Datos sintéticos, sin licencia de terceros.'; return c;
}
function nuevaRonda(){
  var jug=jugados(), libres=CASOS.filter(function(c){return jug.indexOf(c.id)<0;}), c, pedido=null;
  try{var qm=/[?&]caso=([^&]+)/.exec(location.search); if(qm){pedido=CASOS.filter(function(x){return x.id===decodeURIComponent(qm[1]);})[0]||null;}}catch(e){}
  if(pedido){ raiz.innerHTML='<p class="jg-carga">Cargando el caso elegido…</p>'; c=pedido; c.libres=libres.length; c.elegido=true; }
  else if(libres.length){ raiz.innerHTML='<p class="jg-carga">Eligiendo un caso real que no hayas jugado…</p>'; c=libres[Math.floor(Math.random()*libres.length)]; c.libres=libres.length; }
  else { raiz.innerHTML='<p class="jg-carga">Has resuelto todos los casos reales de este nivel. Generando un caso nuevo…</p>'; c=sintetico(); }
  c.total=CASOS.length;
  cargar(c).then(function(D){ S=prepara(c,D); pinta_ronda(); }).catch(function(){
    raiz.innerHTML='<p class="vacio">No se han podido cargar los datos de este caso. Recarga la página.</p>';
  });
}
function prepara(c,D){
  var N=D.t.length, idx=[],i; for(i=0;i<N;i++) idx.push(i); shuffle(idx);
  var tr=idx.slice(0,NP), resto=idx.slice(NP);
  var x=tr.map(function(i){return D.t[i];}), y=tr.map(function(i){return D.p[i];});
  var xmn=Math.min.apply(null,x), xmx=Math.max.apply(null,x);
  var cand=resto.filter(function(i){return D.t[i]>xmn&&D.t[i]<xmx;}).sort(function(a,b){return D.t[a]-D.t[b];});
  var tercio=Math.floor(cand.length/3), pr=[];
  for(i=0;i<3;i++){var lo=i*tercio, hi=i===2?cand.length:(i+1)*tercio; pr.push(cand[lo+Math.floor(Math.random()*(hi-lo))]);}
  var ex=pr.map(function(i){return D.t[i];}), ey=pr.map(function(i){return D.p[i];});
  var ia=ols(x,y), ev=evalua(x,y,ia.m,ia.b);
  var rg=xmx-xmn;
  return {c:c,N:N,x:x,y:y,ex:ex,ey:ey,ia:ia,ev:ev,xout:xmx+0.3*rg,xmn:xmn,xmx:xmx,
          ymn:Math.min.apply(null,y),ymx:Math.max.apply(null,y),um:(MEDIO||AV)?null:0,yc:ia.my,ub:ia.my,reveal:false,ans:{},intento:0,nota1:null};
}
function pinta_ronda(){
  if(MEDIO) return pinta_medio();
  if(AV) return pinta_av();
  var c=S.c, ia=S.ia, mR=2.5*Math.abs(ia.m), yrg=0.75*(S.ymx-S.ymn), un_x=c.xu||c.xq;
  var L=['A','B','C'];
  raiz.innerHTML=
  '<section class="jg-card"><div class="jg-etq">'+(c.sint?'Caso sintético (inventado)':'Caso real '+(c.total-c.libres+1)+' de '+c.total)+(S.intento?' · repetición, no puntúa':'')+'</div>'+
  '<h2>'+esc(c.titulo)+'</h2><p>'+esc(c.contexto)+'</p>'+
  '<p class="jg-tarea"><b>Tu misión:</b> '+esc(c.mision)+'</p>'+
  '<p class="jg-datos">Tienes <b>'+NP+'</b> registros reales (de '+fmt(S.N,0)+' que tiene la tabla completa). <b>'+esc(c.xn)+'</b>'+un(c.xu)+' es la entrada (x) y <b>'+esc(c.yn)+'</b>'+un(c.yu)+', lo que hay que predecir (y).</p></section>'+
  '<section class="jg-card"><h3>Los datos</h3><div class="jg-cv"><canvas id="jg-cv"></canvas></div>'+
  '<p class="jg-leyenda"><span class="p1"></span> registros reales · <span class="p2"></span> tu recta · líneas ámbar: los tres valores de x que tendrás que predecir (A, B y C)</p>'+
  '<p><button class="jg-btn" id="jg-csv" type="button">⬇ Descargar los '+NP+' registros (CSV)</button></p>'+
  '<details class="jg-det"><summary>Ver la tabla de datos</summary><div class="jg-sc"><table class="jg-tb"><thead><tr><th>#</th><th>'+esc(c.xl)+'</th><th>'+esc(c.yl)+'</th></tr></thead><tbody>'+
  S.x.map(function(v,i){return '<tr><td>'+(i+1)+'</td><td>'+fmt(v,c.xd)+'</td><td>'+fmt(S.y[i],c.yd+1)+'</td></tr>';}).join('')+'</tbody></table></div></details></section>'+
  '<section class="jg-card"><h3>Las preguntas</h3>'+
  q_radio(1,'¿Qué tipo de relación ves entre '+esc(c.xq)+' y '+esc(c.yq)+'?',[['pos','Positiva: si x sube, y tiende a subir'],['neg','Negativa: si x sube, y tiende a bajar'],['nula','No hay relación clara']])+
  q_radio(2,'¿Qué fuerza tiene esa relación?',[['debil','Débil (la nube es casi redonda)'],['mod','Moderada (sube o baja, pero muy abierta)'],['fuerte','Fuerte (los puntos siguen una línea)']])+
  '<div class="jg-q"><b>3. Dibuja tu recta.</b> Mueve la pendiente y el intercepto hasta que la recta pase lo mejor posible por la nube. El error (SSE) debe bajar.'+
  '<div class="jg-sl"><label>Pendiente m ('+esc(c.yu)+' por cada '+esc(un_x)+') <output id="jg-mv"></output><input type="range" id="jg-m" min="'+(-mR)+'" max="'+mR+'" step="'+(mR/300)+'" value="0"></label>'+
  '<label>Altura de la recta en el centro de los datos (cuando x = '+fmt(ia.mx,c.xd)+') <output id="jg-bv"></output><input type="range" id="jg-b" min="'+(ia.my-yrg)+'" max="'+(ia.my+yrg)+'" step="'+(yrg/300)+'" value="'+ia.my+'"></label>'+
  '<small class="jg-bcalc">Con esa altura, el intercepto b (el valor en x = 0) sale solo: <b id="jg-b2"></b></small></div>'+
  '<div class="jg-kp"><div><small>Tu SSE</small><b id="jg-sse"></b></div><div><small>Tu R²</small><b id="jg-r2"></b></div><div><small>Tu RMSE</small><b id="jg-rm"></b></div></div></div>'+
  '<div class="jg-q"><b>4. Predice.</b> Con tu recta (o con tu ojo), ¿qué valor de '+esc(c.yq)+' esperas para cada caso?'+un(c.yu)+'<div class="jg-pred">'+
  S.ex.map(function(v,i){return '<label><span>'+L[i]+': '+esc(c.xn)+' = <b>'+fmt(v,c.xd)+'</b>'+sp(c.xu)+'</span><input type="text" inputmode="decimal" class="jg-p" data-i="'+i+'" placeholder="tu predicción"></label>';}).join('')+'</div></div>'+
  q_radio(5,'Te piden predecir para '+esc(c.xq)+' = '+fmt(S.xout,c.xd)+sp(c.xu)+', que está fuera del rango de tus datos ('+fmt(S.xmn,c.xd)+' a '+fmt(S.xmx,c.xd)+'). ¿Qué haces?',[['si','Me fío: la recta lo calcula igual'],['no','No me fío: no hay datos ahí, es extrapolar']])+
  q_radio(6,'¿Qué R² esperas de la mejor recta posible con estos '+NP+' registros?',[['bajo','Bajo (menos de 0,3)'],['medio','Medio (entre 0,3 y 0,7)'],['alto','Alto (más de 0,7)']])+
  '<p class="jg-aviso" id="jg-aviso"></p><button class="jg-btn" id="jg-comp" disabled>Comparar con la IA</button></section>'+
  '<div id="jg-res"></div>';
  $('#jg-m').addEventListener('input',actualiza); $('#jg-b').addEventListener('input',actualiza);
  $$('#jg input[type=radio]').forEach(function(e){e.addEventListener('change',valida);});
  $$('.jg-p').forEach(function(e){e.addEventListener('input',valida);});
  if($('#jg-csv')) $('#jg-csv').addEventListener('click',csvDescarga);
  $('#jg-comp').addEventListener('click',comparar);
  actualiza(); valida(); dibuja();
}
function q_radio(n,txt,ops){
  return '<div class="jg-q"><b>'+n+'. '+txt+'</b><div class="jg-ops">'+ops.map(function(o){return '<label><input type="radio" name="q'+n+'" value="'+o[0]+'"> '+o[1]+'</label>';}).join('')+'</div></div>';
}
function actualiza(){
  S.um=parseFloat($('#jg-m').value); S.yc=parseFloat($('#jg-b').value); S.ub=S.yc-S.um*S.ia.mx;
  var e=evalua(S.x,S.y,S.um,S.ub), r2=1-e.sse/S.ia.sst;
  $('#jg-mv').textContent=fs(S.um); $('#jg-bv').textContent=fs(S.yc); $('#jg-b2').textContent=fs(S.ub)+sp(S.c.yu);
  $('#jg-sse').textContent=fs(e.sse); $('#jg-r2').textContent=fmt(r2,3); $('#jg-rm').textContent=fs(e.rmse)+' '+S.c.yu;
  dibuja();
}
function valida(){
  if(MEDIO||AV) return valida_medio();
  var ok=true,f=[1,2,5,6]; f.forEach(function(n){ if(!$('input[name=q'+n+']:checked')) ok=false; });
  $$('.jg-p').forEach(function(e){ if(num(e.value)===null) ok=false; });
  $('#jg-comp').disabled=!ok; $('#jg-aviso').textContent=ok?'':'Responde todas las preguntas y escribe las tres predicciones para poder comparar.';
}
function dibuja(sel){
  var cv=$(sel||'#jg-cv'); if(!cv) return; var c=S.c;
  var W=cv.parentNode.clientWidth||640, H=Math.round(Math.min(380,Math.max(260,W*0.55))), dpr=window.devicePixelRatio||1;
  cv.width=W*dpr; cv.height=H*dpr; cv.style.width=W+'px'; cv.style.height=H+'px';
  var g=cv.getContext('2d'); g.setTransform(dpr,0,0,dpr,0,0); g.clearRect(0,0,W,H);
  var L=60,R=14,T=14,B=40, xa=Math.min(S.xmn,Math.min.apply(null,S.ex)), xb=Math.max(S.xmx,Math.max.apply(null,S.ex));
  var ya=S.ymn, yb=S.ymx;
  if(S.reveal){ S.ey.concat(S.pu,S.pa).forEach(function(v){ya=Math.min(ya,v);yb=Math.max(yb,v);}); }
  var px=(xb-xa)*0.05, py=(yb-ya)*0.08; xa-=px; xb+=px; ya-=py; yb+=py;
  function X(v){return L+(v-xa)/(xb-xa)*(W-L-R);} function Y(v){return H-B-(v-ya)/(yb-ya)*(H-T-B);}
  g.font='12px sans-serif'; g.strokeStyle='#22304a'; g.fillStyle='#9aa8bf'; g.lineWidth=1;
  ticks(ya,yb,5).forEach(function(v){g.beginPath();g.moveTo(L,Y(v));g.lineTo(W-R,Y(v));g.stroke();g.textAlign='right';g.fillText(fmt(v,v%1?1:0),L-6,Y(v)+4);});
  ticks(xa,xb,6).forEach(function(v){g.beginPath();g.moveTo(X(v),T);g.lineTo(X(v),H-B);g.stroke();g.textAlign='center';g.fillText(fmt(v,v%1?1:0),X(v),H-B+16);});
  g.fillStyle='#cbd5e1'; g.textAlign='center'; g.fillText(c.xl,L+(W-L-R)/2,H-6);
  g.save(); g.translate(14,T+(H-T-B)/2); g.rotate(-Math.PI/2); g.fillText(c.yl,0,0); g.restore();
  g.fillStyle='rgba(56,189,248,.7)'; S.x.forEach(function(v,i){g.beginPath();g.arc(X(v),Y(S.y[i]),3,0,6.3);g.fill();});
  g.save(); g.beginPath(); g.rect(L,T,W-L-R,H-T-B); g.clip();
  function recta(m,b,col,dash,w){g.strokeStyle=col;g.lineWidth=w;g.setLineDash(dash);g.beginPath();g.moveTo(X(xa),Y(m*xa+b));g.lineTo(X(xb),Y(m*xb+b));g.stroke();g.setLineDash([]);}
  if(S.um!==null&&isFinite(S.um)&&isFinite(S.ub)) recta(S.um,S.ub,'#60a5fa',[],2.5);
  if(S.reveal) recta(S.ia.m,S.ia.b,'#4ade80',[7,5],2.5);
  g.restore();
  ['A','B','C'].forEach(function(l,i){
    g.strokeStyle='#fbbf24'; g.setLineDash([4,4]); g.lineWidth=1.2; g.beginPath(); g.moveTo(X(S.ex[i]),T); g.lineTo(X(S.ex[i]),H-B); g.stroke(); g.setLineDash([]);
    g.fillStyle='#fbbf24'; g.textAlign='center'; g.fillText(l,X(S.ex[i]),T+11);
    if(S.reveal){
      g.fillStyle='#fff'; g.beginPath(); g.arc(X(S.ex[i]),Y(S.ey[i]),6,0,6.3); g.fill();
      g.fillStyle='#60a5fa'; g.fillRect(X(S.ex[i])-4,Y(S.pu[i])-4,8,8);
      g.fillStyle='#4ade80'; g.beginPath(); g.moveTo(X(S.ex[i]),Y(S.pa[i])-6); g.lineTo(X(S.ex[i])+6,Y(S.pa[i])); g.lineTo(X(S.ex[i]),Y(S.pa[i])+6); g.lineTo(X(S.ex[i])-6,Y(S.pa[i])); g.fill();
    }
  });
}
function comparar(){
  if(MEDIO) return comparar_medio();
  if(AV) return comparar_av();
  var c=S.c, ia=S.ia, L=['A','B','C'];
  S.reveal=true; S.pu=$$('.jg-p').map(function(e){return num(e.value);}); S.pa=S.ex.map(function(v){return ia.m*v+ia.b;});
  var ans={}; [1,2,5,6].forEach(function(n){ans[n]=$('input[name=q'+n+']:checked').value;});
  var eu=evalua(S.x,S.y,S.um,S.ub), ratio=Math.min(1,S.ev.sse/eu.sse), r2u=1-eu.sse/ia.sst;
  var ptsRecta=40*ratio, ptsPred=0, filas='';
  S.ex.forEach(function(v,i){
    var eU=Math.abs(S.pu[i]-S.ey[i]), eA=Math.abs(S.pa[i]-S.ey[i]), p=10*Math.max(0,1-eU/(3*S.ev.rmse)); ptsPred+=p;
    filas+='<tr><td>'+L[i]+'</td><td>'+fmt(v,c.xd)+'</td><td>'+fmt(S.pu[i],c.yd+1)+'</td><td>'+fmt(S.pa[i],c.yd+1)+'</td><td><b>'+fmt(S.ey[i],c.yd+1)+'</b></td><td>'+fmt(eU,c.yd+1)+'</td><td>'+fmt(eA,c.yd+1)+'</td><td>'+(eU<eA?'<span class="jg-ok">Tú</span>':(eU===eA?'Empate':'IA'))+'</td></tr>';
  });
  var rr=ia.r>0.1?'pos':(ia.r<-0.1?'neg':'nula'), af=Math.abs(ia.r), ff=af<0.3?'debil':(af<0.7?'mod':'fuerte'), r2c=ia.r2<0.3?'bajo':(ia.r2<0.7?'medio':'alto');
  var NOM={pos:'Positiva',neg:'Negativa',nula:'Sin relación clara',debil:'Débil',mod:'Moderada',fuerte:'Fuerte',si:'Me fío',no:'No me fío (extrapolar)',bajo:'Bajo (< 0,3)',medio:'Medio (0,3–0,7)',alto:'Alto (> 0,7)'};
  var conc=[
   {n:1,t:'Tipo de relación',cor:rr,exp:'En esta muestra r = '+fmt(ia.r,3)+'.',paso:4},
   {n:2,t:'Fuerza de la relación',cor:ff,exp:'|r| = '+fmt(af,3)+': por debajo de 0,3 es débil, hasta 0,7 moderada y por encima fuerte.',paso:4},
   {n:5,t:'Extrapolar',cor:'no',exp:'Fuera del rango de los datos la recta no tiene información: es una extrapolación y no hay que fiarse.',paso:9},
   {n:6,t:'R² esperado',cor:r2c,exp:'La mejor recta de esta muestra tiene R² = '+fmt(ia.r2,3)+'.',paso:7}];
  var ptsConc=0, tc='';
  conc.forEach(function(q){var ok=ans[q.n]===q.cor; if(ok) ptsConc+=7.5; q.ok=ok;
    tc+='<tr><td>'+esc(q.t)+'</td><td>'+NOM[ans[q.n]]+'</td><td>'+NOM[q.cor]+'</td><td>'+(ok?'<span class="jg-ok">✓</span>':'<span class="jg-ko">✗</span>')+'</td><td>'+esc(q.exp)+'</td></tr>';});
  var nota=Math.round(ptsRecta+ptsPred+ptsConc), cal=nota>=85?'Sobresaliente':nota>=70?'Notable':nota>=50?'Aprobado':'A repasar';
  var aciertos=[], fallos=[];
  if(ratio>=0.8) aciertos.push('Tu recta está muy cerca de la mejor posible (SSE solo un '+fmt((eu.sse/S.ev.sse-1)*100,0)+' % mayor).'); else fallos.push('Tu recta deja un SSE '+fmt(eu.sse/S.ev.sse,1)+' veces el de la IA. Ajusta primero la pendiente y luego el intercepto. <a href="'+PROY+'6.html">Repasa el paso 6</a>.');
  var gan=0; S.ex.forEach(function(v,i){ if(Math.abs(S.pu[i]-S.ey[i])<Math.abs(S.pa[i]-S.ey[i])) gan++; });
  if(gan>0) aciertos.push('En '+gan+' de 3 predicciones te acercaste más al valor real que la IA. Es posible: la recta de la IA es la mejor para los '+NP+' registros, no para los nuevos.');
  if(ptsPred<18) fallos.push('Tus predicciones se alejan bastante del valor real. Léelas sobre la recta, no a ojo. <a href="'+PROY+'7.html">Repasa el paso 7</a>.');
  conc.forEach(function(q){ if(q.ok) aciertos.push('Acertaste: '+q.t.toLowerCase()+'.'); else fallos.push('Fallaste: '+q.t.toLowerCase()+'. <a href="'+PROY+q.paso+'.html">Repasa el paso '+q.paso+'</a>.'); });
  var hist=[]; try{hist=JSON.parse(localStorage.getItem(CLAVE)||'[]');}catch(e){}
  if(!S.intento){ S.nota1=nota; hist.push({n:nota,c:c.id}); hist=hist.slice(-10); try{localStorage.setItem(CLAVE,JSON.stringify(hist));}catch(e){} if(!c.sint) marca(c.id); }
  var ult=hist.slice(-3), media=ult.reduce(function(a,b){return a+b.n;},0)/ult.length, consejo;
  if(ult.length>=3&&media>=80) consejo='Tu media de las últimas 3 rondas es '+fmt(media,0)+': estás listo para subir al nivel medio (lo abriremos pronto).';
  else if(nota<50) consejo='Conviene que te quedes en este nivel y repases los pasos indicados antes de otra ronda.';
  else consejo='Sigue en el nivel básico: con 3 rondas seguidas por encima de 80 de media te propondré subir'+(ult.length>=3?' (ahora llevas '+fmt(media,0)+')':'')+'.';
  if(S.intento) consejo='Repetición de práctica: no puntúa. Tu nota oficial en este caso fue '+S.nota1+'. Esta vez has sacado '+nota+(nota>S.nota1?' (has mejorado).':'.');
  $('#jg-res').innerHTML=
  '<section class="jg-card jg-nota"><div class="jg-n"><b>'+nota+'</b><small>/ 100</small></div><div><h2>'+cal+'</h2><p>'+consejo+'</p></div></section>'+
  '<section class="jg-card"><h3>Tu recta contra la de la IA</h3><div class="jg-cv"><canvas id="jg-cv2"></canvas></div>'+
  '<p class="jg-leyenda"><span class="p2"></span> tu recta · <span class="p3"></span> recta de la IA · ◯ valor real · ■ tu predicción · ◆ predicción de la IA</p>'+
  '<table class="jg-tb"><thead><tr><th></th><th>Pendiente m</th><th>Intercepto b</th><th>SSE</th><th>R²</th><th>RMSE</th></tr></thead><tbody>'+
  '<tr><td>Tú</td><td>'+fs(S.um)+'</td><td>'+fs(S.ub)+'</td><td>'+fs(eu.sse)+'</td><td>'+fmt(r2u,3)+'</td><td>'+fs(eu.rmse)+'</td></tr>'+
  '<tr><td>IA (mínimos cuadrados)</td><td>'+fs(ia.m)+'</td><td>'+fs(ia.b)+'</td><td>'+fs(S.ev.sse)+'</td><td>'+fmt(ia.r2,3)+'</td><td>'+fs(S.ev.rmse)+'</td></tr></tbody></table>'+
  '<p class="jg-nota-p">Sobre los '+NP+' registros que viste, la IA no puede perder en SSE: su recta es, matemáticamente, la de menor error. La partida de verdad está abajo, en datos que ninguno de los dos había visto.</p></section>'+
  '<section class="jg-card"><h3>Predicciones sobre datos nuevos</h3><div class="jg-sc"><table class="jg-tb"><thead><tr><th></th><th>'+esc(c.xn)+'</th><th>Tu predicción</th><th>IA</th><th>Valor real</th><th>Tu error</th><th>Error IA</th><th>Más cerca</th></tr></thead><tbody>'+filas+'</tbody></table></div></section>'+
  '<section class="jg-card"><h3>Preguntas de comprensión</h3><div class="jg-sc"><table class="jg-tb"><thead><tr><th>Pregunta</th><th>Tu respuesta</th><th>Correcta</th><th></th><th>Por qué</th></tr></thead><tbody>'+tc+'</tbody></table></div></section>'+
  '<section class="jg-card"><h3>Valoración</h3><div class="jg-val"><div><h4>En qué has acertado</h4><ul>'+(aciertos.length?aciertos.map(function(t){return '<li>'+t+'</li>';}).join(''):'<li>Esta vez nada: ¡a por la siguiente!</li>')+'</ul></div>'+
  '<div><h4>En qué has fallado</h4><ul>'+(fallos.length?fallos.map(function(t){return '<li>'+t+'</li>';}).join(''):'<li>Sin fallos en esta ronda.</li>')+'</ul></div></div>'+
  '<p class="jg-reparto">Puntuación: recta '+fmt(ptsRecta,0)+'/40 · predicciones '+fmt(ptsPred,0)+'/30 · preguntas '+fmt(ptsConc,0)+'/30.</p>'+
  '<p class="jg-fuente"><b>Sobre estos datos:</b> '+esc(c.nota)+'</p><p class="jg-fuente">Fuente: '+esc(c.fuente)+'. '+esc(c.licencia)+'</p>'+
  '<button class="jg-btn" id="jg-rep">Reintentar este caso (no puntúa)</button> <button class="jg-btn" id="jg-nueva">Nueva ronda con otro caso</button></section>';
  $('#jg-comp').disabled=true; $$('#jg input').forEach(function(e){e.disabled=true;});
  $('#jg-rep').addEventListener('click',function(){ S.um=(MEDIO||AV)?null:0; S.yc=S.ia.my; S.ub=S.ia.my; S.reveal=false; S.intento++; window.scrollTo(0,0); pinta_ronda(); });
  $('#jg-nueva').addEventListener('click',function(){window.scrollTo(0,0); nuevaRonda();});
  dibuja(); dibuja('#jg-cv2');
  $('#jg-res').scrollIntoView({behavior:'smooth',block:'start'});
}

function csvDescarga(){
  var t=S.c.xl.replace(/[;,]/g,' ')+','+S.c.yl.replace(/[;,]/g,' ')+'\n'; S.x.forEach(function(v,i){t+=v+','+S.y[i]+'\n';});
  var a=document.createElement('a'); a.href=URL.createObjectURL(new Blob([t],{type:'text/csv;charset=utf-8'})); a.download='registros-'+S.c.id+'.csv'; document.body.appendChild(a); a.click(); a.remove();
}
function opsPorc(r2){
  var c=Math.round(r2*100), v=[c,100-c,Math.round(c/2),Math.min(99,c+25),Math.max(1,c-25)], o=[],i;
  for(i=0;i<v.length&&o.length<3;i++){ if(o.indexOf(v[i])<0&&Math.abs(v[i]-c)+0===Math.abs(v[i]-c)&&(i===0||Math.abs(v[i]-c)>=8)) o.push(v[i]); }
  while(o.length<3) o.push(Math.max(1,Math.min(99,c+10*o.length+10)));
  return {ops:shuffle(o.map(function(x){return [String(x),'Alrededor del '+x+' %'];})),cor:String(c)};
}
function pinta_medio(){
  var c=S.c, ia=S.ia, L=['A','B','C'], po=opsPorc(ia.r2); S.po=po;
  var pen=shuffle([['ok','Lo que cambia '+esc(c.yq)+' por cada unidad que aumenta '+esc(c.xq)],['b','El valor de '+esc(c.yq)+' cuando '+esc(c.xq)+' vale 0'],['r2','Cuánto de bien se ajusta la recta a los puntos']]);
  var filas=S.x.map(function(v,i){return '<tr><td>'+(i+1)+'</td><td>'+fmt(v,c.xd)+'</td><td>'+fmt(S.y[i],c.yd+1)+'</td></tr>';}).join('');
  raiz.innerHTML=
  '<section class="jg-card"><div class="jg-etq">'+(c.sint?'Caso sintético (inventado)':'Caso real '+(c.total-c.libres+1)+' de '+c.total)+(S.intento?' · repetición, no puntúa':'')+' · Nivel medio: con cálculos</div>'+
  '<h2>'+esc(c.titulo)+'</h2><p>'+esc(c.contexto)+'</p><p class="jg-tarea"><b>Tu misión:</b> '+esc(c.mision)+'</p>'+
  '<p class="jg-datos">Tienes <b>'+NP+'</b> registros reales (de '+fmt(S.N,0)+' que tiene la tabla completa). <b>'+esc(c.xn)+'</b>'+un(c.xu)+' es x y <b>'+esc(c.yn)+'</b>'+un(c.yu)+' es y. En este nivel <b>calculas tú</b> la recta con cualquier herramienta (Excel, Colab, calculadora) y escribes los resultados.</p></section>'+
  '<section class="jg-card"><h3>Los datos</h3><div class="jg-cv"><canvas id="jg-cv"></canvas></div>'+
  '<p class="jg-leyenda"><span class="p1"></span> registros reales · <span class="p2"></span> tu recta (aparece cuando escribes m y b) · líneas ámbar: los tres valores de x que tendrás que predecir</p>'+
  '<p><button class="jg-btn" id="jg-csv" type="button">⬇ Descargar los '+NP+' registros (CSV)</button></p>'+
  '<details class="jg-det"><summary>Ver la tabla de datos</summary><div class="jg-sc"><table class="jg-tb"><thead><tr><th>#</th><th>'+esc(c.xl)+'</th><th>'+esc(c.yl)+'</th></tr></thead><tbody>'+filas+'</tbody></table></div></details></section>'+
  '<section class="jg-card"><h3>Tus cálculos</h3>'+
  '<div class="jg-q"><b>1. La recta de mínimos cuadrados.</b> Pendiente m e intercepto b de y = m·x + b. Usa punto como decimal o coma.<div class="jg-pred">'+
  '<label><span>Pendiente m ('+esc(c.yu||'y')+' por cada '+esc(c.xpor||c.xu||'unidad de x')+')</span><input type="text" inputmode="decimal" class="jg-in" id="jg-im" placeholder="m"></label>'+
  '<label><span>Intercepto b'+un(c.yu)+'</span><input type="text" inputmode="decimal" class="jg-in" id="jg-ib" placeholder="b"></label></div></div>'+
  '<div class="jg-q"><b>2. El error de tu recta sobre los '+NP+' registros.</b> SSE = suma de los errores al cuadrado, y R².<div class="jg-pred">'+
  '<label><span>SSE</span><input type="text" inputmode="decimal" class="jg-in" id="jg-isse" placeholder="SSE"></label>'+
  '<label><span>R² (entre 0 y 1)</span><input type="text" inputmode="decimal" class="jg-in" id="jg-ir2" placeholder="R²"></label></div></div>'+
  '<div class="jg-q"><b>3. Predice con tu recta</b> '+esc(c.yq)+un(c.yu)+' en cada caso:<div class="jg-pred">'+
  S.ex.map(function(v,i){return '<label><span>'+L[i]+': '+esc(c.xn)+' = <b>'+fmt(v,c.xd)+'</b>'+sp(c.xu)+'</span><input type="text" inputmode="decimal" class="jg-p" data-i="'+i+'" placeholder="predicción"></label>';}).join('')+'</div></div>'+
  q_radio(5,'Te piden predecir para '+esc(c.xq)+' = '+fmt(S.xout,c.xd)+sp(c.xu)+', fuera del rango de tus datos ('+fmt(S.xmn,c.xd)+' a '+fmt(S.xmx,c.xd)+'). ¿Qué haces?',[['si','Me fío: la recta lo calcula igual'],['no','No me fío: no hay datos ahí, es extrapolar']])+
  q_radio(6,'Con el R² de la mejor recta, ¿qué porcentaje de la variación de '+esc(c.yq)+' explica la recta?',po.ops)+
  q_radio(7,'¿Qué significa la pendiente m?',pen)+
  '<p class="jg-aviso" id="jg-aviso"></p><button class="jg-btn" id="jg-comp" disabled>Comparar con la IA</button></section>'+
  '<div id="jg-res"></div>';
  $('#jg-csv').addEventListener('click',csvDescarga);
  function ev(){ var m=num($('#jg-im').value), b=num($('#jg-ib').value); S.um=(m!==null&&b!==null)?m:null; S.ub=b; dibuja(); valida(); }
  $('#jg-im').addEventListener('input',ev); $('#jg-ib').addEventListener('input',ev);
  $$('#jg input[type=radio]').forEach(function(e){e.addEventListener('change',valida);});
  $$('.jg-p,.jg-in').forEach(function(e){e.addEventListener('input',valida);});
  $('#jg-comp').addEventListener('click',comparar); valida(); dibuja();
}
function valida_medio(){
  var ok=true; (AV?[5,6,7,8]:[5,6,7]).forEach(function(n){ if(!$('input[name=q'+n+']:checked')) ok=false; });
  $$('.jg-p,.jg-p2,.jg-in').forEach(function(e){ if(num(e.value)===null) ok=false; });
  $('#jg-comp').disabled=!ok; $('#jg-aviso').textContent=ok?'':'Escribe todos los cálculos y responde las preguntas para poder comparar.';
}
function tramo(err,t1,t2,pt){return err<=t1?pt:(err<=t2?pt/2:0);}
function comparar_medio(){
  var c=S.c, ia=S.ia, L=['A','B','C'];
  S.reveal=true; S.pu=$$('.jg-p').map(function(e){return num(e.value);}); S.pa=S.ex.map(function(v){return ia.m*v+ia.b;});
  var m=num($('#jg-im').value), b=num($('#jg-ib').value), sseU=num($('#jg-isse').value), r2U=num($('#jg-ir2').value);
  S.um=m; S.ub=b;
  var eu=evalua(S.x,S.y,m,b), yc=m*ia.mx+b, dy=Math.abs(yc-ia.my);
  var pM=tramo(Math.abs(m-ia.m)/Math.abs(ia.m),0.03,0.10,10), pB=tramo(dy,0.15*S.ev.rmse,0.5*S.ev.rmse,10);
  var pS=tramo(Math.abs(sseU-eu.sse)/eu.sse,0.05,0.15,8), r2Real=1-eu.sse/ia.sst, pR=tramo(Math.abs(r2U-r2Real),0.02,0.05,7);
  var ptsPred=0, filas='';
  S.ex.forEach(function(v,i){
    var eU=Math.abs(S.pu[i]-S.ey[i]), eA=Math.abs(S.pa[i]-S.ey[i]), p=10*Math.max(0,1-eU/(3*S.ev.rmse)); ptsPred+=p;
    filas+='<tr><td>'+L[i]+'</td><td>'+fmt(v,c.xd)+'</td><td>'+fmt(S.pu[i],c.yd+1)+'</td><td>'+fmt(S.pa[i],c.yd+1)+'</td><td><b>'+fmt(S.ey[i],c.yd+1)+'</b></td><td>'+fmt(eU,c.yd+1)+'</td><td>'+fmt(eA,c.yd+1)+'</td><td>'+(eU<eA?'<span class="jg-ok">Tú</span>':(eU===eA?'Empate':'IA'))+'</td></tr>';
  });
  var ans={}; [5,6,7].forEach(function(n){ans[n]=$('input[name=q'+n+']:checked').value;});
  var NOM={si:'Me fío',no:'No me fío (extrapolar)',ok:'Lo que cambia y por cada unidad de x',b:'El valor de y cuando x vale 0',r2:'Cuánto se ajusta la recta'};
  var conc=[{n:5,t:'Extrapolar',cor:'no',paso:9,exp:'Fuera del rango de los datos la recta no tiene información: es una extrapolación.',nom:NOM[ans[5]],cn:NOM.no,w:12},
            {n:6,t:'Qué explica el R²',cor:po_c(),paso:7,exp:'R² = '+fmt(ia.r2,3)+': la recta explica ≈ '+fmt(ia.r2*100,0)+' % de la variación de y.',nom:'Alrededor del '+ans[6]+' %',cn:'Alrededor del '+po_c()+' %',w:12},
            {n:7,t:'Significado de la pendiente',cor:'ok',paso:6,exp:'La pendiente es el cambio de y por cada unidad que aumenta x. El valor en x = 0 es b y el ajuste es R².',nom:NOM[ans[7]],cn:NOM.ok,w:11}];
  function po_c(){return S.po.cor;}
  var ptsConc=0, tc='';
  conc.forEach(function(q){var ok=ans[q.n]===q.cor; if(ok) ptsConc+=q.w; q.ok=ok;
    tc+='<tr><td>'+esc(q.t)+'</td><td>'+esc(q.nom)+'</td><td>'+esc(q.cn)+'</td><td>'+(ok?'<span class="jg-ok">✓</span>':'<span class="jg-ko">✗</span>')+'</td><td>'+esc(q.exp)+'</td></tr>';});
  var ptsCalc=pM+pB+pS+pR, nota=Math.round(ptsCalc+ptsPred+ptsConc), cal=nota>=85?'Sobresaliente':nota>=70?'Notable':nota>=50?'Aprobado':'A repasar';
  var aciertos=[],fallos=[];
  (pM===10?aciertos:fallos).push(pM===10?'Pendiente correcta.':'Tu pendiente ('+fs(m)+') se aparta de la de mínimos cuadrados ('+fs(ia.m)+'). <a href="'+PROY+'6.html">Repasa el paso 6</a>.');
  (pB===10?aciertos:fallos).push(pB===10?'Tu recta pasa por donde debe en el centro de los datos.':'Tu recta queda a '+fs(dy)+sp(c.yu)+' de la correcta en el centro de los datos. Revisa el intercepto.');
  (pS===8?aciertos:fallos).push(pS===8?'SSE coherente con tu recta.':'El SSE que escribes ('+fs(sseU)+') no corresponde a tu recta (sería '+fs(eu.sse)+'). <a href="'+PROY+'6.html">Repasa el paso 6</a>.');
  (pR===7?aciertos:fallos).push(pR===7?'R² coherente con tu recta.':'Tu R² ('+fmt(r2U,3)+') no corresponde a tu recta (sería '+fmt(r2Real,3)+'). <a href="'+PROY+'7.html">Repasa el paso 7</a>.');
  if(ptsPred<18) fallos.push('Tus predicciones se alejan del valor real. Compruébalas sustituyendo x en tu recta.');
  var gan=0; S.ex.forEach(function(v,i){ if(Math.abs(S.pu[i]-S.ey[i])<Math.abs(S.pa[i]-S.ey[i])) gan++; });
  if(gan>0) aciertos.push('En '+gan+' de 3 predicciones te acercaste más al valor real que la IA.');
  conc.forEach(function(q){ if(q.ok) aciertos.push('Acertaste: '+q.t.toLowerCase()+'.'); else fallos.push('Fallaste: '+q.t.toLowerCase()+'. <a href="'+PROY+q.paso+'.html">Repasa el paso '+q.paso+'</a>.'); });
  var hist=[]; try{hist=JSON.parse(localStorage.getItem(CLAVE)||'[]');}catch(e){}
  if(!S.intento){ S.nota1=nota; hist.push({n:nota,c:c.id}); hist=hist.slice(-10); try{localStorage.setItem(CLAVE,JSON.stringify(hist));}catch(e){} if(!c.sint) marca(c.id); }
  var ult=hist.slice(-3), media=ult.reduce(function(a,b2){return a+b2.n;},0)/ult.length, consejo;
  if(S.intento) consejo='Repetición de práctica: no puntúa. Tu nota oficial en este caso fue '+S.nota1+'. Esta vez has sacado '+nota+(nota>S.nota1?' (has mejorado).':'.');
  else if(ult.length>=3&&media>=80) consejo='Tu media de las últimas 3 rondas es '+fmt(media,0)+': estás listo para el nivel avanzado (lo abriremos pronto).';
  else if(nota<50) consejo='Conviene que repases los pasos indicados antes de otra ronda; si el cálculo te cuesta, practica antes en el nivel básico.';
  else consejo='Sigue en el nivel medio: con 3 rondas seguidas por encima de 80 de media te propondré subir'+(ult.length>=3?' (ahora llevas '+fmt(media,0)+')':'')+'.';
  $('#jg-res').innerHTML=
  '<section class="jg-card jg-nota"><div class="jg-n"><b>'+nota+'</b><small>/ 100</small></div><div><h2>'+cal+'</h2><p>'+consejo+'</p></div></section>'+
  '<section class="jg-card"><h3>Tu recta contra la de la IA</h3><div class="jg-cv"><canvas id="jg-cv2"></canvas></div>'+
  '<p class="jg-leyenda"><span class="p2"></span> tu recta · <span class="p3"></span> recta de la IA · ◯ valor real · ■ tu predicción · ◆ predicción de la IA</p>'+
  '<table class="jg-tb"><thead><tr><th></th><th>Pendiente m</th><th>Intercepto b</th><th>SSE</th><th>R²</th></tr></thead><tbody>'+
  '<tr><td>Tú (lo que escribiste)</td><td>'+fs(m)+'</td><td>'+fs(b)+'</td><td>'+fs(sseU)+'</td><td>'+fmt(r2U,3)+'</td></tr>'+
  '<tr><td>Tu recta, calculada</td><td>'+fs(m)+'</td><td>'+fs(b)+'</td><td>'+fs(eu.sse)+'</td><td>'+fmt(r2Real,3)+'</td></tr>'+
  '<tr><td>IA (mínimos cuadrados)</td><td>'+fs(ia.m)+'</td><td>'+fs(ia.b)+'</td><td>'+fs(S.ev.sse)+'</td><td>'+fmt(ia.r2,3)+'</td></tr></tbody></table>'+
  '<p class="jg-nota-p">Si calculas bien, tu recta coincide con la de la IA: es el mismo método, y es normal empatar en la recta. Aquí se puntúa que los cálculos sean correctos y coherentes, y lo que decides con ellos.</p></section>'+
  '<section class="jg-card"><h3>Predicciones sobre datos nuevos</h3><div class="jg-sc"><table class="jg-tb"><thead><tr><th></th><th>'+esc(c.xn)+'</th><th>Tu predicción</th><th>IA</th><th>Valor real</th><th>Tu error</th><th>Error IA</th><th>Más cerca</th></tr></thead><tbody>'+filas+'</tbody></table></div></section>'+
  '<section class="jg-card"><h3>Preguntas de comprensión</h3><div class="jg-sc"><table class="jg-tb"><thead><tr><th>Pregunta</th><th>Tu respuesta</th><th>Correcta</th><th></th><th>Por qué</th></tr></thead><tbody>'+tc+'</tbody></table></div></section>'+
  '<section class="jg-card"><h3>Valoración</h3><div class="jg-val"><div><h4>En qué has acertado</h4><ul>'+(aciertos.length?aciertos.map(function(t){return '<li>'+t+'</li>';}).join(''):'<li>Esta vez nada: ¡a por la siguiente!</li>')+'</ul></div>'+
  '<div><h4>En qué has fallado</h4><ul>'+(fallos.length?fallos.map(function(t){return '<li>'+t+'</li>';}).join(''):'<li>Sin fallos en esta ronda.</li>')+'</ul></div></div>'+
  '<p class="jg-reparto">Puntuación: cálculos '+fmt(ptsCalc,0)+'/35 · predicciones '+fmt(ptsPred,0)+'/30 · preguntas '+fmt(ptsConc,0)+'/35.</p>'+
  '<p class="jg-fuente"><b>Sobre estos datos:</b> '+esc(c.nota)+'</p><p class="jg-fuente">Fuente: '+esc(c.fuente)+'. '+esc(c.licencia)+'</p>'+
  '<button class="jg-btn" id="jg-rep">Reintentar este caso (no puntúa)</button> <button class="jg-btn" id="jg-nueva">Nueva ronda con otro caso</button></section>';
  $('#jg-comp').disabled=true; $$('#jg input').forEach(function(e){e.disabled=true;});
  $('#jg-rep').addEventListener('click',function(){ S.um=null; S.reveal=false; S.intento++; window.scrollTo(0,0); pinta_ronda(); });
  $('#jg-nueva').addEventListener('click',function(){window.scrollTo(0,0); nuevaRonda();});
  dibuja(); dibuja('#jg-cv2'); $('#jg-res').scrollIntoView({behavior:'smooth',block:'start'});
}

function diag(){
  var n=S.x.length,ia=S.ia,sxx=0,i; for(i=0;i<n;i++) sxx+=(S.x[i]-ia.mx)*(S.x[i]-ia.mx);
  var s2=S.ev.sse/(n-2), s=Math.sqrt(s2), sem=s/Math.sqrt(sxx), cook=[], lev=[], res=[];
  for(i=0;i<n;i++){ var h=1/n+(S.x[i]-ia.mx)*(S.x[i]-ia.mx)/sxx, e=S.y[i]-(ia.m*S.x[i]+ia.b); lev.push(h); res.push(e); cook.push(e*e/(2*s2)*h/((1-h)*(1-h))); }
  var imax=0, ilev=0; for(i=1;i<n;i++){ if(cook[i]>cook[imax]) imax=i; if(lev[i]>lev[ilev]) ilev=i; }
  var mx=0,ma=0,k; for(i=0;i<n;i++){mx+=S.x[i];ma+=Math.abs(res[i]);} mx/=n; ma/=n; var sxa=0,saa=0,sxx2=0;
  for(i=0;i<n;i++){ sxa+=(S.x[i]-mx)*(Math.abs(res[i])-ma); saa+=Math.pow(Math.abs(res[i])-ma,2); sxx2+=Math.pow(S.x[i]-mx,2); }
  var rh=sxa/Math.sqrt(saa*sxx2);
  function pi(x0){var h=Math.sqrt(1+1/n+(x0-ia.mx)*(x0-ia.mx)/sxx), c=ia.m*x0+ia.b; return {c:c,lo:c-TC*s*h,hi:c+TC*s*h};}
  return {s:s,sem:sem,sxx:sxx,imax:imax,ilev:ilev,rh:rh,pi:pi,cook:cook,icl:[ia.m-TC*sem,ia.m+TC*sem]};
}
function pinta_av(){
  var c=S.c, ia=S.ia, L=['A','B','C'], D=diag(); S.D=D;
  var cand=[D.imax]; if(D.ilev!==D.imax) cand.push(D.ilev); while(cand.length<3){var r=Math.floor(Math.random()*S.x.length); if(cand.indexOf(r)<0) cand.push(r);}
  var opI=shuffle(cand.map(function(i){return [String(i),'El registro nº '+(i+1)+' ('+fmt(S.x[i],c.xd)+sp(c.xu)+', '+fmt(S.y[i],c.yd+1)+sp(c.yu)+')'];}));
  var filas=S.x.map(function(v,i){return '<tr><td>'+(i+1)+'</td><td>'+fmt(v,c.xd)+'</td><td>'+fmt(S.y[i],c.yd+1)+'</td></tr>';}).join('');
  raiz.innerHTML=
  '<section class="jg-card"><div class="jg-etq">'+(c.sint?'Caso sintético (inventado)':'Caso real '+(c.total-c.libres+1)+' de '+c.total)+(S.intento?' · repetición, no puntúa':'')+' · Nivel avanzado: inferencia y diagnóstico</div>'+
  '<h2>'+esc(c.titulo)+'</h2><p>'+esc(c.contexto)+'</p><p class="jg-tarea"><b>Tu misión:</b> '+esc(c.mision)+' Esta vez no basta con un número: debes decir <b>cuánta confianza merece</b> y vigilar que el modelo no te engañe.</p>'+
  '<p class="jg-datos">Tienes <b>'+NP+'</b> registros reales (de '+fmt(S.N,0)+'). <b>'+esc(c.xn)+'</b>'+un(c.xu)+' es x y <b>'+esc(c.yn)+'</b>'+un(c.yu)+' es y. Calcula con Excel, Colab o calculadora. Para el 95 % usa <b>t = 2,024</b> (38 grados de libertad).</p></section>'+
  '<section class="jg-card"><h3>Los datos</h3><div class="jg-cv"><canvas id="jg-cv"></canvas></div>'+
  '<p class="jg-leyenda"><span class="p1"></span> registros reales · <span class="p2"></span> tu recta · líneas ámbar: los tres valores de x que debes predecir</p>'+
  '<p><button class="jg-btn" id="jg-csv" type="button">⬇ Descargar los '+NP+' registros (CSV)</button></p>'+
  '<details class="jg-det"><summary>Ver la tabla de datos</summary><div class="jg-sc"><table class="jg-tb"><thead><tr><th>#</th><th>'+esc(c.xl)+'</th><th>'+esc(c.yl)+'</th></tr></thead><tbody>'+filas+'</tbody></table></div></details></section>'+
  '<section class="jg-card"><h3>Tus cálculos</h3>'+
  '<div class="jg-q"><b>1. La recta.</b><div class="jg-pred"><label><span>Pendiente m</span><input type="text" inputmode="decimal" class="jg-in" id="jg-im" placeholder="m"></label><label><span>Intercepto b'+un(c.yu)+'</span><input type="text" inputmode="decimal" class="jg-in" id="jg-ib" placeholder="b"></label></div></div>'+
  '<div class="jg-q"><b>2. ¿Cuánta confianza merece la pendiente?</b> Error típico de los residuos s = √(SSE/(n−2)), error estándar de m, y el intervalo de confianza al 95 % de m (m ± t·SE).<div class="jg-pred">'+
  '<label><span>s (error típico residual)'+un(c.yu)+'</span><input type="text" inputmode="decimal" class="jg-in" id="jg-is" placeholder="s"></label>'+
  '<label><span>Error estándar de m</span><input type="text" inputmode="decimal" class="jg-in" id="jg-isem" placeholder="SE(m)"></label>'+
  '<label><span>IC 95 % de m: límite inferior</span><input type="text" inputmode="decimal" class="jg-in" id="jg-ilo" placeholder="inferior"></label>'+
  '<label><span>IC 95 % de m: límite superior</span><input type="text" inputmode="decimal" class="jg-in" id="jg-ihi" placeholder="superior"></label></div></div>'+
  '<div class="jg-q"><b>3. Intervalos de predicción al 95 %</b> para tres casos nuevos (donde caerá el 95 % de los valores reales):'+
  S.ex.map(function(v,i){return '<div class="jg-pred"><label><span>'+L[i]+': '+esc(c.xn)+' = <b>'+fmt(v,c.xd)+'</b>'+sp(c.xu)+' → desde</span><input type="text" inputmode="decimal" class="jg-p" data-i="'+i+'" placeholder="inferior"></label><label><span>hasta</span><input type="text" inputmode="decimal" class="jg-p2" data-i="'+i+'" placeholder="superior"></label></div>';}).join('')+'</div>'+
  q_radio(5,'Te piden predecir para '+esc(c.xq)+' = '+fmt(S.xout,c.xd)+sp(c.xu)+', fuera del rango de tus datos ('+fmt(S.xmn,c.xd)+' a '+fmt(S.xmx,c.xd)+'). ¿Qué haces con el intervalo de la fórmula?',[['no','No me fío: la fórmula supone que el modelo vale ahí y no lo sé'],['si','Me fío: el intervalo ya incluye la incertidumbre']])+
  q_radio(6,'¿Es significativa la pendiente (el IC 95 % de m deja fuera el 0)?',[['si','Sí: hay evidencia de relación'],['no','No: no se puede descartar pendiente 0']])+
  q_radio(7,'¿Qué registro es el más influyente (mayor distancia de Cook: lejos en x y con residuo grande)?',opI)+
  q_radio(8,'Mira los residuos: ¿cómo cambia su dispersión al aumentar x?',[['abre','Se abre: hay más dispersión con x grandes (heterocedasticidad)'],['cons','Se mantiene parecida (varianza constante)'],['cierra','Se cierra: menos dispersión con x grandes']])+
  '<p class="jg-aviso" id="jg-aviso"></p><button class="jg-btn" id="jg-comp" disabled>Comparar con la IA</button></section><div id="jg-res"></div>';
  $('#jg-csv').addEventListener('click',csvDescarga);
  function ev(){ var m=num($('#jg-im').value), b=num($('#jg-ib').value); S.um=(m!==null&&b!==null)?m:null; S.ub=b; dibuja(); valida(); }
  $('#jg-im').addEventListener('input',ev); $('#jg-ib').addEventListener('input',ev);
  $$('#jg input[type=radio]').forEach(function(e){e.addEventListener('change',valida);});
  $$('.jg-p,.jg-p2,.jg-in').forEach(function(e){e.addEventListener('input',valida);});
  $('#jg-comp').addEventListener('click',comparar); valida(); dibuja();
}
function comparar_av(){
  var c=S.c, ia=S.ia, D=S.D, L=['A','B','C'];
  var m=num($('#jg-im').value), b=num($('#jg-ib').value), sU=num($('#jg-is').value), semU=num($('#jg-isem').value), loU=num($('#jg-ilo').value), hiU=num($('#jg-ihi').value);
  var lo=$$('.jg-p').map(function(e){return num(e.value);}), hi=$$('.jg-p2').map(function(e){return num(e.value);});
  S.reveal=true; S.um=m; S.ub=b; S.pu=S.ex.map(function(v){return m*v+b;}); S.pa=S.ex.map(function(v){return ia.m*v+ia.b;});
  var yc=m*ia.mx+b, dy=Math.abs(yc-ia.my);
  var pM=tramo(Math.abs(m-ia.m)/Math.abs(ia.m),0.03,0.10,6), pB=tramo(dy,0.15*S.ev.rmse,0.5*S.ev.rmse,6);
  var pS=tramo(Math.abs(sU-D.s)/D.s,0.03,0.10,5), pE=tramo(Math.abs(semU-D.sem)/D.sem,0.03,0.10,5);
  var pI=tramo(Math.abs(loU-D.icl[0])/(2*TC*D.sem),0.03,0.10,4)+tramo(Math.abs(hiU-D.icl[1])/(2*TC*D.sem),0.03,0.10,4);
  var ptsPI=0, filas='';
  S.ex.forEach(function(v,i){
    var P=D.pi(v), l=Math.min(lo[i],hi[i]), h=Math.max(lo[i],hi[i]), dentro=S.ey[i]>=l&&S.ey[i]<=h, rat=(h-l)/(P.hi-P.lo);
    var p=(dentro?6:0)+(rat<=1.5?4:(rat<=2.5?2:0)); if(rat<0.5) p=Math.min(p,dentro?6:0); ptsPI+=p; if(!dentro) ; 
    filas+='<tr><td>'+L[i]+'</td><td>'+fmt(v,c.xd)+'</td><td>'+fmt(l,c.yd+1)+' a '+fmt(h,c.yd+1)+'</td><td>'+fmt(P.lo,c.yd+1)+' a '+fmt(P.hi,c.yd+1)+'</td><td><b>'+fmt(S.ey[i],c.yd+1)+'</b></td><td>'+(dentro?'<span class="jg-ok">dentro</span>':'<span class="jg-ko">fuera</span>')+'</td><td>'+fmt(rat,2)+'×</td></tr>';
  });
  var ans={}; [5,6,7,8].forEach(function(n){ans[n]=$('input[name=q'+n+']:checked').value;});
  var sig=(D.icl[0]>0||D.icl[1]<0)?'si':'no', het=D.rh>0.25?'abre':(D.rh<-0.25?'cierra':'cons');
  var NH={abre:'Se abre',cons:'Se mantiene',cierra:'Se cierra'}, NS={si:'Sí',no:'No'};
  var conc=[
   {t:'Extrapolar con el intervalo',cor:'no',nom:ans[5]==='no'?'No me fío':'Me fío',cn:'No me fío',paso:9,w:8,exp:'El intervalo supone que la recta sigue valiendo fuera del rango observado; eso no se puede comprobar con los datos.'},
   {t:'Significación de la pendiente',cor:sig,nom:NS[ans[6]],cn:NS[sig],paso:7,w:8,exp:'IC 95 % de m = ['+fs(D.icl[0])+'; '+fs(D.icl[1])+']: '+(sig==='si'?'no incluye el 0.':'incluye el 0.')},
   {t:'Registro más influyente',cor:String(D.imax),nom:'Registro nº '+(parseInt(ans[7],10)+1),cn:'Registro nº '+(D.imax+1),paso:8,w:12,exp:'Mayor distancia de Cook ('+fmt(D.cook[D.imax],2)+'): combina distancia al centro de x y tamaño del residuo.'},
   {t:'Dispersión de los residuos',cor:het,nom:NH[ans[8]],cn:NH[het],paso:10,w:12,exp:'Correlación entre x y |residuo| = '+fmt(D.rh,2)+': por encima de 0,25 se abre y por debajo de −0,25 se cierra.'}];
  var ptsConc=0, tc='';
  conc.forEach(function(q,k){var a=[ans[5],ans[6],ans[7],ans[8]][k], ok=(a===q.cor); if(ok) ptsConc+=q.w; q.ok=ok;
    tc+='<tr><td>'+esc(q.t)+'</td><td>'+esc(q.nom)+'</td><td>'+esc(q.cn)+'</td><td>'+(ok?'<span class="jg-ok">✓</span>':'<span class="jg-ko">✗</span>')+'</td><td>'+esc(q.exp)+'</td></tr>';});
  var ptsCalc=pM+pB+pS+pE+pI, nota=Math.round(ptsCalc+ptsPI+ptsConc), cal=nota>=85?'Sobresaliente':nota>=70?'Notable':nota>=50?'Aprobado':'A repasar';
  var aciertos=[],fallos=[];
  (pM+pB>=12?aciertos:fallos).push(pM+pB>=12?'Recta correcta.':'Tu recta se aparta de la de mínimos cuadrados (m = '+fs(ia.m)+', b = '+fs(ia.b)+').');
  (pS+pE+pI>=18?aciertos:fallos).push(pS+pE+pI>=18?'Inferencia sobre la pendiente bien calculada.':'Revisa la inferencia: s = '+fs(D.s)+', SE(m) = '+fs(D.sem)+', IC 95 % = ['+fs(D.icl[0])+'; '+fs(D.icl[1])+']. <a href="'+PROY+'7.html">Repasa el paso 7</a>.');
  (ptsPI>=24?aciertos:fallos).push(ptsPI>=24?'Tus intervalos de predicción son útiles: cubren el valor real sin ser demasiado anchos.':'Tus intervalos de predicción fallan al cubrir el valor real o son demasiado anchos/estrechos. Fórmula: ŷ ± t·s·√(1 + 1/n + (x₀−x̄)²/Sxx).');
  conc.forEach(function(q){ if(q.ok) aciertos.push('Acertaste: '+q.t.toLowerCase()+'.'); else fallos.push('Fallaste: '+q.t.toLowerCase()+'. <a href="'+PROY+q.paso+'.html">Repasa el paso '+q.paso+'</a>.'); });
  var hist=[]; try{hist=JSON.parse(localStorage.getItem(CLAVE)||'[]');}catch(e){}
  if(!S.intento){ S.nota1=nota; hist.push({n:nota,c:c.id}); hist=hist.slice(-10); try{localStorage.setItem(CLAVE,JSON.stringify(hist));}catch(e){} if(!c.sint) marca(c.id); }
  var ult=hist.slice(-3), media=ult.reduce(function(a,b2){return a+b2.n;},0)/ult.length, consejo;
  if(S.intento) consejo='Repetición de práctica: no puntúa. Tu nota oficial en este caso fue '+S.nota1+'. Esta vez has sacado '+nota+(nota>S.nota1?' (has mejorado).':'.');
  else if(ult.length>=3&&media>=80) consejo='Tu media de las últimas 3 rondas es '+fmt(media,0)+': dominas la regresión simple. Cuando abramos clasificación estarás listo para dar el salto.';
  else if(nota<50) consejo='Conviene que repases los pasos indicados; si la inferencia se te atraganta, vuelve un momento al nivel medio.';
  else consejo='Sigue en el nivel avanzado: con 3 rondas seguidas por encima de 80 de media estarás listo para el siguiente bloque'+(ult.length>=3?' (ahora llevas '+fmt(media,0)+')':'')+'.';
  $('#jg-res').innerHTML=
  '<section class="jg-card jg-nota"><div class="jg-n"><b>'+nota+'</b><small>/ 100</small></div><div><h2>'+cal+'</h2><p>'+consejo+'</p></div></section>'+
  '<section class="jg-card"><h3>Tu recta contra la de la IA</h3><div class="jg-cv"><canvas id="jg-cv2"></canvas></div>'+
  '<p class="jg-leyenda"><span class="p2"></span> tu recta · <span class="p3"></span> recta de la IA · ◯ valor real · ■ tu predicción central · ◆ predicción de la IA</p>'+
  '<table class="jg-tb"><thead><tr><th></th><th>m</th><th>b</th><th>s</th><th>SE(m)</th><th>IC 95 % de m</th></tr></thead><tbody>'+
  '<tr><td>Tú</td><td>'+fs(m)+'</td><td>'+fs(b)+'</td><td>'+fs(sU)+'</td><td>'+fs(semU)+'</td><td>'+fs(loU)+' a '+fs(hiU)+'</td></tr>'+
  '<tr><td>IA</td><td>'+fs(ia.m)+'</td><td>'+fs(ia.b)+'</td><td>'+fs(D.s)+'</td><td>'+fs(D.sem)+'</td><td>'+fs(D.icl[0])+' a '+fs(D.icl[1])+'</td></tr></tbody></table></section>'+
  '<section class="jg-card"><h3>Intervalos de predicción sobre datos nuevos</h3><div class="jg-sc"><table class="jg-tb"><thead><tr><th></th><th>'+esc(c.xn)+'</th><th>Tu intervalo</th><th>Intervalo de la IA</th><th>Valor real</th><th>¿Lo cubres?</th><th>Anchura vs IA</th></tr></thead><tbody>'+filas+'</tbody></table></div>'+
  '<p class="jg-nota-p">Un intervalo al 95 % bien calibrado cubre el valor real 19 de cada 20 veces. Aquí se premia cubrir el valor real sin dar un intervalo inútilmente ancho (hasta 1,5 veces el de la IA).</p></section>'+
  '<section class="jg-card"><h3>Diagnóstico</h3><div class="jg-sc"><table class="jg-tb"><thead><tr><th>Pregunta</th><th>Tu respuesta</th><th>Correcta</th><th></th><th>Por qué</th></tr></thead><tbody>'+tc+'</tbody></table></div></section>'+
  '<section class="jg-card"><h3>Valoración</h3><div class="jg-val"><div><h4>En qué has acertado</h4><ul>'+(aciertos.length?aciertos.map(function(t){return '<li>'+t+'</li>';}).join(''):'<li>Esta vez nada: ¡a por la siguiente!</li>')+'</ul></div>'+
  '<div><h4>En qué has fallado</h4><ul>'+(fallos.length?fallos.map(function(t){return '<li>'+t+'</li>';}).join(''):'<li>Sin fallos en esta ronda.</li>')+'</ul></div></div>'+
  '<p class="jg-reparto">Puntuación: recta e inferencia '+fmt(ptsCalc,0)+'/30 · intervalos de predicción '+fmt(ptsPI,0)+'/30 · diagnóstico '+fmt(ptsConc,0)+'/40.</p>'+
  '<p class="jg-fuente"><b>Sobre estos datos:</b> '+esc(c.nota)+'</p><p class="jg-fuente">Fuente: '+esc(c.fuente)+'. '+esc(c.licencia)+'</p>'+
  '<button class="jg-btn" id="jg-rep">Reintentar este caso (no puntúa)</button> <button class="jg-btn" id="jg-nueva">Nueva ronda con otro caso</button></section>';
  $('#jg-comp').disabled=true; $$('#jg input').forEach(function(e){e.disabled=true;});
  $('#jg-rep').addEventListener('click',function(){ S.um=null; S.reveal=false; S.intento++; window.scrollTo(0,0); pinta_ronda(); });
  $('#jg-nueva').addEventListener('click',function(){window.scrollTo(0,0); nuevaRonda();});
  dibuja(); dibuja('#jg-cv2'); $('#jg-res').scrollIntoView({behavior:'smooth',block:'start'});
}
window.addEventListener('resize',function(){ if(S&&$('#jg-cv')){ dibuja(); dibuja('#jg-cv2'); } });
nuevaRonda();
})();
