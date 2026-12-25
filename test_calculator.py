import unittest
from calculator import calculator, is_even, safe_divide


class TestCalculator(unittest.TestCase):

    # --- Задача 1: каждая операция через assertEqual ---
    def test_add(self):
        self.assertEqual(calculator(2, 3, 'add'), 5)

    def test_subtract(self):
        self.assertEqual(calculator(10, 4, 'subtract'), 6)

    def test_multiply(self):
        self.assertEqual(calculator(7, 6, 'multiply'), 42)

    def test_divide(self):
        self.assertEqual(calculator(20, 5, 'divide'), 4)

    # --- Задача 2: параметрический тест через subTest ---
    def test_is_even(self):
        cases = {
            2: True,    # положительное чётное
            7: False,   # положительное нечётное
            0: True,    # ноль — чётный
            -4: True,   # отрицательное чётное
            -3: False,  # отрицательное нечётное
            100: True,  # ещё одно положительное
        }
        for num, expected in cases.items():
            with self.subTest(num=num):
                self.assertEqual(is_even(num), expected)

    # --- Задача 3: исключение через assertRaises ---
    def test_safe_divide_zero(self):
        with self.assertRaises(ZeroDivisionError):
            safe_divide(10, 0)

    def test_safe_divide_normal(self):
        self.assertEqual(safe_divide(10, 2), 5)


if __name__ == '__main__':
    unittest.main()