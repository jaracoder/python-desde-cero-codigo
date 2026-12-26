numeros = [4, 3, 1, 2]

for i in range(len(numeros) - 1):
    if numeros[i] > numeros[i + 1]:
        numeros[i], numeros[i + 1] = numeros[i + 1], numeros[i]

print(numeros)