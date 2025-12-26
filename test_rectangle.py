import unittest
from rectangle import area, perimetr


class RectangleTestCase(unittest.TestCase):

    def test_area_normal(self):
        self.assertEqual(area(5, 10), 50)

    def test_area_zero(self):
        self.assertEqual(area(10, 0), 0)

    def test_perimeter_normal(self):
        self.assertEqual(perimetr(5, 10), 30)

    def test_perimeter_square(self):
        self.assertEqual(perimetr(7, 7), 28)


if __name__ == '__main__':
    unittest.main()
