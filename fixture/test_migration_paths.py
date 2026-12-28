import unittest
from migration_paths import route


class Contract(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(
            route([('a','b',1),('b','c',2)],'a','c'),
            ['a', 'b', 'c'],
        )

    def test_boundary(self):
        self.assertEqual(
            route([('a','b',0),('b','a',0)],'a','c'),
            None,
        )

    def test_regression(self):
        self.assertEqual(
            route([('a','c',9),('a','b',1),('b','c',3)],'a','c'),
            ['a', 'b', 'c'],
        )

    def test_interaction(self):
        self.assertEqual(
            route([('a','b',1),('b','c',1),('c','z',2),('a','y',3),('y','z',1)],'a','z'),
            ['a', 'y', 'z'],
        )

    def test_unseen(self):
        self.assertEqual(
            route([('a','z',8),('a','x',1),('x','y',1),('y','z',0)],'a','z'),
            ['a', 'x', 'y', 'z'],
        )

    def test_zero_cost_routes_prefer_fewer_hops(self):
        edges = [
            ('a', 'b', 0), ('b', 'c', 0), ('c', 'z', 0),
            ('a', 'y', 0), ('y', 'z', 0),
        ]
        self.assertEqual(route(edges, 'a', 'z'), ['a', 'y', 'z'])

    def test_equal_cost_and_hops_prefer_lexicographic_path(self):
        edges = [
            ('a', 'c', 0), ('c', 'z', 2),
            ('a', 'b', 1), ('b', 'z', 1),
        ]
        self.assertEqual(route(edges, 'a', 'z'), ['a', 'b', 'z'])
