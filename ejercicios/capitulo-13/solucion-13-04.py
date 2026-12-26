import math


def raiz_cuadrada(x):
    if x < 0:
        raise ValueError("Número negativo")
    return math.sqrt(x)


numero = float(input())

try:
    print(f"{raiz_cuadrada(numero):.2f}")
except ValueError as error:
    print(f"Error: {error}")
