import unittest
from core.agent import WarehouseAgent, AgentState, is_goal
from core.warehouse import Warehouse

class TestAgent(unittest.TestCase):
    def setUp(self):
        self.w = Warehouse(4, 4, (0,0), {'P1': (2,2)}, {(1,1)})

    def test_goal_requires_return(self):
        self.assertFalse(is_goal(AgentState((2,2), frozenset()), self.w.depot))

    def test_execution(self):
        agent = WarehouseAgent(self.w)
        route = agent.solve()['optimized']
        self.assertTrue(is_goal(route['history'][-1], self.w.depot))
        self.assertEqual(len(route['history']), route['cost'] + 1)

    def test_invalid_move(self):
        with self.assertRaises(ValueError):
            WarehouseAgent(self.w).execute([(0,0),(1,1)], ['P1'])
