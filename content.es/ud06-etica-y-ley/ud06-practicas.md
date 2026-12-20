---
title: "UD06 · Prácticas"
weight: 2
bookToc: true
---

# UD06 · Prácticas

{{< ra "RA6:a,b,c,d,e,f" >}}

| Práctica | Tipo | Nivel | Horas | CE principales |
|---|---|---|--:|---|
| [6.1 Riesgos y nivel de riesgo](#práctica-61--riesgos-y-nivel-de-riesgo) | Análisis | ●○○ | 1,5 | RA6: a, c |
| [6.2 Una evaluación de impacto](#práctica-62--una-evaluación-de-impacto) | Guiada | ●●○ | 1,5 | RA6: b, c |
| [6.3 Ataques y defensas](#práctica-63--ataques-y-defensas) | Guiada | ●●● | 1,5 | RA6: d |
| [6.4 Privacidad desde el diseño](#práctica-64--privacidad-desde-el-diseño) | Guiada | ●●○ | 1,5 | RA6: b, e |
| [6.5 Auditoría de sesgo de género](#práctica-65--auditoría-de-sesgo-de-género) | Guiada | ●●● | 2 | RA6: f |
| [Tarea del proyecto · Evaluación legal y ética de BiciTuria](#tarea-del-proyecto--evaluación-legal-y-ética-de-bicituria) | Proyecto | ●●● | 1 | RA6: a, b, c, d, e, f |
| **Total** | | | **9 h** | |

---

## Práctica 6.1 · Riesgos y nivel de riesgo

{{< practica num="6.1" tipo="Análisis" duracion="1,5 h" nivel="1" ra="RA6: a, c" teo="6.1 6.3" entorno="Markdown" entrega="informes/p6_1-riesgos.md" >}}

{{< teoria "6.1" >}}

#### Objetivo

Argumentar los riesgos legales y éticos de los sistemas de IA de BiciTuria y clasificarlos según el Reglamento europeo de IA.

#### Desarrollo

{{% steps %}}

1. **Inventario.** Haz la lista de todos los sistemas de IA que han aparecido en el módulo: agentes de alertas, planificador, analizador de quejas, célula robotizada, sistema experto, cargador difuso, programa de embajadores y un posible chatbot de atención.
2. **Riesgos.** Para cada uno, anota los riesgos de la tabla de la teoría que le afectan, a quién perjudicarían y con qué gravedad.
3. **Clasificación.** Clasifica cada sistema según el Reglamento (UE) 2024/1689: prohibido, alto riesgo, transparencia o mínimo. Justifica con el artículo o el anexo correspondiente (consulta el texto en el BOE o en EUR-Lex).
4. **Papel y plazos.** Indica si BiciTuria sería proveedora o responsable del despliegue de cada uno, qué obligaciones tendría y desde qué fecha.
5. **Ética.** Elige el sistema más delicado y analízalo con los siete requisitos de las directrices europeas para una IA fiable.

{{% /steps %}}

#### Lista de comprobación

- [ ] Inventario completo de sistemas.
- [ ] Riesgos con afectados y gravedad.
- [ ] Clasificación justificada con la norma.
- [ ] Papel, obligaciones y fechas.
- [ ] Análisis con los siete requisitos.

---

## Práctica 6.2 · Una evaluación de impacto

{{< practica num="6.2" tipo="Guiada" duracion="1,5 h" nivel="2" ra="RA6: b, c" teo="6.2" entorno="Markdown" entrega="informes/p6_2-eipd.md" >}}

{{< teoria "6.2" >}}

#### Objetivo

Reconocer la necesidad de proteger los datos personales y decidir cómo cumplir el RGPD en el programa de embajadores.

#### Desarrollo

{{% steps %}}

1. **Datos.** Lista los datos de `usuarios.csv` y `viajes.csv` que usaría el programa y marca cuáles son personales y cuáles podrían revelar información sensible (dónde vive o trabaja una persona).
2. **Principios.** Para cada principio del RGPD, escribe qué haría falta cumplir en este proyecto. Señala qué datos sobran (minimización).
3. **Base legal.** Elige una base legal y justifica por qué. ¿Bastaría el contrato del abono? ¿Haría falta informar o pedir consentimiento?
4. **Artículo 22.** ¿La decisión de elegir embajadores sería solo automatizada? Propón cómo incluir la intervención humana y cómo podría una persona impugnar la decisión.
5. **EIPD.** Usa la herramienta o las guías de la AEPD para decidir si hace falta una evaluación de impacto y redacta un resumen con los riesgos y las medidas.

{{% /steps %}}

#### Lista de comprobación

- [ ] Datos clasificados.
- [ ] Principios aplicados y datos sobrantes señalados.
- [ ] Base legal justificada.
- [ ] Intervención humana y vía de impugnación.
- [ ] Resumen de la evaluación de impacto.

---

## Práctica 6.3 · Ataques y defensas

{{< practica num="6.3" tipo="Guiada" duracion="1,5 h" nivel="3" ra="RA6: d" teo="6.4" entorno="JupyterLab · scikit-learn" entrega="cuadernos/p6_3-ataques.ipynb" >}}

{{< teoria "6.3" >}}

#### Objetivo

Integrar en el proceso la protección frente a errores y ataques comprobando cómo afectan al clasificador de quejas.

#### Desarrollo

{{% steps %}}

1. **Envenenamiento.** Con el clasificador de la práctica 3.4, cambia la etiqueta de un 0 %, 20 %, 40 % y 60 % de las quejas de frenos del entrenamiento a «luces». Reproduce la tabla de la teoría con la exactitud global y la de frenos.
2. **Detectar.** Programa una comprobación que, antes de entrenar, compare la proporción de cada categoría con la de la versión anterior de los datos y avise si cambia más de un 10 %. ¿Habría detectado el ataque?
3. **Evasión.** Escribe diez quejas de frenos modificadas para engañar al clasificador sin que una persona deje de entenderlas (faltas, letras cambiadas por números, palabras añadidas). ¿Cuántas consiguen cambiar la categoría?
4. **Defensa.** Prueba una defensa contra la evasión: normalizar el texto antes de clasificar o añadir al entrenamiento ejemplos con faltas. Mide de nuevo.
5. **Diseño.** Escribe el modelo de amenazas del analizador de quejas: activos, quién podría atacar, cómo, qué impacto tendría y qué medida se aplica en cada fase (datos, entrenamiento, despliegue, uso).

{{% /steps %}}

#### Lista de comprobación

- [ ] Tabla de envenenamiento reproducida.
- [ ] Comprobación de proporciones antes de entrenar.
- [ ] Diez ejemplos de evasión probados.
- [ ] Una defensa medida.
- [ ] Modelo de amenazas por fases.

---

## Práctica 6.4 · Privacidad desde el diseño

{{< practica num="6.4" tipo="Guiada" duracion="1,5 h" nivel="2" ra="RA6: b, e" teo="6.5" entorno="JupyterLab · pandas" entrega="cuadernos/p6_4-privacidad.ipynb" >}}

{{< teoria "6.4" >}}

#### Objetivo

Comprobar el cumplimiento de la privacidad aplicando minimización, seudonimización y k-anonimato a los datos de BiciTuria.

#### Desarrollo

{{% steps %}}

1. **Clave.** Crea un fichero `.env` con `CLAVE_SEUDONIMO=` y una clave larga aleatoria (`python -c "import secrets; print(secrets.token_hex(32))"`). Sube al repositorio solo un `env.ejemplo` sin la clave real y añade `.env` al `.gitignore`.
2. **Seudonimizar.** Sustituye el id de usuario por su seudónimo HMAC en `usuarios.csv` y en `viajes.csv`. Comprueba que los viajes de una persona siguen enlazados con ella.
3. **Únicos.** Cuenta cuántas personas son únicas con (año, género, código postal). Deberías obtener 309.
4. **k-anonimato.** Generaliza el año a décadas y el código postal a cuatro cifras y vuelve a contar. Prueba otras generalizaciones hasta conseguir *k* = 5 perdiendo la menor información posible. Anota cuántos registros has tenido que suprimir.
5. **Viajes.** Calcula para cada persona la estación de origen más frecuente por la mañana y por la tarde. Explica por qué eso puede revelar dónde vive y trabaja, y propón cómo publicar estadísticas de viajes sin ese riesgo (agregación por barrio y hora, sin grupos de menos de 10 viajes).
6. **Lista de verificación.** Rellena la lista de verificación de la teoría para el conjunto de datos que entregarías al equipo de ciencia de datos.

{{% /steps %}}

#### Lista de comprobación

- [ ] `.env` fuera del repositorio y `env.ejemplo` subido.
- [ ] Datos seudonimizados y enlazados.
- [ ] Recuento de únicos.
- [ ] Generalización con *k* = 5 y registros suprimidos.
- [ ] Riesgo de los viajes y propuesta de publicación.
- [ ] Lista de verificación completa.

---

## Práctica 6.5 · Auditoría de sesgo de género

{{< practica num="6.5" tipo="Guiada" duracion="2 h" nivel="3" ra="RA6: f" teo="6.6" entorno="JupyterLab · scikit-learn" entrega="cuadernos/p6_5-sesgo.ipynb" >}}

{{< teoria "6.5" >}}

#### Objetivo

Identificar y corregir un sesgo de género en un modelo que decide sobre personas.

#### Desarrollo

{{% steps %}}

1. **Datos.** Une a cada persona usuaria el número de viajes, los kilómetros medios y la proporción de viajes nocturnos (de 21 h a 6 h). Calcula su edad.
2. **Decisiones históricas.** Genera las decisiones del programa de embajadores con el sesgo plantado de la teoría:

    ```python
    rng = np.random.default_rng(7)
    p = 1 / (1 + np.exp(-(-3 + 0.12 * u.viajes + 1.0 * (u.genero == "hombre"))))
    u["elegido"] = rng.random(len(u)) < p
    ```

    Comprueba primero que los datos de uso **no** dependen del género: viajes, kilómetros y horarios son casi iguales en todos los grupos.
3. **Modelo con género.** Divide en entrenamiento y prueba (70 % y 30 %, estratificando por género) y entrena una regresión logística con viajes, kilómetros, noche, edad, abono y género. Calcula la tasa de selección por género, el cociente mujeres/hombres y la tasa entre quienes tienen de 12 a 25 viajes.
4. **Sin género.** Repite quitando el género. Compara con la tabla de la teoría.
5. **Reponderar.** Repite con el género y pesos que hagan independientes el género y la etiqueta en el entrenamiento: `peso = P(género) · P(etiqueta) / P(género, etiqueta)`.
6. **Proxy.** Añade una variable intermediaria inventada que dependa del género (por ejemplo, `color_casco` con un 80 % de coincidencia) y repite el modelo sin género. ¿Vuelve el sesgo?
7. **Grupos pequeños.** Calcula las tasas de las personas no binarias y de las que prefieren no decirlo. ¿Por qué no son fiables? ¿Cómo lo resolverías?
8. **Informe.** Escribe tus conclusiones: qué corrección recomiendas y qué etiqueta usarías para entrenar.

{{% /steps %}}

#### Lista de comprobación

- [ ] Datos de uso comparados por género.
- [ ] Decisiones históricas generadas.
- [ ] Tres modelos con sus métricas de equidad y su exactitud.
- [ ] Efecto de una variable intermediaria.
- [ ] Análisis de los grupos pequeños.
- [ ] Recomendación razonada.

---

## Tarea del proyecto · Evaluación legal y ética de BiciTuria

{{< practica etiqueta="Proyecto" num="UD06" tipo="Proyecto" duracion="1 h" nivel="3" ra="RA6: a, b, c, d, e, f" teo="6.1 6.6" entorno="Markdown · Python" entrega="proyecto/etica/" >}}

{{< teoria "6.P" >}}

#### Objetivo

Cerrar el proyecto con la evaluación legal y ética de todos los sistemas de IA de BiciTuria.

#### Desarrollo

{{% steps %}}

1. **Informe.** Escribe `evaluacion.md` con el inventario y la clasificación por riesgo (6.1), el resumen de la evaluación de impacto (6.2), el modelo de amenazas (6.3), las medidas de privacidad (6.4) y la auditoría de sesgo (6.5).
2. **Comprobación automática.** Crea `comprobar.py` que, dado un conjunto de datos y las predicciones de un modelo, calcule las tasas por grupo y el cociente de los cuatro quintos, y avise si es menor de 0,8 o si algún grupo tiene menos de 100 personas.
3. **Plan.** Termina con un plan de revisión: qué se comprueba en cada nueva versión de un modelo, quién lo firma y cuándo se repite la evaluación.

{{% /steps %}}

#### Lista de comprobación

- [ ] Informe con las cinco partes.
- [ ] `comprobar.py` con los dos avisos.
- [ ] Plan de revisión con responsables.
