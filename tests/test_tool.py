import unittest

from tool import assess, read


class ToolTest(unittest.TestCase):
    def test_examples_and_edge_cases(self):
        data = read('example.json')
        self.assertFalse(assess(data)[1])
        data['checks']['approval'] = 'signed record'
        self.assertTrue(assess(data)[1])
        del data['checks']['shadow']
        with self.assertRaises(ValueError):
            assess(data)
