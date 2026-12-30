---
title: "UD03 · Teoría"
weight: 1
bookToc: true
---

# UD03 · Procesamiento del lenguaje natural

## Resumen del tema

Cada día llegan a BiciTuria centenares de quejas escritas por la app, la web, el teléfono y las redes. Leerlas una a una no escala, pero entenderlas es difícil para una máquina: la gente escribe con faltas, ironía, emojis y frases a medias. En esta unidad caracterizas el **procesamiento del lenguaje natural**, ves por qué un proyecto de PLN necesita **lingüistas** además de informáticos, comparas las técnicas de **reglas**, **estadísticas** y **neuronales**, mides su potencial y sus límites, decides cuándo merece la pena usarlas y construyes un analizador de quejas.

{{< ra "RA3:a,b,c,d,e,f,g" >}}

> [!TIP]
> **Desde cero.** «He dejado la bici y no la coge» y «el anclaje no reconoce la bici» dicen lo mismo con palabras distintas. «Genial, otra vez sin frenos» parece positivo y es una queja. Una persona lo entiende sin esfuerzo porque conoce la lengua y el contexto. Para que un programa lo haga hay que descomponer el lenguaje en niveles (palabras, frases, significado, intención) y decidir en cada uno si se usan reglas escritas a mano o modelos aprendidos de ejemplos.

### Objetivos de aprendizaje

- Caracterizar el procesamiento del lenguaje natural y sus niveles de análisis.
- Justificar el papel del lingüista y la formación que necesita quien investiga en PLN.
- Evaluar cómo cooperan lingüistas e informáticos en un proyecto.
- Determinar el potencial y las limitaciones de las técnicas actuales, y cuándo es factible aplicarlas.
- Elaborar un sistema de PLN orientado a una tarea concreta.

---

## 1. Qué es el procesamiento del lenguaje natural

El **{{< g "pln" "procesamiento del lenguaje natural" >}}** (PLN) es la parte de la IA que permite a las máquinas analizar, entender y generar lenguaje humano, escrito o hablado. Sus aplicaciones están por todas partes: buscadores, correctores, traductores, asistentes de voz, clasificadores de correo, resúmenes automáticos y chatbots.

El lenguaje se analiza en **niveles**, cada uno sobre el anterior:

| Nivel | Pregunta | Ejemplo con «Las luces no se encienden» |
|---|---|---|
| Morfológico | ¿Qué forma tiene cada palabra? | «luces» es el plural de «luz»; «encienden» es una forma de «encender» |
| Sintáctico | ¿Cómo se relacionan las palabras? | «luces» es el sujeto de «encienden»; «no» niega el verbo |
| Semántico | ¿Qué significa? | Un componente (las luces) no cumple su función |
| Pragmático | ¿Qué quiere quien lo dice? | Pide que reparen la bici: es una queja de la categoría *luces* |

En cada nivel aparece la **ambigüedad**. «Bajo» puede ser un adjetivo, una preposición o un verbo; en «vi a la chica con la bici» no sabemos quién lleva la bici; «qué bien, otra vez rota» dice lo contrario de lo que significa. Resolver estas ambigüedades es el problema central del PLN.

La librería **spaCy** hace el análisis morfológico y sintáctico de una frase en una línea. La forma base de cada palabra se llama **{{< g "lema" "lema" >}}**:

```python
import spacy
nlp = spacy.load("es_core_news_sm")       # modelo pequeño para español
doc = nlp("El freno trasero no frena y la rueda delantera está deshinchada.")
for t in doc:
    print(t.text, t.lemma_, t.pos_, t.dep_, t.head.text)
# freno    freno    NOUN  nsubj  frena    ← sujeto del verbo «frena»
# trasero  trasero  ADJ   amod   freno    ← adjetivo que modifica a «freno»
# no       no       ADV   advmod frena    ← negación
# frena    frenar   VERB  ROOT   frena    ← verbo principal
```

El análisis devuelve la categoría gramatical (`pos_`), la función sintáctica (`dep_`) y de qué palabra depende cada una (`head`). Con esto ya se puede saber qué pieza falla y si la frase es negativa.

{{< practicas "3.1" >}}

## 2. Lingüística computacional: el papel del lingüista

La **{{< g "linguistica_computacional" "lingüística computacional" >}}** estudia el lenguaje con métodos computacionales. El PLN es su cara aplicada: la lingüística aporta la descripción de la lengua, y la informática, los algoritmos.

Aunque hoy muchos modelos aprenden solos de grandes cantidades de texto, el lingüista sigue siendo necesario en un proyecto de IA:

- **Define las categorías.** ¿«La app no me deja desbloquear» es un problema de anclaje o de la app? Decidir y documentar los criterios es trabajo lingüístico.
- **Diseña y anota el {{< g "corpus" "corpus" >}}.** Elige textos representativos (canales, registros, variedades del español, también valenciano) y escribe la guía de anotación.
- **Analiza los errores.** Explica por qué el modelo falla con la ironía, las negaciones dobles o las frases sin verbo, y propone soluciones.
- **Escribe reglas y gramáticas** cuando hay pocos datos o se necesita precisión total, como al extraer matrículas, fechas o direcciones.
- **Evalúa la calidad** de lo que genera un modelo: corrección, registro, sesgos en el lenguaje.

### La formación del investigador en PLN

Quien investiga en PLN combina tres formaciones:

| Área | Contenidos |
|---|---|
| Lingüística | Fonética, morfología, sintaxis, semántica, pragmática, lingüística de corpus, sociolingüística |
| Matemáticas | Probabilidad y estadística, álgebra lineal (vectores y matrices), teoría de la información |
| Informática | Programación (Python), estructuras de datos, aprendizaje automático y redes neuronales, bases de datos |

Además necesita saber **diseñar experimentos y evaluarlos** (conjuntos de prueba, métricas, significación) y leer artículos científicos en inglés. En España se forma en másteres de lingüística computacional o de tecnologías del lenguaje, y en grupos de investigación de universidades y centros como el Barcelona Supercomputing Center.

{{< practicas "3.2" >}}

## 3. Trabajar en equipo: lingüistas e informáticos

Los proyectos de PLN salen bien cuando lingüistas e informáticos trabajan juntos desde el principio, no cuando unos «pasan los datos» a los otros. Un ciclo típico:

1. **Lingüistas e informáticos** definen la tarea y las categorías.
2. **Lingüistas** escriben la guía de anotación con ejemplos y casos dudosos.
3. **Varias personas anotan** el mismo subconjunto y se mide si están de acuerdo.
4. **Informáticos** entrenan y evalúan el modelo.
5. **Juntos** analizan los errores y corrigen la guía, los datos o el modelo.

La **{{< g "anotacion" "anotación" >}}** consiste en añadir a cada texto la información que el modelo debe aprender: su categoría, las entidades que aparecen, si es positivo o negativo. Si dos personas no se ponen de acuerdo, el modelo tampoco podrá aprender. El acuerdo se mide con la **kappa de Cohen**, que descuenta el acuerdo que saldría por azar:

```python
from sklearn.metrics import cohen_kappa_score
ana  = ["queja", "queja", "sugerencia", "queja", "otro", "sugerencia", "queja", "otro", "queja", "sugerencia"]
luis = ["queja", "sugerencia", "sugerencia", "queja", "otro", "queja", "queja", "otro", "queja", "sugerencia"]
cohen_kappa_score(ana, luis)    # 0,68: coinciden en 8 de 10, pero parte de eso es azar
```

Una kappa por encima de 0,8 se considera muy buena; entre 0,6 y 0,8, aceptable; por debajo de 0,6, la guía de anotación no está clara y hay que revisarla antes de seguir.

| Riesgo | Qué pasa | Cómo evitarlo |
|---|---|---|
| Cada perfil trabaja aislado | Las categorías no sirven para el modelo o el modelo no respeta la lengua | Reuniones de análisis de errores con los dos perfiles |
| Guía de anotación vaga | Kappa baja y modelo inestable | Ejemplos y contraejemplos para cada categoría |
| Solo se mira la exactitud | Se esconden errores graves en clases pequeñas | Revisar ejemplos mal clasificados uno a uno |

{{< practicas "3.3" >}}

## 4. Técnicas: reglas, estadística y redes neuronales

Hay tres familias de técnicas, que aparecieron en este orden y hoy se combinan.

### Reglas y gramáticas

Se escriben a mano patrones sobre las palabras, sus lemas y sus categorías. Son precisas, explicables y no necesitan datos etiquetados, pero cuesta cubrir todas las formas de decir algo. spaCy trae el `Matcher`:

```python
from spacy.matcher import Matcher
m = Matcher(nlp.vocab)
m.add("PIEZA", [[{"LEMMA": {"IN": ["freno", "rueda", "luz", "cadena", "sillín", "anclaje"]}},
                 {"LOWER": {"IN": ["trasero", "delantero", "trasera", "delantera"]}, "OP": "?"}]])
m.add("NEGACION", [[{"LOWER": "no"}, {"POS": {"IN": ["VERB", "AUX"]}}]])
for regla, i, j in m(doc):
    print(nlp.vocab.strings[regla], doc[i:j].text)
# PIEZA freno trasero · NEGACION no frena · PIEZA rueda delantera
```

Al buscar por **lema**, la regla de «luz» encuentra también «luces».

### Modelos estadísticos

Se convierten los textos en números y un algoritmo aprende de ejemplos etiquetados. La forma clásica es **TF-IDF**: cada texto es un vector con el peso de cada palabra, alto si la palabra aparece mucho en ese texto y poco en el resto. Después, un clasificador como la regresión logística aprende qué palabras indican cada categoría:

```python
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
v = TfidfVectorizer(ngram_range=(1, 2), min_df=2)        # palabras sueltas y parejas
clf = LogisticRegression(max_iter=1000).fit(v.fit_transform(textos_ent), cat_ent)
clf.predict(v.transform(["se me ha salido la cadena"]))   # ['cadena']
```

{{< ilustra id="ud03-ngrama" alt="Un modelo de bigramas ha contado qué palabra sigue a buenos en los textos: días en 60 de cada 100 casos, amigos en 35 y precios en 5. Propone la más frecuente, días." pie="El modelo cuenta qué palabra ha venido después y propone la más frecuente." >}}

### Redes neuronales, embeddings y grandes modelos de lenguaje

Un **{{< g "embedding" "embedding" >}}** representa cada palabra o frase como un vector de cientos de números en el que los significados parecidos quedan cerca: «freno» y «frenar» casi juntos, «freno» y «sillín» más lejos. Así, el modelo entiende sinónimos que nunca ha visto en los ejemplos.

Los **transformers** calculan embeddings que dependen del contexto («banco» de sentarse o de dinero) y son la base de los **{{< g "llm" "grandes modelos de lenguaje" >}}** (LLM), entrenados con billones de palabras para predecir la siguiente. Un LLM puede clasificar, resumir, extraer datos o responder sin entrenamiento específico, solo con instrucciones. Para el español hay modelos abiertos entrenados en España, como los de la familia MarIA y Salamandra.

{{< animacion titulo="De la queja a la categoría" alto="250" >}}
nodos:
  - {id: q, x: 90, y: 60, t: "Texto de la queja", forma: caja, w: 150, h: 50, c: 3}
  - {id: tk, x: 280, y: 60, t: "Tokens y lemas", forma: caja, w: 130, h: 44, c: 1}
  - {id: an, x: 450, y: 60, t: "Análisis", forma: caja, w: 120, h: 44, c: 1}
  - {id: ve, x: 450, y: 170, t: "Vector", forma: caja, w: 120, h: 44, c: 1}
  - {id: cl, x: 280, y: 170, t: "Clasificador", forma: caja, w: 130, h: 44, c: 1}
  - {id: ca, x: 100, y: 170, t: "luces · 0,97", forma: caja, w: 130, h: 44, c: 2}
  - {id: m, x: 290, y: 230, t: "", forma: texto, w: 520, h: 20}
flechas:
  - {id: f1, de: q, a: tk}
  - {id: f2, de: tk, a: an}
  - {id: f3, de: an, a: ve}
  - {id: f4, de: ve, a: cl}
  - {id: f5, de: cl, a: ca}
pasos:
  - texto: "Entra una queja escrita por una persona usuaria: «Las luces no se encienden»."
    mostrar: [q, m]
    cambiar: {m: "Texto libre, tal como llega"}
  - texto: "Se divide en **tokens** y cada uno se reduce a su lema: «luces» pasa a «luz», «encienden» a «encender»."
    mostrar: [tk, f1]
    resaltar: [tk]
    cambiar: {m: "Nivel morfológico"}
  - texto: "El análisis sintáctico descubre que «luz» es el sujeto y que el verbo está negado."
    mostrar: [an, f2]
    resaltar: [an]
    cambiar: {m: "Nivel sintáctico"}
  - texto: "El texto se convierte en números: un vector TF-IDF o un embedding."
    mostrar: [ve, f3]
    resaltar: [ve]
    cambiar: {m: "Representación numérica"}
  - texto: "El clasificador, entrenado con quejas ya etiquetadas, da la categoría y su **confianza**. Si la confianza es baja, la queja pasa a una persona."
    mostrar: [cl, ca, f4, f5]
    resaltar: [ca]
    cambiar: {m: "Categoría y confianza"}
{{< /animacion >}}

{{< ilustra id="ud02-embeddings" alt="Cada palabra es un punto. Bici, patinete y tranvía quedan juntas, lluvia y viento forman otro grupo y pan está lejos. Palabras de significado parecido caen cerca." pie="Lo que se parece cae cerca." >}}

{{< practicas "3.4" >}}

## 5. Potencial y límites

Con las quejas de BiciTuria, el clasificador TF-IDF acierta el **100 %** del conjunto de prueba. Parece perfecto, pero el resultado engaña: los datos son sintéticos y repiten pocas frases. Cuando se le dan frases nuevas, se ve el límite:

| Frase nueva | Predicción | Confianza | ¿Bien? |
|---|---|---|---|
| se me ha salido la cadena | cadena | 0,96 | Sí |
| frena fatal | frenos | 0,79 | Sí |
| el timbre no suena | anclaje | 0,39 | No: el timbre no es ninguna categoría |
| no hay forma de anclarla | luces | 0,49 | No: «anclarla» no aparece en los ejemplos |

El reconocimiento de entidades (**{{< g "ner" "NER" >}}**) del modelo pequeño de spaCy también falla en frases sencillas: en «Ayer en la estación de Benimaclet, Ana López dejó la bici B0115» etiqueta «Ayer» como organización y «Benimaclet» como persona.

Las técnicas actuales **pueden**: clasificar textos de un dominio acotado con buenos datos, extraer datos con formato (fechas, códigos, importes), traducir, resumir y redactar borradores con calidad alta, y responder preguntas sobre documentos.

Y tienen estos **límites**:

- **Fuera del dominio** fallan sin avisar, a veces con confianza alta.
- **Ironía, negación y contexto** siguen siendo difíciles («genial, otra vez sin frenos»).
- **Lenguas y variedades con pocos datos**: funcionan peor en valenciano o con jerga que en el español estándar.
- Los LLM **alucinan**: generan texto convincente y falso, y su resultado puede cambiar entre ejecuciones.
- **Sesgos**: reproducen los estereotipos de los textos con los que se entrenaron.
- **Coste y privacidad**: los modelos grandes necesitan mucho cálculo, y enviar textos con datos personales a un servicio externo tiene implicaciones legales (unidad 6).

{{< practicas "3.5" >}}

## 6. Cuándo es factible aplicar PLN

Antes de empezar un proyecto de PLN conviene responder estas preguntas:

| Pregunta | Señal a favor | Señal en contra |
|---|---|---|
| ¿Hay suficiente texto? | Miles de ejemplos o un modelo preentrenado que sirva | Unos pocos textos y muy variados |
| ¿La tarea está bien definida? | Las personas coinciden (kappa alta) | Ni las personas se ponen de acuerdo |
| ¿Qué cuesta un error? | Poco: se revisa después | Mucho: decisiones sobre personas sin revisión |
| ¿Hay una solución más simple? | No: el texto es libre y variado | Sí: un formulario con opciones lo resuelve |
| ¿Hay datos personales? | Se pueden anonimizar o procesar en local | Hay que enviarlos fuera sin base legal |

Para las quejas de BiciTuria la respuesta es sí con matices: hay miles de textos, las categorías son claras y un error solo retrasa una reparación. Pero las 656 quejas sin categoría y las frases nuevas obligan a dejar **una persona en el bucle** para los casos de baja confianza. Y quizá la mejor solución para una parte del problema sea **no usar IA**: añadir a la app un desplegable con la pieza averiada.

{{< practicas "3.6" >}}

## 7. Un sistema de PLN para una tarea concreta

El analizador de quejas de BiciTuria une las tres técnicas, cada una donde mejor funciona:

1. **Limpieza.** Pasar a minúsculas, quitar espacios repetidos y separar los emojis.
2. **Clasificación estadística.** TF-IDF y regresión logística entrenados con las quejas etiquetadas. Si la probabilidad más alta es menor que 0,6, la categoría es «revisar».
3. **Extracción por reglas.** El `Matcher` saca la pieza y su posición (*freno trasero*), y una expresión regular, el código de la bici (`B\d{4}`).
4. **Urgencia por reglas.** Palabras como «urgente», «segunda vez», «esperando» o el emoji 😡 marcan la queja como urgente.
5. **Evaluación.** Informe de clasificación con un conjunto de prueba, prueba con frases nuevas escritas por la clase y revisión de los errores.

```python
URGENTE = ["urgente", "segunda vez", "esperando", "😡"]
def analizar(texto):
    p = clf.predict_proba(v.transform([texto]))[0]
    doc = nlp(texto)
    return {"categoria": clf.classes_[p.argmax()] if p.max() >= 0.6 else "revisar",
            "confianza": round(p.max(), 2),
            "piezas": [doc[i:j].text for r, i, j in m(doc) if nlp.vocab.strings[r] == "PIEZA"],
            "urgente": any(u in texto.lower() for u in URGENTE)}
```

En los datos de BiciTuria, 892 de las 2 500 quejas salen urgentes con esta regla. Que sea una regla y no un modelo es una decisión de diseño: cualquiera puede leerla, discutirla y cambiarla.

{{< practicas "3.7" >}}

## Autoevaluación

{{< quiz >}}
- q: "¿En qué nivel de análisis se decide que «Las luces no se encienden» es una petición de reparación?"
  options: ["Morfológico", "Sintáctico", "Semántico", "Pragmático"]
  answer: 3
  explain: "La pragmática estudia la intención de quien habla."
- q: "¿Qué es el lema de «encienden»?"
  options: ["encien", "encender", "VERB", "enciende"]
  answer: 1
  explain: "El lema es la forma base de la palabra, la que aparece en el diccionario."
- q: "Dos anotadoras obtienen una kappa de Cohen de 0,45. ¿Qué haces?"
  options: ["Entrenar el modelo igualmente", "Revisar la guía de anotación antes de seguir", "Quitar a una anotadora", "Usar un LLM"]
  answer: 1
  explain: "Una kappa baja indica que las categorías o los criterios no están claros."
- q: "¿Qué ventaja tienen las reglas frente a un modelo estadístico?"
  options: ["Cubren todas las formas de decir algo", "Son explicables y no necesitan datos etiquetados", "Aprenden solas", "Entienden la ironía"]
  answer: 1
  explain: "A cambio, cuesta mucho cubrir todas las variantes."
- q: "Un clasificador acierta el 100 % en el conjunto de prueba. ¿Qué deberías sospechar?"
  options: ["Nada, es perfecto", "Que los datos de prueba se parecen demasiado a los de entrenamiento", "Que hay que usar un LLM", "Que el TF-IDF está mal"]
  answer: 1
  explain: "Hay que probarlo con textos nuevos y reales para ver sus límites."
- q: "¿Cuándo NO es buena idea aplicar PLN?"
  options: ["Cuando hay miles de textos", "Cuando un formulario con opciones resuelve el problema", "Cuando las categorías están claras", "Cuando un error se puede revisar"]
  answer: 1
  explain: "Si hay una solución más simple y fiable, la IA sobra."
{{< /quiz >}}

> [!TIP]
> **Ponte a prueba.** ¿Has terminado la unidad? Intenta ganar la medalla en el [juego](/ud03-lenguaje-natural/ud03-juego/): quiz, parejas y caza de errores.
