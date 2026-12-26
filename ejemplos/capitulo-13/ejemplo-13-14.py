def sumar_pares(numeros):
    total = 0
    for n in numeros:
        if n % 2 == 0:
            total = n
        print(f"{n=} {total=}")
    return total


print(sumar_pares([2, 5, 4]))