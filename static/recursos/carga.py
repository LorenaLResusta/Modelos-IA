"""Simulación de la carga de la batería de una bici de BiciTuria.

Modelo: el estado de carga sube con la corriente y la batería se calienta
por efecto Joule (R·I²) y se enfría hacia la temperatura ambiente.
Uso: python3 carga.py [temperatura_ambiente]
"""
import sys
import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

CAP, R, CT, H = 10.0, 0.05, 400.0, 2.0   # capacidad (Ah), resistencia (Ω), capacidad térmica (J/°C), disipación (W/°C)
DT = 1.0                                  # paso de simulación (s)
I_MAX = 20.0                              # corriente máxima del cargador (A)


def simular(control, tamb=25.0, objetivo=0.8, horas=3):
    """Devuelve (minutos hasta el objetivo de carga, temperatura máxima, historial)."""
    soc, T, hist = 0.2, tamb, []
    for k in range(int(horas * 3600 / DT)):
        I = float(np.clip(control(T, soc), 0, I_MAX))
        soc = min(1.0, soc + I * DT / 3600 / CAP)
        T += (R * I * I - H * (T - tamb)) / CT * DT
        hist.append((k * DT, soc, T, I))
        if soc >= objetivo:
            break
    h = np.array(hist)
    return round(h[-1, 0] / 60, 1), round(h[:, 2].max(), 1), h


def fijo(corriente):
    return lambda T, soc: corriente


def todo_nada(apagar=44, encender=40):
    estado = {"on": True}
    def c(T, soc):
        if T > apagar:
            estado["on"] = False
        if T < encender:
            estado["on"] = True
        return I_MAX if estado["on"] else 0
    return c


def pid(kp=3, ki=0.01, ref=42):
    s = {"i": 0.0}
    def c(T, soc):
        e = ref - T
        s["i"] = float(np.clip(s["i"] + e * DT, -500, 2000))   # límite contra la saturación de la integral
        return kp * e + ki * s["i"]
    return c


def difuso():
    temp = ctrl.Antecedent(np.arange(20, 56, 0.5), "temp")
    socv = ctrl.Antecedent(np.arange(0, 1.01, 0.01), "soc")
    corr = ctrl.Consequent(np.arange(0, 20.5, 0.5), "corriente")
    temp["fria"] = fuzz.trapmf(temp.universe, [20, 20, 38, 42])
    temp["tibia"] = fuzz.trimf(temp.universe, [40, 43, 46])
    temp["caliente"] = fuzz.trapmf(temp.universe, [44, 47, 55, 55])
    socv["baja"] = fuzz.trapmf(socv.universe, [0, 0, 0.5, 0.7])
    socv["alta"] = fuzz.trapmf(socv.universe, [0.6, 0.75, 1, 1])
    corr["poca"] = fuzz.trimf(corr.universe, [0, 0, 6])
    corr["media"] = fuzz.trimf(corr.universe, [6, 12, 18])
    corr["mucha"] = fuzz.trimf(corr.universe, [14, 20, 20])
    reglas = [ctrl.Rule(temp["fria"] & socv["baja"], corr["mucha"]),
              ctrl.Rule(temp["fria"] & socv["alta"], corr["media"]),
              ctrl.Rule(temp["tibia"], corr["media"]),
              ctrl.Rule(temp["caliente"], corr["poca"])]
    sim = ctrl.ControlSystemSimulation(ctrl.ControlSystem(reglas))
    memo = {}
    def c(T, soc):
        clave = (round(T * 2) / 2, round(soc, 2))          # se redondea para no recalcular en cada segundo
        if clave not in memo:
            sim.input["temp"] = min(max(clave[0], 20), 55)
            sim.input["soc"] = clave[1]
            sim.compute()
            memo[clave] = sim.output["corriente"]
        return memo[clave]
    return c


if __name__ == "__main__":
    tamb = float(sys.argv[1]) if len(sys.argv) > 1 else 25.0
    print(f"Temperatura ambiente: {tamb} °C · objetivo: del 20 % al 80 %")
    for nombre, c in [("Fijo 10 A", fijo(10)), ("Fijo 20 A", fijo(20)), ("Todo o nada", todo_nada()),
                      ("PID", pid()), ("Difuso", difuso())]:
        minutos, tmax, _ = simular(c, tamb)
        print(f"{nombre:12} {minutos:6.1f} min  máx. {tmax:5.1f} °C")
