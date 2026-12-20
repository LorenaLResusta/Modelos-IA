---
title: "UD05 · Prácticas"
weight: 2
bookToc: true
---

# UD05 · Prácticas

{{< ra "RA5:a,b,c,d,e" >}}

| Práctica | Tipo | Nivel | Horas | CE principales |
|---|---|---|--:|---|
| [5.1 Un sistema experto de diagnóstico](#práctica-51--un-sistema-experto-de-diagnóstico) | Guiada | ●●○ | 2 | RA5: a |
| [5.2 Ingeniería del conocimiento](#práctica-52--ingeniería-del-conocimiento) | Cooperativa | ●●○ | 1,5 | RA5: a |
| [5.3 Simular la carga de una batería](#práctica-53--simular-la-carga-de-una-batería) | Guiada | ●●○ | 1,5 | RA5: b |
| [5.4 Cómo influyen los parámetros](#práctica-54--cómo-influyen-los-parámetros) | Guiada | ●●○ | 1 | RA5: c |
| [5.5 Especificar y controlar](#práctica-55--especificar-y-controlar) | Guiada | ●●● | 1 | RA5: d |
| [5.6 Controlador difuso frente a PID](#práctica-56--controlador-difuso-frente-a-pid) | Análisis | ●●● | 1 | RA5: e |
| [Tarea del proyecto · El experto en averías y la carga de baterías](#tarea-del-proyecto--el-experto-en-averías-y-la-carga-de-baterías) | Proyecto | ●●● | 1 | RA5: a, b, c, d, e |
| **Total** | | | **9 h** | |

---

## Práctica 5.1 · Un sistema experto de diagnóstico

{{< practica num="5.1" tipo="Guiada" duracion="2 h" nivel="2" ra="RA5: a" teo="5.1 5.2" entorno="JupyterLab · Python" entrega="cuadernos/p5_1-experto.ipynb" >}}

{{< teoria "5.1" >}}

#### Objetivo

Describir la estructura y la dinámica de un sistema experto programando uno de diagnóstico de bicis.

#### Desarrollo

{{% steps %}}

1. **Motor.** Copia las reglas, `inferir` y `como` de la teoría. Prueba tres casos y comprueba la acción recomendada.
2. **Ampliar.** Añade al menos seis reglas nuevas para otras averías (frenos, cadena, luces), sacadas de las categorías de `datos/incidencias.csv`. Alguna debe necesitar dos pasos de razonamiento.
3. **Preguntar.** Programa `preguntar(objetivo)`: encadenamiento hacia atrás que, cuando le falta un hecho que nadie ha deducido, se lo pregunta a la persona (`input`) con un sí o no.
4. **Por qué.** Si la persona responde `¿por qué?` a una pregunta, el sistema debe mostrar la regla que está intentando demostrar.
5. **Estructura.** Haz un esquema de tu programa señalando la base de conocimiento, la base de hechos, el motor, la explicación y la interfaz.

{{% /steps %}}

#### Lista de comprobación

- [ ] Motor funcionando con tres casos.
- [ ] Seis reglas nuevas, alguna en dos pasos.
- [ ] Encadenamiento hacia atrás con preguntas.
- [ ] Respuesta a «¿por qué?».
- [ ] Esquema de la estructura.

---

## Práctica 5.2 · Ingeniería del conocimiento

{{< practica num="5.2" tipo="Cooperativa" duracion="1,5 h" nivel="2" ra="RA5: a" teo="5.2" entorno="Markdown · Python" entrega="informes/p5_2-conocimiento.md" >}}

{{< teoria "5.2" >}}

#### Objetivo

Adquirir conocimiento de una persona experta, escribirlo como reglas y validarlo.

#### Desarrollo

{{% steps %}}

1. **Entrevista.** Por parejas, una persona hace de experta en un tema que conozca bien (arreglar un pinchazo, diagnosticar por qué no hay internet en casa…) y la otra la entrevista durante 15 minutos para sacar reglas. Después, cambiad.
2. **Reglas.** Escribe las reglas obtenidas en el formato del sistema de la práctica 5.1 y cárgalas en tu motor.
3. **Validación.** La persona experta propone cinco casos nuevos con su solución. ¿Cuántos resuelve bien el sistema? ¿Qué faltaba?
4. **Reflexión.** Anota qué conocimiento fue difícil de explicar con palabras, qué reglas se contradecían y cuánto tiempo costaría mantener el sistema con cien reglas.

{{% /steps %}}

#### Lista de comprobación

- [ ] Reglas obtenidas de la entrevista.
- [ ] Reglas cargadas en el motor.
- [ ] Validación con cinco casos.
- [ ] Reflexión sobre la adquisición del conocimiento.

---

## Práctica 5.3 · Simular la carga de una batería

{{< practica num="5.3" tipo="Guiada" duracion="1,5 h" nivel="2" ra="RA5: b" teo="5.3" entorno="JupyterLab · NumPy · Matplotlib" entrega="cuadernos/p5_3-simular.ipynb" >}}

{{< teoria "5.3" >}}

#### Objetivo

Representar un sistema dinámico con sus variables de estado y simular su comportamiento.

#### Desarrollo

{{% steps %}}

1. **Modelo.** Descarga `carga.py` y localiza las variables de estado, la entrada, la perturbación y las dos ecuaciones.
2. **Gráficas.** Usa el historial que devuelve `simular` para dibujar el estado de carga, la temperatura y la corriente frente al tiempo con 10 A y con 20 A fijos.
3. **Paso de simulación.** Repite con `DT = 10` y `DT = 60`. ¿Cambian los resultados? ¿A partir de qué paso deja de ser fiable?
4. **Otro sistema.** Representa y simula con el mismo método un sistema de otro ámbito: el número de bicis de una estación que recibe y pierde bicis cada hora según `ocupacion.jsonl`, o la temperatura de un aula con la calefacción encendida. Indica sus variables de estado, entradas y ecuaciones.

{{% /steps %}}

#### Lista de comprobación

- [ ] Elementos del modelo identificados.
- [ ] Tres gráficas con dos corrientes.
- [ ] Efecto del paso de simulación.
- [ ] Un segundo sistema modelado y simulado.

---

## Práctica 5.4 · Cómo influyen los parámetros

{{< practica num="5.4" tipo="Guiada" duracion="1 h" nivel="2" ra="RA5: c" teo="5.4" entorno="JupyterLab" entrega="cuadernos/p5_4-parametros.ipynb" >}}

{{< teoria "5.4" >}}

#### Objetivo

Razonar cómo cambia el comportamiento del sistema al variar sus características.

#### Desarrollo

{{% steps %}}

1. **Constante de tiempo.** Con 20 A fijos, dibuja la temperatura para CT = 200, 400 y 800. Mide en cada caso el tiempo hasta el 63 % de la subida final y compáralo con CT / H.
2. **Resistencia.** Una batería vieja tiene más resistencia interna. Repite con R = 0,05, 0,08 y 0,12 Ω. ¿Qué corriente fija máxima podrías usar en cada caso sin pasar de 42 °C a 38 °C de ambiente? Calcúlalo con la fórmula y compruébalo simulando.
3. **Ambiente.** Simula 20 A fijos con temperaturas ambiente de 0 a 40 °C cada 5 °C y dibuja la temperatura máxima. ¿A partir de qué ambiente deja de ser seguro?
4. **Conclusión.** Resume en una tabla qué parámetro afecta a la velocidad de respuesta y cuál al valor final.

{{% /steps %}}

#### Lista de comprobación

- [ ] Tres constantes de tiempo comparadas con CT / H.
- [ ] Corriente máxima segura para tres resistencias.
- [ ] Curva de temperatura máxima frente a ambiente.
- [ ] Tabla de conclusiones.

---

## Práctica 5.5 · Especificar y controlar

{{< practica num="5.5" tipo="Guiada" duracion="1 h" nivel="3" ra="RA5: d" teo="5.5" entorno="JupyterLab" entrega="cuadernos/p5_5-control.ipynb" >}}

{{< teoria "5.5" >}}

#### Objetivo

Definir los objetivos y especificaciones de la respuesta y desarrollar estrategias de control que los cumplan.

#### Desarrollo

{{% steps %}}

1. **Especificaciones.** Escribe el objetivo y al menos tres especificaciones medibles para el cargador (tiempo, temperatura máxima, cambios de corriente).
2. **Métricas.** Programa una función que, a partir del historial, calcule tiempo de carga, temperatura máxima, minutos por encima de 42 °C y número de cambios bruscos de corriente (más de 5 A en un segundo).
3. **Todo o nada.** Prueba la histéresis 40-44 °C y otras dos (41-43, 38-42). ¿Cuál cumple tus especificaciones a 38 °C?
4. **PID.** Prueba tres juegos de ganancias del PID y quita el límite de la integral en uno de ellos. ¿Qué pasa? Explica el efecto *windup*.

{{% /steps %}}

#### Lista de comprobación

- [ ] Objetivo y especificaciones medibles.
- [ ] Función de métricas.
- [ ] Tres histéresis comparadas.
- [ ] Tres PID comparados y *windup* explicado.

---

## Práctica 5.6 · Controlador difuso frente a PID

{{< practica num="5.6" tipo="Análisis" duracion="1 h" nivel="3" ra="RA5: e" teo="5.6" entorno="JupyterLab · scikit-fuzzy" entrega="cuadernos/p5_6-difuso.ipynb" >}}

{{< teoria "5.6" >}}

#### Objetivo

Relacionar el diseño de un controlador inteligente con el comportamiento del sistema.

#### Desarrollo

{{% steps %}}

1. **Superficie.** Dibuja la superficie de control del difuso: la corriente que decide para cada temperatura (20-50 °C) y cada carga (0-1).
2. **Comparación.** Con tu función de métricas, compara todo o nada, PID y difuso a 10, 25 y 38 °C. Haz una tabla.
3. **Rediseño.** Añade una entrada nueva al difuso: la **velocidad** a la que sube la temperatura (°C por minuto), con reglas como «si está tibia y sube rápido, poca corriente». ¿Mejora los resultados?
4. **Robustez.** Simula una batería vieja (R = 0,10 Ω) con el PID y con el difuso sin volver a ajustarlos. ¿Cuál cumple mejor las especificaciones?

{{% /steps %}}

#### Lista de comprobación

- [ ] Superficie de control dibujada.
- [ ] Tabla de tres controladores en tres ambientes.
- [ ] Difuso con la velocidad de subida.
- [ ] Prueba de robustez con una batería vieja.

---

## Tarea del proyecto · El experto en averías y la carga de baterías

{{< practica etiqueta="Proyecto" num="UD05" tipo="Proyecto" duracion="1 h" nivel="3" ra="RA5: a, b, c, d, e" teo="5.1 5.6" entorno="Python" entrega="proyecto/experto/" >}}

{{< teoria "5.P" >}}

#### Objetivo

Entregar a BiciTuria el sistema experto del taller y la recomendación de controlador para los cargadores.

#### Desarrollo

{{% steps %}}

1. **Experto.** Guarda en `proyecto/experto/` tu sistema experto con las reglas en un fichero aparte (`reglas.json`) para que el taller las pueda editar sin tocar el código.
2. **Casos.** Añade un fichero de casos de prueba con su diagnóstico esperado y un programa que los compruebe todos.
3. **Cargador.** Escribe `cargador.md` con las especificaciones, la tabla comparativa de controladores y tu recomendación justificada.

{{% /steps %}}

#### Lista de comprobación

- [ ] Reglas en un fichero editable.
- [ ] Casos de prueba automáticos.
- [ ] Recomendación de controlador justificada.
