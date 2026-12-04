import unittest
from itertools import permutations
from core.optimizer import compare_routes, evaluate_order
from evaluation.test_scenarios import sample_scenarios

class TestOptimizer(unittest.TestCase):
    def test_exact_cost_all_scenarios(self):
        for name, w in sample_scenarios().items():
            for algorithm in ('BFS','UCS','A*'):
                with self.subTest(name=name, algorithm=algorithm):
                    result = compare_routes(w, algorithm)
                    expected = min(evaluate_order(w, order, algorithm)['cost'] for order in permutations(w.products))
                    self.assertEqual(result['optimized']['cost'], expected)
                    self.assertLessEqual(expected, result['fixed']['cost'])
                    n = len(w.products)+1
                    self.assertEqual(result['optimized']['search_calls'], n*(n-1)//2)

    def test_failed_search_metrics(self):
        result = compare_routes(sample_scenarios()['Inalcanzable'], 'BFS')['optimized']
        self.assertFalse(result['success'])
        self.assertGreater(result['expanded'], 0)
