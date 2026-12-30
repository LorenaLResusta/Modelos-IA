---
title: "UD01 · Teoría"
weight: 1
bookToc: true
---

# UD01 · Sistemas inteligentes en la empresa

## Resumen del tema

Se llama «inteligencia artificial» a cosas muy distintas: un navegador que calcula rutas, un filtro de correo basura, un brazo robótico o un asistente que conversa. En esta unidad pones orden. Caracterizas los sistemas inteligentes como **agentes** que perciben y actúan, recorres sus campos de aplicación, identificas las técnicas básicas de la IA y analizas cómo cambian la forma de trabajar de una empresa para hacerla más eficiente.

{{< ra "RA1:a,b,c,d" >}}

> [!TIP]
> **Desde cero.** Un sistema es inteligente, en el sentido de la IA, cuando **elige qué hacer** según lo que percibe para conseguir un objetivo, en lugar de repetir siempre lo mismo. Un semáforo con temporizador fijo no es inteligente; uno que alarga el verde cuando detecta una cola de coches empieza a serlo. La pregunta útil no es «¿piensa?», sino «¿qué percibe, qué decide y qué consigue?».

### Objetivos de aprendizaje

- Identificar los principios fundamentales de los sistemas inteligentes.
- Recopilar información sobre los campos donde se aplica la inteligencia artificial.
- Identificar las técnicas básicas de la IA y cuándo usar cada una.
- Identificar nuevas formas de interacción en los negocios que mejoran la eficiencia operativa.

---

## 1. ¿Qué es la inteligencia artificial?

No hay una definición única. Russell y Norvig, autores del manual de referencia, ordenan las definiciones en dos preguntas: ¿se busca **pensar** o **actuar**?, ¿se compara con **las personas** o con un ideal de **racionalidad**?

| | Como las personas | Racionalmente |
|---|---|---|
| **Pensar** | Modelar cómo pensamos (ciencia cognitiva) | Razonar con lógica correcta |
| **Actuar** | Comportarse como una persona (test de Turing) | Hacer lo que mejor consigue el objetivo |

La IA que se construye en las empresas sigue casi siempre el enfoque de **actuar racionalmente**: no importa si el sistema «piensa» como nosotros, sino si toma buenas decisiones con la información que tiene. Ese es el enfoque de este módulo.

Los **principios fundamentales** de un sistema inteligente son cuatro:

1. **Percepción.** Recibe información del entorno: sensores, datos, textos, imágenes.
2. **Representación del conocimiento.** Guarda lo que sabe de una forma que pueda usar: reglas, grafos, probabilidades, pesos de una red.
3. **Razonamiento o aprendizaje.** Saca conclusiones de lo que sabe, o mejora con la experiencia.
4. **Acción.** Hace algo en el entorno: responde, mueve un motor, envía un aviso.

{{< practicas "1.1" >}}

## 2. Agentes y entornos

Un **{{< g "agente" "agente inteligente" >}}** es cualquier sistema que percibe su entorno mediante sensores y actúa sobre él mediante actuadores. Para describir un agente se usa la ficha **REAS** (en inglés, PEAS):

| | Qué es | Agente que reequilibra las estaciones de BiciTuria |
|---|---|---|
| **R**endimiento | Cómo se mide si lo hace bien | Minutos con estaciones vacías o llenas, kilómetros de furgoneta |
| **E**ntorno | Dónde actúa | Las 60 estaciones, el tráfico, el tiempo |
| **A**ctuadores | Con qué actúa | Órdenes a la furgoneta: recoger o dejar bicis |
| **S**ensores | Con qué percibe | Ocupación de cada anclaje, previsión de demanda |

Los agentes se clasifican por cómo deciden, de más simple a más complejo:

| Tipo | Cómo decide | Ejemplo |
|---|---|---|
| **Reactivo simple** | Regla condición → acción con lo que percibe ahora | «Si quedan menos de 2 bicis, avisa» |
| **Con modelo** | Recuerda el estado del mundo que no ve | Sabe que la furgoneta ya va hacia esa estación |
| **Basado en objetivos** | Busca acciones que lleven al objetivo | Planifica la ruta de la furgoneta |
| **Basado en utilidad** | Compara cuánto vale cada resultado | Elige entre llenar una estación céntrica o una periférica |
| **Que aprende** | Mejora sus decisiones con la experiencia | Ajusta las previsiones con los datos de cada día |

El **{{< g "entorno" "entorno" >}}** condiciona qué tipo de agente hace falta. Un entorno puede ser observable del todo o en parte, determinista o con azar, estático o cambiante, discreto o continuo, y con un solo agente o con varios. El ajedrez es observable, determinista y discreto; el tráfico de una ciudad no es nada de eso.

{{< animacion titulo="El ciclo de un agente" alto="260" >}}
nodos:
  - {id: e, x: 90, y: 120, t: "Entorno", sub: "estaciones", forma: cilindro, w: 120, h: 70, c: 3}
  - {id: s, x: 290, y: 50, t: "Sensores", sub: "ocupación", forma: caja, w: 130, h: 50, c: 1}
  - {id: d, x: 470, y: 120, t: "Decisión", sub: "reglas, búsqueda, modelo", forma: caja, w: 180, h: 54, c: 1}
  - {id: a, x: 290, y: 190, t: "Actuadores", sub: "orden a la furgoneta", forma: caja, w: 170, h: 50, c: 2}
  - {id: m, x: 290, y: 245, t: "", forma: texto, w: 480, h: 20}
flechas:
  - {id: f1, de: e, a: s}
  - {id: f2, de: s, a: d}
  - {id: f3, de: d, a: a}
  - {id: f4, de: a, a: e}
pasos:
  - texto: "El **entorno** cambia solo: la gente coge y deja bicis todo el día."
    mostrar: [e, m]
    cambiar: {m: "El mundo en el que actúa el agente"}
  - texto: "Los **sensores** perciben una parte: cuántas bicis y anclajes libres hay en cada estación."
    mostrar: [s, f1]
    resaltar: [s]
    cambiar: {m: "Percepción"}
  - texto: "El agente **decide** con lo que sabe: una regla, una búsqueda de la mejor ruta o un modelo aprendido."
    mostrar: [d, f2]
    resaltar: [d]
    cambiar: {m: "Razonamiento"}
  - texto: "Los **actuadores** cambian el entorno: la furgoneta lleva bicis de una estación llena a una vacía."
    mostrar: [a, f3, f4]
    resaltar: [a]
    cambiar: {m: "Acción, y vuelta a empezar"}
{{< /animacion >}}

{{< practicas "1.2" >}}

## 3. Una historia en cinco etapas

| Etapa | Años | Qué pasó |
|---|---|---|
| **Nacimiento** | 1950-1970 | Turing propone su prueba (1950). En el taller de Dartmouth (1956) se acuña el término. Primeros programas que juegan, demuestran teoremas y conversan. |
| **Primer invierno** | 1974-1980 | Las promesas no se cumplen y se recorta la financiación: los problemas reales eran mucho más grandes que los de juguete. |
| **Sistemas expertos** | 1980-1990 | Las empresas usan reglas escritas por especialistas para diagnosticar y configurar. Su mantenimiento se vuelve imposible: segundo invierno. |
| **Aprendizaje automático** | 1990-2010 | Más datos y más cálculo: los sistemas aprenden de ejemplos. Deep Blue gana a Kaspárov (1997). |
| **Aprendizaje profundo e IA generativa** | 2012-hoy | Las redes neuronales profundas reconocen imágenes y voz, traducen y, desde 2022, conversan y generan textos e imágenes. |

La lección para una empresa: la IA avanza a saltos y cada ola viene con **promesas exageradas**. Hay que distinguir lo que funciona hoy de lo que se anuncia.

{{< practicas "1.3" >}}

## 4. Campos de aplicación

La IA ya está en casi todos los sectores. Para cada uno conviene saber qué problema resuelve, con qué técnica y qué riesgos tiene.

| Sector | Aplicaciones típicas | Técnica principal |
|---|---|---|
| **Movilidad y logística** | Rutas, previsión de demanda, conducción asistida | Búsqueda, aprendizaje automático, visión |
| **Industria** | Robots, mantenimiento predictivo, control de calidad | Control, visión, sistemas expertos |
| **Salud** | Apoyo al diagnóstico por imagen, triaje, descubrimiento de fármacos | Aprendizaje profundo, sistemas expertos |
| **Finanzas** | Detección de fraude, riesgo de crédito, atención al cliente | Aprendizaje automático, PLN |
| **Comercio** | Recomendaciones, precios dinámicos, chatbots | Aprendizaje automático, PLN |
| **Administración** | Clasificar expedientes, asistentes de trámites, detección de errores | PLN, reglas |
| **Energía** | Previsión de consumo, gestión de redes y baterías | Series temporales, control |
| **Agricultura** | Riego inteligente, detección de plagas con drones | Visión, control difuso |

Para recopilar información fiable sobre un campo de aplicación, busca **casos documentados** (artículos técnicos, informes de organismos públicos, noticias contrastadas) en lugar de folletos comerciales, y anota siempre la fuente.

{{< practicas "1.4" >}}

## 5. Las técnicas básicas de la IA

Las técnicas de la IA se agrupan en familias. Este curso las recorre todas: este módulo las que **no aprenden de datos** y el de Sistemas de aprendizaje automático las que sí.

{{< ilustra id="ud01-familias" alt="Dos maneras de conseguir el mismo resultado. En la IA simbólica una persona escribe las reglas. En el aprendizaje automático se dan ejemplos y la máquina saca las reglas." pie="Escribir las reglas o sacarlas de los ejemplos." >}}

| Familia | Idea | Cuándo usarla | Unidad |
|---|---|---|---|
| **Búsqueda** | Explorar las secuencias de acciones posibles hasta llegar al objetivo | El problema se puede describir con estados y acciones | UD02 |
| **Reglas y sistemas expertos** | Escribir el conocimiento como «si… entonces…» | Hay personas expertas y el conocimiento es estable | UD02, UD05 |
| **Razonamiento impreciso** | Lógica difusa y probabilidad | Los conceptos son vagos o hay incertidumbre | UD02, UD05 |
| **Lenguaje natural** | Analizar y generar texto | La entrada o la salida son palabras | UD03 |
| **Control y robótica** | Actuar sobre sistemas físicos que cambian | Hay motores, temperaturas, movimientos | UD04, UD05 |
| **Aprendizaje automático** | Aprender patrones de ejemplos | Hay datos de sobra y las reglas son difíciles de escribir | módulo 5072 |

Una regla práctica: **si una persona puede escribir las reglas y no cambian a menudo, empieza por las reglas**. Son baratas, explicables y fáciles de auditar. Si las reglas son demasiadas, cambian cada mes o nadie sabe escribirlas, toca aprender de datos.

{{< practicas "1.5" >}}

## 6. Nuevas formas de interacción y eficiencia operativa

La **{{< g "eficiencia_operativa" "eficiencia operativa" >}}** es dar el mismo servicio, o uno mejor, con menos recursos. La IA la mejora sobre todo cambiando **cómo interactúan** la empresa, su personal y su clientela:

| Forma de interacción | Qué cambia | Ejemplo en BiciTuria |
|---|---|---|
| **Conversacional** | El cliente pregunta en lenguaje natural, a cualquier hora | Asistente que dice cuántas bicis hay en una estación |
| **Automatización de procesos ({{< g "rpa" "RPA" >}})** | Un programa repite las tareas de pantalla | Pasar los avisos del correo al sistema de incidencias |
| **Decisión asistida** | El sistema propone y la persona decide | Plan de reequilibrado que el jefe de turno aprueba |
| **Visual** | Cámaras que reconocen situaciones | Detectar bicis mal ancladas |
| **Proactiva** | El sistema avisa antes de que pase | Aviso de que una estación se va a vaciar en una hora |
| **Máquina a máquina** | Los equipos se coordinan sin intervención | La estación pide recarga de baterías al almacén |

Para cada propuesta hay que medir el beneficio con un **indicador** antes y después (tiempo medio de respuesta, minutos sin bicis, coste por viaje) y contar también los costes: datos, desarrollo, mantenimiento, formación y riesgos.

{{< practicas "1.6" >}}

## 7. Analizar una oportunidad de IA

Antes de proponer IA para un proceso, responde por escrito a estas preguntas:

1. **Problema.** ¿Qué decisión o tarea se quiere mejorar y cuánto cuesta hoy?
2. **Indicador.** ¿Cómo se medirá la mejora?
3. **Agente.** Ficha REAS: qué percibe, qué hace, cómo se mide.
4. **Técnica.** ¿Bastan reglas o búsqueda, o hace falta aprender de datos?
5. **Datos y conocimiento.** ¿Existen? ¿Quién los tiene? ¿Son personales?
6. **Interacción.** ¿Quién usa el sistema y cómo cambia su trabajo?
7. **Riesgos.** ¿Qué pasa si se equivoca? ¿Afecta a derechos de las personas?

Si la respuesta a la pregunta 4 es «una regla de tres líneas», no hace falta IA: basta con programar bien.

> [!TIP]
> **Prueba la opción aburrida.** Antes de proponer IA, pregunta si se arregla con un formulario mejor o con una hoja de cálculo. Muchas veces, sí.

{{< practicas "1.7" >}}

## Autoevaluación

{{< quiz >}}
- q: "¿Qué enfoque de la IA siguen casi todos los sistemas que se construyen en las empresas?"
  options: ["Pensar como las personas", "Actuar racionalmente: tomar la mejor decisión para el objetivo", "Pasar el test de Turing", "Imitar el cerebro"]
  answer: 1
  explain: "Importa que decida bien, no que piense como nosotros."
- q: "En la ficha REAS de un agente, ¿qué son los actuadores?"
  options: ["Los datos de entrada", "Los medios con los que actúa sobre el entorno", "La medida de rendimiento", "Las reglas"]
  answer: 1
  explain: "Los sensores perciben; los actuadores actúan."
- q: "Un agente que recuerda que la furgoneta ya va de camino a una estación, aunque no la ve, es…"
  options: ["Reactivo simple", "Con modelo del mundo", "Que aprende", "No es un agente"]
  answer: 1
  explain: "Mantiene un estado interno de lo que no percibe."
- q: "Las reglas de un proceso son pocas, estables y una persona experta sabe escribirlas. ¿Por dónde empiezas?"
  options: ["Por una red neuronal", "Por un sistema basado en reglas", "Por un modelo de lenguaje", "Por recoger datos durante un año"]
  answer: 1
  explain: "Las reglas son baratas, explicables y fáciles de auditar."
- q: "¿Qué es la eficiencia operativa?"
  options: ["Usar más IA", "Dar el mismo servicio, o mejor, con menos recursos", "Despedir personal", "Tener más datos"]
  answer: 1
  explain: "Se mide con indicadores antes y después."
- q: "¿Qué hay que hacer antes de proponer IA para un proceso?"
  options: ["Elegir el modelo más moderno", "Definir el problema, el indicador, los datos y los riesgos", "Comprar una plataforma", "Nada, se prueba y se ve"]
  answer: 1
  explain: "Sin problema e indicador no se puede saber si la IA mejora algo."
{{< /quiz >}}

> [!TIP]
> **Ponte a prueba.** ¿Has terminado la unidad? Intenta ganar la medalla en el [juego](/ud01-sistemas-inteligentes/ud01-juego/): quiz, parejas y caza de errores.
