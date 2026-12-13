# -*- coding: utf-8 -*-
"""Paquete de gráficos de diagnóstico de regresión: mismo código en Colab y en la web."""
KIT = r'''# ---------- Herramientas de dibujo del diagnóstico (no hace falta tocarlas) ----------
from scipy import stats as st                    # scipy.stats: estadística (campana normal, Q-Q)

AZUL, AMBAR, VERDE, ROJO, GRIS = "#2563eb", "#d97706", "#16a34a", "#dc2626", "#6b7280"
plt.rcParams.update({"figure.dpi": 110, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.alpha": .25, "font.size": 10, "axes.titlesize": 11,
                     "axes.titleweight": "bold", "figure.facecolor": "white"})

def es(v, d=1):
    """Número con coma decimal y punto de millar (formato español)."""
    s = f"{v:,.{d}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")

y_e, p_e = np.asarray(Y_ENT, float), np.asarray(P_ENT, float)     # entrenamiento: real y predicho
y_p, p_p = np.asarray(Y_PRU, float), np.asarray(P_PRU, float)     # prueba: real y predicho
err_e, err_p = y_e - p_e, y_p - p_p                                # error = real - predicho
rmse_e, rmse_p = np.sqrt(np.mean(err_e ** 2)), np.sqrt(np.mean(err_p ** 2))

def tolerancias(rmse):
    """Cuatro tolerancias «redondas» alrededor del error típico."""
    cand = [m * 10.0 ** k for k in range(-4, 7) for m in (1, 2, 5)]
    util = [c for c in cand if 0.3 * rmse <= c <= 4 * rmse]
    return util[:4] if len(util) >= 4 else sorted(cand, key=lambda c: abs(np.log(c / rmse)))[:4]
D = int(min(4, max(0, 2 - np.floor(np.log10(rmse_p)))))          # decimales adecuados a la escala del error
TOLS = sorted(tolerancias(rmse_p))
TOL = TOLS[1] if len(TOLS) > 1 else TOLS[0]

def pct_dentro(err, tol):
    return 100 * np.mean(np.abs(err) <= tol)

def fmt_tol(t):
    return es(t, 0) if t >= 10 else (es(t, 1) if t >= 1 else es(t, 2 if t >= .1 else 3))

def estadisticos(v):
    v = np.asarray(v, float)
    return {"n": len(v), "media": v.mean(), "mediana": np.median(v), "mínimo": v.min(), "máximo": v.max(),
            "desv. típica": v.std(ddof=1), "p25": np.percentile(v, 25), "p75": np.percentile(v, 75)}

def g_histogramas():
    """Histograma de la variable a predecir y de las variables de entrada, con sus estadísticos."""
    cols = [(OBJETIVO + f" ({UNIDAD})", np.asarray(TODA_Y, float))]
    for c in ENTRADAS.columns[:5]:
        if pd.api.types.is_numeric_dtype(ENTRADAS[c]): cols.append((str(c), ENTRADAS[c].to_numpy(float)))
    n = len(cols); nc = 2 if n <= 4 else 3; nf = int(np.ceil(n / nc))
    fig, axs = plt.subplots(nf, nc, figsize=(5.2 * nc, 3.6 * nf)); axs = np.atleast_1d(axs).ravel()
    for ax, (nom, v) in zip(axs, cols):
        v = v[np.isfinite(v)]; e = estadisticos(v)
        ax.hist(v, bins=30, color=AZUL if nom.startswith(OBJETIVO) else GRIS, alpha=.85, edgecolor="white")
        ax.axvline(e["media"], color=ROJO, lw=2, label=f"media {es(e['media'], 2)}")
        ax.axvline(e["mediana"], color=VERDE, lw=2, ls="--", label=f"mediana {es(e['mediana'], 2)}")
        ax.axvline(e["mínimo"], color=GRIS, lw=1, ls=":"); ax.axvline(e["máximo"], color=GRIS, lw=1, ls=":")
        ax.set_title(nom, fontsize=10); ax.set_ylabel("Registros")
        ax.legend(fontsize=7.5, loc="best", title=f"mín {es(e['mínimo'], 2)} · máx {es(e['máximo'], 2)}\ndesv. {es(e['desv. típica'], 2)} · n {es(e['n'], 0)}", title_fontsize=7.5)
    for ax in axs[n:]: ax.axis("off")
    fig.suptitle("Histogramas: cómo se reparten los valores", fontweight="bold"); fig.tight_layout(); plt.show()

def g_reparto():
    """Cada cuadradito es un registro: azul entrenamiento, ámbar prueba."""
    ne, npr = len(y_e), len(y_p); tot = ne + npr; m = 200
    k = int(round(m * ne / tot)); rng = np.random.default_rng(0)
    orden = rng.permutation(m); es_ent = np.zeros(m, bool); es_ent[orden[:k]] = True
    fig, (ax, ax2) = plt.subplots(2, 1, figsize=(8.5, 4.6), gridspec_kw={"height_ratios": [4, 1]})
    for i in range(m):
        f, c = divmod(i, 20)
        ax.add_patch(plt.Rectangle((c, 9 - f), .86, .86, color=AZUL if es_ent[i] else AMBAR))
    ax.set_xlim(-.1, 20); ax.set_ylim(-.1, 10); ax.axis("off")
    ax.set_title(f"Cada cuadradito es un registro (una muestra de 200 de los {es(tot, 0)})", fontsize=11)
    ax2.barh([0], [ne], color=AZUL); ax2.barh([0], [npr], left=[ne], color=AMBAR)
    ax2.text(ne / 2, 0, f"Entrenamiento: {es(ne, 0)} ({es(100 * ne / tot, 0)} %)", ha="center", va="center", color="white", fontweight="bold")
    ax2.text(ne + npr / 2, 0, f"Prueba: {es(npr, 0)}", ha="center", va="center", color="white", fontweight="bold", fontsize=8)
    ax2.axis("off"); fig.tight_layout(); plt.show()

def g_recta_dos_piezas():
    """La recta y = b + m·x con sus dos piezas: el punto de partida b y el escalón de la pendiente m."""
    x = ENTRADAS.iloc[:, 0].to_numpy(float); y = np.asarray(TODA_Y, float)
    x0, x1 = float(x.min()), float(x.max()); xs = np.linspace(min(0, x0), x1, 100)
    fig, ax = plt.subplots(figsize=(8, 5.2))
    ax.scatter(x, y, s=8, alpha=.25, color=GRIS, label="registros")
    ax.plot(xs, INTERCEPTO + PENDIENTE * xs, color=ROJO, lw=2.5, label="la recta")
    ax.scatter([0], [INTERCEPTO], s=80, color="#db2777", zorder=5)
    rg = max(y.max(), INTERCEPTO) - min(y.min(), 0 if y.min() > INTERCEPTO else y.min()); ax.set_ylim(y.min() - .05 * rg, max(y.max(), INTERCEPTO) + .22 * rg); ax.set_xlim(min(0, x0) - .03 * (x1 - x0), x1 + .32 * (x1 - x0))
    ax.annotate(f"b = {es(INTERCEPTO, 2)}  (valor de la recta cuando x = 0)", (0, INTERCEPTO), (min(0, x0) + (x1 - x0) * .06, max(y.max(), INTERCEPTO) + .13 * rg), color="#db2777", fontweight="bold", arrowprops=dict(arrowstyle="->", color="#db2777"))
    xa = x0 + (x1 - x0) * .55; ya = INTERCEPTO + PENDIENTE * xa; xb = xa + (x1 - x0) * .2
    ax.plot([xa, xb], [ya, ya], color=AMBAR, lw=2.5); ax.plot([xb, xb], [ya, ya + PENDIENTE * (xb - xa)], color=AMBAR, lw=2.5)
    ax.text(xb + (x1 - x0) * .02, ya + PENDIENTE * (xb - xa) / 2, f"m = {es(PENDIENTE, 3)}\npor cada {es(xb - xa, 1)} {UNIDAD_X}\nde {NOMBRE_X.lower()}", color=AMBAR, va="center", fontweight="bold", bbox=dict(facecolor="white", edgecolor="none", alpha=.85))
    ax.set_xlabel(f"{NOMBRE_X} ({UNIDAD_X})"); ax.set_ylabel(f"{OBJETIVO} ({UNIDAD})"); ax.legend(); ax.set_title("La recta tiene dos piezas: b (rosa) y m (ámbar)")
    plt.show()

def g_entrenamiento_prueba_x():
    """Entrenamiento (azul) y prueba (ámbar) sobre la misma recta."""
    xe = np.asarray(X_ENT_TABLA.iloc[:, 0], float); xp = np.asarray(X_PRU_TABLA.iloc[:, 0], float)
    fig, ax = plt.subplots(figsize=(8, 5.2))
    ax.scatter(xe, y_e, s=9, alpha=.35, color=AZUL, label=f"entrenamiento ({es(len(xe), 0)})")
    ax.scatter(xp, y_p, s=9, alpha=.5, color=AMBAR, label=f"prueba ({es(len(xp), 0)})")
    xs = np.linspace(min(xe.min(), xp.min()), max(xe.max(), xp.max()), 100); ax.plot(xs, INTERCEPTO + PENDIENTE * xs, color=ROJO, lw=2.5, label="recta ajustada")
    ax.set_xlabel(f"{NOMBRE_X} ({UNIDAD_X})"); ax.set_ylabel(f"{OBJETIVO} ({UNIDAD})"); ax.legend(); ax.set_title("La recta se ajusta con lo azul y se examina con lo ámbar")
    plt.show()

def g_real_vs_predicho():
    """Real frente a predicho, con la banda de tolerancia."""
    fig, axs = plt.subplots(1, 2, figsize=(11, 5), sharex=True, sharey=True)
    lo, hi = min(y_e.min(), y_p.min(), p_e.min(), p_p.min()), max(y_e.max(), y_p.max(), p_e.max(), p_p.max())
    for ax, (yy, pp, nom, col) in zip(axs, [(y_e, p_e, "Entrenamiento", AZUL), (y_p, p_p, "Prueba", AMBAR)]):
        ax.fill_between([lo, hi], [lo - TOL, hi - TOL], [lo + TOL, hi + TOL], color=VERDE, alpha=.15, label=f"±{fmt_tol(TOL)} {UNIDAD}")
        ax.scatter(yy, pp, s=7, alpha=.4, color=col); ax.plot([lo, hi], [lo, hi], color=ROJO, lw=1.8, label="predicción perfecta")
        ax.set_title(f"{nom}: {es(pct_dentro(yy - pp, TOL), 1)} % dentro de ±{fmt_tol(TOL)} {UNIDAD}")
        ax.set_xlabel(f"Real ({UNIDAD})"); ax.set_aspect("equal", adjustable="box"); ax.legend(fontsize=8, loc="upper left")
    axs[0].set_ylabel(f"Predicho ({UNIDAD})"); fig.tight_layout(); plt.show()

def g_residuos():
    """Errores frente al valor predicho: no debe haber ningún patrón."""
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.6), sharey=True)
    for ax, (pp, ee, r, nom, col) in zip(axs, [(p_e, err_e, rmse_e, "Entrenamiento", AZUL), (p_p, err_p, rmse_p, "Prueba", AMBAR)]):
        ax.scatter(pp, ee, s=7, alpha=.4, color=col); ax.axhline(0, color=ROJO, lw=1.8)
        for k, ls in ((1, "--"), (2, ":")): ax.axhline(k * r, color=GRIS, ls=ls); ax.axhline(-k * r, color=GRIS, ls=ls)
        ax.set_title(f"{nom}: error medio {es(ee.mean(), D)} {UNIDAD}"); ax.set_xlabel(f"Predicho ({UNIDAD})")
    axs[0].set_ylabel(f"Error = real − predicho ({UNIDAD})")
    axs[1].text(.98, .03, "líneas grises: ±1 y ±2 RMSE", transform=axs[1].transAxes, ha="right", fontsize=8, color=GRIS)
    fig.tight_layout(); plt.show()

def g_errores_campana():
    """Histograma de los errores (la campana) de entrenamiento y prueba, con mínimo y máximo."""
    fig, ax = plt.subplots(figsize=(9.5, 5))
    lo, hi = min(err_e.min(), err_p.min()), max(err_e.max(), err_p.max()); bins = np.linspace(lo, hi, 45); xs = np.linspace(lo, hi, 300)
    for ee, nom, col in ((err_e, "Entrenamiento", AZUL), (err_p, "Prueba", AMBAR)):
        ax.hist(ee, bins=bins, density=True, alpha=.45, color=col, label=f"{nom}: media {es(ee.mean(), D)} · desv. {es(ee.std(ddof=1), D)}")
        ax.plot(xs, st.norm.pdf(xs, ee.mean(), ee.std(ddof=1)), color=col, lw=2)
    for ee, col, dy in ((err_p, AMBAR, .93), (err_e, AZUL, .83)):
        ax.axvline(ee.min(), color=col, ls=":"); ax.axvline(ee.max(), color=col, ls=":")
        ax.text(ee.min(), ax.get_ylim()[1] * dy, f" más negativo {es(ee.min(), D)}", color=col, ha="left", fontsize=8, bbox=dict(facecolor="white", edgecolor="none", alpha=.8))
        ax.text(ee.max(), ax.get_ylim()[1] * dy, f"más positivo +{es(ee.max(), D)} ", color=col, ha="right", fontsize=8, bbox=dict(facecolor="white", edgecolor="none", alpha=.8))
    ax.axvline(0, color=ROJO, lw=1.8); ax.set_xlabel(f"Error = real − predicho ({UNIDAD})"); ax.set_ylabel("Densidad")
    ax.set_title("La campana de los errores: ¿centrada en cero y parecida en entrenamiento y prueba?"); ax.legend(fontsize=8.5, loc="upper left"); plt.show()

def g_tolerancias():
    """Qué porcentaje de las predicciones queda a menos de cada tolerancia."""
    fig, ax = plt.subplots(figsize=(8.5, 4.6)); x = np.arange(len(TOLS)); w = .38
    ve = [pct_dentro(err_e, t) for t in TOLS]; vp = [pct_dentro(err_p, t) for t in TOLS]
    ax.bar(x - w / 2, ve, w, color=AZUL, label="Entrenamiento"); ax.bar(x + w / 2, vp, w, color=AMBAR, label="Prueba")
    for i, (a, b) in enumerate(zip(ve, vp)):
        ax.text(i - w / 2, a + 1.5, es(a, 1) + " %", ha="center", fontsize=8); ax.text(i + w / 2, b + 1.5, es(b, 1) + " %", ha="center", fontsize=8)
    ax.set_xticks(x); ax.set_xticklabels([f"±{fmt_tol(t)} {UNIDAD}" for t in TOLS]); ax.set_ylim(0, 112); ax.set_ylabel("% de predicciones dentro")
    ax.set_title("Cuántas predicciones caen dentro de cada tolerancia"); ax.legend(loc="upper left"); plt.show()
    for t in TOLS:
        print(f"El {es(pct_dentro(err_p, t), 1)} % de las predicciones de prueba queda a menos de {fmt_tol(t)} {UNIDAD} del valor real.")

def g_qq():
    """Gráfico Q-Q: ¿los errores se parecen a una campana normal?"""
    fig, ax = plt.subplots(figsize=(6, 5.2))
    for ee, nom, col in ((err_e, "Entrenamiento", AZUL), (err_p, "Prueba", AMBAR)):
        (tq, vq), (a, b, r) = st.probplot(ee, dist="norm"); ax.scatter(tq, vq, s=7, alpha=.5, color=col, label=nom)
    ax.plot(tq, a * tq + b, color=ROJO, lw=1.8, label="campana normal ideal"); ax.set_xlabel("Valor esperado si fuera una campana"); ax.set_ylabel(f"Error observado ({UNIDAD})")
    ax.set_title("Gráfico Q-Q de los errores"); ax.legend(fontsize=8.5); plt.show()

def g_error_por_tramo():
    """Error absoluto de la prueba según el tramo del valor real."""
    DT = 0 if (y_p.max() - y_p.min()) >= 20 else D                                  # decimales de las etiquetas
    tr = pd.qcut(pd.Series(y_p), 5, duplicates="drop"); cajas = [np.abs(err_p)[(tr == c).to_numpy()] for c in tr.cat.categories]
    fig, ax = plt.subplots(figsize=(9, 4.8))
    ax.boxplot(cajas, patch_artist=True, boxprops=dict(facecolor="#fde68a"), medianprops=dict(color=ROJO, lw=2), flierprops=dict(markersize=3))
    ax.set_xticklabels([f"{es(c.left, DT)} a\n{es(c.right, DT)}" for c in tr.cat.categories], fontsize=8)
    ax.set_xlabel(f"Tramo del valor real ({UNIDAD}), cada tramo con el 20 % de los datos de prueba"); ax.set_ylabel(f"Error absoluto ({UNIDAD})")
    ax.set_title("¿En qué tramos se equivoca más?"); plt.show()

def tabla_metricas():
    """Todas las medidas de error con los datos de entrenamiento y de prueba."""
    def m(y, p, e):
        a = np.abs(e); r2 = 1 - np.sum(e ** 2) / np.sum((y - y.mean()) ** 2)
        return {"R²": r2, f"RMSE ({UNIDAD})": np.sqrt(np.mean(e ** 2)), f"Error absoluto medio ({UNIDAD})": a.mean(), f"Error medio con signo ({UNIDAD})": e.mean(),
                f"Error más negativo: el modelo se pasa ({UNIDAD})": e.min(), f"Error más positivo: el modelo se queda corto ({UNIDAD})": e.max(), f"Mayor error absoluto ({UNIDAD})": a.max(),
                f"Mediana del error absoluto ({UNIDAD})": np.median(a), f"El 90 % de los errores es menor que ({UNIDAD})": np.percentile(a, 90),
                f"El 95 % de los errores es menor que ({UNIDAD})": np.percentile(a, 95)}
    t = pd.DataFrame({"Entrenamiento": m(y_e, p_e, err_e), "Prueba": m(y_p, p_p, err_p)})
    t["Prueba / entrenamiento"] = t["Prueba"] / t["Entrenamiento"].replace(0, np.nan)
    for fila in t.index:                                   # el cociente solo tiene sentido para medidas positivas
        if "con signo" in fila or "más negativo" in fila or "más positivo" in fila: t.loc[fila, "Prueba / entrenamiento"] = np.nan
    print(t.round(3).fillna("").to_string()); print()
    ratio = rmse_p / rmse_e
    print(f"El error típico (RMSE) de la prueba es {es(ratio, 2)} veces el del entrenamiento.",
          "Se parecen: no hay señales de sobreajuste." if ratio < 1.15 else ("Algo mayor en la prueba: vigila el sobreajuste." if ratio < 1.6 else "Mucho mayor en la prueba: el modelo no generaliza (sobreajuste, o datos de prueba distintos de los de entrenamiento)."))
    return t
'''
# Llamadas de cada figura: (función, título corto, subtítulo, qué se ve, cómo se lee, si sale bien, si sale mal, para qué sirve)
FIGS = [
 ("g_histogramas", "Histogramas con media, mediana, mínimo y máximo", "Cómo se reparten los valores de cada variable.",
  "Una barra por tramo de valores: cuántos registros caen en cada uno. La línea roja es la media, la verde discontinua la mediana, y las grises punteadas el mínimo y el máximo.",
  "Mira si el montón es simétrico (media y mediana juntas) o se estira hacia un lado (la media se separa de la mediana). Los números de la leyenda dan el rango exacto.",
  "Valores repartidos sin saltos raros, y media y mediana parecidas.",
  "Un montón aislado, valores imposibles o una cola muy larga: hay que revisar los datos o transformarlos antes de modelar.",
  "Conocer los datos antes de modelar y detectar errores de unidades o valores atípicos."),
 ("g_reparto", "Reparto entre entrenamiento y prueba", "Cada cuadradito es un registro.",
  "200 cuadraditos que representan la tabla: azules para los datos de entrenamiento y ámbar para los de prueba. Debajo, la barra con las proporciones reales.",
  "Los azules sirven para aprender; los ámbar no se tocan hasta el examen final.",
  "Aproximadamente 4 azules por cada ámbar (80 / 20) y mezclados, sin bloques.",
  "Un bloque entero de ámbar (por ejemplo, solo los datos más recientes) no es un fallo si se hace a propósito, pero hay que saberlo: cambia lo que mide el examen.",
  "Recordar que el modelo se evalúa con datos que no ha visto."),
 ("g_recta_dos_piezas", "La recta con sus dos piezas", "El punto de partida b y el escalón de la pendiente m.",
  "La recta sobre los datos. El punto rosa es b, el valor cuando x vale 0. El escalón ámbar es m: cuánto sube o baja la recta cuando x avanza un tramo.",
  "Para predecir: empieza en b y suma m por cada unidad de x.",
  "Una recta que atraviesa la nube de puntos por el medio.",
  "Una recta alejada de la nube o con la pendiente contraria a lo esperado: revisa unidades y datos.",
  "Entender qué significan b y m y leer la predicción a mano."),
 ("g_entrenamiento_prueba_x", "Recta, entrenamiento y prueba", "Los mismos puntos de entrenamiento y de prueba sobre la recta.",
  "Los puntos azules (entrenamiento) y ámbar (prueba) con la recta ajustada encima.",
  "Compara si los ámbar se reparten alrededor de la recta igual que los azules.",
  "Ámbar y azules mezclados alrededor de la recta con la misma dispersión.",
  "Ámbar sistemáticamente por encima o por debajo: la recta no sirve igual con datos nuevos.",
  "Comprobar visualmente que la recta generaliza."),
 ("g_real_vs_predicho", "Real frente a predicho, con tolerancia", "Cada punto es un registro: su valor real y lo que predijo el modelo.",
  "A la izquierda, los datos de entrenamiento; a la derecha, los de prueba. La línea roja es la predicción perfecta y la banda verde la tolerancia elegida. El título dice qué porcentaje cae dentro de la banda.",
  "Cuanto más pegados a la línea roja, mejor. Los puntos fuera de la banda verde son las predicciones que se pasan de la tolerancia.",
  "Una nube estrecha sobre la línea, parecida en las dos gráficas, con un porcentaje alto dentro de la banda.",
  "Una nube curvada, abierta como un abanico o mucho más ancha en prueba: el modelo se equivoca de forma sistemática o memoriza.",
  "Ver de un vistazo cuánto y dónde se equivoca, y traducirlo a un porcentaje dentro de una tolerancia."),
 ("g_residuos", "Gráfico de residuos", "Error (real − predicho) frente al valor predicho.",
  "Cada punto es el error de una predicción. La línea roja es el error cero y las grises marcan ±1 y ±2 veces el error típico (RMSE).",
  "Los errores deben formar una nube horizontal, sin forma, centrada en cero.",
  "Nube plana alrededor del cero, con anchura similar de izquierda a derecha y en las dos gráficas.",
  "Una curva (el modelo se deja una forma sin captar), un abanico (el error crece con el valor) o una nube desplazada del cero.",
  "Detectar patrones que las medidas de resumen esconden."),
 ("g_errores_campana", "Histograma de los errores (la campana)", "Entrenamiento y prueba juntos, con el error más negativo y el más positivo.",
  "Cuántas veces se da cada tamaño de error. Las curvas son la campana normal con la misma media y dispersión. Las líneas punteadas marcan el error más negativo (el modelo se pasa) y el más positivo (se queda corto).",
  "La campana debe estar centrada en cero (línea roja). Cuanto más estrecha, mejor. Si la de prueba es mucho más ancha que la de entrenamiento, hay sobreajuste.",
  "Dos campanas casi iguales, centradas en cero y sin extremos aislados.",
  "Campana descentrada (el modelo se equivoca siempre hacia el mismo lado), muy ancha o con extremos lejanos (casos que el modelo no entiende).",
  "Conocer el error típico, los casos extremos de cada signo y si hay sesgo."),
 ("g_tolerancias", "Porcentaje de predicciones dentro de una tolerancia", "Qué parte de las predicciones queda a menos de cada distancia del valor real.",
  "Barras para varias tolerancias, de entrenamiento (azul) y de prueba (ámbar). Debajo se escribe la frase con el porcentaje de prueba.",
  "Elige la tolerancia que importa en tu problema y lee el porcentaje: por ejemplo, «el 64 % de las predicciones queda a menos de 5 unidades del valor real».",
  "Porcentajes altos y parecidos en entrenamiento y prueba.",
  "Porcentajes bajos en la tolerancia que necesitas: el modelo no es lo bastante preciso para ese uso, aunque el R² parezca bueno.",
  "Traducir el error a una frase que entienda cualquiera y decidir si el modelo sirve."),
 ("g_qq", "Gráfico Q-Q de los errores", "¿Los errores se comportan como una campana normal?",
  "Cada punto compara un error con el que tendría una campana perfecta. La línea roja es la campana ideal.",
  "Si los puntos siguen la línea, los errores se parecen a una campana normal. Es una condición de los rangos de predicción (±1,96 desviaciones), no una garantía: también hace falta que la dispersión sea parecida en todo el rango y que el modelo sea adecuado.",
  "Puntos pegados a la línea roja, con desviaciones solo en los extremos.",
  "Puntos que se curvan: hay errores grandes más frecuentes de lo normal. Los rangos de predicción serían demasiado optimistas.",
  "Comprobar una de las condiciones de los intervalos de predicción. Por sí solo no basta para darlos por buenos."),
 ("g_error_por_tramo", "Error según el tramo del valor real", "Dónde se equivoca más el modelo.",
  "Los datos de prueba se reparten en cinco tramos de valor real; cada caja resume los errores absolutos de su tramo (la línea roja es la mediana).",
  "Compara la altura de las cajas: dónde son más altas, el modelo se equivoca más.",
  "Cajas de altura parecida en todos los tramos.",
  "Una caja mucho más alta en un extremo: el modelo falla justo en los casos más altos o más bajos.",
  "Saber en qué situaciones no conviene fiarse del modelo."),
]

# Nivel de cada gráfico: 1 = esencial (siempre visible), 2 = medio, 3 = avanzado (desplegables)
NIVEL = {"g_entrenamiento_prueba_x": 1, "g_real_vs_predicho": 1, "g_residuos": 1, "g_tolerancias": 1,
         "g_histogramas": 2, "g_reparto": 2, "g_recta_dos_piezas": 2, "g_errores_campana": 2,
         "g_qq": 3, "g_error_por_tramo": 3}
NIVEL_TXT = {1: ("Esencial", "lo que todo el mundo debe mirar"), 2: ("Diagnóstico medio", "para entender mejor los datos y los errores"), 3: ("Diagnóstico avanzado", "para quien quiera profundizar")}
