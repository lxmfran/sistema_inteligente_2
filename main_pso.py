# main_pso.py
import numpy as np

from pso import dpso
from tsp_problem import parse_tsp_file


FILE_PATH = "d493.tsp"
MAX_FES = 1000000

print(f"Cargando {FILE_PATH}")

coords, distances = parse_tsp_file(FILE_PATH)
print(f"Se han cargado {len(coords)} ciudades")

print("Iniciando PSO...")

best_route, best_cost, cost_history = dpso(distances, max_fes=MAX_FES)

print("\n--- FIN DEL ALGORITMO ---")
print(f"Coste: {best_cost:.2f}")

if len(best_route) > 20:
    print(f"Ruta (inicio): {best_route[:10]} ... {best_route[-10:]}")
else:
    print(f"Ruta: {best_route}")
