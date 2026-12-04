import copy
import unittest
from total import total_centimes


class TotalTests(unittest.TestCase):
    def test_multiple_lines(self):
        self.assertEqual(total_centimes([
            {"price_centimes": 1000, "quantity": 3},
            {"price_centimes": 250, "quantity": 2},
        ]), 3500)

    def test_empty_cart(self):
        self.assertEqual(total_centimes([]), 0)

    def test_zero_quantity(self):
        self.assertEqual(total_centimes([
            {"price_centimes": 1000, "quantity": 0},
        ]), 0)

    def test_input_not_modified(self):
        lines = [{"price_centimes": 1000, "quantity": 3}]
        snapshot = copy.deepcopy(lines)
        total_centimes(lines)
        self.assertEqual(lines, snapshot)

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            total_centimes([{"price_centimes": 1000, "quantity": -2}])

    def test_negative_even_if_total_cancels(self):
        with self.assertRaises(ValueError):
            total_centimes([
                {"price_centimes": 1000, "quantity": 1},
                {"price_centimes": 1000, "quantity": -1},
            ])


if __name__ == "__main__":
    unittest.main()
