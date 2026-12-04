import unittest
from core.warehouse import Warehouse

class TestWarehouse(unittest.TestCase):
    def test_empty_order(self):
        with self.assertRaises(ValueError):
            Warehouse.from_grid([['D','.'],['.','.']])

    def test_invalid_product(self):
        with self.assertRaises(ValueError):
            Warehouse.from_grid([['D','P4'],['.','.']])

    def test_valid_grid(self):
        w = Warehouse.from_grid([['D','P1'],['#','.']])
        self.assertEqual(w.neighbors(w.depot), [(0,1)])
