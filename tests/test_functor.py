"""Small independent oracles for the numbers printed in the Functor notes."""
from itertools import product
from pathlib import Path
import unittest


class FunctorExamples(unittest.TestCase):
    def test_chains(self):
        maps = [f"{i}{j}" for i, j in product(range(3), repeat=2) if i <= j]
        self.assertEqual(len(maps), 6)
        self.assertIn(",".join(maps), Path("wiki/Functor.md").read_text())

    def test_row_convention(self):
        def matrix(values, size):
            return [[int(value == col) for col in range(1, size + 1)] for value in values]

        f, g = (2, 1, 2), (2, 1)
        result = [[sum(x*y for x, y in zip(row, col)) for col in zip(*matrix(g, 2))]
                  for row in matrix(f, 2)]
        self.assertEqual(result, matrix([g[i-1] for i in f], 2))
        tex = r"\\".join("&".join(map(str, row)) for row in result)
        self.assertIn(tex, Path("wiki/Functor.md").read_text())

    def test_list(self):
        image = ["acbac"[i-1] for i in (1, 1, 3, 5, 4, 5, 3, 2, 4, 1)]
        note = Path("wiki/Examples/Functor examples by construction.md").read_text()
        self.assertIn(",".join(image), note)
