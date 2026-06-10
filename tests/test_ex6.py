import unittest
import pandas as pd
import numpy as np
from src.exercises.ex6 import fun_total_goals


class TestFunTotalGoals(unittest.TestCase):

    def test_sum_goals(self):
        # Sumatorio de goles locales y de visitantes
        data = pd.DataFrame({
            "FTHG": [4, 8, 1],
            "FTAG": [0, 5, 0]
        })

        home, away, total = fun_total_goals(data)

        self.assertEqual(home, 13)
        self.assertEqual(away, 5)
        self.assertEqual(total, 18)

    def test_is_number(self):
        # Comprobamos que nos devuelve un número
        data = pd.DataFrame({
                     "FTHG": [4, 0, 1],
                     "FTAG": [0, 5, 0]
            })

        home, away, total = fun_total_goals(data)

        self.assertIsInstance(home,  (int, np.integer))
        self.assertIsInstance(away,  (int, np.integer))
        self.assertIsInstance(total,  (int,  np.integer))


if __name__ == "__main__":
    hs
    unittest.main()