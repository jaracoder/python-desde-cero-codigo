def extremos(numeros):
    return min(numeros), max(numeros)


bajo, alto = extremos([14, 9, 21, 17])
print(f"Entre {bajo} y {alto} grados")