---
title: "UD04 · Prácticas"
weight: 2
bookToc: true
---

# UD04 · Prácticas

{{< ra "RA4:a,b,c,d" >}}

| Práctica | Tipo | Nivel | Horas | CE principales |
|---|---|---|--:|---|
| [4.1 Robots y sus problemas](#práctica-41--robots-y-sus-problemas) | Investigación | ●○○ | 1 | RA4: a, b |
| [4.2 Cinemática directa de un brazo plano](#práctica-42--cinemática-directa-de-un-brazo-plano) | Guiada | ●●○ | 1,5 | RA4: a |
| [4.3 Cinemática inversa y alcance](#práctica-43--cinemática-inversa-y-alcance) | Guiada | ●●○ | 1,5 | RA4: a, b |
| [4.4 Trayectorias y control PID](#práctica-44--trayectorias-y-control-pid) | Guiada | ●●● | 2 | RA4: a, b |
| [4.5 Formas de programar un robot](#práctica-45--formas-de-programar-un-robot) | Análisis | ●●○ | 1 | RA4: c |
| [4.6 Diseñar la célula de baterías](#práctica-46--diseñar-la-célula-de-baterías) | Cooperativa | ●●● | 1 | RA4: d |
| [Tarea del proyecto · La célula de cambio de baterías](#tarea-del-proyecto--la-célula-de-cambio-de-baterías) | Proyecto | ●●● | 1 | RA4: a, b, c, d |
| **Total** | | | **9 h** | |

---

## Práctica 4.1 · Robots y sus problemas

{{< practica num="4.1" tipo="Investigación" duracion="1 h" nivel="1" ra="RA4: a, b" teo="4.1 4.2" entorno="Navegador · Markdown" entrega="informes/p4_1-robots.md" >}}

{{< teoria "4.1" >}}

#### Objetivo

Recopilar los problemas del modelado y del control cinemático de los robots manipuladores a partir de robots reales.

#### Desarrollo

{{% steps %}}

1. **Fichas.** Busca la hoja técnica de tres robots reales de tipos distintos (por ejemplo, un SCARA, un articulado de seis ejes y un cobot). Anota grados de libertad, alcance, carga útil, repetibilidad y velocidad.
2. **Aplicación.** Para cada uno, describe una aplicación real documentada y qué característica de la ficha la hace adecuada.
3. **Problemas.** Haz una lista de los problemas cinemáticos que aparecen en esas aplicaciones: llegar a un punto, varias soluciones, límites de las articulaciones, singularidades, obstáculos, precisión.
4. **Soluciones.** Para cada problema, anota cómo lo resuelven los fabricantes o los programas (cinemática inversa numérica, planificadores, calibración…).

{{% /steps %}}

#### Lista de comprobación

- [ ] Tres fichas técnicas comparadas.
- [ ] Una aplicación justificada por robot.
- [ ] Lista de problemas cinemáticos con su solución.

---

## Práctica 4.2 · Cinemática directa de un brazo plano

{{< practica num="4.2" tipo="Guiada" duracion="1,5 h" nivel="2" ra="RA4: a" teo="4.2 4.3" entorno="JupyterLab · NumPy · Matplotlib" entrega="cuadernos/p4_2-directa.ipynb" >}}

{{< teoria "4.2" >}}

#### Objetivo

Modelar un brazo de dos articulaciones y calcular su cinemática directa y su espacio de trabajo.

#### Desarrollo

{{% steps %}}

1. **Función.** Programa `directa(q1, q2)` con L1 = 0,40 m y L2 = 0,30 m. Comprueba que con 20° y 60° la pinza queda en (0,428; 0,432).
2. **Dibujo.** Programa `dibujar(q1, q2)` que pinte con Matplotlib la base, los dos eslabones y la pinza. Dibuja cuatro posturas distintas.
3. **Espacio de trabajo.** Genera 5 000 parejas de ángulos al azar con los límites q1 ∈ [−90°, 90°] y q2 ∈ [−150°, 150°] y dibuja la nube de puntos que alcanza la pinza. ¿Qué forma tiene? ¿Por qué no es un anillo completo?
4. **Límites.** Cambia los límites de q2 a [0°, 150°] y repite. ¿Qué zona deja de alcanzar?
5. **Precisión.** Si el encoder de cada motor tiene un error de 0,1°, ¿cuánto se mueve la pinza en el peor caso con el brazo estirado? Calcúlalo sumando 0,1° a cada ángulo.

{{% /steps %}}

#### Lista de comprobación

- [ ] `directa` comprobada con el ejemplo.
- [ ] Cuatro posturas dibujadas.
- [ ] Espacio de trabajo con dos juegos de límites.
- [ ] Error de posición por el encoder calculado.

---

## Práctica 4.3 · Cinemática inversa y alcance

{{< practica num="4.3" tipo="Guiada" duracion="1,5 h" nivel="2" ra="RA4: a, b" teo="4.3" entorno="JupyterLab · NumPy" entrega="cuadernos/p4_3-inversa.ipynb" >}}

{{< teoria "4.3" >}}

#### Objetivo

Resolver la cinemática inversa del brazo, tratar sus casos difíciles y detectar las singularidades.

#### Desarrollo

{{% steps %}}

1. **Función.** Programa `inversa(x, y, codo)` con el teorema del coseno. Comprueba las dos soluciones para (0,5; 0,2) pasándolas por `directa`.
2. **Fuera de alcance.** Prueba con (0,8; 0) y con (0,05; 0). Explica por qué no tienen solución.
3. **Elegir solución.** Programa `mejor_solucion(x, y, q_actual)` que devuelva la solución que respete los límites de la práctica 4.2 y esté más cerca de la postura actual.
4. **Singularidades.** El determinante de la jacobiana de este brazo vale `L1 * L2 * sin(q2)`. Calcúlalo a lo largo de una línea recta de (0,2; 0) a (0,69; 0). ¿Dónde se acerca a cero? ¿Qué le pasa ahí a la velocidad de los motores si la pinza avanza a velocidad constante?
5. **Recorrido.** Mueve la pinza por diez puntos en línea recta entre (0,3; 0,3) y (0,5; −0,1) y dibuja las posturas. Comprueba que no salta de codo arriba a codo abajo.

{{% /steps %}}

#### Lista de comprobación

- [ ] Inversa comprobada con la directa.
- [ ] Casos sin solución explicados.
- [ ] Elección de solución por límites y cercanía.
- [ ] Singularidad localizada y explicada.
- [ ] Recorrido de diez puntos sin saltos.

---

## Práctica 4.4 · Trayectorias y control PID

{{< practica num="4.4" tipo="Guiada" duracion="2 h" nivel="3" ra="RA4: a, b" teo="4.4" entorno="JupyterLab · NumPy · Matplotlib" entrega="cuadernos/p4_4-control.ipynb" >}}

{{< teoria "4.4" >}}

#### Objetivo

Buscar soluciones al control de movimiento de una articulación con trayectorias suaves y un controlador PID.

#### Desarrollo

{{% steps %}}

1. **Trayectoria cúbica.** Programa `cubica` y dibuja posición, velocidad y aceleración para ir de 0° a 90° en 2 s. Compárala con un movimiento a velocidad constante. ¿Dónde está el tirón?
2. **Simulador.** Copia la función `simular` de la teoría y haz que devuelva también la lista de ángulos. Dibuja la respuesta de un controlador P, un PD y un PID.
3. **Tabla.** Reproduce la tabla de la teoría y añade el tiempo que tarda en quedarse a menos del 2 % de los 90°.
4. **Sintonía.** Con carga de 0,5 N·m, busca valores de kp, ki y kd que cumplan a la vez: sobreoscilación menor de 5° y error final menor de 0,5° a los 3 s. Explica el método que has seguido.
5. **Seguir la trayectoria.** Cambia la referencia fija por la trayectoria cúbica y mide el error máximo durante el movimiento con tus valores.

{{% /steps %}}

#### Lista de comprobación

- [ ] Trayectoria cúbica comparada con velocidad constante.
- [ ] Respuestas P, PD y PID dibujadas.
- [ ] Tabla con tiempo de establecimiento.
- [ ] Sintonía que cumple las dos condiciones.
- [ ] Error al seguir la trayectoria.

---

## Práctica 4.5 · Formas de programar un robot

{{< practica num="4.5" tipo="Análisis" duracion="1 h" nivel="2" ra="RA4: c" teo="4.5" entorno="Navegador · Python" entrega="informes/p4_5-programar.md" >}}

{{< teoria "4.5" >}}

#### Objetivo

Valorar las características de la programación guiada, textual y fuera de línea, y de entornos como ROS 2.

#### Desarrollo

{{% steps %}}

1. **Vídeos y manuales.** Busca un vídeo o manual oficial de cada técnica: guiado con consola, guiado a mano de un cobot, un programa en el lenguaje de un fabricante y una simulación fuera de línea.
2. **Un programa textual.** Escribe en Python, usando tus funciones `inversa` y `cubica`, el programa de cambio de batería como una secuencia de puntos con nombre (`aproximar`, `coger`, `retirar`, `cargador`…). Cada movimiento debe comprobar que el punto es alcanzable.
3. **ROS 2 (opcional).** Si el aula tiene Docker, arranca la imagen oficial `ros:jazzy` y ejecuta el nodo de la teoría. Escucha el tema con `ros2 topic echo /celula/estado`.
4. **Tabla.** Compara las técnicas en tiempo de programación, parada de producción, facilidad de cambio, conocimientos necesarios y riesgo de choque.

{{% /steps %}}

#### Lista de comprobación

- [ ] Una fuente oficial por técnica.
- [ ] Programa por puntos con comprobación de alcance.
- [ ] Nodo de ROS 2 ejecutado (opcional).
- [ ] Tabla comparativa razonada.

---

## Práctica 4.6 · Diseñar la célula de baterías

{{< practica num="4.6" tipo="Cooperativa" duracion="1 h" nivel="3" ra="RA4: d" teo="4.6" entorno="Markdown · hoja de cálculo" entrega="informes/p4_6-diseno.md" >}}

{{< teoria "4.6" >}}

#### Objetivo

Evaluar opciones de diseño e implementación de la estación de cambio de baterías.

#### Desarrollo

{{% steps %}}

1. **Requisitos.** En grupos, completad la lista de requisitos de la célula: tarea, tiempo, carga, entorno (en la calle, lluvia, vandalismo), seguridad y presupuesto.
2. **Opciones.** Proponed tres diseños con distinto tipo de robot, herramienta y sensores.
3. **Matriz.** Acordad los pesos de los criterios y puntuad cada diseño. Calculad el total en una hoja de cálculo.
4. **Sensibilidad.** Cambiad los pesos dos veces (más coste, más seguridad) y comprobad si cambia el ganador.
5. **Riesgos.** Para el diseño elegido, listad tres fallos posibles (la batería se cae, una persona mete la mano, se va la luz) y la medida para cada uno.

{{% /steps %}}

#### Lista de comprobación

- [ ] Requisitos completos.
- [ ] Tres diseños descritos.
- [ ] Matriz ponderada y análisis de sensibilidad.
- [ ] Tres riesgos con su medida.

---

## Tarea del proyecto · La célula de cambio de baterías

{{< practica etiqueta="Proyecto" num="UD04" tipo="Proyecto" duracion="1 h" nivel="3" ra="RA4: a, b, c, d" teo="4.1 4.6" entorno="Python · Markdown" entrega="proyecto/celula/" >}}

{{< teoria "4.P" >}}

#### Objetivo

Documentar y simular la célula robotizada que propones a BiciTuria.

#### Desarrollo

{{% steps %}}

1. **Simulación.** Crea `celula.py` que simule el ciclo completo de cambio de batería con tu programa por puntos, tus trayectorias y tu PID, y que mida el tiempo total. ¿Cumple los 90 s?
2. **Animación.** Guarda una animación o una tira de imágenes de las posturas del brazo durante el ciclo.
3. **Memoria.** Escribe `celula.md` con el diseño elegido, la matriz de decisión, la forma de programarlo y los riesgos con sus medidas.

{{% /steps %}}

#### Lista de comprobación

- [ ] Ciclo simulado y tiempo total medido.
- [ ] Animación o tira de posturas.
- [ ] Memoria del diseño completa.
