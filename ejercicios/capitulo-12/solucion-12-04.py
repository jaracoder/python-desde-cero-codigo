def cuadrado(n):
    return n ** 2


def es_par(n):
    return n % 2 == 0


def main():
    n = int(input())
    print(f"Cuadrado: {cuadrado(n)}")
    print(f"Par: {es_par(n)}")


if __name__ == "__main__":
    main()
