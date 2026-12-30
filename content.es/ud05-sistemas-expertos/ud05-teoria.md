---
title: "UD05 · Teoría"
weight: 1
bookToc: true
---

# UD05 · Sistemas expertos y control inteligente

## Resumen del tema

El taller de BiciTuria tiene una técnica, Marta, que diagnostica en un minuto por qué una bici no carga. Cuando ella no está, el diagnóstico tarda horas. Un **sistema experto** guarda su conocimiento en reglas para que cualquiera pueda usarlo y, además, explica por qué llega a cada conclusión. En la misma estación, el cargador decide cada segundo cuánta corriente meter en la batería sin que se caliente demasiado: es un problema de **control** de un sistema que cambia con el tiempo. En esta unidad construyes un sistema experto de diagnóstico, representas y simulas la carga de una batería, estudias cómo influyen sus características y comparas controladores clásicos con un **controlador difuso**.

{{< ra "RA5:a,b,c,d,e" >}}

> [!TIP]
> **Desde cero.** Piensa en la ducha: abres el grifo, notas el agua fría, giras hacia el caliente, notas que quema, giras un poco hacia el frío… Mides, comparas con lo que quieres y corriges. Eso es un **lazo de control cerrado**. Si giras muy deprisa, te pasas de caliente a frío y vuelta: el sistema oscila. Un buen controlador corrige lo justo, y uno «inteligente» lo hace con reglas como las que usarías tú: «si está tibia y sube rápido, toca poco el grifo».

### Objetivos de aprendizaje

- Describir la dinámica y las estructuras elementales de los sistemas expertos.
- Representar y simular el comportamiento de un sistema dinámico.
- Razonar cómo influyen las características de un sistema en su comportamiento.
- Definir objetivos y especificaciones de control y desarrollar estrategias para cumplirlos.
- Relacionar los controladores inteligentes con el comportamiento del sistema.

---

## 1. Estructura de un sistema experto

Un **{{< g "sistema_experto" "sistema experto" >}}** es un programa que resuelve problemas de un dominio concreto con el conocimiento de personas expertas, y que puede explicar cómo lo ha hecho. Fueron la primera IA con éxito comercial en los años setenta y ochenta (MYCIN para infecciones, DENDRAL para química, XCON para configurar ordenadores), y su idea sigue viva en los motores de reglas de negocio, los asistentes de diagnóstico y los sistemas de recomendación técnica.

Sus partes elementales son:

| Parte | Qué contiene o hace | En el diagnóstico de BiciTuria |
|---|---|---|
| Base de conocimiento | Reglas del dominio, normalmente SI… ENTONCES… | «SI no carga Y la luz del cargador está apagada ENTONCES fallo de alimentación» |
| Base de hechos | Lo que se sabe del caso actual, observado o deducido | «no carga», «luz encendida», «batería caliente» |
| **{{< g "motor_inferencia" "Motor de inferencia" >}}** | Aplica las reglas a los hechos para deducir otros nuevos | Encadenamiento hacia delante o hacia atrás |
| Módulo de explicación | Responde «¿cómo has llegado a esto?» y «¿por qué me preguntas eso?» | Muestra las reglas usadas |
| Interfaz | Pregunta a la persona usuaria y muestra el resultado | Formulario del taller |
| Módulo de adquisición | Permite añadir y corregir reglas | Editor para Marta |

La **dinámica** de un sistema experto es el ciclo **reconocer y actuar**: el motor busca las reglas cuyas condiciones se cumplen, elige una si hay varias (resolución de conflictos), la dispara, añade su conclusión a la base de hechos y vuelve a empezar, hasta que no hay reglas nuevas que disparar o se alcanza un objetivo.

{{< ilustra id="ud05-experto" alt="Estructura de un sistema experto: la persona usa la interfaz, el motor de inferencia combina la base de hechos con la base de conocimiento, y el módulo de explicación dice por qué." pie="El conocimiento está separado del motor que lo usa." >}}

{{< practicas "5.1" >}}

## 2. Construir y explicar un sistema experto

Este sistema experto de diagnóstico separa el **conocimiento** (la lista de reglas) del **motor** (la función que las aplica). Así Marta puede añadir reglas sin tocar el código:

```python
REGLAS = [
    ("R1", {"no_carga", "luz_cargador_apagada"}, "fallo_alimentacion"),
    ("R2", {"no_carga", "luz_cargador_encendida", "bateria_caliente"}, "proteccion_termica"),
    ("R3", {"no_carga", "luz_cargador_encendida", "conector_sucio"}, "mal_contacto"),
    ("R4", {"autonomia_baja", "bateria_antigua"}, "bateria_degradada"),
    ("R5", {"fallo_alimentacion"}, "avisar_electricista"),
    ("R6", {"proteccion_termica"}, "esperar_y_reintentar"),
    ("R7", {"mal_contacto"}, "limpiar_conector"),
    ("R8", {"bateria_degradada"}, "sustituir_bateria"),
]
def inferir(hechos):
    hechos, traza = set(hechos), []
    cambio = True
    while cambio:                                  # ciclo reconocer y actuar
        cambio = False
        for nombre, si, entonces in REGLAS:
            if si <= hechos and entonces not in hechos:
                hechos.add(entonces)
                traza.append((nombre, si, entonces))
                cambio = True
    return hechos, traza
def como(conclusion, traza, nivel=0):            # módulo de explicación
    for nombre, si, entonces in traza:
        if entonces == conclusion:
            print("  " * nivel + f"{conclusion} porque {nombre}: {' y '.join(sorted(si))}")
            for h in si:
                como(h, traza, nivel + 1)
hechos, traza = inferir({"no_carga", "luz_cargador_encendida", "bateria_caliente"})
como("esperar_y_reintentar", traza)
# esperar_y_reintentar porque R6: proteccion_termica
#   proteccion_termica porque R2: bateria_caliente y luz_cargador_encendida y no_carga
```

La explicación es la gran ventaja frente a un modelo de aprendizaje automático: el técnico puede comprobar el razonamiento y detectar una regla equivocada.

### Ingeniería del conocimiento

La **{{< g "ingenieria_conocimiento" "ingeniería del conocimiento" >}}** es el trabajo de sacar el conocimiento de la cabeza de la persona experta y escribirlo como reglas. Se hace con entrevistas, observando cómo trabaja, analizando casos resueltos (como las incidencias de BiciTuria) y validando las reglas con casos nuevos. Es la parte más lenta: las personas expertas suelen saber **hacer** mejor que **explicar**.

Los sistemas expertos tienen límites claros: solo saben lo que se les ha escrito, fallan ante casos no previstos sin avisar, y con cientos de reglas se vuelven difíciles de mantener porque unas interfieren con otras.

{{< practicas "5.2" >}}

## 3. Representar y simular un sistema dinámico

Un **{{< g "sistema_dinamico" "sistema dinámico" >}}** es el que cambia con el tiempo según su estado actual y lo que le entra. Para representarlo hace falta:

- **Variables de estado**: lo que hay que conocer para saber cómo seguirá. En una batería que carga, el **estado de carga** (SOC, de 0 a 1) y la **temperatura**.
- **Entradas**: lo que podemos manipular (la corriente de carga) y lo que no (la temperatura ambiente, que actúa como **perturbación**).
- **Ecuaciones** que dicen cómo cambia cada variable de estado:
  - la carga sube con la corriente: ΔSOC = I · Δt / capacidad;
  - la batería se calienta por efecto Joule (R · I²) y se enfría hacia el ambiente en proporción a la diferencia de temperatura.

Para **simular** se avanza el tiempo en pasos pequeños y se aplican las ecuaciones en cada paso (método de Euler). Las mismas destrezas sirven para sistemas de ámbitos muy distintos: un depósito que se llena, la población de una ciudad, la temperatura de una casa o el número de bicis de una estación.

```python
CAP, R, CT, H = 10.0, 0.05, 400.0, 2.0   # capacidad (Ah), resistencia (Ω), capacidad térmica (J/°C), disipación (W/°C)
DT = 1.0                                  # paso de simulación (s)
def simular(control, tamb=25.0, objetivo=0.8, horas=3):
    soc, T, hist = 0.2, tamb, []
    for k in range(int(horas * 3600 / DT)):
        I = float(np.clip(control(T, soc), 0, 20))           # el cargador da como mucho 20 A
        soc = min(1.0, soc + I * DT / 3600 / CAP)
        T += (R * I * I - H * (T - tamb)) / CT * DT
        hist.append((k * DT, soc, T, I))
        if soc >= objetivo:
            break
    ...
```

El simulador completo, con todos los controladores de esta unidad, está en {{< descarga "recursos/carga.py" >}}. Se ejecuta con `python3 carga.py 38` para simular un día a 38 °C.

{{< practicas "5.3" >}}

## 4. Cómo influyen las características del sistema

El comportamiento de un sistema depende de sus parámetros. En el modelo de la batería:

- La **constante de tiempo térmica** CT / H = 400 / 2 = 200 s dice lo rápido que reacciona la temperatura: en unos 200 s recorre el 63 % del camino hasta su valor final. Una batería más grande (CT mayor) se calienta más despacio.
- La **subida final de temperatura** con corriente fija es R · I² / H. Con 20 A: 0,05 · 400 / 2 = 10 °C por encima del ambiente. Con 10 A, solo 2,5 °C: el calor crece con el **cuadrado** de la corriente.
- La **temperatura ambiente** es una perturbación: la misma estrategia que funciona en invierno puede fallar en verano.

Con corriente fija, del 20 % al 80 % de carga:

| Estrategia | 25 °C: tiempo | 25 °C: máx. | 38 °C: tiempo | 38 °C: máx. |
|---|---|---|---|---|
| 10 A fijos | 36,0 min | 27,5 °C | 36,0 min | 40,5 °C |
| 20 A fijos | 18,0 min | 35,0 °C | 18,0 min | **48,0 °C** |

Si el fabricante de la batería pide no pasar de 42 °C, cargar a 20 A es seguro en invierno y peligroso en verano. Cargar a 10 A siempre es seguro pero desperdicia la mitad de la capacidad del cargador. La corriente fija es un **control en lazo abierto**: no mira cómo está la batería.

{{< practicas "5.4" >}}

## 5. Estrategias de control

Antes de elegir un controlador hay que fijar el **objetivo** y las **especificaciones** de la respuesta:

1. **Objetivo**: cargar la batería del 20 % al 80 % lo antes posible.
2. **Especificaciones**: la temperatura no debe superar los 42 °C; la corriente no debe cambiar a saltos bruscos; debe funcionar entre 0 °C y 40 °C de ambiente.

{{< ilustra id="ud05-lazo" alt="Lazo cerrado de un termostato. Se compara la temperatura pedida con la medida, el controlador decide, la caldera calienta la habitación y el sensor mide y devuelve el dato al principio." pie="La medida vuelve al principio: por eso el sistema se corrige solo." >}}

En **{{< g "lazo_cerrado" "lazo cerrado" >}}** el controlador mide la temperatura, la compara con lo que se quiere y corrige la corriente.

{{< animacion titulo="El lazo cerrado del cargador" alto="250" >}}
nodos:
  - {id: r, x: 70, y: 70, t: "Referencia 42 °C", forma: caja, w: 120, h: 44, c: 3}
  - {id: s, x: 200, y: 70, t: "Comparar", forma: circulo, r: 40, c: 3}
  - {id: c, x: 330, y: 70, t: "Controlador", forma: caja, w: 110, h: 44, c: 1}
  - {id: b, x: 480, y: 70, t: "Batería", forma: caja, w: 100, h: 44, c: 1}
  - {id: m, x: 330, y: 180, t: "Sensor de temperatura", forma: caja, w: 160, h: 44, c: 2}
  - {id: p, x: 480, y: 180, t: "Ambiente 38 °C", forma: etiqueta, w: 110, c: 3}
  - {id: x, x: 290, y: 232, t: "", forma: texto, w: 540, h: 20}
flechas:
  - {id: f1, de: r, a: s}
  - {id: f2, de: s, a: c}
  - {id: f3, de: c, a: b}
  - {id: f4, de: b, a: m}
  - {id: f5, de: m, a: s}
  - {id: f6, de: p, a: b}
pasos:
  - texto: "Queremos que la batería no pase de **42 °C** mientras carga lo más rápido posible."
    mostrar: [r, s, x, f1]
    cambiar: {x: "Objetivo y especificación"}
  - texto: "El controlador decide la corriente y la batería se carga y se calienta."
    mostrar: [c, b, f2, f3]
    viaje: [{de: c, a: b, t: "20 A", c: 1}]
    cambiar: {x: "Actuar"}
  - texto: "El sensor mide la temperatura y la devuelve al comparador: el **error** es la diferencia con los 42 °C."
    mostrar: [m, f4, f5]
    viaje: [{de: m, a: s, t: "41 °C", c: 2}]
    cambiar: {x: "Medir y comparar: error = 1 °C"}
  - texto: "Hace calor: la perturbación calienta más la batería. El controlador **reduce la corriente** sin que nadie se lo diga."
    mostrar: [p, f6]
    viaje: [{de: c, a: b, t: "11 A", c: 1}]
    resaltar: [c]
    cambiar: {x: "Corregir ante la perturbación"}
{{< /animacion >}}

Hay tres estrategias clásicas de lazo cerrado:

- **Todo o nada** (con histéresis): carga a 20 A hasta que la batería llega a 44 °C, para hasta que baja a 40 °C y vuelve a empezar. Es lo que hace un termostato. Sencillo, pero oscila entre los dos límites.
- **PID** sobre la temperatura: calcula la corriente a partir del error respecto a 42 °C, como en el control del brazo de la unidad 4. Hay que limitar la integral para que no crezca sin control mientras la corriente está al máximo (efecto *windup*).
- **Controlador difuso**: decide con reglas lingüísticas (apartado 6).

{{< practicas "5.5" >}}

## 6. Controladores inteligentes

Un **{{< g "controlador_difuso" "controlador difuso" >}}** usa la lógica difusa de la unidad 2 para decidir la acción. No necesita una ecuación del sistema: se escribe con reglas como las explicaría una técnica, y puede usar varias entradas a la vez. Este tiene en cuenta la temperatura y también la carga, porque las baterías de litio sufren si se cargan a tope cuando están casi llenas:

```python
reglas = [ctrl.Rule(temp["fria"] & socv["baja"], corr["mucha"]),
          ctrl.Rule(temp["fria"] & socv["alta"], corr["media"]),
          ctrl.Rule(temp["tibia"], corr["media"]),
          ctrl.Rule(temp["caliente"], corr["poca"])]
```

Resultados de la simulación, del 20 % al 80 % de carga:

| Controlador | 25 °C: tiempo | 25 °C: máx. | 38 °C: tiempo | 38 °C: máx. |
|---|---|---|---|---|
| Todo o nada (40-44 °C) | 18,0 min | 35,0 °C | 43,7 min | 44,0 °C |
| PID (referencia 42 °C) | 18,0 min | 35,0 °C | 29,4 min | 42,0 °C |
| Difuso | 22,8 min | 32,9 °C | 28,7 min | 41,8 °C |

- El **todo o nada** se pasa del límite de 42 °C y, en verano, tarda más que cargar a 10 A fijos: pasa mucho tiempo apagado esperando a enfriarse.
- El **PID** cumple la especificación justo en el límite y es rápido.
- El **difuso** nunca llega a 42 °C, es el más rápido en verano y en invierno carga algo más despacio porque baja la corriente al final para cuidar la batería: es una decisión de diseño que está escrita en sus reglas.

El comportamiento del sistema depende de **cómo** se ha escrito el controlador: cambiar un conjunto difuso o una ganancia del PID cambia los resultados. Por eso se comparan siempre con las mismas especificaciones y en varias condiciones.

### Tendencias

- **Control predictivo** (MPC): usa un modelo del sistema para prever los próximos minutos y elegir la mejor secuencia de acciones.
- **Aprendizaje por refuerzo**: el controlador aprende probando, con recompensas, normalmente primero en simulación.
- **Gemelos digitales**: una simulación que se actualiza con los datos reales del sistema y permite probar estrategias sin riesgo.
- **Sistemas híbridos**: reglas expertas que vigilan a un modelo aprendido y lo frenan si propone algo peligroso.

{{< practicas "5.6" >}}

## Autoevaluación

{{< quiz >}}
- q: "¿Qué parte de un sistema experto aplica las reglas a los hechos?"
  options: ["La base de conocimiento", "El motor de inferencia", "La interfaz", "La base de hechos"]
  answer: 1
  explain: "El motor dispara las reglas cuyas condiciones se cumplen."
- q: "¿Qué ventaja tiene un sistema experto frente a un modelo de aprendizaje automático?"
  options: ["Aprende solo", "Puede explicar las reglas que ha usado", "No necesita personas expertas", "Funciona con cualquier caso"]
  answer: 1
  explain: "El módulo de explicación muestra el razonamiento."
- q: "¿Cuáles son las variables de estado de la batería que carga?"
  options: ["La corriente y el voltaje", "El estado de carga y la temperatura", "La temperatura ambiente", "El tiempo"]
  answer: 1
  explain: "La corriente es la entrada y el ambiente, una perturbación."
- q: "Si duplicas la corriente fija, la subida de temperatura final…"
  options: ["Se duplica", "Se multiplica por cuatro", "No cambia", "Se reduce a la mitad"]
  answer: 1
  explain: "El calor por efecto Joule es R · I²."
- q: "¿Por qué el control todo o nada tarda tanto en verano?"
  options: ["Porque carga a poca corriente", "Porque pasa mucho tiempo apagado esperando a que se enfríe", "Porque no mide la temperatura", "Porque usa lógica difusa"]
  answer: 1
  explain: "Oscila entre encendido a tope y apagado."
- q: "¿Qué permite un controlador difuso que no permite un PID sencillo?"
  options: ["No necesita sensores", "Decidir con reglas lingüísticas y varias entradas sin una ecuación del sistema", "Garantiza el óptimo", "No hay que ajustarlo"]
  answer: 1
  explain: "Las reglas se escriben como las explicaría una persona experta."
{{< /quiz >}}

> [!TIP]
> **Ponte a prueba.** ¿Has terminado la unidad? Intenta ganar la medalla en el [juego](/ud05-sistemas-expertos/ud05-juego/): quiz, parejas y caza de errores.
