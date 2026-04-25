# tsp_plotter.py
import os

import numpy as np


class TSPPlotter:

    @staticmethod
    def plot_complete(coords, route, cost, cost_history, title, file_path, show_plot):
        import matplotlib.pyplot as plt

        carpeta = os.path.dirname(file_path)
        if carpeta != "":
            os.makedirs(carpeta, exist_ok=True)

        ruta_cerrada = route.copy()
        ruta_cerrada.append(route[0])

        x = []
        y = []

        for ciudad in ruta_cerrada:
            x.append(coords[ciudad][0])
            y.append(coords[ciudad][1])

        plt.figure(figsize=(12, 5))

        plt.subplot(1, 2, 1)
        plt.plot(x, y, marker="o", linewidth=1)
        plt.title(title + f" - Coste: {cost:.2f}")
        plt.xlabel("X")
        plt.ylabel("Y")
        plt.grid(True)

        for i in range(len(coords)):
            plt.text(coords[i][0], coords[i][1], str(i), fontsize=7)

        plt.subplot(1, 2, 2)
        plt.plot(cost_history)
        plt.title("Evolucion del coste")
        plt.xlabel("Evaluaciones")
        plt.ylabel("Mejor coste")
        plt.grid(True)

        plt.tight_layout()
        plt.savefig(file_path)

        if show_plot:
            plt.show()

        plt.close()

    @staticmethod
    def plot_statistics(resultados, nombres):
        import matplotlib.pyplot as plt

        os.makedirs("fotos", exist_ok=True)

        medias = []
        mejores = []

        for lista_resultados in resultados:
            medias.append(np.mean(lista_resultados))
            mejores.append(np.min(lista_resultados))

        posiciones = np.arange(len(nombres))

        plt.figure(figsize=(10, 5))

        plt.subplot(1, 2, 1)
        plt.boxplot(resultados, labels=nombres)
        plt.title("Distribucion de resultados")
        plt.ylabel("Coste")
        plt.grid(True)

        plt.subplot(1, 2, 2)
        plt.bar(posiciones - 0.2, mejores, width=0.4, label="Best")
        plt.bar(posiciones + 0.2, medias, width=0.4, label="Mean")
        plt.xticks(posiciones, nombres)
        plt.title("Best y Mean")
        plt.ylabel("Coste")
        plt.legend()
        plt.grid(True)

        plt.tight_layout()
        plt.savefig("fotos/statistics.png")
        plt.close()
