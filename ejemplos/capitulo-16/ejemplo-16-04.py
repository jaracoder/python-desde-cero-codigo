import math

PRECIO_METRO = 12.5


def precio(ancho, alto):
    """Devuelve lo que cuesta pintar una pared."""
    return math.ceil(ancho * alto) * PRECIO_METRO


def main():
    print(precio(3, 2.5))


if __name__ == "__main__":
    main()