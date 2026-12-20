---
title: "UD01 · Prácticas"
weight: 2
bookToc: true
---

# UD01 · Prácticas

{{< ra "RA1:a,b,c,d" >}}

| Práctica | Tipo | Nivel | Horas | CE principales |
|---|---|---|--:|---|
| [1.1 Los agentes de BiciTuria](#práctica-11--los-agentes-de-bicituria) | Guiada | ●○○ | 1,5 | RA1: a |
| [1.2 Mapa de aplicaciones de la IA](#práctica-12--mapa-de-aplicaciones-de-la-ia) | Guiada | ●○○ | 1,5 | RA1: b |
| [1.3 Una técnica para cada problema](#práctica-13--una-técnica-para-cada-problema) | Guiada | ●●○ | 1,5 | RA1: c |
| [1.4 Rediseñar un proceso con IA](#práctica-14--rediseñar-un-proceso-con-ia) | Guiada | ●●○ | 1,5 | RA1: d |
| [Tarea del proyecto · Mapa de IA de BiciTuria](#tarea-del-proyecto--mapa-de-ia-de-bicituria) | Proyecto | ●●○ | 1 | RA1: a, b, c, d |
| **Total** | | | **7 h** | |

---

## Práctica 1.1 · Los agentes de BiciTuria

{{< practica num="1.1" tipo="Guiada" duracion="1,5 h" nivel="1" ra="RA1: a" teo="1.1 1.2" entorno="JupyterLab · Python" entrega="cuadernos/p1_1-agentes.ipynb" >}}

{{< teoria "1.1" >}}

#### Objetivo

Identificar los principios fundamentales de los sistemas inteligentes describiendo y programando agentes sencillos.

#### Desarrollo

{{% steps %}}

1. **Datos.** Genera los datos de BiciTuria con `python3 bicituria.py --limpio` y carga `datos/ocupacion.jsonl` (una lectura por estación y hora, ordenadas por estación y fecha).
2. **Fichas REAS.** Escribe la ficha REAS de tres agentes de BiciTuria: el que avisa de estaciones vacías o llenas, el que planifica la ruta de la furgoneta y el asistente de la web. Para cada uno, di qué tipo de entorno tiene (observable, determinista, estático, discreto, uno o varios agentes).
3. **Agente reactivo.** Programa un agente reactivo simple que, para cada lectura, devuelva `avisar: vacía` si quedan menos de 2 bicis, `avisar: llena` si quedan menos de 2 anclajes, y `nada` en otro caso. Cuenta cuántos avisos genera en un año.
4. **Agente con modelo.** Programa una clase `AgenteConModelo` que recuerde qué estaciones tienen ya un aviso abierto y no lo repita hasta que la estación vuelva a la normalidad. Compara el número de avisos con el del agente reactivo. En el aula salieron unos 21 200 frente a unos 6 300.
5. **Principios.** Señala en tu código dónde están la percepción, la representación del conocimiento, el razonamiento y la acción. ¿Qué le faltaría para ser un agente basado en objetivos?

{{% /steps %}}

#### Lista de comprobación

- [ ] Tres fichas REAS con el tipo de entorno.
- [ ] Agente reactivo y recuento de avisos.
- [ ] Agente con modelo y comparación.
- [ ] Los cuatro principios señalados en el código.

---

## Práctica 1.2 · Mapa de aplicaciones de la IA

{{< practica num="1.2" tipo="Guiada" duracion="1,5 h" nivel="1" ra="RA1: b" teo="1.3 1.4" entorno="Navegador · Markdown" entrega="informes/p1_2-aplicaciones.md" >}}

{{< teoria "1.2" >}}

#### Objetivo

Recopilar información sobre los campos donde se aplica la inteligencia artificial, con fuentes fiables.

#### Desarrollo

{{% steps %}}

1. **Reparto.** En grupos, elegid tres sectores distintos de la tabla de la teoría, uno de ellos la movilidad.
2. **Casos.** Para cada sector, busca dos casos reales documentados de uso de IA. Para cada caso anota la empresa u organismo, el problema, la técnica, el resultado medido y la fuente (con fecha). Descarta las fuentes que solo sean publicidad.
3. **Etapa histórica.** Sitúa cada caso en una etapa de la historia de la IA según la técnica que usa.
4. **Puesta en común.** Juntad todos los casos de la clase en una tabla común. ¿Qué técnicas se repiten más? ¿En qué sectores hay más casos con resultados medidos?
5. **Valoración.** Elige el caso que más te haya convencido y el que menos, y explica por qué en cinco líneas cada uno.

{{% /steps %}}

#### Lista de comprobación

- [ ] Seis casos con todos los campos y su fuente.
- [ ] Cada caso situado en su etapa.
- [ ] Tabla común de la clase.
- [ ] Valoración razonada de dos casos.

---

## Práctica 1.3 · Una técnica para cada problema

{{< practica num="1.3" tipo="Guiada" duracion="1,5 h" nivel="2" ra="RA1: c" teo="1.5" entorno="Markdown" entrega="informes/p1_3-tecnicas.md" >}}

{{< teoria "1.3" >}}

#### Objetivo

Identificar las técnicas básicas de la IA y justificar cuál conviene en cada problema.

#### Desarrollo

{{% steps %}}

1. **Problemas.** Para cada uno de estos problemas de BiciTuria, propón una técnica de la tabla de la teoría y justifícala: calcular la ruta más corta de la furgoneta, decidir si una avería necesita taller, decidir cuánta corriente dar a una batería según su temperatura, saber de qué se queja un mensaje, prever cuántos viajes habrá mañana, mover el brazo que cambia baterías.
2. **Reglas o datos.** Para cada problema, responde: ¿podría una persona escribir las reglas? ¿Cambian a menudo? ¿Hay datos para aprender? Rellena una tabla con las tres respuestas.
3. **Combinaciones.** Elige un problema que necesite dos técnicas a la vez (por ejemplo, previsión aprendida más reglas de seguridad) y explica cómo se reparten el trabajo.
4. **Sin IA.** Busca un problema de BiciTuria que alguien podría querer resolver con IA pero que se resuelve mejor con un programa normal. Explica por qué.

{{% /steps %}}

#### Lista de comprobación

- [ ] Técnica justificada para los seis problemas.
- [ ] Tabla «reglas o datos».
- [ ] Un problema con dos técnicas combinadas.
- [ ] Un problema que no necesita IA.

---

## Práctica 1.4 · Rediseñar un proceso con IA

{{< practica num="1.4" tipo="Guiada" duracion="1,5 h" nivel="2" ra="RA1: d" teo="1.6 1.7" entorno="Markdown · Mermaid" entrega="informes/p1_4-proceso.md" >}}

{{< teoria "1.4" >}}

#### Objetivo

Identificar nuevas formas de interacción en los negocios que mejoran la eficiencia operativa, con indicadores medibles.

#### Desarrollo

{{% steps %}}

1. **Proceso actual.** Dibuja en Mermaid cómo gestiona hoy BiciTuria un aviso de avería: llega por la app, el correo o las redes, una persona lo lee, lo clasifica, lo pasa al taller y responde a quien avisó.
2. **Indicadores.** Con `incidencias.csv`, calcula cuántos avisos llegan por canal y por mes. Supón 4 minutos de trabajo por aviso: ¿cuántas horas al año dedica BiciTuria a clasificarlos?
3. **Proceso nuevo.** Rediseña el proceso con dos formas de interacción de la teoría (por ejemplo, conversacional y automatización). Dibuja el nuevo diagrama y marca qué hace la máquina y qué sigue haciendo una persona.
4. **Balance.** Estima la mejora en los indicadores y enumera los costes y riesgos: desarrollo, errores de clasificación, quejas que necesitan una persona, datos personales.
5. **Las siete preguntas.** Responde a las siete preguntas del apartado 7 de la teoría para tu propuesta.

{{% /steps %}}

#### Lista de comprobación

- [ ] Diagrama del proceso actual y del nuevo.
- [ ] Indicadores calculados con los datos.
- [ ] Balance de mejoras, costes y riesgos.
- [ ] Las siete preguntas respondidas.

---

## Tarea del proyecto · Mapa de IA de BiciTuria

{{< practica etiqueta="Proyecto" num="UD01" tipo="Proyecto" duracion="1 h" nivel="2" ra="RA1: a, b, c, d" teo="1.7" entorno="Markdown" entrega="informes/mapa-ia.md" >}}

{{< teoria "1.P" >}}

Redacta en `informes/mapa-ia.md` el mapa de IA de BiciTuria que guiará el resto del módulo. Para cada uno de sus procesos principales (reequilibrado, mantenimiento, atención a la clientela, carga de baterías y gestión de altas) incluye la ficha REAS del agente que lo mejoraría, la técnica propuesta y la unidad del módulo donde la trabajarás, la nueva forma de interacción, el indicador de eficiencia con su valor actual estimado, y un caso real de otro sector que use una técnica parecida, con su fuente. Termina con una prioridad razonada: qué harías primero y por qué.

- [ ] Los cinco procesos con ficha REAS, técnica e indicador.
- [ ] Una forma de interacción nueva para cada proceso.
- [ ] Un caso real de referencia con fuente para cada uno.
- [ ] Prioridades justificadas.
