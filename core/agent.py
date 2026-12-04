"""Agente basado en objetivos: planificación y ejecución simulada."""
from dataclasses import dataclass
from .warehouse import Position, Warehouse


@dataclass(frozen=True)
class AgentState:
    position: Position
    pending_products: frozenset[str]


def is_goal(state: AgentState, depot: Position) -> bool:
    return not state.pending_products and state.position == depot


class WarehouseAgent:
    def __init__(self, warehouse: Warehouse, algorithm: str = "A*"):
        warehouse.validate()
        self.warehouse = warehouse
        self.algorithm = algorithm
        self.state = AgentState(warehouse.depot, frozenset(warehouse.products))

    def plan(self) -> dict:
        from .optimizer import compare_routes
        return compare_routes(self.warehouse, self.algorithm)

    def execute(self, path: list[Position], order: list[str]) -> list[AgentState]:
        """Recoge según el orden planificado; pasar por otro producto no lo recoge."""
        w = self.warehouse
        if not path or path[0] != w.depot:
            raise ValueError("La ruta debe comenzar en el despacho.")
        if len(order) != len(w.products) or set(order) != set(w.products):
            raise ValueError("El orden debe incluir cada producto exactamente una vez.")
        state = AgentState(w.depot, frozenset(w.products))
        history = [state]
        index = 0
        for position in path[1:]:
            if position not in w.neighbors(state.position):
                raise ValueError(f"Movimiento inválido: {state.position} -> {position}")
            pending = state.pending_products
            if index < len(order) and position == w.products[order[index]]:
                pending = pending - {order[index]}
                index += 1
            state = AgentState(position, pending)
            history.append(state)
        if not is_goal(state, w.depot):
            raise ValueError("La ruta no completa el objetivo del agente.")
        self.state = state
        return history

    def solve(self) -> dict:
        result = self.plan()
        for mode in ("fixed", "optimized"):
            route = result[mode]
            route["history"] = self.execute(route["path"], route["order"]) if route["success"] else []
        return result
