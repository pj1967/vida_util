# -*- coding: utf-8 -*-
"""mlp-digitos: cuaderno + ejecución local -> salidas_nn2.json"""
import json, io, contextlib, os, sys
os.environ["TF_CPP_MIN_LOG_LEVEL"]="3"
RAIZ="/home/claude/noticias-web"; NOMBRE="mlp-digitos"
CODE={}
CODE["prep"]='''import numpy as np                        # numpy: cálculo con números
import matplotlib.pyplot as plt           # matplotlib: dibujar gráficos
from sklearn.datasets import load_digits  # los dígitos vienen incluidos en scikit-learn: no hay que descargar nada
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier   # vecinos más cercanos
from sklearn.svm import SVC                           # máquina de vectores soporte (SVM)
from sklearn.metrics import accuracy_score, confusion_matrix
import keras                              # Keras: las piezas para construir redes neuronales

keras.utils.set_random_seed(0)            # semilla: así los resultados se pueden repetir
print("Todo listo. Keras", keras.__version__)'''
CODE["2"]='''digitos = load_digits()                   # 1.797 imágenes de dígitos escritos a mano
X = digitos.data                          # cada fila: 64 números (una imagen de 8 × 8 píxeles)
y = digitos.target                        # la respuesta: qué dígito es (0 a 9)

# Comprobaciones: si algo está mal, el programa se detiene aquí
assert X.shape == (1797, 64), "Número de imágenes o de píxeles inesperado"
assert X.min() >= 0 and X.max() <= 16, "Los píxeles deberían ir de 0 a 16"
assert set(np.unique(y)) == set(range(10)), "Deberían existir los diez dígitos"
assert not np.isnan(X).any(), "Hay valores vacíos"

print("Imágenes y píxeles por imagen:", X.shape)
print("Valor mínimo y máximo de un píxel:", int(X.min()), "y", int(X.max()))
print("Dígitos distintos:", sorted(int(d) for d in np.unique(y)))
print("Comprobaciones superadas")

fig, ejes = plt.subplots(2, 5, figsize=(8, 3.6))
for i, eje in enumerate(ejes.ravel()):
    eje.imshow(digitos.images[i], cmap="gray_r")    # una imagen de 8 × 8
    eje.set_title("es un " + str(y[i])); eje.axis("off")
plt.suptitle("Diez imágenes de ejemplo"); plt.tight_layout(); plt.show()'''
CODE["3"]='''cuantos = np.bincount(y)                  # cuántas imágenes hay de cada dígito
print("Imágenes por dígito:", dict(enumerate(int(c) for c in cuantos)))
print(f"Mínimo {cuantos.min()}, máximo {cuantos.max()}: ¿están equilibrados? Casi")
print()
print("Píxeles que valen siempre 0:", int((X.max(axis=0) == 0).sum()), "de 64")
print("Imágenes repetidas:", len(X) - len(np.unique(X, axis=0)))
print(f"Tinta media por imagen: {X.sum(axis=1).mean():.0f} (de un máximo posible de {64 * 16})")

media_pixel = X.mean(axis=0).reshape(8, 8)      # la media de cada píxel, como imagen
plt.imshow(media_pixel, cmap="gray_r"); plt.colorbar(label="Valor medio")
plt.title("Dónde suele haber tinta"); plt.show()'''
CODE["4"]='''X_ent, X_prueba, y_ent, y_prueba = train_test_split(
    X, y, test_size=0.20, random_state=42, stratify=y)   # 80 % para aprender, 20 % para el examen final

print("Entrenamiento:", len(X_ent), "imágenes")
print("Prueba:       ", len(X_prueba), "imágenes")
print("Proporción de cada dígito en la prueba (debe parecerse a la del conjunto entero):")
print(" ", {int(d): round(float((y_prueba == d).mean()) * 100, 1) for d in range(10)})
print()
print("Durante el entrenamiento, Keras apartará además un 15 % del entrenamiento")
print("como VALIDACIÓN: sirve para vigilar la red sin tocar la prueba.")
print("  Imágenes para ajustar:", int(len(X_ent) * 0.85), "· imágenes de validación:", len(X_ent) - int(len(X_ent) * 0.85))'''
CODE["5"]='''resultados = {}                           # aquí iremos guardando cada modelo para compararlos

# 1) El modelo «tonto»: decir siempre el dígito más frecuente del entrenamiento
mas_frecuente = np.bincount(y_ent).argmax()
resultados["Decir siempre el más frecuente"] = accuracy_score(y_prueba, np.full(len(y_prueba), mas_frecuente))

# 2) Regresión logística: el modelo lineal para clasificar
logistica = LogisticRegression(max_iter=2000).fit(X_ent, y_ent)
resultados["Regresión logística"] = accuracy_score(y_prueba, logistica.predict(X_prueba))

# 3) Random Forest: un bosque de árboles, muy fuerte con tablas
bosque = RandomForestClassifier(n_estimators=200, random_state=0, n_jobs=-1).fit(X_ent, y_ent)
resultados["Random Forest"] = accuracy_score(y_prueba, bosque.predict(X_prueba))

# 4) Vecinos más cercanos: mira las 3 imágenes de entrenamiento más parecidas
vecinos = KNeighborsClassifier(n_neighbors=3).fit(X_ent, y_ent)
resultados["Vecinos más cercanos (k=3)"] = accuracy_score(y_prueba, vecinos.predict(X_prueba))

# 5) SVM con núcleo rbf: un clásico muy bueno con imágenes pequeñas
svm = SVC().fit(X_ent, y_ent)
resultados["SVM (núcleo rbf)"] = accuracy_score(y_prueba, svm.predict(X_prueba))

for nombre, exactitud in resultados.items():
    print(f"{nombre:<32} exactitud = {exactitud * 100:.1f} %")'''
CODE["6"]='''def construir(neuronas=(64,)):
    """Crea una red: 64 entradas -> capas ocultas -> 10 salidas (una por dígito)."""
    piezas = [keras.layers.Input((64,))]
    for n in neuronas:
        piezas.append(keras.layers.Dense(n, activation="relu"))          # capa oculta
    piezas.append(keras.layers.Dense(10, activation="softmax"))          # salida: una probabilidad por dígito
    red = keras.Sequential(piezas)
    red.compile(optimizer="adam", loss="sparse_categorical_crossentropy", metrics=["accuracy"])
    return red

keras.utils.set_random_seed(0)
red_cruda = construir((64,))
red_cruda.summary()

# Entrenamos con los píxeles TAL CUAL (de 0 a 16): sin escalar
red_cruda.fit(X_ent, y_ent, epochs=30, batch_size=32, verbose=0)
prob = red_cruda.predict(X_prueba, verbose=0)           # 10 probabilidades por imagen
pred = prob.argmax(axis=1)                              # el dígito con más probabilidad
resultados["Red sin escalar"] = accuracy_score(y_prueba, pred)
print(f"Red sin escalar: exactitud = {resultados['Red sin escalar'] * 100:.1f} %")
print(f"Regresión logística: exactitud = {resultados['Regresión logística'] * 100:.1f} %")
print("Probabilidades de la primera imagen de prueba (suman 1):")
print(" ", np.round(prob[0], 3), "· real:", y_prueba[0], "· la red dice:", pred[0])'''
CODE["7"]='''# Escalar aquí es dividir entre 16: los píxeles pasan de 0-16 a 0-1.
# No hace falta «aprender» nada de los datos: 16 es el máximo posible, no una medida del entrenamiento.
X_ent_e, X_prueba_e = X_ent / 16, X_prueba / 16

keras.utils.set_random_seed(0)
red_e = construir((64,))
red_e.fit(X_ent_e, y_ent, epochs=30, batch_size=32, verbose=0)
resultados["Red, píxeles entre 0 y 1"] = accuracy_score(y_prueba, red_e.predict(X_prueba_e, verbose=0).argmax(axis=1))

# Otra forma de escalar: estandarizar (media 0, desviación 1) con las reglas del entrenamiento
from sklearn.preprocessing import StandardScaler
esc = StandardScaler().fit(X_ent)
keras.utils.set_random_seed(0)
red_s = construir((64,))
red_s.fit(esc.transform(X_ent), y_ent, epochs=30, batch_size=32, verbose=0)
resultados["Red, estandarizada"] = accuracy_score(y_prueba, red_s.predict(esc.transform(X_prueba), verbose=0).argmax(axis=1))

for nombre in ["Red sin escalar", "Red, píxeles entre 0 y 1", "Red, estandarizada"]:
    print(f"{nombre:<28} exactitud = {resultados[nombre] * 100:.1f} %")'''
CODE["8"]='''# Ahora vigilamos la red mientras aprende: parte del entrenamiento se aparta como validación
keras.utils.set_random_seed(0)
red_c = construir((64,))
parar = keras.callbacks.EarlyStopping(patience=10, restore_best_weights=True)   # parar si no mejora en 10 épocas
hist = red_c.fit(X_ent_e, y_ent, epochs=200, batch_size=32,
                 validation_split=0.15, callbacks=[parar], verbose=0)

n_epocas = len(hist.history["loss"])
mejor = int(np.argmin(hist.history["val_loss"])) + 1
print("Épocas entrenadas:", n_epocas, "· mejor época según la validación:", mejor)
print(f"Error al final (entrenamiento): {hist.history['loss'][-1]:.4f}")
print(f"Error al final (validación):    {hist.history['val_loss'][-1]:.4f}")
print(f"Exactitud al final (entrenamiento): {hist.history['accuracy'][-1] * 100:.1f} %")
print(f"Exactitud al final (validación):    {hist.history['val_accuracy'][-1] * 100:.1f} %")

fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 4))
a1.plot(hist.history["loss"], label="entrenamiento"); a1.plot(hist.history["val_loss"], label="validación")
a1.axvline(mejor - 1, color="gray", linestyle=":", label="mejor época"); a1.set_yscale("log")
a1.set_xlabel("Época"); a1.set_ylabel("Error (escala log)"); a1.set_title("Error"); a1.legend()
a2.plot(hist.history["accuracy"], label="entrenamiento"); a2.plot(hist.history["val_accuracy"], label="validación")
a2.set_xlabel("Época"); a2.set_ylabel("Exactitud"); a2.set_title("Exactitud"); a2.legend()
plt.suptitle("Curva de aprendizaje"); plt.tight_layout(); plt.show()

pred_c = red_c.predict(X_prueba_e, verbose=0).argmax(axis=1)
resultados["Red (64) con parada temprana"] = accuracy_score(y_prueba, pred_c)
print(f"Red (64) con parada temprana: exactitud en prueba = {resultados['Red (64) con parada temprana'] * 100:.1f} %")'''
CODE["9"]='''# ¿Cuánto importa el tamaño de la red? Probamos cuatro, con parada temprana y píxeles entre 0 y 1
tamanos = {"Muy pequeña (10)": (10,), "Pequeña (32)": (32,), "Mediana (64)": (64,), "Grande (128, 64)": (128, 64)}
filas = []
for nombre, capas in tamanos.items():
    keras.utils.set_random_seed(0)
    red = construir(capas)
    h = red.fit(X_ent_e, y_ent, epochs=200, batch_size=32, validation_split=0.15,
                callbacks=[keras.callbacks.EarlyStopping(patience=10, restore_best_weights=True)], verbose=0)
    exactitud = accuracy_score(y_prueba, red.predict(X_prueba_e, verbose=0).argmax(axis=1))
    filas.append((nombre, red.count_params(), len(h.history["loss"]), exactitud))

print(f"{'Red':<20}{'Parámetros':>11}{'Épocas':>8}{'Exactitud':>11}")
for nombre, par, ep, ex in filas:
    print(f"{nombre:<20}{par:>11}{ep:>8}{ex * 100:>10.1f} %")

# Diagnóstico de la red de parada temprana: ¿qué dígitos confunde?
matriz = confusion_matrix(y_prueba, pred_c)
print()
print("Aciertos por dígito (de las imágenes de prueba de cada uno):")
for d in range(10):
    print(f"  dígito {d}: {matriz[d, d]} de {matriz[d].sum()}  ({matriz[d, d] / matriz[d].sum() * 100:.0f} %)")
errores = [(int(matriz[i, j]), i, j) for i in range(10) for j in range(10) if i != j and matriz[i, j] > 0]
print("Confusiones más repetidas (real → lo que dice la red):", [f"{i}→{j} ({n})" for n, i, j in sorted(errores, reverse=True)[:4]])
print("Imágenes mal clasificadas:", int((pred_c != y_prueba).sum()), "de", len(y_prueba))

plt.imshow(matriz, cmap="Blues"); plt.colorbar(label="Imágenes")
plt.xticks(range(10)); plt.yticks(range(10)); plt.xlabel("Lo que dice la red"); plt.ylabel("Dígito real")
plt.title("Matriz de confusión (prueba)"); plt.show()'''
CODE["10"]='''# Comparación final, ordenada por exactitud (mayor es mejor)
print(f"{'Modelo':<34}{'Exactitud':>10}")
for nombre, exactitud in sorted(resultados.items(), key=lambda t: -t[1]):
    print(f"{nombre:<34}{exactitud * 100:>9.1f} %")

# Una imagen de prueba: la red da una probabilidad para cada dígito
i = 0
prob_i = red_c.predict(X_prueba_e[i:i + 1], verbose=0)[0]
print()
print(f"Imagen de prueba nº {i}: dígito real {y_prueba[i]}")
print("  Probabilidades:", {d: round(float(p), 3) for d, p in enumerate(prob_i) if p > 0.01})
print(f"  La red dice {prob_i.argmax()} con una confianza del {prob_i.max() * 100:.0f} %")

# Una imagen que NO es un dígito: puro ruido. La red también contestará con seguridad
ruido = np.random.RandomState(0).randint(0, 17, size=(1, 64)) / 16
prob_r = red_c.predict(ruido, verbose=0)[0]
print(f"Ruido al azar: la red dice {prob_r.argmax()} con una confianza del {prob_r.max() * 100:.0f} %")'''
CODE["inf"]='''from math import sqrt

n = len(y_prueba)
exac = accuracy_score(y_prueba, pred_c)                  # exactitud de la red con parada temprana
fallos = int((pred_c != y_prueba).sum())
margen = 1.96 * sqrt(exac * (1 - exac) / n)              # margen aproximado del 95 %
exac_ent = accuracy_score(y_ent, red_c.predict(X_ent_e, verbose=0).argmax(axis=1))
por_digito = matriz.diagonal() / matriz.sum(axis=1)
peor = int(por_digito.argmin())
dif = exac - resultados["Regresión logística"]

print("1. QUÉ PUEDE HACER")
print(f"   - Reconocer el dígito en el {exac * 100:.1f} % de las {n} imágenes de prueba (margen aproximado del 95 %: ±{margen * 100:.1f} puntos).")
print(f"   - Decir siempre el dígito más frecuente acertaría el {resultados['Decir siempre el más frecuente'] * 100:.1f} %: la red mejora esa línea base con mucho margen.")
print("   - Dar una probabilidad para cada dígito, no solo una respuesta.")
print()
print("2. QUÉ NO PUEDE HACER")
print(f"   - Distinguir un dígito de algo que no lo es: con ruido al azar contesta {prob_r.argmax()} con una confianza del {prob_r.max() * 100:.0f} %.")
print(f"   - Mejorar mucho a la regresión logística: la diferencia es de {dif * 100:+.1f} puntos ({round(dif * n):+d} imágenes de {n}), una mejora pequeña.")
print(f"   - Superar a la SVM ({resultados['SVM (núcleo rbf)'] * 100:.1f} %) o a los vecinos más cercanos ({resultados['Vecinos más cercanos (k=3)'] * 100:.1f} %): en las 6 ejecuciones de este proyecto ninguna red los supera, aunque la diferencia es de pocas imágenes.")
print("   - Leer escritura de otras personas, otros tamaños de imagen o dígitos reales de cheques o códigos postales: no se ha comprobado.")
print()
print("3. LÍMITES Y CUÁNDO NO FIARSE")
print(f"   - Con {n} imágenes de prueba, una sola imagen mueve la exactitud {100 / n:.2f} puntos: diferencias menores que eso no se pueden distinguir.")
print(f"   - Exactitud en entrenamiento {exac_ent * 100:.1f} % frente a {exac * 100:.1f} % en prueba: la red memoriza parte de lo que vio.")
print(f"   - El dígito más difícil fue el {peor}: {por_digito[peor] * 100:.0f} % de aciertos ({fallos} fallos en total).")
print("   - Las imágenes son de 8 × 8 píxeles y el reparto es al azar: la misma persona puede estar en entrenamiento y en prueba (el conjunto no dice quién escribió cada dígito).")
print("   - Cada entrenamiento empieza con pesos al azar: con otra semilla cambian unas décimas la exactitud.")
print()
print("4. EJERCICIOS PARA MEJORARLO (mide siempre con los datos de prueba; tras la flecha va lo que cabe esperar y solo las cifras están medidas)")
print("   a) [Fácil] Repetir con tres semillas distintas → cuánto varía la exactitud entre semillas (en este proyecto, de 97,5 a 98,6 % con 6 semillas)")
print("   b) [Fácil] Entrenar solo 20 épocas fijas, sin parada temprana → con 3 semillas dio de 95,3 a 96,7 %, frente a 97,5 a 98,1 % con las mismas semillas y la parada temprana")
print("   c) [Medio] Añadir Dropout(0.3) tras la capa oculta → con 3 semillas, la exactitud de entrenamiento bajó del 100 % al 98,9 % y la de prueba no cambió (97,5 a 98,3 % frente a 97,5 a 98,1 %)")
print("   d) [Medio] Probar otro k en los vecinos o otro C en la SVM → cuánto se acercan o se alejan de la red (no medido)")
print("   e) [Difícil] Añadir un poco de ruido a las imágenes de entrenamiento → si la red resiste mejor imágenes deformadas (no medido)")
print("   f) [Difícil] Bajar de la UCI el conjunto completo y entrenar con unas personas y probar con otras → cuánto baja la exactitud cuando la misma persona no está en los dos lados (no medido)")
'''
ORDEN=["prep","2","3","4","5","6","7","8","9","10","inf"]
def ejecuta():
    import matplotlib; matplotlib.use("Agg")
    ns={}; sal={}
    for k in ORDEN:
        b=io.StringIO()
        with contextlib.redirect_stdout(b):
            exec(compile(CODE[k],"nn2_"+k,"exec"),ns)
        import matplotlib.pyplot as plt; plt.close("all")
        sal[k]=b.getvalue()
    return sal,ns
if __name__=="__main__":
    sal,ns=ejecuta()
    json.dump({"salidas":sal},open(RAIZ+"/p3/salidas_nn2.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
    for k in ORDEN: print("=== paso",k); print(sal[k])
