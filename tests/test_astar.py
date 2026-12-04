import unittest
from core.warehouse import Warehouse
from core.astar import astar


class TestAStar(unittest.TestCase):
    def test_manhattan_optimal_on_open_grid(self):
        w = Warehouse(5, 5, (0, 0), {}, set())
        result = astar(w, (0, 0), (3, 2))
        self.assertTrue(result.success)
        self.assertEqual(result.cost, 5)


if __name__ == "__main__":
    unittest.main()
