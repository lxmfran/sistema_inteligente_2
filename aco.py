# aco.py
import random

import numpy as np


def calcular_coste(ruta, distances):
    coste = 0

    for i in range(len(ruta)):
        ciudad_actual = ruta[i]
        ciudad_siguiente = ruta[(i + 1) % len(ruta)]
        coste += distances[ciudad_actual][ciudad_siguiente]

    return coste


def calcular_visibilidad(distances):
    num_ciudades = len(distances)
    visibilidad = np.zeros((num_ciudades, num_ciudades))

    for i in range(num_ciudades):
        for j in range(num_ciudades):
            if i != j and distances[i][j] > 0:
                visibilidad[i][j] = 1 / distances[i][j]

    return visibilidad


def elegir_siguiente_ciudad(ciudad_actual, no_visitadas, feromonas, visibilidad, alfa, beta):
    probabilidades = []
    suma = 0

    for ciudad in no_visitadas:
        valor = (feromonas[ciudad_actual][ciudad] ** alfa) * (visibilidad[ciudad_actual][ciudad] ** beta)
        probabilidades.append(valor)
        suma += valor

    if suma == 0:
        return random.choice(no_visitadas)

    ruleta = random.random() * suma
    acumulado = 0

    for i in range(len(no_visitadas)):
        acumulado += probabilidades[i]
        if acumulado >= ruleta:
            return no_visitadas[i]

    return no_visitadas[-1]


def construir_ruta(feromonas, visibilidad, alfa, beta):
    num_ciudades = len(feromonas)
    ciudad_inicial = random.randint(0, num_ciudades - 1)

    ruta = [ciudad_inicial]
    no_visitadas = list(range(num_ciudades))
    no_visitadas.remove(ciudad_inicial)

    while len(no_visitadas) > 0:
        ciudad_actual = ruta[-1]
        siguiente = elegir_siguiente_ciudad(ciudad_actual, no_visitadas, feromonas, visibilidad, alfa, beta)

        ruta.append(siguiente)
        no_visitadas.remove(siguiente)

    return ruta


def evaporar_feromonas(feromonas, rho):
    feromonas *= (1 - rho)


def depositar_feromonas(feromonas, rutas, costes, q):
    for k in range(len(rutas)):
        ruta = rutas[k]
        coste = costes[k]
        deposito = q / coste

        for i in range(len(ruta)):
            ciudad_a = ruta[i]
            ciudad_b = ruta[(i + 1) % len(ruta)]

            feromonas[ciudad_a][ciudad_b] += deposito
            feromonas[ciudad_b][ciudad_a] += deposito


def aco(distances, max_fes=10000):
    num_ciudades = len(distances)
    num_hormigas = 20

    alfa = 1
    beta = 3
    rho = 0.15
    q = 100

    feromonas = np.ones((num_ciudades, num_ciudades))
    visibilidad = calcular_visibilidad(distances)

    best_route = []
    best_cost = float("inf")
    cost_history = []
    fes = 0

    while fes < max_fes:
        rutas = []
        costes = []

        for _ in range(num_hormigas):
            if fes >= max_fes:
                break

            ruta = construir_ruta(feromonas, visibilidad, alfa, beta)
            coste = calcular_coste(ruta, distances)
            fes += 1

            rutas.append(ruta)
            costes.append(coste)

            if coste < best_cost:
                best_route = ruta.copy()
                best_cost = coste

            cost_history.append(best_cost)

        evaporar_feromonas(feromonas, rho)
        depositar_feromonas(feromonas, rutas, costes, q)

    return best_route, best_cost, cost_history
