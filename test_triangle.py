import unittest
from triangle import area, perimetr


class TriangleTestCase(unittest.TestCase):

    def test_perimeter_normal(self):
        self.assertEqual(perimetr(3, 4, 5), 12)

    def test_area_right_triangle(self):
        self.assertEqual(area(3, 4), 6)

    def test_area_equilateral(self):
        self.assertAlmostEqual(area(5.5, 5.5), 15.125, places=3)


if __name__ == '__main__':
    unittest.main()

