def summarize_result(result: dict) -> dict:
    return {
        'Estado': 'Éxito' if result['success'] else 'Sin ruta',
        'Orden': ' → '.join(result['order']),
        'Movimientos': result['cost'] if result['success'] else None,
        'Nodos expandidos': result['expanded'],
        'Tiempo de búsqueda (ms)': round(result['search_ms'], 4),
        'Tiempo de planificación (ms)': round(result['planning_ms'], 4),
        'Llamadas de búsqueda': result['search_calls'],
    }
