# pso.py
import random


def calcular_coste(ruta, distances):
    coste = 0

    for i in range(len(ruta)):
        ciudad_actual = ruta[i]
        ciudad_siguiente = ruta[(i + 1) % len(ruta)]
        coste += distances[ciudad_actual][ciudad_siguiente]

    return coste


def crear_ruta_aleatoria(num_ciudades):
    ruta = list(range(num_ciudades))
    random.shuffle(ruta)
    return ruta


def aplicar_swaps(ruta, swaps):
    nueva_ruta = ruta.copy()

    for i, j in swaps:
        nueva_ruta[i], nueva_ruta[j] = nueva_ruta[j], nueva_ruta[i]

    return nueva_ruta


def swaps_hacia_objetivo(ruta_actual, ruta_objetivo):
    ruta_trabajo = ruta_actual.copy()
    swaps = []

    for i in range(len(ruta_trabajo)):
        if ruta_trabajo[i] != ruta_objetivo[i]:
            ciudad_buscada = ruta_objetivo[i]
            j = ruta_trabajo.index(ciudad_buscada)

            ruta_trabajo[i], ruta_trabajo[j] = ruta_trabajo[j], ruta_trabajo[i]
            swaps.append((i, j))

    return swaps


def seleccionar_algunos_swaps(swaps, probabilidad):
    swaps_elegidos = []

    for swap in swaps:
        if random.random() < probabilidad:
            swaps_elegidos.append(swap)

    return swaps_elegidos


def swaps_aleatorios(num_ciudades, cantidad):
    swaps = []

    for _ in range(cantidad):
        i = random.randint(0, num_ciudades - 1)
        j = random.randint(0, num_ciudades - 1)

        while i == j:
            j = random.randint(0, num_ciudades - 1)

        swaps.append((i, j))

    return swaps


def dpso(distances, max_fes=10000):
    num_ciudades = len(distances)
    num_particulas = 30

    # Probabilidades del Tema 3:
    # p1 = movimiento independiente
    # p2 = movimiento hacia pbest
    # p3 = movimiento hacia gbest
    p1 = 0.20
    p2 = 0.40
    p3 = 0.40

    particulas = []
    velocidades = []
    pbest = []
    pbest_costes = []
    cost_history = []
    fes = 0

    for _ in range(num_particulas):
        ruta = crear_ruta_aleatoria(num_ciudades)
        coste = calcular_coste(ruta, distances)
        fes += 1

        particulas.append(ruta)
        velocidades.append([])
        pbest.append(ruta.copy())
        pbest_costes.append(coste)

    mejor_indice = pbest_costes.index(min(pbest_costes))
    gbest = pbest[mejor_indice].copy()
    gbest_coste = pbest_costes[mejor_indice]

    for _ in range(fes):
        cost_history.append(gbest_coste)

    while fes < max_fes:
        for i in range(num_particulas):
            if fes >= max_fes:
                break

            ruta_actual = particulas[i]

            # Se conserva parte de la velocidad anterior.
            nueva_velocidad = seleccionar_algunos_swaps(velocidades[i], 0.5)

            r = random.random()

            if r < p1:
                # Movimiento independiente: exploracion.
                nueva_velocidad += swaps_aleatorios(num_ciudades, 2)

            elif r < p1 + p2:
                # Movimiento hacia la mejor posicion personal.
                swaps = swaps_hacia_objetivo(ruta_actual, pbest[i])
                nueva_velocidad += seleccionar_algunos_swaps(swaps, 0.5)

            else:
                # Movimiento hacia la mejor posicion global.
                swaps = swaps_hacia_objetivo(ruta_actual, gbest)
                nueva_velocidad += seleccionar_algunos_swaps(swaps, 0.5)

            if len(nueva_velocidad) == 0:
                nueva_velocidad = swaps_aleatorios(num_ciudades, 1)

            nueva_ruta = aplicar_swaps(ruta_actual, nueva_velocidad)
            nuevo_coste = calcular_coste(nueva_ruta, distances)
            fes += 1

            particulas[i] = nueva_ruta
            velocidades[i] = nueva_velocidad

            if nuevo_coste < pbest_costes[i]:
                pbest[i] = nueva_ruta.copy()
                pbest_costes[i] = nuevo_coste

            if nuevo_coste < gbest_coste:
                gbest = nueva_ruta.copy()
                gbest_coste = nuevo_coste

            cost_history.append(gbest_coste)

    return gbest, gbest_coste, cost_history
