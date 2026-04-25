# format_file.py
import csv


def file_format(resultados_alg1, resultados_alg2, archivo_salida):
    max_filas = max(len(resultados_alg1), len(resultados_alg2))

    archivo = open(archivo_salida, "w", newline="")
    writer = csv.writer(archivo)

    writer.writerow(["Ejecucion", "PSO", "ACO"])

    for i in range(max_filas):
        if i < len(resultados_alg1):
            valor_pso = resultados_alg1[i]
        else:
            valor_pso = ""

        if i < len(resultados_alg2):
            valor_aco = resultados_alg2[i]
        else:
            valor_aco = ""

        writer.writerow([i + 1, valor_pso, valor_aco])

    archivo.close()
