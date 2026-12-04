"""Evaluación experimental de BFS, UCS y A*."""

import pandas as pd

from core.optimizer import compare_routes


def run_benchmark(scenarios):
    """
    Ejecuta los algoritmos en todos los escenarios.

    scenarios:
        Diccionario con el nombre de cada escenario
        y su objeto Warehouse.
    """

    algorithms = ["BFS", "UCS", "A*"]
    records = []

    for scenario_name, warehouse in scenarios.items():

        for algorithm in algorithms:

            comparison = compare_routes(warehouse, algorithm)

            for mode in ["fixed", "optimized"]:

                result = comparison[mode]

                records.append({
                    "Escenario": scenario_name,
                    "Algoritmo": algorithm,
                    "Tipo de recorrido": (
                        "Orden fijo"
                        if mode == "fixed"
                        else "Orden optimizado"
                    ),
                    "Estado": (
                        "Éxito"
                        if result["success"]
                        else "Sin solución"
                    ),
                    "Movimientos": (
                        result["cost"]
                        if result["success"]
                        else None
                    ),
                    "Nodos expandidos": result["expanded"],
                    "Tiempo de búsqueda (ms)": round(
                        result["search_ms"], 4
                    )
                })

    return pd.DataFrame(records)
