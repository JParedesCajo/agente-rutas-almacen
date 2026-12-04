import unittest
from core.warehouse import Warehouse
from core.bfs import bfs


class TestBFS(unittest.TestCase):
    def test_shortest_path_open_grid(self):
        w = Warehouse(4, 4, (0, 0), {}, set())
        result = bfs(w, (0, 0), (2, 2))
        self.assertTrue(result.success)
        self.assertEqual(result.cost, 4)


if __name__ == "__main__":
    unittest.main()
