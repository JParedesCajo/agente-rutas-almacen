"""Representación y validación del almacén como una cuadrícula."""
from dataclasses import dataclass
from typing import Iterable

Position = tuple[int, int]


@dataclass
class Warehouse:
    rows: int
    cols: int
    depot: Position
    products: dict[str, Position]
    obstacles: set[Position]

    def validate(self) -> None:
        if self.rows < 2 or self.cols < 2:
            raise ValueError("El almacén debe tener al menos 2 filas y 2 columnas.")
        if not 1 <= len(self.products) <= 3:
            raise ValueError("El pedido debe contener de 1 a 3 productos.")
        if not self.in_bounds(self.depot):
            raise ValueError("El despacho está fuera de los límites del almacén.")
        if self.depot in self.obstacles:
            raise ValueError("El despacho no puede estar sobre un obstáculo.")
        if self.depot in self.products.values():
            raise ValueError("Un producto no puede ocupar la celda del despacho.")
        if len(set(self.products.values())) != len(self.products):
            raise ValueError("Cada producto debe ocupar una celda diferente.")
        for name, pos in self.products.items():
            if name not in {"P1", "P2", "P3"}:
                raise ValueError(f"Identificador de producto inválido: {name}.")
            if not self.in_bounds(pos):
                raise ValueError(f"{name} está fuera de los límites del almacén.")
            if pos in self.obstacles:
                raise ValueError(f"{name} está ubicado sobre un obstáculo.")
        for pos in self.obstacles:
            if not self.in_bounds(pos):
                raise ValueError(f"El obstáculo {pos} está fuera del almacén.")

    def in_bounds(self, pos: Position) -> bool:
        r, c = pos
        return 0 <= r < self.rows and 0 <= c < self.cols

    def is_walkable(self, pos: Position) -> bool:
        return self.in_bounds(pos) and pos not in self.obstacles

    def neighbors(self, pos: Position) -> list[Position]:
        r, c = pos
        candidates = [(r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)]
        return [p for p in candidates if self.is_walkable(p)]

    @classmethod
    def from_grid(cls, grid: list[list[str]]) -> "Warehouse":
        rows = len(grid)
        cols = len(grid[0]) if rows else 0
        depots: list[Position] = []
        products: dict[str, Position] = {}
        obstacles: set[Position] = set()

        for r, row in enumerate(grid):
            if len(row) != cols:
                raise ValueError("Todas las filas deben tener la misma cantidad de columnas.")
            for c, raw in enumerate(row):
                value = str(raw).strip().upper()
                if value in ("D", "DESPACHO"):
                    depots.append((r, c))
                elif value in ("#", "X", "OBSTACULO", "OBSTÁCULO"):
                    obstacles.add((r, c))
                elif value.startswith("P") and value[1:].isdigit():
                    if value in products:
                        raise ValueError(f"El identificador {value} está repetido.")
                    products[value] = (r, c)
                elif value not in ("", ".", "-", "0"):
                    raise ValueError(
                        f"Símbolo no reconocido en fila {r + 1}, columna {c + 1}: {value}"
                    )

        if len(depots) != 1:
            raise ValueError("Debe existir exactamente una celda de despacho, identificada con D.")
        warehouse = cls(rows, cols, depots[0], products, obstacles)
        warehouse.validate()
        return warehouse
