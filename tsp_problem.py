# tsp_problem.py
import math

import numpy as np


def parse_tsp_file(file_path):
    archivo = open(file_path, "r")
    lineas = archivo.readlines()
    archivo.close()

    dimension = 0
    edge_weight_type = ""
    edge_weight_format = ""

    for linea in lineas:
        linea = linea.strip()

        if linea.startswith("DIMENSION"):
            dimension = int(linea.replace(":", " ").split()[-1])

        elif linea.startswith("EDGE_WEIGHT_TYPE"):
            edge_weight_type = linea.replace(":", " ").split()[-1]

        elif linea.startswith("EDGE_WEIGHT_FORMAT"):
            edge_weight_format = linea.replace(":", " ").split()[-1]

    if edge_weight_type == "EUC_2D":
        coords = leer_coordenadas(lineas, "NODE_COORD_SECTION", dimension)
        distances = calcular_matriz_euc_2d(coords)
        return coords, distances

    if edge_weight_type == "EXPLICIT":
        distances = leer_matriz_explicita(lineas, dimension, edge_weight_format)
        coords = leer_coordenadas(lineas, "DISPLAY_DATA_SECTION", dimension)
        return coords, distances

    print("Tipo de archivo no soportado:", edge_weight_type)
    return [], np.array([])


def leer_coordenadas(lineas, nombre_seccion, dimension):
    coords = []
    leyendo = False

    for linea in lineas:
        linea = linea.strip()

        if linea == nombre_seccion:
            leyendo = True
            continue

        if leyendo:
            if linea == "EOF" or linea == "" or linea.endswith("_SECTION"):
                break

            partes = linea.split()

            if len(partes) >= 3:
                x = float(partes[1])
                y = float(partes[2])
                coords.append((x, y))

            if len(coords) == dimension:
                break

    if len(coords) == 0:
        for i in range(dimension):
            coords.append((i, 0))

    return coords


def calcular_matriz_euc_2d(coords):
    num_ciudades = len(coords)
    distances = np.zeros((num_ciudades, num_ciudades))

    for i in range(num_ciudades):
        for j in range(num_ciudades):
            x1 = coords[i][0]
            y1 = coords[i][1]
            x2 = coords[j][0]
            y2 = coords[j][1]

            distancia = math.sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)
            distances[i][j] = int(distancia + 0.5)

    return distances


def leer_matriz_explicita(lineas, dimension, edge_weight_format):
    numeros = []
    leyendo = False

    for linea in lineas:
        linea = linea.strip()

        if linea == "EDGE_WEIGHT_SECTION":
            leyendo = True
            continue

        if leyendo:
            if linea == "DISPLAY_DATA_SECTION" or linea == "EOF":
                break

            partes = linea.split()

            for valor in partes:
                numeros.append(int(valor))

    distances = np.zeros((dimension, dimension))

    if edge_weight_format == "LOWER_DIAG_ROW":
        contador = 0

        for i in range(dimension):
            for j in range(i + 1):
                distances[i][j] = numeros[contador]
                distances[j][i] = numeros[contador]
                contador += 1

    else:
        contador = 0

        for i in range(dimension):
            for j in range(dimension):
                distances[i][j] = numeros[contador]
                contador += 1

    return distances
