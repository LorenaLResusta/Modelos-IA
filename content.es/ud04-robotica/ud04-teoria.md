---
title: "UD04 · Teoría"
weight: 1
bookToc: true
---

# UD04 · Sistemas robotizados

## Resumen del tema

BiciTuria quiere una **estación automática de cambio de baterías**: la bici eléctrica entra en un hueco, un brazo robótico saca la batería gastada, la deja en el cargador y coloca una cargada. Un robot es un sistema inteligente con cuerpo: percibe, decide y se mueve en el mundo físico, y por eso tiene problemas que no tiene un programa: dónde está su pinza, cómo llegar a un punto sin chocar, cómo frenar a tiempo. En esta unidad conoces los tipos de robots, modelas un brazo de dos articulaciones, resuelves su **cinemática directa e inversa**, lo controlas con un **PID**, comparas las formas de programar robots y evalúas opciones para diseñar la célula de baterías.

{{< ra "RA4:a,b,c,d" >}}

> [!TIP]
> **Desde cero.** Tu brazo tiene hombro y codo. Si alguien te dice «gira el hombro 20 grados y el codo 60», sabes dónde acabará tu mano: es la **cinemática directa**. Si te dicen «coge esa taza», tienes que calcular cuánto girar cada articulación: es la **cinemática inversa**, más difícil, porque puede haber dos formas de llegar (con el codo hacia arriba o hacia abajo) o ninguna, si la taza está demasiado lejos.

### Objetivos de aprendizaje

- Recopilar los problemas del modelado y del control cinemático en robots manipuladores.
- Buscar soluciones a esos problemas: cinemática inversa, trayectorias y control.
- Valorar las técnicas de programación de robots y de sistemas robotizados.
- Evaluar opciones de diseño e implementación de un sistema robotizado.

---

## 1. Robots: tipos y aplicaciones

Un **robot** es una máquina programable que percibe su entorno con sensores y actúa sobre él con actuadores, con cierto grado de autonomía. Los más extendidos son los **{{< g "robot_manipulador" "robots manipuladores" >}}** (brazos) de la industria, pero cada vez hay más robots móviles y de servicio.

| Tipo | Cómo es | Aplicaciones típicas |
|---|---|---|
| Cartesiano | Se mueve en líneas rectas por tres ejes X, Y, Z | Impresoras 3D, almacenes, coger y dejar piezas |
| SCARA | Dos articulaciones que giran en horizontal y un eje vertical | Montaje rápido de piezas pequeñas, electrónica |
| Articulado | Seis articulaciones como un brazo humano | Soldadura, pintura, automoción |
| Paralelo (delta) | Tres brazos unidos en una plataforma | Envasado muy rápido de alimentos |
| Colaborativo (cobot) | Articulado, ligero, con sensores de fuerza | Trabajar al lado de personas sin vallas |
| Móvil (AGV, AMR) | Plataforma con ruedas que navega sola | Transporte en almacenes y hospitales |

Cada aplicación tiene sus exigencias: **precisión** (cuánto se acerca al punto pedido), **repetibilidad** (si vuelve siempre al mismo sitio), **carga útil**, **velocidad**, **alcance** y **seguridad** para las personas cercanas.

{{< practicas "4.1" >}}

## 2. Modelar un robot manipulador

Un manipulador es una cadena de **eslabones** unidos por **articulaciones**. Cada articulación puede ser de **rotación** (gira) o **prismática** (se desliza). El número de movimientos independientes es el número de **{{< g "grados_libertad" "grados de libertad" >}}**: para colocar un objeto en cualquier posición y con cualquier orientación en el espacio hacen falta seis.

Hay dos formas de describir dónde está el robot:

- **Espacio articular**: los ángulos de cada articulación (q1, q2…). Es lo que controlan los motores.
- **Espacio cartesiano**: la posición (x, y, z) y la orientación de la pinza. Es lo que le importa a la tarea.

Los problemas del **modelado cinemático** son pasar de un espacio a otro, saber qué puntos puede alcanzar el robot y detectar las posiciones en las que pierde movilidad. Para entenderlos basta con un brazo **plano de dos articulaciones**, con un eslabón de 0,40 m y otro de 0,30 m.

{{< ilustra id="ud04-robot" alt="Un brazo robot con base fija, dos articulaciones que giran un ángulo cada una, dos eslabones rígidos y la pinza en la punta." pie="Eslabones, articulaciones y pinza: con los ángulos se sabe dónde está la pinza." >}}

{{< practicas "4.2" >}}

## 3. Cinemática directa e inversa

La **{{< g "cinematica_directa" "cinemática directa" >}}** calcula la posición de la pinza a partir de los ángulos. Con trigonometría:

```python
import numpy as np
L1, L2 = 0.40, 0.30                     # longitud de los eslabones (m)
def directa(q1, q2):
    x = L1 * np.cos(q1) + L2 * np.cos(q1 + q2)
    y = L1 * np.sin(q1) + L2 * np.sin(q1 + q2)
    return x, y
directa(np.radians(20), np.radians(60))    # (0,428, 0,432)
```

La **{{< g "cinematica_inversa" "cinemática inversa" >}}** hace el camino contrario: dado un punto, calcula los ángulos. Es más difícil porque puede tener **dos soluciones** (codo arriba y codo abajo) o **ninguna**:

```python
def inversa(x, y, codo=+1):
    c2 = (x*x + y*y - L1*L1 - L2*L2) / (2 * L1 * L2)    # teorema del coseno
    if abs(c2) > 1:
        return None                                       # fuera de alcance
    q2 = codo * np.arccos(c2)
    q1 = np.arctan2(y, x) - np.arctan2(L2 * np.sin(q2), L1 + L2 * np.cos(q2))
    return q1, q2
inversa(0.5, 0.2)        # q1 = −11,5°, q2 = 80,4°  (codo abajo)
inversa(0.5, 0.2, -1)    # q1 =  55,1°, q2 = −80,4° (codo arriba)
inversa(0.8, 0.0)        # None: el brazo solo llega a 0,70 m
```

Para comprobar una inversa, se pasa el resultado por la directa y debe salir el punto de partida.

{{< animacion titulo="Directa e inversa en un brazo de dos articulaciones" alto="360" >}}
nodos:
  - {id: b, x: 120, y: 250, t: "Base", forma: circulo, r: 26, c: 3}
  - {id: k, x: 320, y: 250, t: "Codo", forma: circulo, r: 26, c: 1}
  - {id: p, x: 470, y: 250, t: "Pinza", forma: circulo, r: 26, c: 2}
  - {id: o, x: 455, y: 150, t: "← objetivo", forma: etiqueta, w: 90, c: 2}
  - {id: x, x: 520, y: 210, t: "(0,8; 0) ✕", forma: etiqueta, w: 90, c: 3}
  - {id: m, x: 320, y: 340, t: "", forma: texto, w: 560, h: 20}
flechas:
  - {id: e1, de: b, a: k}
  - {id: e2, de: k, a: p}
pasos:
  - texto: "Un brazo plano con dos eslabones de 0,40 m y 0,30 m, en reposo: los dos ángulos valen 0."
    mostrar: [b, k, p, e1, e2, m]
    cambiar: {m: "Reposo: q1 = 0°, q2 = 0°"}
  - texto: "**Cinemática directa.** Giramos el hombro 20° y el codo 60°: la trigonometría dice que la pinza queda en (0,43; 0,43)."
    mover: {k: [308, 182], p: [334, 34]}
    resaltar: [p]
    cambiar: {m: "Directa: ángulos → posición"}
  - texto: "**Cinemática inversa.** Queremos llevar la pinza al punto (0,5; 0,2). Una solución es con el codo arriba: q1 = 55,1°, q2 = −80,4°."
    mostrar: [o]
    mover: {k: [234, 86], p: [370, 150]}
    cambiar: {m: "Inversa: posición → ángulos (codo arriba)"}
  - texto: "Con el codo abajo llegamos al **mismo punto**: q1 = −11,5°, q2 = 80,4°. El programa debe elegir una, por ejemplo la que no choca o la que mueve menos los motores."
    mover: {k: [316, 290]}
    resaltar: [k]
    cambiar: {m: "Dos soluciones para el mismo punto"}
  - texto: "Un punto a 0,8 m de la base está **fuera del espacio de trabajo**: el brazo estirado solo mide 0,70 m. La inversa no tiene solución."
    mostrar: [x]
    resaltar: [x]
    cambiar: {m: "Sin solución: fuera de alcance"}
{{< /animacion >}}

### Espacio de trabajo y singularidades

El **{{< g "espacio_trabajo" "espacio de trabajo" >}}** es el conjunto de puntos que alcanza la pinza. Para este brazo es un anillo entre 0,10 m (L1 − L2) y 0,70 m (L1 + L2) de la base, recortado por los límites de giro de cada motor.

Una **singularidad** es una posición en la que el robot pierde un grado de libertad: con el brazo totalmente estirado (q2 = 0) no puede moverse hacia fuera, y cerca de ahí pequeños movimientos de la pinza exigen giros enormes de los motores. Los programas de robots evitan pasar cerca de las singularidades.

| Problema | Solución habitual |
|---|---|
| Varias soluciones de la inversa | Elegir la más cercana a la posición actual o la que respeta los límites |
| Punto fuera de alcance | Comprobarlo antes de mover y avisar |
| Singularidades | Planificar trayectorias que las rodeen |
| Robots de seis ejes sin fórmula cerrada | Métodos numéricos iterativos (jacobiana) |
| Obstáculos | Planificadores de trayectorias que buscan caminos libres (como la búsqueda de la unidad 2) |

{{< practicas "4.3" >}}

## 4. Control del movimiento

Saber los ángulos de destino no basta: hay que llegar **suavemente**, sin tirones que dañen la mecánica, y **sin pasarse**.

### Trayectorias

Una **trayectoria** describe la posición en función del tiempo. Un polinomio cúbico lleva una articulación de 0° a 90° en 2 s con velocidad cero al principio y al final:

```python
def cubica(q0, qf, T, t):
    a2 = 3 * (qf - q0) / T**2
    a3 = -2 * (qf - q0) / T**3
    return q0 + a2 * t**2 + a3 * t**3
cubica(0, 90, 2, np.linspace(0, 2, 5))    # 0 · 14,1 · 45 · 75,9 · 90
```

El robot arranca despacio, acelera en el centro y frena al llegar.

### Control PID

Cada motor tiene un **controlador** que compara la posición deseada con la medida por el sensor (el *encoder*) y decide cuánta fuerza aplicar. El más usado es el **{{< g "pid" "PID" >}}**, que suma tres términos del error *e*:

- **P** (proporcional): empuja más cuanto más lejos está. Solo P suele pasarse y oscilar.
- **I** (integral): acumula el error pasado. Corrige el error que queda cuando hay una carga constante, como el peso de la batería.
- **D** (derivativo): mira lo rápido que cambia el error y frena antes de llegar.

```python
J, b, dt = 0.05, 0.2, 0.001          # inercia (kg·m²), rozamiento y paso de simulación (s)
def simular(kp, ki, kd, carga=0.0, ref=90, T=3.0):
    ref = np.radians(ref); th = w = integ = 0.0; prev = ref; hist = []
    for _ in range(int(T / dt)):
        e = ref - th
        integ += e * dt
        der = (e - prev) / dt; prev = e
        u = np.clip(kp * e + ki * integ + kd * der, -5, 5)     # par del motor, limitado a ±5 N·m
        w += (u - b * w - carga) / J * dt                       # 2.ª ley de Newton para el giro
        th += w * dt
        hist.append(np.degrees(th))
    h = np.array(hist)
    return round(h.max() - 90, 1), round(90 - h[-1], 2)        # sobreoscilación y error final (°)
```

| Controlador | Carga | Se pasa | Error al final |
|---|---|---|---|
| P (kp = 5) | No | 43,5° | 0,2° (aún oscila) |
| PD (kp = 5, kd = 0,5) | No | 4,0° | 0° |
| PD (kp = 5, kd = 0,5) | 0,5 N·m | No llega | 5,7° |
| PID (ki = 5) | 0,5 N·m | 12,0° | 0,4° |
| PID (ki = 10) | 0,5 N·m | 23,9° | 0,01° |

Ajustar un PID es buscar un equilibrio: más integral elimina el error pero hace que se pase más. Este ajuste se llama **sintonía** y se hace con reglas prácticas, con simulación o probando con cuidado sobre el robot real.

{{< ilustra id="ud04-pid" alt="Cómo llega un motor a la posición pedida. Con ganancia baja llega tarde. Con ganancia demasiado alta se pasa y oscila. Bien ajustado llega pronto y se queda." pie="Naranja: se pasa y oscila. Azul: tarda. Verde: bien ajustado." >}}

> [!TIP]
> **Ajusta el PID en este orden:** sube P hasta que oscile un poco, añade D para calmarlo y al final un poco de I para quitar el error que queda.

{{< practicas "4.4" >}}

## 5. Programar robots

Hay tres grandes formas de programar un robot, que se combinan en la práctica:

| Técnica | Cómo se hace | Ventajas | Inconvenientes |
|---|---|---|---|
| **Guiada** | Se lleva el robot a cada punto con la consola (*teach pendant*) o empujándolo con la mano (cobots) y se graban los puntos | Muy intuitiva, no requiere saber programar | Para la producción mientras se programa; difícil de modificar |
| **Textual** | Se escribe un programa en el lenguaje del fabricante (RAPID de ABB, KRL de KUKA, URScript de Universal Robots) o en Python | Lógica compleja, sensores, comunicación con otros sistemas | Hay que saber programar; cada marca tiene su lenguaje |
| **Fuera de línea** | Se programa y se prueba en un simulador con el modelo 3D de la célula (RoboDK, Gazebo) y luego se carga en el robot | No para la producción, detecta choques antes de construir | El modelo nunca es idéntico a la realidad; requiere calibrar |

**{{< g "ros" "ROS 2" >}}** (Robot Operating System) es un conjunto de librerías y herramientas libres, no un sistema operativo, que comunica las partes de un robot (sensores, planificador, controladores) mediante mensajes entre **nodos**. Permite reutilizar componentes, como el planificador de movimiento MoveIt o el simulador Gazebo, sea cual sea la marca del robot. Un nodo en Python es así de corto:

```python
import rclpy
from rclpy.node import Node
from std_msgs.msg import String
class Estado(Node):
    def __init__(self):
        super().__init__("estado_celula")
        self.pub = self.create_publisher(String, "celula/estado", 10)
        self.create_timer(1.0, lambda: self.pub.publish(String(data="esperando bici")))
rclpy.init(); rclpy.spin(Estado())
```

En la estación de baterías, la posición de cada hueco se enseñaría de forma guiada, la lógica (qué batería coger, qué hacer si falla) iría en un programa textual, y toda la célula se probaría antes fuera de línea.

{{< practicas "4.5" >}}

## 6. Diseñar un sistema robotizado

Diseñar una célula robotizada es elegir entre opciones y justificarlo. Para la estación de cambio de baterías:

1. **Tarea.** Sacar una batería de 3 kg de la bici, dejarla en el cargador, coger una cargada y colocarla, en menos de 90 s.
2. **Robot.** Un cartesiano es barato y preciso, pero ocupa mucho; un SCARA es rápido en un plano; un cobot articulado es más caro pero flexible y puede trabajar sin vallas.
3. **Herramienta.** Pinza adaptada al asa de la batería, con sensor que confirme que la ha cogido.
4. **Sensores.** Cámara para localizar la batería (la bici nunca queda exactamente en el mismo sitio), sensor de presencia para detectar personas.
5. **Seguridad.** Normas ISO 10218 para robots industriales; en un cobot, límites de fuerza y velocidad. Al estar en la calle, la célula debe ser inaccesible mientras se mueve.
6. **Control y comunicación.** Programa de la célula, conexión con el sistema de BiciTuria para saber qué baterías están cargadas, registro de fallos.
7. **Coste y mantenimiento.** Precio, consumo, piezas de recambio y quién lo repara.

Una **matriz de decisión** pondera cada criterio y puntúa cada opción:

| Criterio (peso) | Cartesiano | SCARA | Cobot |
|---|---|---|---|
| Coste (30 %) | 3 | 2 | 1 |
| Flexibilidad ante la posición de la bici (25 %) | 1 | 1 | 3 |
| Espacio ocupado (20 %) | 1 | 3 | 2 |
| Seguridad junto a personas (25 %) | 2 | 2 | 3 |
| **Total** | **1,85** | **1,95** | **2,2** |

La decisión depende de los pesos: si el coste pesara mucho más, podría ganar el cartesiano. Por eso los pesos se acuerdan con quien encarga el proyecto antes de puntuar.

{{< practicas "4.6" >}}

## Autoevaluación

{{< quiz >}}
- q: "¿Qué calcula la cinemática directa?"
  options: ["Los ángulos necesarios para llegar a un punto", "La posición de la pinza a partir de los ángulos", "La fuerza de cada motor", "La trayectoria más corta"]
  answer: 1
  explain: "La inversa hace el camino contrario."
- q: "¿Por qué la cinemática inversa puede tener dos soluciones?"
  options: ["Porque hay dos motores", "Porque se puede llegar al mismo punto con el codo arriba o abajo", "Porque hay errores de redondeo", "Nunca tiene dos"]
  answer: 1
  explain: "El programa debe elegir una de las configuraciones."
- q: "Un brazo con eslabones de 0,40 y 0,30 m, ¿puede alcanzar un punto a 0,80 m?"
  options: ["Sí", "No: su alcance máximo es 0,70 m", "Solo con el codo abajo", "Depende del PID"]
  answer: 1
  explain: "Está fuera del espacio de trabajo."
- q: "Con carga constante, un controlador PD deja un error de 5,7°. ¿Qué término lo corrige?"
  options: ["El proporcional", "El integral", "El derivativo", "Ninguno"]
  answer: 1
  explain: "La integral acumula el error y aumenta la fuerza hasta eliminarlo."
- q: "¿Qué ventaja tiene la programación fuera de línea?"
  options: ["No necesita modelo 3D", "No para la producción y detecta choques antes de construir", "Es idéntica a la realidad", "No requiere calibrar"]
  answer: 1
  explain: "Se programa y prueba en un simulador."
- q: "¿Qué es ROS 2?"
  options: ["Un sistema operativo como Linux", "Un conjunto de librerías que comunica las partes de un robot con mensajes entre nodos", "Un lenguaje de una marca de robots", "Un robot colaborativo"]
  answer: 1
  explain: "Permite reutilizar componentes sea cual sea la marca."
{{< /quiz >}}

> [!TIP]
> **Ponte a prueba.** ¿Has terminado la unidad? Intenta ganar la medalla en el [juego](/ud04-robotica/ud04-juego/): quiz, parejas y caza de errores.
