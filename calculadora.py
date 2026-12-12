"""Operaciones básicas de la calculadora (lógica separada de la web)."""


def sumar(a, b):
    """Devuelve la suma de a y b."""
    return a + b


def restar(a, b):
    """Devuelve la resta de a menos b."""
    return a - b


def multiplicar(a, b):
    """Devuelve el producto de a y b."""
    return a * b


def dividir(a, b):
    """Devuelve a dividido entre b. Lanza ValueError si b es cero."""
    if b == 0:
        raise ValueError("No se puede dividir entre cero.")
    return a / b


OPERACIONES = {
    "sumar": ("+", sumar),
    "restar": ("−", restar),
    "multiplicar": ("×", multiplicar),
    "dividir": ("÷", dividir),
}
