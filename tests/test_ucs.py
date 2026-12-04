import unittest
from core.warehouse import Warehouse
from core.ucs import ucs


class TestUCS(unittest.TestCase):
    def test_path_exists(self):
        w = Warehouse(4, 4, (0, 0), {}, {(1, 1)})
        result = ucs(w, (0, 0), (2, 2))
        self.assertTrue(result.success)
        self.assertEqual(result.cost, 4)


if __name__ == "__main__":
    unittest.main()
