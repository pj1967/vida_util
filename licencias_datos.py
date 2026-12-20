# -*- coding: utf-8 -*-
"""Añade a licencias.json los datos de procedencia que se escriben en el LEEME de cada descarga."""
import json
L=json.load(open("licencias.json",encoding="utf-8"))
CC="Creative Commons Attribution 4.0 International (CC BY 4.0)"; CCU="https://creativecommons.org/licenses/by/4.0/"
SINLIC="No indicada en la ficha de UCI (revisada el 08/12/2026). Uso educativo con atribución completa; pendiente de aclarar con la fuente."
def e(clave,nombre,autores,anio,url,ref,doi,lic,licurl,desc,orig,mod,uso,verificada,fecha="2026-12-08",fuente="UCI Machine Learning Repository"):
    d=L.setdefault(clave,{})
    d.update({"nombre":nombre,"autores":autores,"anio":anio,"fuente_origen":fuente,"url":url,"referencia":ref,"doi":doi,"licencia":lic,"licencia_url":licurl,
              "descripcion":desc,"modificaciones_origen":orig,"modificaciones":mod,"uso":uso,"comprobada":verificada,"fecha":fecha if verificada else fecha})
CCPP=dict(nombre="Combined Cycle Power Plant",autores="Pınar Tüfekci y Heysem Kaya",anio=2014,url="https://archive.ics.uci.edu/dataset/294/combined+cycle+power+plant",
 ref="Tüfekci, P. y Kaya, H. (2014). Combined Cycle Power Plant [Dataset]. UCI Machine Learning Repository.",doi="https://doi.org/10.24432/C5002N",lic=CC,licurl=CCU,
 desc="Medias horarias de una central eléctrica de ciclo combinado: temperatura ambiente (AT), vacío del escape (V), presión ambiente (AP), humedad relativa (RH) y potencia eléctrica neta (PE). 9.568 registros.",
 orig="Ninguna conocida.",mod="Datos descargados de UCI y guardados como CSV, con las cinco columnas y los valores originales, sin filas eliminadas.",verificada=True)
e("potencia-central-regresion-simple",uso="Prácticas de regresión lineal simple: predecir la potencia a partir de la temperatura ambiente.",**CCPP)
e("potencia-central-regresion-multiple",uso="Prácticas de regresión lineal múltiple: predecir la potencia a partir de cuatro variables ambientales.",**CCPP)
e("mlp-potencia-central",uso="Prácticas de redes neuronales: predecir la potencia de la central con un perceptrón multicapa y compararlo con modelos clásicos.",**CCPP)
e("mlp-digitos",nombre="Optical Recognition of Handwritten Digits",autores="E. Alpaydin y C. Kaynak",anio=1998,url="https://archive.ics.uci.edu/dataset/80/optical+recognition+of+handwritten+digits",
 ref="Alpaydin, E. y Kaynak, C. (1998). Optical Recognition of Handwritten Digits [Dataset]. UCI Machine Learning Repository.",doi="https://doi.org/10.24432/C50P49",lic=CC,licurl=CCU,
 desc="Imágenes de dígitos escritos a mano por 43 personas, reducidas de 32 × 32 a 8 × 8 píxeles contando los puntos encendidos de cada bloque de 4 × 4 (valores de 0 a 16). La UCI publica 5.620 imágenes; 30 personas escribieron las de entrenamiento y otras 13, las de prueba.",
 orig="Ninguna conocida.",mod="Se usa la copia del conjunto de prueba (1.797 imágenes) que incluye scikit-learn (load_digits), sin filas eliminadas ni valores cambiados. En el proyecto los píxeles se dividen entre 16 o se estandarizan según el experimento.",
 uso="Prácticas de redes neuronales: reconocer dígitos escritos a mano con un perceptrón multicapa y compararlo con modelos clásicos.",verificada=True,fecha="2026-12-14")
e("consumo-coche-peso",nombre="Auto MPG",autores="R. Quinlan",anio=1993,url="https://archive.ics.uci.edu/dataset/9/auto+mpg",
 ref="Quinlan, R. (1993). Auto MPG [Dataset]. UCI Machine Learning Repository.",doi="https://doi.org/10.24432/C5859H",lic=CC,licurl=CCU,
 desc="Consumo de combustible de automóviles (millas por galón) y variables de cilindrada, cilindros, potencia, peso, aceleración, año del modelo y origen. 398 registros.",
 orig="La versión publicada por UCI excluye ocho registros del conjunto original que no tenían valor conocido de MPG.",
 mod="Datos descargados de UCI y guardados como CSV con los valores originales. En el proyecto, el peso se convierte de libras a kilogramos y el consumo de millas por galón a litros cada 100 km; el CSV conserva las unidades originales.",
 uso="Prácticas de análisis de datos y regresión para predecir el consumo de combustible a partir del peso.",verificada=True)
e("fallo-maquina-clases-desequilibradas",nombre="AI4I 2020 Predictive Maintenance Dataset",autores="S. Matzka",anio=2020,url="https://archive.ics.uci.edu/dataset/601/ai4i+2020+predictive+maintenance+dataset",
 ref="Matzka, S. (2020). AI4I 2020 Predictive Maintenance Dataset [Dataset]. UCI Machine Learning Repository.",doi="https://doi.org/10.24432/C5HS5C",lic=CC,licurl=CCU,
 desc="10.000 registros sintéticos de una máquina herramienta (calidad del producto, temperaturas, velocidad, par, desgaste) y si hubo fallo y de qué tipo. Son datos sintéticos, no medidas reales.",
 orig="Ninguna conocida.",mod="Datos descargados de UCI y guardados como CSV con los nombres de las columnas traducidos al español; valores sin cambios.",
 uso="Prácticas de clasificación con clases desequilibradas.",verificada=True)
e("fallos-planchas-acero",nombre="Steel Plates Faults",autores="M. Buscema, S. Terzi y W. Tastle",anio=2010,url="https://archive.ics.uci.edu/dataset/198/steel+plates+faults",
 ref="Buscema, M., Terzi, S. y Tastle, W. (2010). Steel Plates Faults [Dataset]. UCI Machine Learning Repository.",doi="https://doi.org/10.24432/C5J88N",lic=SINLIC,licurl="",
 desc="1.941 planchas de acero con 27 medidas de inspección de sus defectos y siete tipos de defecto.",orig="Ninguna conocida.",
 mod="Datos descargados de UCI y guardados como CSV con los nombres de las columnas traducidos al español; las siete columnas de tipo de defecto se unen en una sola columna («fallo»). Valores de las medidas sin cambios.",
 uso="Prácticas de clasificación con varias clases.",verificada=False)
HID=dict(nombre="Condition Monitoring of Hydraulic Systems",autores="Nikolai Helwig, Eliseo Pignanelli y Andreas Schütze",anio=2015,url="https://archive.ics.uci.edu/dataset/447/condition+monitoring+of+hydraulic+systems",
 ref="Helwig, N., Pignanelli, E. y Schütze, A. (2015). Condition Monitoring of Hydraulic Systems [Dataset]. UCI Machine Learning Repository.",doi="https://doi.org/10.24432/C5CW21",lic=SINLIC,licurl="",
 desc="2.205 ciclos de 60 segundos de un banco de pruebas hidráulico, con 17 sensores y el estado de enfriador, válvula, bomba y acumulador.",orig="Ninguna conocida.",
 mod="Datos descargados de UCI. Cada serie temporal de cada sensor se resume en su media por ciclo y las etiquetas de estado se unen en una sola tabla CSV.",verificada=False)
e("enfriador-hidraulico-binario",uso="Prácticas de clasificación binaria: enfriador sano o degradado.",**HID)
e("estado-circuito-hidraulico",uso="Prácticas de clasificación del estado de los componentes de un circuito hidráulico.",**HID)
e("mlp-circuito-hidraulico",uso="Prácticas de redes neuronales: estado de los componentes de un circuito hidráulico con una red de cuatro salidas.",**HID)
e("autoencoder-hidraulico",uso="Prácticas de redes neuronales: detección de componentes degradados en un circuito hidráulico con un autoencoder entrenado solo con ciclos normales.",**HID)
e("temperatura-series-jena",nombre="Jena Climate 2009-2016 (estación meteorológica del Instituto Max Planck de Biogeoquímica)",autores="Instituto Max Planck de Biogeoquímica (Jena); copia preparada por François Chollet",anio=2017,url="https://www.bgc-jena.mpg.de/wetter/",
 ref="Max Planck Institute for Biogeochemistry, Jena. Datos de la estación meteorológica del tejado del instituto (www.bgc-jena.mpg.de/wetter/). Subconjunto 2009-2016 preparado por François Chollet para «Deep Learning with Python» y distribuido en https://storage.googleapis.com/tensorflow/tf-keras-datasets/jena_climate_2009_2016.csv.zip.",doi="",lic=SINLIC,licurl="",
 desc="Una lectura cada 10 minutos de 14 variables meteorológicas (presión, temperatura, humedad, viento y derivadas) entre 2009 y 2016: 420.551 filas.",orig="Ninguna conocida de la copia del servidor de TensorFlow; la documentación de la estación indica que los datos están disponibles libremente, sin licencia ni forma de citarlos.",
 mod="El cuaderno descarga el archivo directamente del servidor de TensorFlow; no se redistribuye. Se quitan 327 filas repetidas, se marcan como datos perdidos los valores -9999 del viento, se conserva una lectura por hora (la de las :00) y se rellenan solo huecos de hasta 3 horas.",
 uso="Prácticas de series temporales: predicción de la temperatura con redes recurrentes.",verificada=False,fuente="Instituto Max Planck de Biogeoquímica (Jena)")
e("cnn-defectos-acero",nombre="NEU-CLS (defectos superficiales de bandas de acero laminado en caliente)",autores="Kechen Song y Yunhui Yan (Universidad del Noreste, Shenyang); copia en figshare de Weilin Cao",anio=2013,url="https://figshare.com/articles/dataset/NEU-CLS/28903550",
 ref="Song, K. y Yan, Y. (2013). A noise robust method based on completed local binary patterns for hot-rolled steel strip surface defects. Applied Surface Science, 285, 858-864. Copia: Cao, W. (2025). NEU-CLS [Dataset]. figshare. https://figshare.com/articles/dataset/NEU-CLS/28903550",doi="",
 lic="Creative Commons Attribution 4.0 International (CC BY 4.0), según la ficha de figshare, donde la copia la publica Weilin Cao y no los autores originales. La página de los autores no indica una licencia formal y solo pide citar su trabajo.",licurl=CCU,
 desc="1.800 imágenes en gris de 200 × 200 píxeles de seis defectos superficiales de banda de acero laminado en caliente (agrietamiento, inclusión, parche, superficie picada, cascarilla laminada y rayado), 300 por clase.",
 orig="La copia descargada trae, además de las imágenes, un archivo de etiquetas con cajas por imagen y un reparto en train (1.770 imágenes) y valid (30).",
 mod="Las imágenes y las etiquetas se redistribuyen sin cambios, pero repartidas en dos archivos (neu-cls-parte1.zip con agrietamiento, inclusión y parche; neu-cls-parte2.zip con superficie picada, cascarilla laminada y rayado) por el límite de tamaño de GitHub; se han omitido dos archivos auxiliares de caché (labels.cache) que no se usan. En el proyecto se juntan train y valid, se pasan a gris con valores de 0 a 1 y se reducen a 32 × 32 y 96 × 96 píxeles; las imágenes originales no se modifican.",
 uso="Prácticas de visión artificial: clasificar el defecto de una superficie de acero con una red convolucional y compararla con modelos clásicos.",verificada=True,fecha="2026-12-19",fuente="figshare (copia de la NEU surface defect database, Universidad del Noreste)")
e("lstm-vida-util",nombre="CMAPSS Jet Engine Simulated Data (subconjunto FD001)",autores="A. Saxena, K. Goebel, D. Simon y N. Eklund",anio=2008,url="https://data.nasa.gov/dataset/cmapss-jet-engine-simulated-data",
 ref="Saxena, A., Goebel, K., Simon, D. y Eklund, N. (2008). Damage Propagation Modeling for Aircraft Engine Run-to-Failure Simulation. Proceedings of the 1st International Conference on Prognostics and Health Management (PHM08), Denver, CO.",doi="",lic="No indicada en la ficha de la NASA (revisada el 17/12/2026). Se cita a los autores; uso educativo, pendiente de aclarar con la fuente.",licurl="",
 desc="Simulación de una flota de motores turbofán que se degradan hasta el fallo, con 3 ajustes de operación y 21 sensores medidos ciclo a ciclo. El subconjunto FD001 tiene 100 motores de entrenamiento y 100 de prueba, con una condición de operación y un tipo de fallo. Datos simulados, no de motores reales.",
 orig="Ninguna conocida.",mod="Datos descargados de la NASA sin cambios. En el proyecto se quitan los 6 sensores que no cambian, se escalan los 15 restantes con el entrenamiento y se limita la vida restante a 125 ciclos.",
 uso="Prácticas de redes recurrentes: estimar la vida restante de un motor simulado con una LSTM.",verificada=False,fecha="2026-12-17",fuente="NASA Open Data Portal (PCoE)")
e("fallos-semiconductores",nombre="SECOM",autores="Michael McCann y Adrian Johnston",anio=2008,url="https://archive.ics.uci.edu/dataset/179/secom",
 ref="McCann, M. y Johnston, A. (2008). SECOM [Dataset]. UCI Machine Learning Repository.",doi="https://doi.org/10.24432/C54305",lic=SINLIC,licurl="",
 desc="1.567 lotes de un proceso de fabricación de semiconductores con 590 sensores anónimos, la fecha y el resultado de la prueba final.",orig="Ninguna conocida.",
 mod="Datos descargados de UCI y guardados como CSV, con la fecha unida a cada registro, los sensores renombrados s000 a s589 y la etiqueta recodificada a 0 (superó la prueba) y 1 (la falló). Los valores vacíos se conservan.",
 uso="Prácticas de clasificación con muchas variables, valores vacíos y clases desequilibradas.",verificada=False)
e("actividad-movil",nombre="Human Activity Recognition Using Smartphones",autores="Jorge Reyes-Ortiz, Davide Anguita, Alessandro Ghio, Luca Oneto y Xavier Parra",anio=2013,url="https://archive.ics.uci.edu/dataset/240/human+activity+recognition+using+smartphones",
 ref="Reyes-Ortiz, J., Anguita, D., Ghio, A., Oneto, L. y Parra, X. (2013). Human Activity Recognition Using Smartphones [Dataset]. UCI Machine Learning Repository. Los autores piden citar: Anguita y otros (2013), A Public Domain Dataset for Human Activity Recognition Using Smartphones, ESANN.",doi="https://doi.org/10.24432/C54S4K",
 lic="La ficha de UCI indica Creative Commons Attribution 4.0 (CC BY 4.0), pero el README del propio conjunto dice «Any commercial use is prohibited». Hasta aclararlo, se usa solo con fines educativos y no comerciales, citando a los autores.",licurl="",
 desc="10.299 ventanas de 2,56 segundos (solapadas al 50 %) de las señales del acelerómetro y el giroscopio de un Samsung Galaxy S II en la cintura de 30 voluntarios de 19 a 48 años, con seis actividades.",orig="Ninguna conocida.",
 mod="Datos descargados de UCI y guardados como CSV: de las 561 medidas originales se conservan las 66 de media y desviación típica (las que llevan «mean()» o «std()» en su nombre), redondeadas a 4 decimales; se añaden la persona (sujeto), la actividad con nombres en español y la marca de la separación original entrenamiento/prueba.",
 uso="Prácticas de clasificación con señales de sensores y validación por personas.",verificada=False)
e("linea-base-anomalias",nombre="Bearing Data Center (Case Western Reserve University)",autores="Case Western Reserve University Bearing Data Center",anio=2015,url="https://engineering.case.edu/bearingdatacenter",
 ref="Case Western Reserve University Bearing Data Center. Smith, W. A. y Randall, R. B. (2015). Rolling element bearing diagnostics using the Case Western Reserve University data: A benchmark study. Mechanical Systems and Signal Processing, 64-65, 100-131.",doi="No indicado en la web de origen",
 lic="No se indican condiciones de uso ni licencia en las páginas del Bearing Data Center que se han revisado (09/12/2026). Uso educativo con atribución completa y citando el centro de datos; pendiente de aclarar con la fuente antes de cualquier uso comercial.",licurl="",
 desc="Vibraciones de un motor de 2 hp medidas con acelerómetros en el lado del motor y del ventilador, con rodamientos sanos y con fallos introducidos en la pista interior, en la bola y en la pista exterior (diámetros de defecto de 0,007, 0,014 y 0,021 pulgadas), con cargas de 0 a 3 hp.",orig="Archivos .mat de MATLAB, uno por condición, con señales de unas 120.000 muestras a 12.000 muestras por segundo.",
 mod="Se descargan 40 archivos .mat (97 a 100, 105 a 108, 118 a 121, 130 a 133, 169 a 172, 185 a 188, 197 a 200, 209 a 212, 222 a 225 y 234 a 237). De cada señal del lado del motor se hacen ventanas de 2.048 muestras (0,17 s) sin solapar y de cada una se calculan 12 medidas (RMS, pico, pico a pico, curtosis, asimetría, factores de cresta, forma e impulso y energía en cuatro bandas de frecuencia), más el RMS del sensor del ventilador. Se guarda un CSV con el archivo de origen, el estado, el diámetro del defecto y la carga. Las señales originales no se redistribuyen.",
 uso="Prácticas de detección de anomalías con vibraciones: entrenar solo con datos sanos y validar por archivos.",verificada=False,fuente="Case Western Reserve University Bearing Data Center",fecha="2026-12-09")
json.dump(L,open("licencias.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print(sum(1 for v in L.values() if v.get("autores")))
