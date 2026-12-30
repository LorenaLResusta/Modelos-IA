---
title: "UD06 · Teoría"
weight: 1
bookToc: true
---

# UD06 · Principios legales y éticos de la IA

## Resumen del tema

BiciTuria guarda la fecha de nacimiento, el género y el código postal de 6 000 personas usuarias y 90 000 viajes. Quiere usar la IA para elegir a quién invita a su programa de embajadores, para clasificar quejas y para predecir la demanda. Cada uno de estos usos tiene **riesgos**: puede discriminar, revelar datos personales o fallar ante un ataque. En esta unidad argumentas esos riesgos con los códigos éticos, aplicas el **RGPD** y el **Reglamento europeo de IA**, integras la seguridad y la privacidad **desde el diseño** y detectas y corriges un **sesgo de género** en un modelo.

{{< ra "RA6:a,b,c,d,e,f" >}}

> [!TIP]
> **Desde cero.** Un modelo aprende de las decisiones del pasado. Si en el pasado se eligió más a hombres que a mujeres con el mismo uso del servicio, el modelo aprenderá a hacer lo mismo, y además lo hará a escala, sin que nadie lo vea. La ética y la ley de la IA no son un trámite al final del proyecto: son preguntas que hay que hacerse antes de recoger el primer dato y comprobaciones que se repiten cada vez que cambia el modelo.

### Objetivos de aprendizaje

- Argumentar los riesgos legales y éticos de una aplicación de IA.
- Reconocer la necesidad de respetar la privacidad de los datos.
- Decidir cómo cumplir estrictamente la legalidad en cada aplicación.
- Integrar la protección frente a errores y ataques desde el diseño.
- Comprobar que se cumplen las normas legales y éticas con la privacidad desde el diseño.
- Identificar y corregir sesgos de género en el desarrollo de sistemas de IA y big data.

---

## 1. Riesgos y códigos éticos

Los riesgos de la IA no son ciencia ficción: ya han pasado en sistemas reales.

| Riesgo | Qué puede pasar | Ejemplo en BiciTuria |
|---|---|---|
| Discriminación | El sistema trata peor a un grupo | El programa de embajadores elige menos mujeres |
| Privacidad | Se revelan o se usan datos para otro fin | Los viajes permiten saber dónde vive y trabaja alguien |
| Seguridad | Un atacante engaña o manipula el modelo | Quejas falsas que enseñan al clasificador a ignorar los frenos |
| Opacidad | Nadie sabe por qué decide lo que decide | Una persona no entiende por qué le han negado un descuento |
| Errores sin control | Decisiones automáticas equivocadas sin revisión | Se bloquea una cuenta por un falso positivo de fraude |
| Responsabilidad difusa | No está claro quién responde | ¿La empresa que hizo el modelo o BiciTuria, que lo usa? |

Para orientar el trabajo hay **códigos deontológicos** y marcos éticos:

- Las **Directrices éticas para una IA fiable** de la Comisión Europea (2019) piden siete requisitos: intervención y supervisión humanas; solidez técnica y seguridad; privacidad y gestión de datos; transparencia; diversidad, no discriminación y equidad; bienestar social y ambiental; y rendición de cuentas.
- La **Recomendación sobre la ética de la IA de la UNESCO** (2021), adoptada por todos los Estados miembros.
- Los códigos profesionales, como el de la ACM o los de los colegios de ingeniería informática, que obligan a evitar daños, ser honesto sobre las limitaciones y respetar la privacidad.

Un código ético no es una ley, pero ayuda a decidir cuando la ley no dice nada, y muchas de sus ideas han acabado en leyes.

{{< practicas "6.1" >}}

## 2. Privacidad y RGPD

El **{{< g "rgpd" "Reglamento General de Protección de Datos" >}}** (RGPD, Reglamento (UE) 2016/679), completado en España por la **Ley Orgánica 3/2018** (LOPDGDD), protege los **datos personales**: cualquier información sobre una persona identificada o identificable. En BiciTuria lo son el nombre y el correo, pero también la fecha de nacimiento, el código postal y los viajes, porque combinados permiten identificar a alguien.

Sus **principios** se aplican directamente a un proyecto de IA:

| Principio | Qué exige | En un proyecto de IA |
|---|---|---|
| Licitud, lealtad y transparencia | Una base legal (consentimiento, contrato, interés legítimo…) e informar | Decir en la política de privacidad que se usan los datos para entrenar modelos |
| Limitación de la finalidad | Usar los datos solo para lo que se recogieron | Los viajes se recogieron para cobrar, no para elegir embajadores sin informar |
| Minimización | Solo los datos necesarios | ¿Hace falta el género para predecir la demanda? |
| Exactitud | Datos correctos y actualizados | Depurar antes de entrenar |
| Limitación del plazo | No guardarlos más de lo necesario | Borrar o anonimizar los viajes antiguos |
| Integridad y confidencialidad | Seguridad adecuada | Cifrado, control de acceso, registros |
| Responsabilidad proactiva | Poder demostrar que se cumple | Documentar decisiones y evaluaciones |

Otros artículos clave para la IA:

- **Artículo 22**: las personas tienen derecho a no ser objeto de una decisión basada **únicamente** en un tratamiento automatizado que les afecte significativamente, salvo excepciones, y entonces a pedir intervención humana y a impugnarla.
- **Artículo 35**: hay que hacer una **evaluación de impacto** (EIPD) cuando el tratamiento supone un alto riesgo, por ejemplo al evaluar personas a gran escala con nuevas tecnologías.
- **Derechos** de acceso, rectificación, supresión, oposición y portabilidad, que también afectan a los datos con los que se entrena un modelo.

En España, la **Agencia Española de Protección de Datos** (AEPD) vigila el cumplimiento y publica guías sobre IA y protección de datos.

{{< practicas "6.2" >}}

## 3. El Reglamento europeo de IA

El **{{< g "aiact" "Reglamento (UE) 2024/1689 de inteligencia artificial" >}}** es la primera ley general sobre IA del mundo. Clasifica los sistemas por su **nivel de riesgo** y pone más obligaciones cuanto más riesgo:

| Nivel | Ejemplos | Obligaciones |
|---|---|---|
| Inaceptable (prohibido) | Puntuación social, manipulación que causa daño, reconocimiento de emociones en el trabajo o en clase, generar imágenes íntimas sin consentimiento | No se pueden usar |
| Alto riesgo | Selección de personal, acceso a la educación, crédito, servicios públicos esenciales, componentes de seguridad de productos | Gestión de riesgos, calidad de los datos, documentación, registros, supervisión humana, exactitud y ciberseguridad, evaluación de conformidad |
| Riesgo de transparencia | Chatbots, contenido generado (texto, imagen, audio), ultrafalsificaciones | Avisar de que se habla con una IA y marcar el contenido generado |
| Mínimo | Filtros de spam, la mayoría de usos | Ninguna específica (códigos voluntarios) |

Además, quien desarrolla **modelos de IA de uso general** (como los grandes modelos de lenguaje) tiene obligaciones de documentación y de respeto a los derechos de autor, y todas las organizaciones que usan IA deben promover la **alfabetización en IA** de su personal.

El calendario se aplica por fases. Entró en vigor el 1 de agosto de 2024; las prohibiciones se aplican desde el 2 de febrero de 2025, las obligaciones de los modelos de uso general desde el 2 de agosto de 2025 y las de transparencia desde el 2 de agosto de 2026. El **Reglamento (UE) 2026/1744** («ómnibus digital» sobre IA) retrasó las de alto riesgo: al **2 de diciembre de 2027** para los usos del anexo III (empleo, educación, crédito…) y al **2 de agosto de 2028** para la IA integrada en productos regulados.

En España supervisa la **Agencia Española de Supervisión de la Inteligencia Artificial** (AESIA), con sede en A Coruña. Para cumplir la ley en cada aplicación hay que: 1) inventariar los sistemas de IA de la organización, 2) clasificar cada uno por riesgo, 3) identificar el papel (proveedor o responsable del despliegue) y 4) aplicar y documentar las obligaciones que correspondan, junto con las del RGPD.

{{< ilustra id="ud03-piramide" alt="Los cuatro niveles del Reglamento europeo. Arriba, riesgo inaceptable, prohibido. Riesgo alto, con requisitos estrictos. Transparencia, hay que avisar de que es una IA. Y riesgo mínimo, sin obligaciones nuevas." pie="Cuanto más daño puede hacer, más obligaciones." >}}

{{< practicas "6.3" >}}

## 4. Seguridad desde el diseño

La **{{< g "security_by_design" "seguridad desde el diseño" >}}** (*security by design*) significa pensar en los errores y en los ataques desde el principio, no añadir parches al final. Los sistemas de IA tienen los ataques de cualquier programa y otros propios:

| Ataque | Cómo funciona | Defensa |
|---|---|---|
| **{{< g "envenenamiento" "Envenenamiento de datos" >}}** | Se introducen datos falsos en el entrenamiento para que el modelo aprenda mal | Controlar el origen de los datos, detectar anomalías, revisar etiquetas |
| **{{< g "ejemplo_adversario" "Ejemplos adversarios" >}}** | Pequeños cambios en la entrada, invisibles para una persona, cambian la predicción | Entrenar con ejemplos adversarios, validar entradas, no depender de un solo modelo |
| Extracción del modelo | Hacer muchas consultas para copiar el modelo | Límite de consultas, vigilancia del uso |
| Inferencia de pertenencia | Averiguar si los datos de una persona se usaron para entrenar | Regularizar, privacidad diferencial |
| Inyección de instrucciones | Texto que hace que un LLM ignore sus instrucciones o revele datos | Separar instrucciones y datos, limitar lo que el LLM puede hacer, revisar salidas |

Un experimento con el clasificador de quejas de la unidad 3 muestra el efecto del envenenamiento. Si un atacante consigue que las quejas de **frenos** se etiqueten como **luces**:

| Quejas de frenos envenenadas | Exactitud global | Quejas de frenos bien clasificadas |
|---|---|---|
| 0 % | 100 % | 100 % |
| 20 % | 100 % | 100 % |
| 40 % | 98 % | 89 % |
| 60 % | 84 % | **9 %** |

Con el 60 % envenenado, la exactitud global todavía parece aceptable, pero las quejas de frenos, las más peligrosas, casi nunca llegan al taller correcto. Por eso hay que medir por clases y vigilar el modelo en producción.

Integrar la seguridad en el proceso es: modelar las amenazas al diseñar, proteger la cadena de datos y de modelos (origen, versiones, firmas), probar el modelo con entradas maliciosas antes de desplegar, dejar siempre una vía de **supervisión humana** y un plan para desactivar el modelo, y registrar sus decisiones. Guías como el OWASP Top 10 para aplicaciones con LLM recogen los fallos más frecuentes.

> [!WARNING]
> **Error típico:** dar a un asistente la clave de administrador. Un texto malicioso puede convencerlo de usarla. Dale solo lo que necesita y pide confirmación en lo importante.

{{< practicas "6.4" >}}

## 5. Privacidad desde el diseño

La **{{< g "privacy_by_design" "privacidad desde el diseño" >}}** (*privacy by design*) y **por defecto** es una obligación del artículo 25 del RGPD: las medidas de protección se deciden al diseñar el sistema, y por defecto solo se tratan los datos necesarios.

Técnicas habituales en proyectos de datos e IA:

- **Minimización**: quitar las columnas que no hacen falta antes de que lleguen al equipo de datos.
- **Seudonimización**: sustituir los identificadores por códigos. Con una función HMAC y una clave secreta guardada fuera del código, el mismo usuario recibe siempre el mismo código, pero sin la clave no se puede revertir. Los datos seudonimizados siguen siendo personales.
- **Generalización y agregación**: año de nacimiento en décadas, código postal recortado, conteos por barrio en vez de viajes individuales.
- **k-anonimato**: cada combinación de datos que podrían identificar a alguien debe compartirla al menos *k* personas.
- **Privacidad diferencial**: añadir ruido controlado a los resultados para que no se pueda saber si una persona concreta está en los datos.

```python
import hmac, hashlib, os
CLAVE = os.environ["CLAVE_SEUDONIMO"].encode()          # la clave va en el .env, nunca en el código
def seudonimo(id_usuario):
    return hmac.new(CLAVE, str(id_usuario).encode(), hashlib.sha256).hexdigest()[:16]

u = pd.read_csv("datos/usuarios.csv")
grupos = u.groupby(["nacimiento", "genero", "cp"]).size()
(grupos == 1).sum()        # 309 personas son las únicas con su año, género y código postal
```

Con año de nacimiento, género y código postal, 309 de las 6 000 personas son **únicas**: quien sepa esos tres datos de una vecina puede encontrar todos sus viajes. Generalizando el año a décadas y el código postal a sus cuatro primeras cifras quedan 7 únicas; para llegar a *k* = 5 hay que generalizar más o suprimir esos registros.

Para **comprobar** que se cumplen las normas, cada proyecto lleva una lista de verificación que se repasa en cada versión: base legal y finalidad documentadas, datos mínimos, seudonimización, plazo de conservación, evaluación de impacto si procede, clasificación según el Reglamento de IA, pruebas de seguridad, medición de sesgos y persona responsable de la supervisión.

{{< ilustra id="ud06-seudonimo" alt="Seudonimizar: el nombre se cambia por un código, pero alguien guarda la tabla que permite volver atrás, así que sigue siendo un dato personal. Anonimizar: no queda forma de volver a la persona." pie="Si existe la tabla para volver atrás, sigue siendo un dato personal." >}}

{{< practicas "6.5" >}}

## 6. Sesgos de género en IA y big data

Un **{{< g "sesgo" "sesgo" >}}** es un error sistemático que perjudica a un grupo. Los sesgos de género aparecen por varias vías:

- **Datos históricos**: el modelo copia decisiones pasadas injustas. Amazon abandonó en 2018 una herramienta de selección que penalizaba los currículos con la palabra «women's».
- **Representación**: un grupo aparece poco en los datos y el modelo funciona peor con él, como los sistemas de reconocimiento facial que fallaban mucho más con mujeres de piel oscura.
- **Variables intermediarias** (*proxies*): aunque se quite el género, otras variables lo delatan (ciertos deportes, nombres, horarios).
- **Medición y categorías**: formularios que solo admiten «hombre» y «mujer» dejan fuera a personas no binarias.
- **Equipos poco diversos**, que no ven los problemas que no les afectan.

### Medir

Las métricas de equidad comparan cómo trata el modelo a cada grupo:

- **{{< g "paridad" "Paridad demográfica" >}}**: la tasa de selección debe ser parecida en todos los grupos. La **regla de los cuatro quintos** considera sospechoso que un grupo tenga menos del 80 % de la tasa del más favorecido.
- **Igualdad de oportunidades**: entre las personas que lo merecen según un criterio objetivo, la tasa de selección debe ser parecida.

En los datos de BiciTuria se ha **plantado a propósito** un sesgo: las decisiones históricas del programa de embajadores eligieron más hombres que mujeres con el mismo número de viajes. El conjunto de prueba tiene 909 hombres, 818 mujeres y solo 73 personas no binarias o que prefieren no decirlo, demasiado pocas para sacar conclusiones fiables sobre ellas.

| Decisiones | Hombres elegidos | Mujeres elegidas | Mujeres / hombres | Con 12-25 viajes (H / M) |
|---|---|---|---|---|
| Históricas | 39,3 % | 24,7 % | 0,63 | 55 % / 32 % |
| Modelo con el género | 30,8 % | 15,6 % | **0,51** | 57 % / **3 %** |
| Modelo sin el género | 22,4 % | 21,6 % | 0,96 | 26 % / 23 % |
| Modelo con el género, reponderado | 24,4 % | 20,2 % | 0,83 | 34 % / 18 % |

El modelo entrenado con el género no solo copia el sesgo: lo **amplifica**. Entre personas con un uso medio del servicio, elige al 57 % de los hombres y al 3 % de las mujeres. Las tres versiones aciertan casi lo mismo respecto a las decisiones históricas (en torno al 78 %), lo que demuestra que la exactitud no avisa del problema.

### Corregir

- **Quitar la variable sensible**. Aquí funciona porque en estos datos no hay variables que delaten el género; con *proxies* no bastaría.
- **Reponderar** los ejemplos para que el género y la decisión parezcan independientes en el entrenamiento.
- **Ajustar umbrales** por grupo, con cuidado de que sea legal y esté justificado.
- **Revisar la etiqueta**: si las decisiones históricas eran injustas, quizá haya que entrenar con un criterio objetivo (número de viajes, antigüedad) en lugar de con lo que se decidió.
- **Recoger mejores datos** y medir siempre, en cada versión, por grupos.

Para medir hace falta conocer el género, así que la equidad y la minimización de datos pueden chocar: se resuelve guardando el dato sensible aparte, con acceso restringido, solo para auditar. En España, la **Ley 15/2022** integral para la igualdad de trato prohíbe la discriminación también cuando la produce un algoritmo, y pide a las administraciones que sus algoritmos tengan en cuenta criterios de minimización de sesgos y transparencia.

{{< practicas "6.6" >}}

## Autoevaluación

{{< quiz >}}
- q: "¿Son datos personales el año de nacimiento, el género y el código postal de una persona usuaria?"
  options: ["No, porque no incluyen el nombre", "Sí, porque combinados permiten identificarla", "Solo el código postal", "Solo si se publican"]
  answer: 1
  explain: "En BiciTuria, 309 personas son únicas con esos tres datos."
- q: "¿Qué artículo del RGPD da derecho a no ser objeto de decisiones solo automatizadas con efectos significativos?"
  options: ["Artículo 5", "Artículo 22", "Artículo 25", "Artículo 35"]
  answer: 1
  explain: "El 25 es la privacidad desde el diseño y el 35, la evaluación de impacto."
- q: "Según el Reglamento de IA, un sistema que filtra currículos para contratar personal es…"
  options: ["De riesgo mínimo", "De alto riesgo", "Prohibido", "Solo de transparencia"]
  answer: 1
  explain: "El empleo está en el anexo III de alto riesgo."
- q: "Con el 60 % de las quejas de frenos envenenadas, la exactitud global es del 84 %. ¿Qué conclusión sacas?"
  options: ["El modelo sigue siendo fiable", "Hay que medir por clases: las quejas de frenos casi nunca se clasifican bien", "El envenenamiento no afecta", "Hay que usar más datos envenenados"]
  answer: 1
  explain: "La métrica global esconde el daño en la clase más peligrosa."
- q: "¿Qué es la seudonimización?"
  options: ["Borrar todos los datos", "Sustituir los identificadores por códigos que sin la clave no se pueden revertir", "Publicar los datos con nombres falsos", "Cifrar el disco"]
  answer: 1
  explain: "Los datos seudonimizados siguen siendo personales."
- q: "Si la tasa de selección de mujeres es el 51 % de la de hombres, según la regla de los cuatro quintos…"
  options: ["No hay problema", "Hay indicio de discriminación, porque es menor del 80 %", "Hay que quitar a los hombres", "La regla no se aplica a modelos"]
  answer: 1
  explain: "Por debajo del 80 % se considera sospechoso."
{{< /quiz >}}

> [!TIP]
> **Ponte a prueba.** ¿Has terminado la unidad? Intenta ganar la medalla en el [juego](/ud06-etica-y-ley/ud06-juego/): quiz, parejas y caza de errores.
