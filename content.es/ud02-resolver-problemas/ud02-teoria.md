---
title: "UD02 · Teoría"
weight: 1
bookToc: true
---

# UD02 · Modelos para resolver problemas

## Resumen del tema

Muchos problemas de BiciTuria se resuelven sin aprender de datos: calcular la ruta de la furgoneta, decidir qué estación atender primero o avisar cuando algo va mal. Basta con **describir bien el problema** y aplicar el modelo adecuado. En esta unidad aprendes a formular problemas, a resolverlos con **búsqueda**, a automatizar tareas, a escribir **sistemas basados en reglas** y a razonar con información **imprecisa o incierta**, y a elegir el modelo que mejor encaja en cada caso.

{{< ra "RA2:a,b,c,d,e,f" >}}

> [!TIP]
> **Desde cero.** Piensa en cómo buscas el camino a una estación que no conoces: sabes dónde estás (estado inicial), adónde quieres ir (objetivo), qué calles puedes tomar (acciones) y cuánto cuesta cada una (distancia). Probar caminos con cabeza, prefiriendo los que se acercan al destino, es exactamente lo que hace el algoritmo A*. Formular así un problema es el primer paso para que una máquina lo resuelva.

### Objetivos de aprendizaje

- Determinar los requisitos básicos de un sistema de resolución de problemas.
- Clasificar los modelos de inteligencia artificial.
- Caracterizar los modelos de automatización de tareas, de razonamiento impreciso y basados en reglas.
- Valorar qué modelo es el adecuado para implementar cada sistema.

---

## 1. Requisitos de un sistema de resolución de problemas

Para que una máquina resuelva un problema hay que **formularlo** con cinco elementos:

| Elemento | Qué es | Ruta de la furgoneta |
|---|---|---|
| **Estado inicial** | Dónde empieza | La furgoneta está en el almacén |
| **Acciones** | Qué se puede hacer en cada estado | Ir a una estación vecina por una calle |
| **Modelo de transición** | Qué estado resulta de cada acción | Estar en la estación de destino |
| **Prueba de objetivo** | Cuándo se ha terminado | Estar en la estación que hay que reponer |
| **Coste** | Cuánto cuesta cada acción | Kilómetros (o minutos) de cada calle |

El conjunto de todas las situaciones posibles es el **{{< g "estado" "espacio de estados" >}}**. Un buen sistema de resolución de problemas cumple estos **requisitos**:

- **Completo.** Si hay solución, la encuentra.
- **Óptimo.** Encuentra la mejor (la de menor coste).
- **Eficiente en tiempo.** No tarda demasiado: se mide por los estados que explora.
- **Eficiente en memoria.** No necesita guardar demasiados estados a la vez.
- **Representación adecuada.** Los estados guardan lo necesario y nada más. Para la ruta basta con la estación actual; no hace falta el color de la furgoneta.

Formular mal es el error más caro: un espacio de estados demasiado grande hace imposible cualquier búsqueda, y uno que olvida una restricción (la furgoneta lleva 12 bicis como mucho) da soluciones que no sirven.

{{< practicas "2.1" >}}

## 2. Clasificar los modelos de IA

Los modelos de IA se clasifican según varios criterios. Conviene conocerlos para elegir y para entender la documentación técnica.

| Criterio | Tipos | Ejemplos |
|---|---|---|
| **Representación** | **Simbólicos** (conocimiento explícito y legible) frente a **subsimbólicos** (números aprendidos) | Reglas, grafos, lógica frente a redes neuronales |
| **Origen del conocimiento** | Escrito por personas frente a aprendido de datos | Sistema experto frente a clasificador entrenado |
| **Certeza** | Deterministas, difusos (grados de verdad) o probabilísticos | A*, lógica difusa, redes bayesianas |
| **Tarea** | Buscar, planificar, clasificar, predecir, controlar, generar | Ruta, plan de trabajo, tipo de avería, demanda, brazo robótico, texto |
| **Explicabilidad** | De caja blanca (se ve por qué decide) o de caja negra | Reglas frente a red profunda |

Esta unidad trabaja tres familias simbólicas que el currículo llama modelos de **automatización de tareas**, de **razonamiento impreciso** y **sistemas basados en reglas**, además de la búsqueda, que es la base de todos.

{{< practicas "2.2" >}}

## 3. Búsqueda no informada

Los algoritmos de búsqueda exploran el espacio de estados desde el inicial. Guardan una **frontera** con los estados pendientes de explorar y eligen cuál expandir. Los no informados no saben nada del objetivo más allá de reconocerlo.

| Algoritmo | Expande primero | Completo | Óptimo | Memoria |
|---|---|---|---|---|
| **Anchura** | El estado menos profundo (cola) | Sí | Solo si todas las acciones cuestan igual | Mucha |
| **Profundidad** | El más profundo (pila) | No en espacios infinitos | No | Poca |
| **Coste uniforme** (Dijkstra) | El de menor coste acumulado *g* | Sí | Sí | Mucha |

```python
import heapq

def coste_uniforme(grafo, inicio, fin):
    frontera = [(0.0, inicio, [inicio])]           # (coste acumulado, estado, camino)
    visto = {}
    while frontera:
        g, n, camino = heapq.heappop(frontera)     # el más barato hasta ahora
        if n == fin:
            return camino, g
        if n in visto and visto[n] <= g:
            continue
        visto[n] = g
        for v in grafo[n]:
            heapq.heappush(frontera, (g + grafo[n][v]["km"], v, camino + [v]))
```

{{< ilustra id="ud02-anchura-profundidad" alt="El mismo árbol recorrido de dos maneras. En anchura se visitan todos los de un nivel antes de bajar: 1, 2, 3, 4, 5, 6, 7. En profundidad se baja hasta el fondo por una rama antes de pasar a la otra." pie="Los números son el orden en que se visita cada nodo." >}}

{{< practicas "2.3" >}}

## 4. Búsqueda informada: heurísticas y A*

Una **{{< g "heuristica" "heurística" >}}** *h(n)* estima lo que falta desde el estado *n* hasta el objetivo. Para rutas, la distancia en línea recta es una heurística perfecta: se calcula al instante y nunca es mayor que la distancia real por las calles. Una heurística que nunca sobreestima se llama **admisible**.

**{{< g "a_estrella" "A*" >}}** expande primero el estado con menor *f(n) = g(n) + h(n)*: lo que ya ha costado llegar más lo que se estima que falta. Con una heurística admisible, A* es completo y óptimo, y explora muchos menos estados que el coste uniforme.

```python
def a_estrella(grafo, inicio, fin, h):
    frontera = [(h(inicio, fin), 0.0, inicio, [inicio])]   # (f, g, estado, camino)
    visto = {}
    while frontera:
        f, g, n, camino = heapq.heappop(frontera)
        if n == fin:
            return camino, g
        if n in visto and visto[n] <= g:
            continue
        visto[n] = g
        for v in grafo[n]:
            g2 = g + grafo[n][v]["km"]
            heapq.heappush(frontera, (g2 + h(v, fin), g2, v, camino + [v]))
```

En el grafo de las 60 estaciones de BiciTuria (cada estación unida a sus cuatro vecinas más cercanas), ir de la estación 1 a la 40 cuesta 5,43 km con los dos algoritmos, pero A* expande 20 estaciones y el coste uniforme, 40. La biblioteca NetworkX trae `nx.astar_path(G, a, b, heuristic=h, weight="km")`.

{{< animacion titulo="Coste uniforme frente a A*" alto="270" >}}
nodos:
  - {id: s, x: 80, y: 130, t: "Inicio", forma: circulo, r: 30, c: 3}
  - {id: a, x: 220, y: 60, t: "A", forma: circulo, r: 24, c: 3}
  - {id: b, x: 220, y: 200, t: "B", forma: circulo, r: 24, c: 3}
  - {id: c, x: 360, y: 60, t: "C", forma: circulo, r: 24, c: 3}
  - {id: d, x: 360, y: 200, t: "D", forma: circulo, r: 24, c: 3}
  - {id: g, x: 500, y: 130, t: "Fin", forma: circulo, r: 30, c: 2}
  - {id: m, x: 290, y: 255, t: "", forma: texto, w: 520, h: 20}
flechas:
  - {id: f1, de: s, a: a}
  - {id: f2, de: s, a: b}
  - {id: f3, de: a, a: c}
  - {id: f4, de: b, a: d}
  - {id: f5, de: c, a: g}
  - {id: f6, de: d, a: g}
pasos:
  - texto: "Desde el inicio se puede ir a A (hacia el norte, lejos del destino) o a B (hacia el destino). Las dos calles miden lo mismo."
    mostrar: [s, a, b, g, f1, f2, m]
    cambiar: {m: "Dos caminos posibles"}
  - texto: "El **coste uniforme** solo mira lo recorrido (*g*): expande A y B por igual, y luego C y D, en todas direcciones."
    mostrar: [c, d, f3, f4]
    resaltar: [a, b, c, d]
    cambiar: {m: "Coste uniforme: explora en círculos"}
  - texto: "**A*** suma la distancia en línea recta al destino (*h*). B y D están más cerca del final, así que los prefiere y casi no toca A ni C."
    resaltar: [b, d]
    cambiar: {m: "A*: f = g + h, prefiere acercarse"}
  - texto: "Los dos encuentran el mismo camino óptimo, pero A* ha explorado la mitad de estados."
    mostrar: [f6, f5]
    resaltar: [s, b, d, g]
    cambiar: {m: "Mismo resultado, menos trabajo"}
{{< /animacion >}}

> [!TIP]
> **Sigue A\* con lápiz.** Dibuja cinco nodos y apunta g, h y f en cada uno. Tras hacerlo una vez a mano, el código se entiende solo.

{{< practicas "2.4" >}}

## 5. Modelos de automatización de tareas

Automatizar una tarea es que un sistema la haga de principio a fin sin intervención, o con una persona que solo supervisa. Hay varios modelos:

| Modelo | Qué automatiza | Ejemplo |
|---|---|---|
| **Planificación** | Elegir una secuencia de acciones que cumpla un objetivo con restricciones | Plan de reequilibrado: qué bicis llevar de dónde a dónde |
| **Programación de tareas** (*scheduling*) | Asignar tareas a recursos y horas | Turnos del taller, recargas de baterías |
| **Algoritmos voraces y heurísticos** | Construir una solución buena paso a paso, sin garantía de óptima | Atender primero la estación con más déficit |
| **Optimización** | Buscar la mejor solución según una función de coste | Minimizar kilómetros de furgoneta |
| **{{< g "rpa" "RPA" >}}** | Repetir lo que hace una persona en las pantallas | Pasar avisos del correo al sistema de incidencias |
| **Flujos de trabajo con reglas** | Encaminar documentos según condiciones | Las averías de frenos van al taller con prioridad alta |

Un plan voraz de reequilibrado empareja cada vez la estación a la que más bicis le sobran con la que más le faltan, respetando la capacidad de la furgoneta:

```python
objetivo = {e: round(capacidad[e] * 0.5) for e in foto}        # media estación llena
sobran = sorted(((foto[e] - objetivo[e], e) for e in foto if foto[e] > objetivo[e]), reverse=True)
faltan = sorted(((objetivo[e] - foto[e], e) for e in foto if foto[e] < objetivo[e]), reverse=True)
ordenes = []
while sobran and faltan:
    (s, a), (f, b) = sobran[0], faltan[0]
    n = min(s, f, 12)                                           # la furgoneta lleva 12 bicis
    ordenes.append((a, b, n))
    sobran[0], faltan[0] = (s - n, a), (f - n, b)
    sobran = sorted([x for x in sobran if x[0] > 0], reverse=True)
    faltan = sorted([x for x in faltan if x[0] > 0], reverse=True)
```

Automatizar no es solo programar el algoritmo: hay que decidir **cuándo** se ejecuta (cada hora, ante un evento), **quién** revisa el resultado, qué pasa si **falla** y cómo se **registra** lo que hizo.

{{< practicas "2.5" >}}

## 6. Sistemas basados en reglas

Un sistema basado en reglas guarda el conocimiento como **{{< g "regla" "reglas de producción" >}}** («SI condiciones ENTONCES conclusión») y lo aplica sobre una **base de hechos** con un motor de inferencia. Hay dos formas de razonar, el **{{< g "encadenamiento" "encadenamiento" >}}**:

- **Hacia delante.** Parte de los hechos y aplica las reglas que se cumplen hasta que no se deduce nada nuevo. Sirve para vigilar y reaccionar.
- **Hacia atrás.** Parte de una hipótesis («¿hay que enviar la furgoneta?») y busca reglas y hechos que la demuestren. Sirve para diagnosticar y responder preguntas.

```python
REGLAS = [
    ({"bicis_bajas", "hora_punta"}, "riesgo_vaciado"),
    ({"riesgo_vaciado", "furgoneta_libre"}, "enviar_furgoneta"),
    ({"riesgo_vaciado", "sin_furgoneta"}, "avisar_jefe_turno"),
    ({"sensor_sin_datos"}, "revisar_sensor"),
]

def hacia_delante(hechos, reglas):
    hechos, traza = set(hechos), []
    cambio = True
    while cambio:
        cambio = False
        for cond, concl in reglas:
            if cond <= hechos and concl not in hechos:
                hechos.add(concl)
                traza.append(f"{' y '.join(sorted(cond))} → {concl}")   # explica cómo llegó
                cambio = True
    return hechos, traza

def hacia_atras(objetivo, hechos, reglas):
    if objetivo in hechos:
        return True
    return any(concl == objetivo and all(hacia_atras(c, hechos, reglas) for c in cond)
               for cond, concl in reglas)
```

Cuando varias reglas se cumplen a la vez hay un **conflicto**, y el motor debe decidir cuál aplicar: por orden, por prioridad, por la más específica o por la más reciente. Los sistemas basados en reglas son **explicables** (la traza dice por qué), fáciles de auditar y de cambiar una regla, pero con cientos de reglas aparecen contradicciones y se vuelven difíciles de mantener.

{{< ilustra id="ud01-reglas" alt="Un sistema basado en reglas tiene tres piezas: los hechos, lo que se sabe del caso; las reglas, del tipo si pasa esto entonces aquello; y el motor, que aplica las reglas a los hechos y saca conclusiones." pie="El motor junta lo que se sabe con las reglas y saca una conclusión." >}}

{{< practicas "2.6" >}}

## 7. Razonamiento impreciso: lógica difusa

¿Cuándo está una estación «casi vacía»? ¿Con 3 bicis de 20? ¿Con 4? La lógica clásica obliga a poner un límite arbitrario. La **{{< g "difusa" "lógica difusa" >}}** permite que algo sea verdad **en un grado** entre 0 y 1, descrito por una **{{< g "pertenencia" "función de pertenencia" >}}**.

Un sistema difuso tiene cuatro pasos:

1. **Fusificar.** Convertir cada entrada en grados de pertenencia: una ocupación del 20 % es «vacía» en grado 0,5 y «media» en grado 0.
2. **Evaluar las reglas.** «SI ocupación es vacía Y demanda es alta ENTONCES prioridad es alta». El Y toma el mínimo de los grados.
3. **Agregar.** Combinar las salidas de todas las reglas.
4. **Desfusificar.** Convertir el resultado en un número concreto, normalmente con el centro de gravedad.

```python
import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

ocup = ctrl.Antecedent(np.arange(0, 101, 1), "ocupacion")       # % de anclajes con bici
dem = ctrl.Antecedent(np.arange(0, 21, 1), "demanda")           # viajes previstos en la próxima hora
prio = ctrl.Consequent(np.arange(0, 11, 1), "prioridad")
ocup["vacia"] = fuzz.trapmf(ocup.universe, [0, 0, 10, 30])
ocup["media"] = fuzz.trimf(ocup.universe, [20, 50, 80])
ocup["llena"] = fuzz.trapmf(ocup.universe, [70, 90, 100, 100])
dem["baja"] = fuzz.trapmf(dem.universe, [0, 0, 3, 8])
dem["alta"] = fuzz.trapmf(dem.universe, [5, 12, 20, 20])
prio["baja"] = fuzz.trimf(prio.universe, [0, 0, 5])
prio["media"] = fuzz.trimf(prio.universe, [2, 5, 8])
prio["alta"] = fuzz.trimf(prio.universe, [5, 10, 10])
reglas = [ctrl.Rule(ocup["vacia"] & dem["alta"], prio["alta"]),
          ctrl.Rule(ocup["vacia"] & dem["baja"], prio["media"]),
          ctrl.Rule(ocup["media"], prio["baja"]),
          ctrl.Rule(ocup["llena"] & dem["alta"], prio["media"]),
          ctrl.Rule(ocup["llena"] & dem["baja"], prio["baja"])]
sim = ctrl.ControlSystemSimulation(ctrl.ControlSystem(reglas))
sim.input["ocupacion"], sim.input["demanda"] = 5, 15
sim.compute()
sim.output["prioridad"]          # 8,33: casi vacía y mucha demanda → prioridad alta
```

La lógica difusa no trata de la probabilidad de que algo pase: describe **conceptos vagos**. Es muy útil cuando una persona experta sabe explicar con palabras cómo actúa («si está bastante vacía y viene mucha gente, corre») pero no con fórmulas.

{{< ilustra id="ud01-difusa" alt="Tres conjuntos difusos de temperatura: frío, templado y calor, con bordes en pendiente. A 23 grados se es templado en 0,7 y calor en 0,3 a la vez." pie="A 23 grados es bastante templado y un poco caluroso a la vez." >}}

{{< practicas "2.7" >}}

## 8. Razonamiento con incertidumbre: probabilidad y redes bayesianas

Otras veces el problema no es que el concepto sea vago, sino que **no sabemos** qué ha pasado. Una estación da una lectura rara: ¿se ha roto el sensor o simplemente llueve y no la usa nadie? El **teorema de Bayes** actualiza la probabilidad de una causa cuando se observa un efecto:

*P(causa | efecto) = P(efecto | causa) · P(causa) / P(efecto)*

Una **{{< g "red_bayesiana" "red bayesiana" >}}** representa varias variables y sus dependencias como un grafo, cada una con su tabla de probabilidades condicionadas, y calcula cualquier probabilidad a partir de lo observado.

```python
from pgmpy.models import DiscreteBayesianNetwork
from pgmpy.factors.discrete import TabularCPD
from pgmpy.inference import VariableElimination

m = DiscreteBayesianNetwork([("Lluvia", "PocaDemanda"), ("Festivo", "PocaDemanda"),
                             ("SensorRoto", "LecturaRara"), ("PocaDemanda", "LecturaRara")])
m.add_cpds(
    TabularCPD("Lluvia", 2, [[0.85], [0.15]]),
    TabularCPD("Festivo", 2, [[0.9], [0.1]]),
    TabularCPD("SensorRoto", 2, [[0.97], [0.03]]),
    TabularCPD("PocaDemanda", 2, [[0.95, 0.4, 0.5, 0.1], [0.05, 0.6, 0.5, 0.9]],
               evidence=["Lluvia", "Festivo"], evidence_card=[2, 2]),
    TabularCPD("LecturaRara", 2, [[0.98, 0.3, 0.1, 0.05], [0.02, 0.7, 0.9, 0.95]],
               evidence=["SensorRoto", "PocaDemanda"], evidence_card=[2, 2]))
inf = VariableElimination(m)
inf.query(["SensorRoto"], evidence={"LecturaRara": 1})                # P(roto) = 0,17
inf.query(["SensorRoto"], evidence={"LecturaRara": 1, "Lluvia": 1})   # P(roto) = 0,07
```

Al saber que llueve, la probabilidad de que el sensor esté roto baja del 17 % al 7 %: la lluvia **explica** la lectura rara. Las probabilidades de las tablas salen de los datos históricos o de la estimación de personas expertas.

| | Lógica difusa | Probabilidad |
|---|---|---|
| Trata | Conceptos vagos («bastante llena») | Hechos inciertos («¿está roto?») |
| Un valor de 0,7 significa | Pertenece en grado 0,7 | Pasa 7 de cada 10 veces |
| Uso típico | Control y decisión con reglas de experto | Diagnóstico y predicción con evidencias |

{{< ilustra id="ud02-bayesiana" alt="Red bayesiana pequeña. La lluvia y el partido influyen en el atasco, y el atasco influye en que el bus llegue tarde. Cada flecha dice qué influye en qué." pie="Las flechas van de la causa al efecto." >}}

{{< practicas "2.8" >}}

## 9. Elegir el modelo adecuado

| Si el problema… | Usa | Porque |
|---|---|---|
| Se describe con estados y acciones y hay que encontrar un camino | Búsqueda (A* si hay buena heurística) | Garantiza la solución óptima |
| Es repetitivo y tiene pasos claros | Automatización: planificación, voraz, RPA | Ahorra tiempo de personas |
| Tiene reglas claras que conocen expertos | Sistema basado en reglas | Explicable y auditable |
| Usa conceptos vagos con reglas de experto | Lógica difusa | Decide de forma suave, sin umbrales arbitrarios |
| Tiene causas ocultas y evidencias inciertas | Red bayesiana | Calcula probabilidades y explica |
| Tiene muchos datos y reglas imposibles de escribir | Aprendizaje automático (módulo 5072) | Aprende el patrón |

Para valorar la adecuación de un modelo, comprueba que cumple los requisitos del apartado 1 (completo, óptimo si hace falta, tiempo y memoria razonables), que se puede **explicar** a quien lo usa y que se puede **mantener** cuando cambien las condiciones.

{{< practicas "2.9" >}}

## Autoevaluación

{{< quiz >}}
- q: "¿Qué cinco elementos formulan un problema de búsqueda?"
  options: ["Datos, modelo, entrenamiento, test y despliegue", "Estado inicial, acciones, transición, objetivo y coste", "Sensores, actuadores, entorno, rendimiento y reglas", "Entrada, salida, pesos, sesgo y función"]
  answer: 1
  explain: "Con ellos se define el espacio de estados."
- q: "¿Por qué A* explora menos estados que el coste uniforme?"
  options: ["Porque usa más memoria", "Porque suma una heurística que le orienta hacia el objetivo", "Porque no es óptimo", "Porque explora en profundidad"]
  answer: 1
  explain: "f = g + h: prefiere los estados que se acercan al objetivo."
- q: "¿Qué encadenamiento usarías para diagnosticar si hay que enviar la furgoneta?"
  options: ["Hacia delante", "Hacia atrás, partiendo de la hipótesis", "Ninguno", "Aleatorio"]
  answer: 1
  explain: "Hacia atrás busca hechos que demuestren la hipótesis."
- q: "En lógica difusa, que una ocupación del 20 % sea «vacía» en grado 0,5 significa…"
  options: ["Que hay un 50 % de probabilidad de que esté vacía", "Que pertenece a medias al concepto «vacía»", "Que el sensor falla la mitad de las veces", "Nada"]
  answer: 1
  explain: "Es un grado de verdad, no una probabilidad."
- q: "Una lectura rara puede deberse a un sensor roto o a la lluvia. Si sabes que llueve, la probabilidad de sensor roto…"
  options: ["Sube", "Baja, porque la lluvia ya explica la lectura", "No cambia", "Es cero"]
  answer: 1
  explain: "En la red bayesiana del aula pasa del 17 % al 7 %."
- q: "Un proceso tiene reglas claras que conoce una persona experta y debe poder explicarse a una inspección. ¿Qué modelo eliges?"
  options: ["Una red neuronal profunda", "Un sistema basado en reglas", "Búsqueda en profundidad", "Ninguno"]
  answer: 1
  explain: "Es de caja blanca: la traza explica cada decisión."
{{< /quiz >}}

> [!TIP]
> **Ponte a prueba.** ¿Has terminado la unidad? Intenta ganar la medalla en el [juego](/ud02-resolver-problemas/ud02-juego/): quiz, parejas y caza de errores.
