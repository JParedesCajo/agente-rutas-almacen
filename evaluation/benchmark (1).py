"""Evaluación repetida de la planificación; tiempos expresados como medianas."""
from statistics import median
import pandas as pd
from core.agent import WarehouseAgent
from .metrics import summarize_result


def run_benchmark(scenarios, repetitions=10):
    if repetitions < 1:
        raise ValueError('Se requiere al menos una repetición.')
    records = []
    for name, warehouse in scenarios.items():
        for algorithm in ('BFS', 'UCS', 'A*'):
            agent = WarehouseAgent(warehouse, algorithm)
            runs = [agent.solve() for _ in range(repetitions)]
            for mode in ('fixed', 'optimized'):
                result = dict(runs[0][mode])
                for field in ('search_ms', 'planning_ms'):
                    result[field] = median(run[mode][field] for run in runs)
                row = summarize_result(result)
                row['Estado'] = 'Éxito' if result['success'] else 'Sin solución'
                records.append({'Escenario': name, 'Algoritmo': algorithm,
                                'Tipo de recorrido': 'Orden fijo' if mode == 'fixed' else 'Orden optimizado',
                                'Repeticiones': repetitions, **row})
    return pd.DataFrame(records)
