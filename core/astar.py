from .search_common import graph_search, SearchResult
from .warehouse import Warehouse, Position

def manhattan(a: Position, b: Position) -> int:
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def astar(warehouse: Warehouse, start: Position, goal: Position) -> SearchResult:
    """A* con heurística Manhattan, admisible para movimientos ortogonales unitarios."""
    return graph_search(warehouse, start, goal, "A*")