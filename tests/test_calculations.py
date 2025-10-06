import unittest
from backend.calculations.lmtd import lmtd
from backend.calculations.ntu import effectiveness_ntu

class TestCalculations(unittest.TestCase):
    def test_lmtd(self):
        self.assertAlmostEqual(lmtd(100, 80, 40, 60), 40.0, places=1)

    def test_ntu(self):
        eff = effectiveness_ntu(0.5, 2.0)
        self.assertTrue(0 < eff <= 1)

if __name__ == '__main__':
    unittest.main()

