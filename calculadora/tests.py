from django.test import TestCase

from .calculator import Calculator


class CalculatorTestCase(TestCase):
    def setUp(self):
        # Cria a calculadora para todos os testes usarem
        self.calc = Calculator()

    def test_add(self):
        self.assertEqual(self.calc.add(2, 3), 5)

    def test_subtract(self):
        self.assertEqual(self.calc.subtract(10, 5), 5)
        self.assertEqual(self.calc.subtract(0, 5), -5)

    def test_multiply(self):
        self.assertEqual(self.calc.multiply(3, 4), 12)
        self.assertEqual(self.calc.multiply(5, 0), 0)

    def test_divide(self):
        self.assertEqual(self.calc.divide(10, 2), 5)
        self.assertEqual(self.calc.divide(9, 3), 3)

    def test_divide_by_zero(self):
        # Teste se o erro ValueError é realmente disparado ao dividir por 0
        with self.assertRaises(ValueError):
            self.calc.divide(10, 0)