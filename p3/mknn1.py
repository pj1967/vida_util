# -*- coding: utf-8 -*-
"""mlp-potencia-central: cuaderno + ejecución local -> salidas_nn1.json"""
import json, io, contextlib, uuid, os, sys
RAIZ="/home/claude/noticias-web"; NOMBRE="mlp-potencia-central"
CODE={}
CODE["prep"]='''!pip install -q ucimlrepo

import pandas as pd                       # pandas: manejar tablas de datos
import numpy as np                        # numpy: cálculo con números
import matplotlib.pyplot as plt           # matplotlib: dibujar gráficos
from ucimlrepo import fetch_ucirepo      # para descargar el conjunto de datos de UCI
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error
import keras                              # Keras: las piezas para construir redes neuronales

keras.utils.set_random_seed(0)            # semilla: así los resultados se pueden repetir
print("Todo listo. Keras", keras.__version__)'''
CODE["2"]='''central = fetch_ucirepo(id=294)            # conjunto nº 294: Combined Cycle Power Plant

df = pd.concat([central.data.features, central.data.targets], axis=1)   # una sola tabla
df = df.rename(columns={"AT": "Temperatura",   # °C, temperatura ambiente
                        "V": "Vacio",          # cm Hg, vacío del escape de la turbina
                        "AP": "Presion",       # mbar, presión ambiente
                        "RH": "Humedad",       # %, humedad relativa
                        "PE": "Potencia"})     # MW, potencia eléctrica neta (lo que queremos predecir)
df = df.dropna()                           # quitar filas incompletas, si las hubiera

# Comprobación de unidades: si algo está mal, el programa se detiene aquí
assert df["Temperatura"].between(0, 45).all(), "Temperatura fuera de lo razonable"
assert df["Vacio"].between(20, 90).all(), "Vacío fuera de lo razonable"
assert df["Presion"].between(980, 1040).all(), "Presión fuera de lo razonable"
assert df["Humedad"].between(20, 101).all(), "Humedad fuera de lo razonable"
assert df["Potencia"].between(400, 520).all(), "Potencia fuera de lo razonable"

print("Filas y columnas:", df.shape)
print("Comprobación de unidades superada")'''
CODE["3"]='''print(df.describe().round(1))              # resumen: media, mínimo, máximo...
print()
print("Filas repetidas:", int(df.duplicated().sum()))
print()
print("Valor típico (media) y dispersión (desviación) de cada columna:")
print(df.agg(["mean", "std"]).T.round(1))  # ¡los valores típicos son muy distintos entre columnas!
print()
print("Correlación de cada variable con la potencia:")
print(df.corr()["Potencia"].drop("Potencia").round(2))'''
CODE["4"]='''X = df[["Temperatura", "Vacio", "Presion", "Humedad"]]   # las cuatro pistas
y = df["Potencia"]                                       # lo que queremos predecir

X_ent, X_prueba, y_ent, y_prueba = train_test_split(
    X, y, test_size=0.20, random_state=42)               # 80 % para aprender, 20 % para el examen final

print("Entrenamiento:", len(X_ent), "filas")
print("Prueba:       ", len(X_prueba), "filas")
print()
print("Durante el entrenamiento, Keras apartará además un 15 % del entrenamiento")
print("como VALIDACIÓN: sirve para vigilar la red sin tocar la prueba.")
print("  Filas para ajustar:", int(len(X_ent) * 0.85), "· filas de validación:", len(X_ent) - int(len(X_ent) * 0.85))'''
CODE["5"]='''def evaluar(pred):
    """Devuelve R², RMSE y MAE sobre la prueba."""
    return (r2_score(y_prueba, pred),
            mean_squared_error(y_prueba, pred) ** 0.5,
            mean_absolute_error(y_prueba, pred))

resultados = {}                            # aquí iremos guardando cada modelo para compararlos

# 1) El modelo «tonto»: predecir siempre la media de entrenamiento
rmse_media = (((y_prueba - y_ent.mean()) ** 2).mean()) ** 0.5
print(f"Predecir siempre la media:  RMSE = {rmse_media:.2f} MW")

# 2) Regresión lineal con las cuatro variables
lineal = LinearRegression().fit(X_ent, y_ent)
resultados["Regresión lineal"] = evaluar(lineal.predict(X_prueba))

# 3) Random Forest: un modelo de árboles, muy fuerte con tablas
bosque = RandomForestRegressor(n_estimators=200, random_state=0, n_jobs=-1).fit(X_ent, y_ent)
resultados["Random Forest"] = evaluar(bosque.predict(X_prueba))

for nombre, (r2, rmse, mae) in resultados.items():
    print(f"{nombre:<18} R² = {r2:.3f} · RMSE = {rmse:.2f} MW · MAE = {mae:.2f} MW")'''
CODE["6"]='''def construir(capas):
    """Crea una red: 4 entradas -> capas ocultas -> 1 salida (la potencia)."""
    piezas = [keras.layers.Input((4,))]
    for neuronas in capas:
        piezas.append(keras.layers.Dense(neuronas, activation="relu"))   # capa oculta
    piezas.append(keras.layers.Dense(1))                                 # salida: un solo número
    red = keras.Sequential(piezas)
    red.compile(optimizer="adam", loss="mse")                            # error cuadrático medio
    return red

keras.utils.set_random_seed(0)
red_cruda = construir((16, 8))
red_cruda.summary()

# Entrenamos con los datos TAL CUAL: sin escalar
historial_crudo = red_cruda.fit(X_ent.values, y_ent.values, epochs=100,
                                batch_size=64, verbose=0)
pred = red_cruda.predict(X_prueba.values, verbose=0).ravel()
resultados["Red sin escalar"] = evaluar(pred)
r2, rmse, mae = resultados["Red sin escalar"]
print(f"Red sin escalar:  R² = {r2:.3f} · RMSE = {rmse:.2f} MW · MAE = {mae:.2f} MW")
print(f"Regresión lineal: R² = {resultados['Regresión lineal'][0]:.3f} · RMSE = {resultados['Regresión lineal'][1]:.2f} MW")'''
CODE["7"]='''# El escalador APRENDE la media y la desviación SOLO con el entrenamiento
esc_x = StandardScaler().fit(X_ent)
X_ent_e, X_prueba_e = esc_x.transform(X_ent), esc_x.transform(X_prueba)

# Escalamos también la salida (la potencia): con la misma regla, solo con el entrenamiento
media_y, desv_y = y_ent.mean(), y_ent.std()
y_ent_e = (y_ent - media_y) / desv_y

# A) Solo las entradas escaladas
keras.utils.set_random_seed(0)
red_a = construir((16, 8))
red_a.fit(X_ent_e, y_ent.values, epochs=100, batch_size=64, verbose=0)
resultados["Red, entradas escaladas"] = evaluar(red_a.predict(X_prueba_e, verbose=0).ravel())

# B) Entradas Y salida escaladas (la predicción se devuelve a MW al final)
keras.utils.set_random_seed(0)
red_b = construir((16, 8))
red_b.fit(X_ent_e, y_ent_e.values, epochs=100, batch_size=64, verbose=0)
pred_b = red_b.predict(X_prueba_e, verbose=0).ravel() * desv_y + media_y
resultados["Red, entradas y salida escaladas"] = evaluar(pred_b)

for nombre in ["Red sin escalar", "Red, entradas escaladas", "Red, entradas y salida escaladas"]:
    r2, rmse, mae = resultados[nombre]
    print(f"{nombre:<34} R² = {r2:.3f} · RMSE = {rmse:.2f} MW · MAE = {mae:.2f} MW")'''
CODE["8"]='''# Ahora vigilamos la red mientras aprende: parte del entrenamiento se aparta como validación
keras.utils.set_random_seed(0)
red_c = construir((64, 32))
parar = keras.callbacks.EarlyStopping(patience=15, restore_best_weights=True)   # parar si no mejora en 15 épocas
hist = red_c.fit(X_ent_e, y_ent_e.values, epochs=500, batch_size=64,
                 validation_split=0.15, callbacks=[parar], verbose=0)

n_epocas = len(hist.history["loss"])
mejor = int(np.argmin(hist.history["val_loss"])) + 1
print("Épocas entrenadas:", n_epocas, "· mejor época según la validación:", mejor)
print(f"Error al final (entrenamiento): {hist.history['loss'][-1]:.4f}")
print(f"Error al final (validación):    {hist.history['val_loss'][-1]:.4f}")

plt.figure(figsize=(7, 4))
plt.plot(hist.history["loss"], label="entrenamiento")
plt.plot(hist.history["val_loss"], label="validación")
plt.axvline(mejor - 1, color="gray", linestyle=":", label="mejor época")
plt.yscale("log"); plt.xlabel("Época"); plt.ylabel("Error (escala log)")
plt.title("Curva de aprendizaje"); plt.legend(); plt.show()

pred_c = red_c.predict(X_prueba_e, verbose=0).ravel() * desv_y + media_y
resultados["Red (64,32) con parada temprana"] = evaluar(pred_c)
r2, rmse, mae = resultados["Red (64,32) con parada temprana"]
print(f"Red (64,32) con parada temprana:  R² = {r2:.3f} · RMSE = {rmse:.2f} MW · MAE = {mae:.2f} MW")'''
CODE["9"]='''# ¿Cuánto importa el tamaño de la red? Probamos tres, con parada temprana y datos escalados
tamanos = {"Pequeña (4)": (4,), "Mediana (16,8)": (16, 8), "Grande (64,32)": (64, 32)}
filas = []
for nombre, capas in tamanos.items():
    keras.utils.set_random_seed(0)
    red = construir(capas)
    h = red.fit(X_ent_e, y_ent_e.values, epochs=500, batch_size=64, validation_split=0.15,
                callbacks=[keras.callbacks.EarlyStopping(patience=15, restore_best_weights=True)], verbose=0)
    p = red.predict(X_prueba_e, verbose=0).ravel() * desv_y + media_y
    r2, rmse, mae = evaluar(p)
    filas.append((nombre, red.count_params(), len(h.history["loss"]), r2, rmse, mae))

print(f"{'Red':<16}{'Parámetros':>11}{'Épocas':>8}{'R²':>8}{'RMSE':>8}{'MAE':>8}")
for nombre, par, ep, r2, rmse, mae in filas:
    print(f"{nombre:<16}{par:>11}{ep:>8}{r2:>8.3f}{rmse:>8.2f}{mae:>8.2f}")

# Diagnóstico de la mejor red: ¿dónde se equivoca?
error = y_prueba.values - pred_c            # error = real - predicho
print()
print(f"Error medio con signo: {error.mean():+.2f} MW")
print(f"Mayor error absoluto:  {np.abs(error).max():.1f} MW")
print(f"Predicciones a menos de 5 MW del real: {(np.abs(error) < 5).mean() * 100:.1f} %")'''
CODE["10"]='''# Comparación final, ordenada por error (RMSE, menor es mejor)
print(f"{'Modelo':<36}{'R²':>7}{'RMSE':>8}{'MAE':>8}")
for nombre, (r2, rmse, mae) in sorted(resultados.items(), key=lambda t: t[1][1]):
    print(f"{nombre:<36}{r2:>7.3f}{rmse:>8.2f}{mae:>8.2f}")
print(f"{'Predecir siempre la media':<36}{'':>7}{rmse_media:>8.2f}")

# Predicción de un caso nuevo: SE ESCALA con las reglas del entrenamiento y se devuelve a MW
caso = pd.DataFrame([[20.0, 50.0, 1013.0, 60.0]], columns=X.columns)
p_red = red_c.predict(esc_x.transform(caso), verbose=0).ravel()[0] * desv_y + media_y
p_lin = lineal.predict(caso)[0]
print()
print(f"Caso nuevo (20 °C, vacío 50, 1013 mbar, 60 %): red {p_red:.1f} MW · lineal {p_lin:.1f} MW")'''
ORDEN=["prep","2","3","4","5","6","7","8","9","10"]
def ejecuta():
    import numpy as np, pandas as pd, matplotlib; matplotlib.use("Agg")
    ns={}
    sal={}
    df=pd.read_csv(RAIZ+"/potencia-central-regresion-multiple.csv")
    class F:  # sustituto local de fetch_ucirepo
        pass
    for k in ORDEN:
        c=CODE[k].replace("!pip install -q ucimlrepo\n\n","")
        c=c.replace("from ucimlrepo import fetch_ucirepo      # para descargar el conjunto de datos de UCI\n","")
        if k=="2":
            c=c.replace("central = fetch_ucirepo(id=294)            # conjunto nº 294: Combined Cycle Power Plant\n\ndf = pd.concat([central.data.features, central.data.targets], axis=1)   # una sola tabla\n","df = pd.read_csv('"+RAIZ+"/potencia-central-regresion-multiple.csv')\n")
        b=io.StringIO()
        with contextlib.redirect_stdout(b):
            exec(compile(c,"nn_"+k,"exec"),ns)
        sal[k]=b.getvalue()
    return sal,ns
if __name__=="__main__":
    sal,ns=ejecuta()
    json.dump({"salidas":sal},open(RAIZ+"/p3/salidas_nn1.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
    for k in ORDEN: print("=== paso",k); print(sal[k])
