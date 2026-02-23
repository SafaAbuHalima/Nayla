import unittest
from subtract import subtract


class TestSubtract(unittest.TestCase):

    def test_subtract_numbers(self):
        self.assertEqual(subtract(10, 4), 6)


if _name_ == "_main_":
    unittest.main()