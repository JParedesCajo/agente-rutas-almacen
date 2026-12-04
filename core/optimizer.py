"""Planificación exacta por permutaciones y caché de caminos mínimos."""
from itertools import permutations, combinations
from time import perf_counter
from .warehouse import Warehouse, Position
from .search_common import SearchResult
from .bfs import bfs
from .ucs import ucs
from .astar import astar

ALGORITHMS = {"BFS": bfs, "UCS": ucs, "A*": astar}


def _assemble(warehouse, order, lookup):
    path = [warehouse.depot]
    cost = 0
    current = warehouse.depot
    for target in [warehouse.products[name] for name in order] + [warehouse.depot]:
        result = lookup(current, target)
        if not result.success:
            return dict(success=False, order=list(order), path=None, cost=float('inf'))
        path.extend(result.path[1:])
        cost += result.cost
        current = target
    return dict(success=True, order=list(order), path=path, cost=cost)


def evaluate_order(warehouse: Warehouse, order: tuple[str, ...], algorithm: str) -> dict:
    started = perf_counter()
    search = ALGORITHMS[algorithm]
    searches = []
    def lookup(a, b):
        result = search(warehouse, a, b)
        searches.append(result)
        return result
    route = _assemble(warehouse, order, lookup)
    return _metrics(route, searches, started)


def _metrics(route, searches, started):
    return dict(route, expanded=sum(r.expanded for r in searches),
                search_ms=sum(r.elapsed_ms for r in searches),
                planning_ms=(perf_counter()-started)*1000,
                search_calls=len(searches))


def compare_routes(warehouse: Warehouse, algorithm: str) -> dict:
    warehouse.validate()
    search = ALGORITHMS[algorithm]
    order = tuple(sorted(warehouse.products, key=lambda name: int(name[1:])))
    # Baseline independiente: no comparte trabajo con la planificación optimizada.
    fixed = evaluate_order(warehouse, order, algorithm)
    started = perf_counter()
    points = [warehouse.depot] + [warehouse.products[n] for n in order]
    cache = {}
    searches = []
    for a, b in combinations(points, 2):
        result = search(warehouse, a, b)
        searches.append(result)
        cache[a, b] = result
        # Válido porque los movimientos tienen costo unitario y son simétricos.
        cache[b, a] = SearchResult(result.path[::-1] if result.success else None,
                                   result.cost, 0, 0.0)
    candidates = [_assemble(warehouse, candidate, lambda a,b: cache[a,b])
                  for candidate in permutations(order)]
    best = min(candidates, key=lambda r: r['cost'])
    optimized = _metrics(best, searches, started)
    return dict(fixed=fixed, optimized=optimized, optimization_ms=optimized['planning_ms'])
