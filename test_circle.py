import unittest
import math

from circle import area, perimeter


class CircleTestCase(unittest.TestCase):

    def test_area_normal(self):
        self.assertAlmostEqual(area(5), math.pi * 25, places=5)

    def test_area_zero(self):
        self.assertEqual(area(0), 0)

    def test_perimeter_normal(self):
        self.assertAlmostEqual(perimeter(5), 2 * math.pi * 5, places=5)


if __name__ == '__main__':
    unittest.main()