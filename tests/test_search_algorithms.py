import unittest

from core.warehouse import Warehouse
from core.bfs import bfs
from core.ucs import ucs
from core.astar import astar


class TestSearchAlgorithms(unittest.TestCase):

    def setUp(self):
        self.warehouse = Warehouse(
            rows=6,
            cols=6,
            depot=(0, 0),
            products={"P1": (4, 4)},
            obstacles={
                (1, 1),
                (1, 2),
                (2, 2)
            }
        )

    def test_all_algorithms_find_a_route(self):

        algorithms = [bfs, ucs, astar]

        for algorithm in algorithms:

            result = algorithm(
                self.warehouse,
                self.warehouse.depot,
                self.warehouse.products["P1"]
            )

            self.assertTrue(result.success)
            self.assertIsNotNone(result.path)

    def test_all_algorithms_find_same_optimal_cost(self):

        results = [
            bfs(self.warehouse, (0, 0), (4, 4)),
            ucs(self.warehouse, (0, 0), (4, 4)),
            astar(self.warehouse, (0, 0), (4, 4))
        ]

        costs = [result.cost for result in results]

        self.assertEqual(costs[0], costs[1])
        self.assertEqual(costs[1], costs[2])

    def test_unreachable_destination(self):

        warehouse = Warehouse(
            rows=5,
            cols=5,
            depot=(0, 0),
            products={"P1": (2, 2)},
            obstacles={
                (1, 2),
                (2, 1),
                (2, 3),
                (3, 2)
            }
        )

        for algorithm in [bfs, ucs, astar]:

            result = algorithm(
                warehouse,
                warehouse.depot,
                warehouse.products["P1"]
            )

            self.assertFalse(result.success)


if __name__ == "__main__":
    unittest.main()
