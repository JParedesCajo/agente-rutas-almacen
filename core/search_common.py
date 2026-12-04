"""Utilidades compartidas por los algoritmos de búsqueda."""
from dataclasses import dataclass
from time import perf_counter
from typing import Callable
import heapq
from itertools import count

from .warehouse import Warehouse, Position


@dataclass
class SearchResult:
    path: list[Position] | None
    cost: float
    expanded: int
    elapsed_ms: float

    @property
    def success(self) -> bool:
        return self.path is not None


def reconstruct_path(parent: dict[Position, Position | None], goal: Position) -> list[Position]:
    path = []
    current: Position | None = goal
    while current is not None:
        path.append(current)
        current = parent[current]
    return list(reversed(path))


def graph_search(
    warehouse: Warehouse,
    start: Position,
    goal: Position,
    strategy: str,
) -> SearchResult:
    """Busca un camino de costo mínimo con BFS, UCS o A* (costos unitarios)."""
    started = perf_counter()

    if not warehouse.is_walkable(start) or not warehouse.is_walkable(goal):
        return SearchResult(None, float("inf"), 0, (perf_counter() - started) * 1000)

    if start == goal:
        return SearchResult([start], 0, 0, (perf_counter() - started) * 1000)

    parent: dict[Position, Position | None] = {start: None}
    best_cost: dict[Position, float] = {start: 0}
    expanded = 0

    if strategy == "BFS":
        from collections import deque
        frontier = deque([start])
        visited = {start}
        while frontier:
            current = frontier.popleft()
            expanded += 1
            if current == goal:
                path = reconstruct_path(parent, goal)
                return SearchResult(path, len(path) - 1, expanded,
                                    (perf_counter() - started) * 1000)
            for nxt in warehouse.neighbors(current):
                if nxt not in visited:
                    visited.add(nxt)
                    parent[nxt] = current
                    frontier.append(nxt)

    else:
        tie = count()
        def heuristic(p: Position) -> float:
            if strategy == "A*":
                return abs(p[0] - goal[0]) + abs(p[1] - goal[1])
            return 0.0

        heap = [(heuristic(start), next(tie), 0.0, start)]
        closed: set[Position] = set()

        while heap:
            _, _, cost, current = heapq.heappop(heap)
            if current in closed or cost != best_cost.get(current):
                continue
            closed.add(current)
            expanded += 1

            if current == goal:
                path = reconstruct_path(parent, goal)
                return SearchResult(path, cost, expanded,
                                    (perf_counter() - started) * 1000)

            for nxt in warehouse.neighbors(current):
                new_cost = cost + 1.0
                if new_cost < best_cost.get(nxt, float("inf")):
                    best_cost[nxt] = new_cost
                    parent[nxt] = current
                    priority = new_cost + heuristic(nxt)
                    heapq.heappush(heap, (priority, next(tie), new_cost, nxt))

    return SearchResult(None, float("inf"), expanded, (perf_counter() - started) * 1000)
