---
title: "UD03 · Prácticas"
weight: 2
bookToc: true
---

# UD03 · Prácticas

{{< ra "RA3:a,b,c,d,e,f,g" >}}

| Práctica | Tipo | Nivel | Horas | CE principales |
|---|---|---|--:|---|
| [3.1 Analizar textos con spaCy](#práctica-31--analizar-textos-con-spacy) | Guiada | ●○○ | 1,5 | RA3: a |
| [3.2 Anotar un corpus en equipo](#práctica-32--anotar-un-corpus-en-equipo) | Cooperativa | ●●○ | 1,5 | RA3: b, e |
| [3.3 Extraer datos con reglas](#práctica-33--extraer-datos-con-reglas) | Guiada | ●●○ | 1,5 | RA3: c |
| [3.4 Un clasificador de quejas](#práctica-34--un-clasificador-de-quejas) | Guiada | ●●○ | 1,5 | RA3: c, g |
| [3.5 Hasta dónde llega el PLN](#práctica-35--hasta-dónde-llega-el-pln) | Análisis | ●●○ | 1 | RA3: c, d |
| [3.6 El perfil de quien investiga en PLN](#práctica-36--el-perfil-de-quien-investiga-en-pln) | Investigación | ●○○ | 1 | RA3: b, f |
| [Tarea del proyecto · El analizador de quejas](#tarea-del-proyecto--el-analizador-de-quejas) | Proyecto | ●●● | 1 | RA3: a, b, c, d, e, f, g |
| **Total** | | | **9 h** | |

---

## Práctica 3.1 · Analizar textos con spaCy

{{< practica num="3.1" tipo="Guiada" duracion="1,5 h" nivel="1" ra="RA3: a" teo="3.1" entorno="JupyterLab · spaCy" entrega="cuadernos/p3_1-spacy.ipynb" >}}

{{< teoria "3.1" >}}

#### Objetivo

Caracterizar el procesamiento del lenguaje natural analizando quejas reales en sus niveles morfológico y sintáctico.

#### Desarrollo

{{% steps %}}

1. **Modelo.** Instala el modelo de español con `python -m spacy download es_core_news_sm` y cárgalo.
2. **Análisis.** Analiza cinco quejas de `datos/incidencias.csv` y muestra en una tabla el texto, el lema, la categoría gramatical, la función sintáctica y la palabra de la que depende cada token.
3. **Árbol.** Dibuja el árbol de dependencias de una de ellas con `spacy.displacy.render(doc, style="dep", jupyter=True)` y señala el sujeto, el verbo y la negación.
4. **Lemas.** Cuenta los 15 lemas de nombre (`NOUN`) más frecuentes en todas las quejas. ¿Coinciden con las categorías de avería?
5. **Ambigüedad.** Escribe tres frases ambiguas sobre bicis (una léxica, una sintáctica y una irónica) y comprueba qué hace spaCy con cada una. Explica en qué nivel está el problema.

{{% /steps %}}

#### Lista de comprobación

- [ ] Tabla de análisis de cinco quejas.
- [ ] Árbol de dependencias comentado.
- [ ] Los 15 lemas más frecuentes comparados con las categorías.
- [ ] Tres frases ambiguas analizadas por niveles.

---

## Práctica 3.2 · Anotar un corpus en equipo

{{< practica num="3.2" tipo="Cooperativa" duracion="1,5 h" nivel="2" ra="RA3: b, e" teo="3.2 3.3" entorno="Hoja de cálculo · Python" entrega="informes/p3_2-anotacion.md" >}}

{{< teoria "3.2" >}}

#### Objetivo

Justificar el papel del lingüista y evaluar el trabajo cooperativo anotando un corpus con una guía y midiendo el acuerdo.

#### Desarrollo

{{% steps %}}

1. **Roles.** En grupos de cuatro, dos personas hacen de lingüistas y dos de informáticas.
2. **Guía.** Las lingüistas escriben una guía de anotación para una tarea nueva: clasificar el **tono** de una queja en *neutro*, *molesto* o *muy enfadado*. Cada categoría lleva una definición, tres ejemplos y un contraejemplo.
3. **Anotación ciega.** Las cuatro personas anotan por separado las mismas 40 quejas elegidas al azar.
4. **Acuerdo.** Las informáticas calculan la kappa de Cohen entre cada pareja con `cohen_kappa_score` y la matriz de confusión entre anotadoras.
5. **Revisión.** Juntas, revisan los desacuerdos, mejoran la guía y anotan otras 20 quejas. ¿Sube la kappa?
6. **Valoración.** Escribe qué aportó cada perfil, qué problemas de comunicación aparecieron y cómo los resolvisteis.

{{% /steps %}}

#### Lista de comprobación

- [ ] Guía de anotación con definiciones, ejemplos y contraejemplos.
- [ ] 40 quejas anotadas por cuatro personas.
- [ ] Kappa de cada pareja antes y después de revisar la guía.
- [ ] Valoración del trabajo en equipo.

---

## Práctica 3.3 · Extraer datos con reglas

{{< practica num="3.3" tipo="Guiada" duracion="1,5 h" nivel="2" ra="RA3: c" teo="3.4" entorno="JupyterLab · spaCy" entrega="cuadernos/p3_3-reglas.ipynb" >}}

{{< teoria "3.3" >}}

#### Objetivo

Determinar el potencial de las técnicas de reglas extrayendo la pieza averiada, su posición y el código de la bici de cada queja.

#### Desarrollo

{{% steps %}}

1. **Piezas.** Crea un `Matcher` con la regla `PIEZA` de la teoría y aplícalo a todas las quejas. ¿En cuántas encuentra al menos una pieza?
2. **Ampliar.** Revisa veinte quejas en las que no encuentre nada y añade lemas o patrones que falten (por ejemplo, «pedal», «manillar», «pantalla»).
3. **Negación.** Añade la regla `NEGACION` y cuenta cuántas quejas contienen una negación.
4. **Códigos.** Extrae con una expresión regular los códigos de bici (`B` seguida de cuatro cifras) y las horas (`\d{1,2}:\d{2}`) que aparezcan en el texto.
5. **Evaluación manual.** Etiqueta a mano la pieza de 30 quejas y calcula la precisión y la exhaustividad de tus reglas.

{{% /steps %}}

#### Lista de comprobación

- [ ] Regla de piezas aplicada a todo el corpus.
- [ ] Reglas ampliadas tras revisar los fallos.
- [ ] Recuento de negaciones.
- [ ] Extracción de códigos y horas.
- [ ] Precisión y exhaustividad sobre 30 quejas.

---

## Práctica 3.4 · Un clasificador de quejas

{{< practica num="3.4" tipo="Guiada" duracion="1,5 h" nivel="2" ra="RA3: c, g" teo="3.4 3.7" entorno="JupyterLab · scikit-learn" entrega="cuadernos/p3_4-clasificador.ipynb" >}}

{{< teoria "3.4" >}}

#### Objetivo

Elaborar un clasificador estadístico de quejas por categoría y medir su rendimiento.

#### Desarrollo

{{% steps %}}

1. **Datos.** Separa las quejas con categoría de las que no la tienen (656). Divide las etiquetadas en entrenamiento y prueba (75 % y 25 %), estratificando por categoría.
2. **Modelo.** Entrena `TfidfVectorizer(ngram_range=(1, 2), min_df=2)` con `LogisticRegression` e imprime el informe de clasificación.
3. **Palabras clave.** Muestra las cinco palabras con más peso para cada categoría (`clf.coef_`). ¿Tienen sentido lingüístico?
4. **Umbral.** Añade la regla de confianza: si la probabilidad máxima es menor que 0,6, la categoría es «revisar». ¿Cuántas de las 656 quejas sin categoría quedan para revisar?
5. **Rellenar.** Asigna categoría al resto de quejas sin etiqueta y revisa a mano diez de ellas.

{{% /steps %}}

#### Lista de comprobación

- [ ] División estratificada de los datos.
- [ ] Informe de clasificación.
- [ ] Palabras con más peso por categoría.
- [ ] Umbral de confianza aplicado.
- [ ] Quejas sin categoría clasificadas y revisión de diez.

---

## Práctica 3.5 · Hasta dónde llega el PLN

{{< practica num="3.5" tipo="Análisis" duracion="1 h" nivel="2" ra="RA3: c, d" teo="3.5 3.6" entorno="JupyterLab" entrega="informes/p3_5-limites.md" >}}

{{< teoria "3.5" >}}

#### Objetivo

Determinar las limitaciones de las técnicas probándolas con textos que no han visto.

#### Desarrollo

{{% steps %}}

1. **Frases nuevas.** Cada persona escribe cinco quejas como las escribiría de verdad: con faltas, ironía, en valenciano o con abreviaturas. Juntad las de la clase.
2. **Clasificador.** Pásalas por tu clasificador de la práctica 3.4 y anota los aciertos. Compara la exactitud con el 100 % del conjunto de prueba.
3. **NER.** Pasa por el NER de spaCy cinco frases con nombres de barrios, personas y fechas. Anota los errores.
4. **LLM.** Si el aula dispone de un modelo de lenguaje (por ejemplo, uno local con Ollama), pídele que clasifique las mismas frases con una instrucción y las categorías. Ejecuta la misma petición tres veces. ¿Da siempre la misma respuesta? Nunca le pases quejas con datos personales reales.
5. **Factibilidad.** Rellena la tabla de factibilidad de la teoría para dos problemas: clasificar las quejas de BiciTuria y responder automáticamente a las reclamaciones de cobro.

{{% /steps %}}

#### Lista de comprobación

- [ ] Frases nuevas de toda la clase.
- [ ] Exactitud con frases nuevas frente al conjunto de prueba.
- [ ] Errores del NER anotados.
- [ ] Prueba con un LLM (si está disponible) y estabilidad de la respuesta.
- [ ] Dos tablas de factibilidad con conclusión.

---

## Práctica 3.6 · El perfil de quien investiga en PLN

{{< practica num="3.6" tipo="Investigación" duracion="1 h" nivel="1" ra="RA3: b, f" teo="3.2" entorno="Navegador · Markdown" entrega="informes/p3_6-perfil.md" >}}

{{< teoria "3.6" >}}

#### Objetivo

Describir la formación teórica que necesita una persona investigadora en procesamiento del lenguaje natural.

#### Desarrollo

{{% steps %}}

1. **Formación.** Busca dos másteres oficiales en España de lingüística computacional o tecnologías del lenguaje y anota sus asignaturas.
2. **Clasificar.** Reparte las asignaturas entre lingüística, matemáticas e informática. ¿Qué peso tiene cada área?
3. **Un grupo real.** Busca un grupo de investigación español en PLN, uno de sus proyectos y la formación de dos de sus miembros.
4. **Ficha.** Escribe la ficha del perfil que buscaría BiciTuria para su proyecto de quejas: formación, conocimientos y tareas.

{{% /steps %}}

#### Lista de comprobación

- [ ] Asignaturas de dos másteres clasificadas por áreas.
- [ ] Grupo de investigación con un proyecto y dos perfiles.
- [ ] Ficha del perfil para BiciTuria.

---

## Tarea del proyecto · El analizador de quejas

{{< practica etiqueta="Proyecto" num="UD03" tipo="Proyecto" duracion="1 h" nivel="3" ra="RA3: a, b, c, d, e, f, g" teo="3.1 3.7" entorno="Python" entrega="proyecto/quejas/" >}}

{{< teoria "3.P" >}}

#### Objetivo

Construir el analizador de quejas que BiciTuria usará para repartir el trabajo de los talleres.

#### Desarrollo

{{% steps %}}

1. **Módulo.** Crea `quejas.py` con la función `analizar(texto)` de la teoría: categoría o «revisar», confianza, piezas, código de bici y urgencia.
2. **Lote.** Añade un modo que procese `datos/incidencias.csv` y escriba `quejas-analizadas.csv` y un resumen con el número de quejas por categoría, las urgentes y las que quedan para revisar.
3. **Guía.** Incluye en `proyecto/quejas/` tu guía de anotación de la práctica 3.2 y explica en el `LEEME.md` qué parte resuelven las reglas y cuál el modelo, y por qué.
4. **Límites.** Termina el `LEEME.md` con los límites que encontraste en la práctica 3.5 y la recomendación de añadir a la app un desplegable con la pieza averiada si lo crees conveniente.

{{% /steps %}}

#### Lista de comprobación

- [ ] `analizar(texto)` devuelve los cinco campos.
- [ ] Modo por lotes con resumen.
- [ ] Guía de anotación y reparto reglas/modelo explicado.
- [ ] Límites y recomendaciones en el `LEEME.md`.
