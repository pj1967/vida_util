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
