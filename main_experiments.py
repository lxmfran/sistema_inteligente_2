# main_experiments.py
import os

import numpy as np

from tsp_problem import parse_tsp_file
from pso import dpso
from aco import aco
from format_file import file_format
from tsp_plotter import TSPPlotter


def calcular_metricas(resultados, optimo_real):
    best = np.min(resultados)
    mean = np.mean(resultados)
    gap = ((best - optimo_real) / optimo_real) * 100
    re = ((mean - optimo_real) / optimo_real) * 100
    dpp = ((mean - best) / best) * 100

    return best, mean, gap, re, dpp


FILE_PATH = "eil51.tsp"
OPTIMO_CONOCIDO = 426.0

print(f"Cargando instancia: {FILE_PATH}")
coords, distances = parse_tsp_file(FILE_PATH)

NUM_EJECUCIONES = 10
MAX_FES = 10000

print(f"\nINICIANDO EXPERIMENTO: {NUM_EJECUCIONES} EJECUCIONES INDEPENDIENTES")
print("-" * 60)

resultados_pso = []
solution_pso = []
history_pso = []

for ejecucion in range(NUM_EJECUCIONES):
    print(f"PSO - Ejecucion {ejecucion + 1}")

    best_route, best_cost, cost_history = dpso(distances, max_fes=MAX_FES)

    resultados_pso.append(best_cost)
    solution_pso.append(best_route)
    history_pso.append(cost_history)

    print(f"Coste PSO: {best_cost:.2f}")

print("-" * 60)

resultados_aco = []
solution_aco = []
history_aco = []

for ejecucion in range(NUM_EJECUCIONES):
    print(f"ACO - Ejecucion {ejecucion + 1}")

    best_route, best_cost, cost_history = aco(distances, max_fes=MAX_FES)

    resultados_aco.append(best_cost)
    solution_aco.append(best_route)
    history_aco.append(cost_history)

    print(f"Coste ACO: {best_cost:.2f}")

print("-" * 60)

# --- CALCULO DE METRICAS Y RESULTADOS ---
best_pso, mean_pso, gap_pso, re_pso, dpp_pso = calcular_metricas(resultados_pso, OPTIMO_CONOCIDO)
best_aco, mean_aco, gap_aco, re_aco, dpp_aco = calcular_metricas(resultados_aco, OPTIMO_CONOCIDO)

print("\n--- TABLA DE RESULTADOS ---")
print(f"{'Algoritmo':<12} {'Best':>12} {'Mean':>12} {'Gap (%)':>12} {'RE (%)':>12} {'DPP (%)':>12}")
print("-" * 76)
print(f"{'PSO':<12} {best_pso:>12.2f} {mean_pso:>12.2f} {gap_pso:>12.2f} {re_pso:>12.2f} {dpp_pso:>12.2f}")
print(f"{'ACO':<12} {best_aco:>12.2f} {mean_aco:>12.2f} {gap_aco:>12.2f} {re_aco:>12.2f} {dpp_aco:>12.2f}")

# --- GRAFICAS Y EXPORTACION ---
os.makedirs("fotos", exist_ok=True)

i = resultados_pso.index(best_pso)
j = resultados_aco.index(best_aco)

TSPPlotter.plot_complete(coords, solution_pso[i], best_pso, history_pso[i], "Best PSO", "fotos/PSO.png", False)
TSPPlotter.plot_complete(coords, solution_aco[j], best_aco, history_aco[j], "Best ACO", "fotos/ACO.png", False)
TSPPlotter.plot_statistics([resultados_pso, resultados_aco], ["PSO", "ACO"])

file_format(resultados_pso, resultados_aco, "results.csv")

print("\nGraficas guardadas en la carpeta fotos")
print("Resultados guardados en results.csv")
