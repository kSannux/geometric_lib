import unittest
from square import area, perimeter


class SquareTestCase(unittest.TestCase):

    def test_area_normal(self):
        self.assertEqual(area(6), 36)

    def test_area_zero(self):
        self.assertEqual(area(0), 0)

    def test_perimeter_normal(self):
        self.assertEqual(perimeter(6), 24)


if __name__ == '__main__':
    unittest.main()
