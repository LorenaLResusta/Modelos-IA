---
title: "Modelos de inteligencia artificial"
weight: 1
bookToc: true
---

# Modelos de inteligencia artificial

> [!NOTE]
> **Este módulo pertenece al curso de especialización** **Inteligencia artificial y big data** ([RD 279/2021](https://www.boe.es/buscar/act.php?id=BOE-A-2021-7686)). No confundir con los otros dos cursos de IA: los tienes [más abajo](#los-cursos-de-especialización).

Apuntes y prácticas del módulo **5071 · Modelos de inteligencia artificial**, del curso de especialización de grado superior **Inteligencia artificial y big data** (familia profesional Informática y Comunicaciones), establecido por el [Real Decreto 279/2021](https://www.boe.es/buscar/act.php?id=BOE-A-2021-7686). 90 horas en la Comunitat Valenciana (Decreto 95/2026), 4 ECTS. Curso **2026/27**.

Hay mucha inteligencia artificial que no aprende de datos: la que busca rutas, la que razona con reglas escritas por personas expertas, la que decide con conceptos imprecisos o la que controla el brazo de un robot. Este módulo recorre esas familias de modelos, el procesamiento del lenguaje natural y el marco legal y ético de la IA. Lo aprendes programando en Python, con los datos de BiciTuria.

| Característica | Valor |
|---|---|
| **Duración** | **90 horas** · 36 h de teoría y 54 h de prácticas (40 h en el BOE) |
| **Resultados de aprendizaje** | 6 (RA1 a RA6). Consulta la [guía](/guia/ra-ce/) |
| **Acceso al curso** | Técnico Superior en ASIR, DAM, DAW y otros títulos de la familia |
| **Profesorado** | Informática |
| **Lenguaje y herramientas** | Python 3.12 · uv · JupyterLab · NetworkX · scikit-fuzzy · pgmpy · spaCy |
| **Proyecto común** | [BiciTuria](/guia/proyecto/), un servicio ficticio de bicicleta compartida con datos sintéticos |

> [!NOTE]
> Se da por sabido programar en Python básico: variables, funciones, listas y diccionarios. El [entorno](/guia/entorno/) incluye un repaso exprés. El [portal de FP](https://lorenalresusta.github.io/FP/) reúne todas las asignaturas y cursos.

## El hilo del módulo

```mermaid
flowchart LR
    A[Sistemas inteligentes<br/>agentes y aplicaciones · UD01] --> B[Resolver problemas<br/>búsqueda, reglas<br/>y lógica difusa · UD02]
    B --> C[Lenguaje natural<br/>lingüística y PLN · UD03]
    B --> D[Robótica<br/>cinemática y control · UD04]
    B --> E[Sistemas expertos<br/>y control inteligente · UD05]
    C --> F[Ética y ley<br/>RGPD, Reglamento IA<br/>y sesgos · UD06]
    D --> F
    E --> F
```

## Unidades didácticas

<div class="sad-cards">
  <div class="sad-card"><span class="sad-card-ra">RA1 · 12 h</span><h3>UD01 · Sistemas inteligentes en la empresa</h3><p>Qué hace inteligente a un sistema, agentes y entornos, campos de aplicación, las técnicas básicas de la IA y las nuevas formas de interacción que mejoran la eficiencia de una empresa.</p><div class="sad-card-links"><a href="ud01-sistemas-inteligentes/ud01-teoria/">Teoría</a> · <a href="ud01-sistemas-inteligentes/ud01-practicas/">Prácticas</a> · <a href="ud01-sistemas-inteligentes/ud01-juego/">Juego</a></div></div>
  <div class="sad-card"><span class="sad-card-ra">RA2 · 18 h</span><h3>UD02 · Modelos para resolver problemas</h3><p>Requisitos de un sistema de resolución de problemas, búsqueda en espacios de estados (anchura, coste uniforme, A*), automatización de tareas, sistemas basados en reglas y razonamiento impreciso con lógica difusa y probabilidad.</p><div class="sad-card-links"><a href="ud02-resolver-problemas/ud02-teoria/">Teoría</a> · <a href="ud02-resolver-problemas/ud02-practicas/">Prácticas</a> · <a href="ud02-resolver-problemas/ud02-juego/">Juego</a></div></div>
  <div class="sad-card"><span class="sad-card-ra">RA3 · 15 h</span><h3>UD03 · Procesamiento del lenguaje natural</h3><p>Qué es el PLN y sus niveles de análisis, el papel de la lingüística y de los lingüistas, técnicas de reglas, estadísticas y neuronales, potencial y límites, y un sistema de PLN para una tarea concreta.</p><div class="sad-card-links"><a href="ud03-lenguaje-natural/ud03-teoria/">Teoría</a> · <a href="ud03-lenguaje-natural/ud03-practicas/">Prácticas</a> · <a href="ud03-lenguaje-natural/ud03-juego/">Juego</a></div></div>
  <div class="sad-card"><span class="sad-card-ra">RA4 · 15 h</span><h3>UD04 · Sistemas robotizados</h3><p>Métodos y aplicaciones de la robótica, modelado y control cinemático de robots manipuladores (cinemática directa e inversa), control de movimiento, programación de robots y diseño de un sistema robotizado.</p><div class="sad-card-links"><a href="ud04-robotica/ud04-teoria/">Teoría</a> · <a href="ud04-robotica/ud04-practicas/">Prácticas</a> · <a href="ud04-robotica/ud04-juego/">Juego</a></div></div>
  <div class="sad-card"><span class="sad-card-ra">RA5 · 15 h</span><h3>UD05 · Sistemas expertos y control inteligente</h3><p>Estructura y dinámica de un sistema experto, representar y simular el comportamiento de un sistema, cómo influyen sus características, estrategias de control y controladores inteligentes (difusos) frente a los clásicos.</p><div class="sad-card-links"><a href="ud05-sistemas-expertos/ud05-teoria/">Teoría</a> · <a href="ud05-sistemas-expertos/ud05-practicas/">Prácticas</a> · <a href="ud05-sistemas-expertos/ud05-juego/">Juego</a></div></div>
  <div class="sad-card"><span class="sad-card-ra">RA6 · 15 h</span><h3>UD06 · Principios legales y éticos de la IA</h3><p>Deontología profesional, riesgos legales y éticos, privacidad y RGPD, Reglamento europeo de IA, seguridad desde el diseño frente a errores y ataques, privacidad desde el diseño y sesgos de género en IA y big data.</p><div class="sad-card-links"><a href="ud06-etica-y-ley/ud06-teoria/">Teoría</a> · <a href="ud06-etica-y-ley/ud06-practicas/">Prácticas</a> · <a href="ud06-etica-y-ley/ud06-juego/">Juego</a></div></div>
</div>

## Tu progreso

Cada unidad tiene un **juego** con tres retos: quiz, parejas y caza de errores. Complétalos para ganar su medalla y subir de nivel. Las marcas se guardan solo en este navegador.

{{< progreso >}}

## Relación entre unidades y resultados de aprendizaje

| Unidad | RA1 | RA2 | RA3 | RA4 | RA5 | RA6 | Horas |
|---|:-:|:-:|:-:|:-:|:-:|:-:|--:|
| UD01 · Sistemas inteligentes en la empresa | ● |  |  |  |  |  | 12 |
| UD02 · Modelos para resolver problemas |  | ● |  |  |  |  | 18 |
| UD03 · Procesamiento del lenguaje natural |  |  | ● |  |  |  | 15 |
| UD04 · Sistemas robotizados |  |  |  | ● |  |  | 15 |
| UD05 · Sistemas expertos y control inteligente |  |  |  |  | ● |  | 15 |
| UD06 · Principios legales y éticos de la IA |  |  |  |  |  | ● | 15 |

## Los cursos de especialización

Este módulo abre el curso de **Inteligencia artificial y big data**: presenta las familias de modelos de IA que no aprenden de datos (búsqueda, reglas, lógica difusa, control) y el marco legal y ético. En [Sistemas de aprendizaje automático](https://lorenalresusta.github.io/Sistemas-AA/) aprenderás a entrenar modelos y en [Programación de inteligencia artificial](https://lorenalresusta.github.io/Programacion-IA/) los convertirás en aplicaciones.

Hay **tres cursos de especialización** relacionados con la inteligencia artificial. Son títulos distintos, cada uno con su real decreto, y se pueden cursar por separado. Este sitio forma parte de una serie de apuntes que cubre **solo los módulos que imparte el profesorado de Informática**.

| Curso de especialización | Real decreto | Familia profesional | Horas | ¿Incluye este módulo? |
|---|---|---|--:|:-:|
| Aprendizaje automático: gestión de datos y entrenamiento | [RD 183/2026](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-5869) | Inteligencia Artificial y Data | 800 | No |
| Aprendizaje automático: instalación, despliegue y explotación de sistemas | [RD 184/2026](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-5870) | Inteligencia Artificial y Data | 540 | No |
| Inteligencia artificial y big data | [RD 279/2021](https://www.boe.es/buscar/act.php?id=BOE-A-2021-7686) | Informática y Comunicaciones | 600 | **Sí** |

Las horas son las del real decreto, con la formación en empresa incluida.

### Aprendizaje automático: gestión de datos y entrenamiento

[RD 183/2026](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-5869), 800 h en total.

| Código | Módulo | Horas | Apuntes |
|---|---|--:|---|
| 5144 | Inteligencia artificial y aprendizaje automático | 45 | [abrir](https://lorenalresusta.github.io/IA-Aprendizaje-Automatico/) |
| 5104 | Extracción, transformación y carga de datos desde fuentes múltiples | 115 | [abrir](https://lorenalresusta.github.io/ETL-Datos/) |
| 5109 | Depuración, limpieza y clasificación de datos | 75 | [abrir](https://lorenalresusta.github.io/Depuracion-Datos/) |
| 5134 | Diseño y evaluación de modelos basados en aprendizaje automático | 75 | [abrir](https://lorenalresusta.github.io/Modelos-AA/) |
| 5149 | Desarrollo de componentes software para sistemas de aprendizaje automático | 90 | [abrir](https://lorenalresusta.github.io/Componentes-AA/) |

### Aprendizaje automático: instalación, despliegue y explotación de sistemas

[RD 184/2026](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-5870), 540 h en total.

| Código | Módulo | Horas | Apuntes |
|---|---|--:|---|
| 5144 | Inteligencia artificial y aprendizaje automático | 45 | [abrir](https://lorenalresusta.github.io/IA-Aprendizaje-Automatico/) |
| 5170 | Instalación y mantenimiento de sistemas de aprendizaje automático | 65 | sin apuntes (Sistemas y Aplicaciones Informáticas) |
| 5171 | Despliegue de sistemas de aprendizaje automático | 70 | sin apuntes (Sistemas y Aplicaciones Informáticas) |
| 5172 | Explotación de servicios de procesamiento y analítica de datos | 90 | [abrir](https://lorenalresusta.github.io/Analitica-Datos/) |

### Inteligencia artificial y big data

[RD 279/2021](https://www.boe.es/buscar/act.php?id=BOE-A-2021-7686), 600 h en total (en la Comunitat Valenciana, el Decreto 95/2026 amplía los módulos a 90, 90, 210, 90 y 120 horas).

| Código | Módulo | Horas | Apuntes |
|---|---|--:|---|
| 5071 | Modelos de inteligencia artificial | 40 | **estás aquí** |
| 5072 | Sistemas de aprendizaje automático | 50 | [abrir](https://lorenalresusta.github.io/Sistemas-AA/) |
| 5073 | Programación de inteligencia artificial | 110 | [abrir](https://lorenalresusta.github.io/Programacion-IA/) |
| 5074 | Sistemas de big data | 55 | sin apuntes (Sistemas y Aplicaciones Informáticas) |
| 5075 | Big data aplicado | 75 | sin apuntes (Sistemas y Aplicaciones Informáticas) |

