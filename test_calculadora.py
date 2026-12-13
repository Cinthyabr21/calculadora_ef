"""Pruebas unitarias de la calculadora.

Objetivo: comprobar que las operaciones básicas devuelven el resultado correcto.
Procedimiento: cada prueba entrega valores conocidos a una función y compara
el resultado obtenido con el esperado.
Recursos: módulo unittest (incluido en Python).
Ejecución: python -m unittest -v
"""
import unittest

from calculadora import dividir, multiplicar, restar, sumar


class TestCalculadora(unittest.TestCase):
    """Casos de prueba de las cuatro operaciones."""

    def test_sumar(self):
        """Suma: 2 + 3 debe dar 5."""
        self.assertEqual(sumar(2, 3), 5)

    def test_restar(self):
        """Resta: 5 - 8 debe dar -3 (resultado negativo)."""
        self.assertEqual(restar(5, 8), -3)

    def test_multiplicar(self):
        """Multiplicación: 2.5 x 4 debe dar 10."""
        self.assertEqual(multiplicar(2.5, 4), 10)

    def test_dividir(self):
        """División: 10 / 4 debe dar 2.5."""
        self.assertEqual(dividir(10, 4), 2.5)

    def test_dividir_entre_cero(self):
        """División entre cero: debe lanzar ValueError."""
        with self.assertRaises(ValueError):
            dividir(1, 0)


if __name__ == "__main__":
    unittest.main()
