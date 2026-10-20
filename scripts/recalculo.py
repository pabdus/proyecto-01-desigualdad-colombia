"""Recalcula desde los microdatos las cifras que cita el README.

Lee los CSV del CNPV 2018 de los cinco departamentos (personas y viviendas)
y escribe en pantalla, en Markdown, las tablas del README. Usa solo la
biblioteca estándar y lee fila a fila, así que no hace falta cargar los
15 millones de registros en memoria.

Definiciones (diccionario oficial del DANE, catálogo 643):
- Urbano = UA_CLASE 1 (cabecera municipal); rural = 2 y 3 (centros poblados
  y rural disperso).
- P_EDADR: 1 = 0-4 años, 2 = 5-9, 3 = 10-14, 4 = 15-19 … 6 = 25-29.
- P_ALFABETA: 1 = sí, 2 = no, 9 = no informa.
- P_NIVEL_ANOSR: 7 = técnica profesional o tecnológica, 8 = universitario,
  9 = especialización, maestría o doctorado, 10 = ninguno, 99 = no informa.
- Servicios de la vivienda: 1 = sí, 2 = no, 9 = no informa (solo vienen
  informados en las viviendas ocupadas con personas presentes).

Uso:
    python scripts/recalculo.py [--data Data]

La carpeta de datos debe tener una subcarpeta por departamento
(05Antioquia, 11Bogota, 17Caldas, 27Choco, 44LaGuajira) con los ficheros
CNPV2018_5PER_A2_NN.CSV y CNPV2018_1VIV_A2_NN.CSV.
"""
import argparse
import csv
import math
import sys
from collections import Counter
from pathlib import Path

DEPTOS = {"11": "Bogotá", "05": "Antioquia", "17": "Caldas", "44": "La Guajira", "27": "Chocó"}
CARPETAS = {"05": "05Antioquia", "11": "11Bogota", "17": "17Caldas", "27": "27Choco", "44": "44LaGuajira"}
SERVICIOS = [("VA_EE", "Energía eléctrica"), ("VB_ACU", "Acueducto"), ("VC_ALC", "Alcantarillado"),
             ("VD_GAS", "Gas natural"), ("VE_RECBAS", "Recolección de basuras"), ("VF_INTERNET", "Internet")]
SUPERIOR = {7, 8, 9}


def entero(v):
    v = v.strip()
    return int(v) if v else None


def zona(ua_clase):
    return "urbano" if ua_clase == 1 else "rural"


def leer(ruta, columnas):
    with open(ruta, encoding="latin-1", newline="") as f:
        lector = csv.reader(f)
        cabecera = next(lector)
        idx = [cabecera.index(c) for c in columnas]
        for fila in lector:
            yield [entero(fila[i]) for i in idx]


def pct(a, b):
    return 100 * a / b if b else float("nan")


def fmt(x, nd=1):
    return f"{x:.{nd}f}".replace(".", ",")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default="Data", type=Path)
    datos = ap.parse_args().data
    sys.stdout.reconfigure(encoding="utf-8")

    personas = Counter()
    alfa = Counter()        # (zona, grupo de edad, P_ALFABETA)
    nivel = Counter()       # (depto, zona, P_NIVEL_ANOSR) para 25 años o más
    servicios = Counter()   # (depto, variable, valor)

    for nn in CARPETAS:
        carpeta = datos / CARPETAS[nn]
        for ua, edad, alf, niv in leer(carpeta / f"CNPV2018_5PER_A2_{nn}.CSV",
                                       ["UA_CLASE", "P_EDADR", "P_ALFABETA", "P_NIVEL_ANOSR"]):
            personas[nn] += 1
            z = zona(ua)
            if alf is not None:
                alfa[(z, "15+" if edad >= 4 else "5-14", alf)] += 1
            if edad >= 6 and niv is not None:
                nivel[(nn, z, niv)] += 1
        cols = [c for c, _ in SERVICIOS]
        for valores in leer(carpeta / f"CNPV2018_1VIV_A2_{nn}.CSV", cols):
            for c, v in zip(cols, valores):
                servicios[(nn, c, v)] += 1

    total = sum(personas.values())
    print(f"## Registros\n\nPersonas: {total:,} ({fmt(total / 1e6)} M)\n".replace(",", ".", 2))

    # --- Analfabetismo, 15 años o más, sin «no informa» ---
    def tasa(z, grupos, contar_9_como_analfabeta=False):
        si = sum(alfa[(z, g, 1)] for g in grupos)
        no = sum(alfa[(z, g, 2)] for g in grupos)
        ni = sum(alfa[(z, g, 9)] for g in grupos)
        if contar_9_como_analfabeta:
            return no + ni, si + no + ni
        return no, si + no

    print("## Analfabetismo urbano y rural\n")
    print("| Definición | Urbano | Rural | Brecha | Rural / urbano | Odds ratio (IC 95 %) |")
    print("|---|---|---|---|---|---|")
    for nombre, grupos, nueve in [("15 años o más, sin «no informa» (recomendada)", ["15+"], False),
                                  ("5 años o más, sin «no informa»", ["15+", "5-14"], False),
                                  ("Notebook: 5 años o más, «no informa» como analfabeta", ["15+", "5-14"], True)]:
        a_u, n_u = tasa("urbano", grupos, nueve)
        a_r, n_r = tasa("rural", grupos, nueve)
        p_u, p_r = a_u / n_u, a_r / n_r
        b_u, b_r = n_u - a_u, n_r - a_r
        oratio = (a_r * b_u) / (b_r * a_u)
        ee = math.sqrt(1 / a_r + 1 / b_r + 1 / a_u + 1 / b_u)
        ic = (math.exp(math.log(oratio) - 1.96 * ee), math.exp(math.log(oratio) + 1.96 * ee))
        print(f"| {nombre} | {fmt(100 * p_u, 2)} % | {fmt(100 * p_r, 2)} % | {fmt(100 * (p_r - p_u), 2)} pp "
              f"| {fmt(p_r / p_u, 2)} | {fmt(oratio, 2)} ({fmt(ic[0], 2)}–{fmt(ic[1], 2)}) |")
    print()

    # --- Educación superior, 25 años o más ---
    print("## Educación superior, 25 años o más\n")
    print("Superior = técnica profesional o tecnológica, universitaria o posgrado (códigos 7, 8 y 9);")
    print("denominador: niveles 1 a 10 (sin «no informa»).\n")
    print("| Departamento | Urbano | Rural | Brecha |")
    print("|---|---|---|---|")
    for nn, nombre in DEPTOS.items():
        fila = []
        for z in ("urbano", "rural"):
            num = sum(nivel[(nn, z, c)] for c in SUPERIOR)
            den = sum(nivel[(nn, z, c)] for c in range(1, 11))
            fila.append(pct(num, den))
        print(f"| {nombre} | {fmt(fila[0])} % | {fmt(fila[1])} % | {fmt(fila[0] - fila[1])} pp |")
    print()

    # --- Cobertura de servicios ---
    print("## Cobertura de servicios (viviendas ocupadas con personas presentes; sin «no informa»)\n")
    print("| Servicio | " + " | ".join(DEPTOS.values()) + " |")
    print("|---|" + "---|" * len(DEPTOS))
    for col, etiqueta in SERVICIOS:
        celdas = []
        for nn in DEPTOS:
            si, no = servicios[(nn, col, 1)], servicios[(nn, col, 2)]
            celdas.append(f"{fmt(pct(si, si + no))} %")
        print(f"| {etiqueta} | " + " | ".join(celdas) + " |")


if __name__ == "__main__":
    main()
