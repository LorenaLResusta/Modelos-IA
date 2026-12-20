---
title: "UD02 · Prácticas"
weight: 2
bookToc: true
---

# UD02 · Prácticas

{{< ra "RA2:a,b,c,d,e,f" >}}

| Práctica | Tipo | Nivel | Horas | CE principales |
|---|---|---|--:|---|
| [2.1 Formular los problemas de BiciTuria](#práctica-21--formular-los-problemas-de-bicituria) | Guiada | ●○○ | 1,5 | RA2: a |
| [2.2 Rutas con A*](#práctica-22--rutas-con-a) | Guiada | ●●○ | 2 | RA2: a, b |
| [2.3 Automatizar el plan de reequilibrado](#práctica-23--automatizar-el-plan-de-reequilibrado) | Guiada | ●●○ | 1,5 | RA2: c |
| [2.4 Reglas de alertas](#práctica-24--reglas-de-alertas) | Guiada | ●●○ | 2 | RA2: e |
| [2.5 Razonar con imprecisión e incertidumbre](#práctica-25--razonar-con-imprecisión-e-incertidumbre) | Guiada | ●●● | 2 | RA2: d |
| [2.6 Comparar modelos](#práctica-26--comparar-modelos) | Análisis | ●●○ | 1 | RA2: b, f |
| [Tarea del proyecto · El planificador de rutas y alertas](#tarea-del-proyecto--el-planificador-de-rutas-y-alertas) | Proyecto | ●●● | 1 | RA2: a, b, c, d, e, f |
| **Total** | | | **11 h** | |

---

## Práctica 2.1 · Formular los problemas de BiciTuria

{{< practica num="2.1" tipo="Guiada" duracion="1,5 h" nivel="1" ra="RA2: a" teo="2.1 2.3" entorno="JupyterLab · Python" entrega="cuadernos/p2_1-formular.ipynb" >}}

{{< teoria "2.1" >}}

#### Objetivo

Determinar los requisitos de un sistema de resolución de problemas formulando tres problemas reales de BiciTuria como estados, acciones, objetivo y coste.

#### Desarrollo

{{% steps %}}

1. **Tres problemas.** Escribe la ficha de formulación de estos problemas: la ruta más corta de la furgoneta entre dos estaciones, el orden de visita para recoger bicis averiadas en cinco estaciones y el reparto de 12 bicis entre estaciones vacías. Para cada uno indica estado inicial, acciones, modelo de transición, prueba de objetivo y coste de un camino.
2. **Tamaño del espacio.** Calcula cuántos estados tiene el problema de visitar cinco estaciones en orden (5! = 120) y cuántos con 10 y con 20 estaciones. ¿A partir de cuántas estaciones deja de ser viable probar todas las combinaciones?
3. **El grafo de calles.** Carga `datos/estaciones.csv` y construye el grafo de la teoría: cada estación unida a sus 4 vecinas más cercanas con la distancia multiplicada por 1,3, más las aristas del árbol de expansión mínima. Comprueba con `nx.is_connected` que no queda ningún barrio aislado.
4. **Anchura frente a profundidad.** Programa la búsqueda en anchura y en profundidad sobre el grafo para ir de la estación 1 a la 40. Anota cuántas paradas tiene cada camino y cuántos kilómetros mide.
5. **Requisitos.** Escribe una lista con los requisitos que ha necesitado tu sistema: representación del estado, generador de sucesores, prueba de objetivo, función de coste y control de estados repetidos.

{{% /steps %}}

#### Lista de comprobación

- [ ] Tres fichas de formulación completas.
- [ ] Cálculo del tamaño del espacio de estados.
- [ ] Grafo conexo construido.
- [ ] Anchura y profundidad comparadas en paradas y kilómetros.
- [ ] Lista de requisitos.

---

## Práctica 2.2 · Rutas con A*

{{< practica num="2.2" tipo="Guiada" duracion="2 h" nivel="2" ra="RA2: a, b" teo="2.2 2.4" entorno="JupyterLab · Python" entrega="cuadernos/p2_2-a-estrella.ipynb" >}}

{{< teoria "2.2" >}}

#### Objetivo

Implementar búsqueda de coste uniforme y A* con una heurística admisible, y clasificar los dos algoritmos dentro de los modelos de IA.

#### Desarrollo

{{% steps %}}

1. **Heurística.** Programa la distancia en línea recta entre dos estaciones con la fórmula del haversine. Explica por qué es admisible en este grafo: ninguna arista mide menos que la línea recta entre sus extremos.
2. **Coste uniforme.** Programa la búsqueda de coste uniforme con `heapq` y un contador de nodos expandidos. Calcula la ruta de la estación 1 a la 40.
3. **A\*.** Copia la función y cambia la prioridad por `g + h`. Comprueba que encuentras la misma longitud (en el aula, 5,43 km) expandiendo menos nodos (20 frente a 40).
4. **Contraste.** Compara tu resultado con `nx.astar_path_length(G, 1, 40, heuristic=dist, weight="km")`. Si no coincide, busca el error.
5. **Experimento.** Repite con 20 parejas de estaciones al azar y haz una tabla con los nodos expandidos por cada algoritmo. ¿Cuánto ahorra A* de media?
6. **Una heurística mala.** Multiplica la heurística por 3. ¿Sigue saliendo la ruta más corta? Relaciónalo con la admisibilidad.
7. **Clasificación.** Sitúa coste uniforme y A* en la clasificación de modelos de la teoría: simbólico o subsimbólico, ¿necesitan datos de entrenamiento?

{{% /steps %}}

#### Lista de comprobación

- [ ] Heurística programada y justificada.
- [ ] Coste uniforme y A* con contador de expandidos.
- [ ] Resultado contrastado con networkx.
- [ ] Tabla de 20 parejas con el ahorro medio.
- [ ] Experimento de la heurística inflada explicado.
- [ ] Algoritmos clasificados.

---

## Práctica 2.3 · Automatizar el plan de reequilibrado

{{< practica num="2.3" tipo="Guiada" duracion="1,5 h" nivel="2" ra="RA2: c" teo="2.5" entorno="JupyterLab · Python" entrega="cuadernos/p2_3-reequilibrado.ipynb" >}}

{{< teoria "2.3" >}}

#### Objetivo

Caracterizar un modelo de automatización de tareas programando un planificador voraz que genere las órdenes de la furgoneta.

#### Desarrollo

{{% steps %}}

1. **La foto.** Toma de `datos/ocupacion.jsonl` las bicis de cada estación el 10 de marzo a las 8:00. Fija como objetivo la mitad de la capacidad de cada estación.
2. **Sobran y faltan.** Calcula qué estaciones tienen bicis de más y cuáles de menos, ordenadas de mayor a menor diferencia.
3. **Planificador voraz.** Empareja siempre la estación a la que más le sobra con la que más le falta y mueve el mínimo entre las dos cantidades y 12 (la capacidad de la furgoneta). Repite hasta que no queden parejas. Imprime las órdenes como `de 7 a 3: 10 bicis`.
4. **Coste del plan.** Usa el grafo de la práctica 2.1 y A* para sumar los kilómetros de todas las órdenes, contando que la furgoneta empieza en la estación 1.
5. **Mejora.** Cambia el criterio para elegir, entre las estaciones con falta, la más cercana a la estación de origen. Compara kilómetros y número de órdenes con el criterio anterior.
6. **Caracterización.** Rellena una tabla con las características de tu automatización: entrada, regla de decisión, salida, si garantiza el óptimo, qué pasa si cambian los datos a mitad del recorrido y quién revisa las órdenes antes de ejecutarlas.

{{% /steps %}}

#### Lista de comprobación

- [ ] Sobrantes y faltantes calculados.
- [ ] Órdenes del planificador voraz.
- [ ] Kilómetros del plan con A*.
- [ ] Comparación de los dos criterios.
- [ ] Tabla de caracterización.

---

## Práctica 2.4 · Reglas de alertas

{{< practica num="2.4" tipo="Guiada" duracion="2 h" nivel="2" ra="RA2: e" teo="2.6" entorno="JupyterLab · Python" entrega="cuadernos/p2_4-reglas.ipynb" >}}

{{< teoria "2.4" >}}

#### Objetivo

Caracterizar un sistema basado en reglas programando un motor con encadenamiento hacia delante y hacia atrás.

#### Desarrollo

{{% steps %}}

1. **Base de reglas.** Escribe al menos ocho reglas de la forma `si condiciones entonces conclusión` para las alertas de BiciTuria. Por ejemplo: si `pocas_bicis` y `hora_punta` entonces `vacía_pronto`; si `vacía_pronto` y `furgoneta_libre` entonces `enviar_furgoneta`.
2. **Hechos.** Programa una función que convierta una lectura de `ocupacion.jsonl` en hechos (`pocas_bicis`, `hora_punta`, `batería_baja`…).
3. **Hacia delante.** Programa el motor de encadenamiento hacia delante de la teoría y haz que guarde la traza: qué regla se disparó y qué hecho añadió.
4. **Hacia atrás.** Programa el encadenamiento hacia atrás y pregúntale si se cumple `enviar_furgoneta` para tres lecturas distintas.
5. **Conflictos.** Añade dos reglas que se contradigan (por ejemplo, `enviar_furgoneta` y `no_enviar` en hora valle) y decide una estrategia de resolución: prioridad, especificidad o la regla más reciente.
6. **Pasar a los datos.** Ejecuta el motor sobre un día completo de una estación y cuenta cuántas veces se concluye `enviar_furgoneta`.

{{% /steps %}}

#### Lista de comprobación

- [ ] Ocho reglas o más.
- [ ] Conversión de lecturas en hechos.
- [ ] Motor hacia delante con traza.
- [ ] Motor hacia atrás probado con tres lecturas.
- [ ] Estrategia de resolución de conflictos.
- [ ] Recuento sobre un día real.

---

## Práctica 2.5 · Razonar con imprecisión e incertidumbre

{{< practica num="2.5" tipo="Guiada" duracion="2 h" nivel="3" ra="RA2: d" teo="2.7 2.8" entorno="JupyterLab · scikit-fuzzy · pgmpy" entrega="cuadernos/p2_5-incertidumbre.ipynb" >}}

{{< teoria "2.5" >}}

#### Objetivo

Caracterizar los modelos de razonamiento impreciso con un sistema difuso de prioridades y una red bayesiana de averías.

#### Desarrollo

{{% steps %}}

1. **Variables difusas.** Con `skfuzzy.control` define la ocupación (0-100 %) con los conjuntos vacía, media y llena, la demanda (0-20 viajes por hora) con baja y alta, y la prioridad de la visita (0-10) con baja, media y alta.
2. **Reglas difusas.** Escribe las reglas de la teoría y calcula la prioridad para (5 %, 15 viajes), (15 %, 6), (50 %, 10) y (95 %, 2). En el aula salieron 8,33, 5,59, 1,67 y 1,67.
3. **Ajuste.** Dibuja las funciones de pertenencia con `.view()`. Cambia el conjunto «vacía» y explica cómo cambian las prioridades.
4. **Red bayesiana.** Con `pgmpy` monta la red de la teoría: Lluvia y Festivo → PocaDemanda; SensorRoto y PocaDemanda → LecturaRara, con sus tablas.
5. **Consultas.** Calcula P(SensorRoto | LecturaRara = sí) y la misma probabilidad sabiendo además que llueve. Explica por qué baja (en el aula, de 0,17 a 0,07).
6. **Comparación.** Escribe un párrafo que diferencie imprecisión (difusa) de incertidumbre (probabilidad) con un ejemplo de BiciTuria para cada una.

{{% /steps %}}

#### Lista de comprobación

- [ ] Tres variables difusas con sus conjuntos.
- [ ] Cuatro prioridades calculadas.
- [ ] Efecto del cambio de un conjunto explicado.
- [ ] Red bayesiana con sus tablas.
- [ ] Dos consultas interpretadas.
- [ ] Párrafo imprecisión frente a incertidumbre.

---

## Práctica 2.6 · Comparar modelos

{{< practica num="2.6" tipo="Análisis" duracion="1 h" nivel="2" ra="RA2: b, f" teo="2.2 2.9" entorno="Markdown" entrega="informes/p2_6-comparar.md" >}}

{{< teoria "2.6" >}}

#### Objetivo

Valorar qué modelo de IA se adecua mejor a cada problema de BiciTuria.

#### Desarrollo

{{% steps %}}

1. **Problemas.** Toma cinco problemas: ruta de la furgoneta, alertas de estaciones, prioridad de visita, diagnóstico de sensores y previsión de demanda para mañana.
2. **Matriz.** Haz una matriz con los modelos de la unidad (búsqueda, voraz, reglas, difusa, bayesiana) y uno de aprendizaje automático. Puntúa de 1 a 3 cada pareja con los criterios de la teoría: datos disponibles, explicabilidad, coste de mantenimiento y tolerancia a errores.
3. **Elección.** Elige un modelo por problema y justifica en tres líneas por qué los otros no encajan.
4. **Riesgos.** Para cada elección, di qué pasa si el modelo se equivoca y quién lo detectaría.

{{% /steps %}}

#### Lista de comprobación

- [ ] Matriz de modelos y problemas puntuada.
- [ ] Una elección justificada por problema.
- [ ] Riesgos de cada elección.

---

## Tarea del proyecto · El planificador de rutas y alertas

{{< practica etiqueta="Proyecto" num="UD02" tipo="Proyecto" duracion="1 h" nivel="3" ra="RA2: a, b, c, d, e, f" teo="2.1 2.9" entorno="Python" entrega="proyecto/planificador/" >}}

{{< teoria "2.P" >}}

#### Objetivo

Unir las piezas de la unidad en un programa que BiciTuria pueda ejecutar cada mañana.

#### Desarrollo

{{% steps %}}

1. **Programa.** Crea `planificador.py` que, dada una fecha y hora, lea la ocupación, aplique tus reglas de alertas, ordene las estaciones por prioridad difusa y genere las órdenes de reequilibrado con su ruta A*.
2. **Salida.** Escribe un informe `plan-AAAA-MM-DD-HH.md` con las alertas, las órdenes, los kilómetros totales y la traza de las reglas disparadas.
3. **Decisiones.** Añade al `LEEME.md` del proyecto una sección con el modelo elegido para cada parte y por qué, tomada de la práctica 2.6.
4. **Prueba.** Ejecútalo para tres horas distintas y comprueba que las órdenes tienen sentido mirando los datos a mano.

{{% /steps %}}

#### Lista de comprobación

- [ ] `planificador.py` funciona con una fecha y hora.
- [ ] Informe con alertas, órdenes, kilómetros y traza.
- [ ] Decisiones de modelo justificadas en el `LEEME.md`.
- [ ] Tres ejecuciones revisadas.
