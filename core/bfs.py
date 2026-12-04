from .search_common import graph_search, SearchResult
from .warehouse import Warehouse, Position

def bfs(warehouse: Warehouse, start: Position, goal: Position) -> SearchResult:
    """Breadth-First Search: Óptimo cuando todos los movimientos cuestan lo mismo."""
    return graph_search(warehouse, start, goal, "BFS")