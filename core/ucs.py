from .search_common import graph_search, SearchResult
from .warehouse import Warehouse, Position


def ucs(warehouse: Warehouse, start: Position, goal: Position) -> SearchResult:
    """Uniform Cost Search: expande primero el menor costo acumulado."""
    return graph_search(warehouse, start, goal, "UCS")
