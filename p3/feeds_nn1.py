# -*- coding: utf-8 -*-
import json
R="/home/claude/noticias-web"
f=json.load(open(R+"/feeds.json",encoding="utf-8"))
p=[x for x in f["proyectos"] if x["id"]=="mlp-potencia-central"][0]
url="https://colab.research.google.com/github/pj1967/vida_util/blob/main/mlp-potencia-central.ipynb"
p.update({
 "estado":"proximo","nivel":"basico","tecnica":"Perceptrón multicapa (MLP) con Keras",
 "titulo":"Red neuronal para la potencia de la central",
 "descripcion":"Entrenar una red neuronal con Keras para predecir la potencia de la central de ciclo combinado, ver por qué hay que escalar los datos, vigilar el aprendizaje con validación y parada temprana, y compararla con la regresión lineal y el Random Forest.",
 "objetivo":"Construir y entrenar una red neuronal sencilla, entender qué pasa si no se escalan los datos, usar la validación para decidir cuándo parar y comprobar con números si la red mejora a un modelo lineal y a un bosque de árboles.",
 "datos":"Los mismos 9.568 registros de la central de ciclo combinado que en los proyectos de regresión: temperatura, vacío, presión y humedad como entradas y potencia eléctrica neta (MW) como salida. Mismo reparto 80/20 (random_state=42). Licencia CC BY 4.0.",
 "herramientas":["Python","pandas","scikit-learn","Keras"],
 "metrica":"R², RMSE y MAE (en MW) en prueba, comparados con la media, la regresión lineal y un Random Forest.",
 "esquema":None,
 "resultados":"Medido con 6 ejecuciones, en prueba: una red (16, 8) con entradas y salida escaladas llega a RMSE de 3,95 a 4,09 MW, y una red (64, 32) con parada temprana a 3,79–3,89 MW (R² ≈ 0,95, MAE ≈ 2,9 MW). Mejoran a la regresión lineal (4,50 MW) pero no al Random Forest (3,23 MW). Con solo las entradas escaladas la red queda en 4,28–4,51 MW, en torno a la lineal; sin escalar, en 5,05–5,71 MW, peor que la lineal. Entre el 82 % y el 84 % de las predicciones queda a menos de 5 MW del valor real.",
 "limitaciones":"Es una sola central a plena carga: no sirve para otra instalación. Con cuatro variables y unas diez mil filas una red no gana por ser una red: el Random Forest sigue por delante. La red es difícil de interpretar y cada entrenamiento varía con la semilla (el RMSE se movió entre ±0,05 y ±0,35 MW según el modelo en 6 ejecuciones); la diferencia entre la red mediana y la grande queda dentro de esa variación. El mayor error absoluto ronda los 29–30 MW.",
 "codigo":url,"entrega":{"notebook":url},
 "registros":"9.568 registros reales · UCI","tiempo":"2 h","dificultad":2,
 "flujo":{"entrada":["🌡️","4 variables","entradas escaladas"],"modelo":["🧠","Red 4-16-8-1","capas Dense con ReLU"],"salida":["⚡","Potencia","salida (y) · MW"]},
 "conclusion":"Una red neuronal bien preparada (datos escalados, validación y parada temprana) mejora a la regresión lineal: de 4,50 a unos 3,8 MW de RMSE. Pero no supera al Random Forest (3,23 MW). Lo que más pesa no es el tamaño de la red sino escalar entradas y salida: sin escalar la red queda peor que la recta. Con pocas variables y muchas filas, un modelo sencillo o un bosque merece probarse antes que una red.",
 "graficos_texto":[["1 · Escala de cada columna","Cada columna vive en una escala distinta: la presión ronda 1.013 y la temperatura 20. Por eso hay que escalar antes de entrenar."],["2 · Curva de aprendizaje","Error de entrenamiento y de validación por época. Cuando la de validación se estanca, se para. Aquí las dos curvas casi coinciden: no hay sobreajuste."],["3 · Real frente a predicho","Cada punto es un registro de prueba. Cuanto más cerca de la diagonal, mejor. La nube es estrecha, con alguna excepción lejana."],["4 · Comparación final","RMSE de cada modelo en la prueba: el Random Forest gana, la mejor red queda segunda y la red sin escalar la última."]],
 "pasos":[
 {"titulo":"De la regresión a la red: qué es una neurona","que":"Entender qué es una neurona, una capa y una época.","como":"Con una explicación sin código comparando la red con la regresión lineal.","porque":"Una red es una pila de sumas ponderadas con una función entre capas; saberlo evita verla como magia.","para":"Llegar al código sabiendo qué se entrena."},
 {"titulo":"Cargar los datos y comprobar que las unidades tienen sentido","que":"Descargar la tabla y comprobar rangos.","como":"fetch_ucirepo y assert sobre cada columna.","porque":"Una red aprende igual de bien algo equivocado.","para":"Partir de datos fiables y comparables con la regresión."},
 {"titulo":"Explorar: las escalas de cada columna","que":"Ver la media, la dispersión y las correlaciones.","como":"describe(), agg y corr().","porque":"Las columnas viven en escalas muy distintas y la red es sensible a eso.","para":"Detectar la necesidad de escalar antes de entrenar."},
 {"titulo":"Separar entrenamiento, validación y prueba","que":"Reservar la prueba y apartar una validación.","como":"train_test_split y validation_split=0.15.","porque":"La validación decide cuándo parar sin tocar la prueba.","para":"Tener una nota final honesta."},
 {"titulo":"Puntos de partida: la media, la regresión lineal y el Random Forest","que":"Fijar con qué se compara la red.","como":"Una función evaluar() y un diccionario de resultados.","porque":"Una red solo se justifica si mejora a algo más sencillo.","para":"Tener una vara de medir."},
 {"titulo":"Primera red, sin escalar: ver que falla","que":"Construir y entrenar una red con los datos tal cual.","como":"keras.Sequential con capas Dense, Adam y mse.","porque":"Ver con números cuánto cuesta no escalar.","para":"Tener el caso mal hecho como referencia."},
 {"titulo":"Escalar las entradas y la salida","que":"Poner todas las columnas en una escala parecida.","como":"StandardScaler ajustado solo con el entrenamiento; la salida se devuelve a MW.","porque":"Ninguna columna debe pesar más por tener números grandes.","para":"Lograr que la red aprenda de verdad."},
 {"titulo":"La curva de aprendizaje y la parada temprana","que":"Vigilar el aprendizaje y parar a tiempo.","como":"validation_split y EarlyStopping.","porque":"Entrenar de más hace memorizar el entrenamiento.","para":"Parar en la mejor época."},
 {"titulo":"Tamaño de la red y diagnóstico de errores","que":"Comparar tres tamaños y mirar dónde falla.","como":"Un bucle sobre arquitecturas y el análisis del error.","porque":"Más neuronas no siempre es más precisión.","para":"Elegir un tamaño razonable."},
 {"titulo":"Conclusiones: qué puede hacer, qué no y cómo mejorarlo","que":"Comparar todos los modelos y escribir las conclusiones.","como":"Tabla ordenada por RMSE y un caso nuevo.","porque":"Un resultado solo se entiende comparado.","para":"Saber cuándo usar una red y cuándo no."}],
 "metodo":"Perceptrón multicapa con Keras (capas Dense con ReLU, Adam, pérdida mse), con entradas y salida escaladas, validación del 15 % y parada temprana; comparado con la media, la regresión lineal y un Random Forest.",
})
pt=[("problema","cumple",""),("datos","cumple",""),("preparacion","cumple",""),("metodo","cumple",""),("referencia","cumple",""),("separacion","cumple",""),("fugas","parcial","41 filas repetidas conservadas, como en los proyectos de regresión; el escalador se ajusta solo con el entrenamiento."),("metricas","cumple",""),("comparacion","cumple",""),("interpretacion","parcial","Una red no se interpreta como una recta; no hay coeficientes que leer."),("limitaciones","cumple",""),("reproducibilidad","parcial","Se fija la semilla, pero una red puede dar cifras algo distintas entre ejecuciones y entornos; no se repiten varias semillas en el cuaderno."),("aplicacion","parcial","Una sola central a plena carga; no se prueba fuera de ella.")]
p["validacion"]={"revisado":"2026-12-12","puntos":[{"k":k,"e":e,"n":n} for k,e,n in pt]}
json.dump(f,open(R+"/feeds.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
# licencias
s=open(R+"/licencias_datos.py",encoding="utf-8").read()
ln='e("mlp-potencia-central",uso="Prácticas de redes neuronales: predecir la potencia de la central con un perceptrón multicapa y compararlo con modelos clásicos.",**CCPP)\n'
if "mlp-potencia-central" not in s:
    k='e("potencia-central-regresion-multiple"'; i=s.index(k); j=s.index("\n",i)+1
    s=s[:j]+ln+s[j:]; open(R+"/licencias_datos.py","w",encoding="utf-8").write(s)
print("ok")
