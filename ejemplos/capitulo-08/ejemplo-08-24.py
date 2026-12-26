numeros = [1, 2, 4, 5]

for numero in numeros:
    if numero % 2 == 0:
        numeros.remove(numero)

print(numeros)