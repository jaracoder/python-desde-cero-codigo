numeros = []

for _ in range(10):
    numeros.append(int(input()))

total = len(numeros)

for pasada in range(total - 1):
    for i in range(total - 1 - pasada):
        if numeros[i] > numeros[i + 1]:
            numeros[i], numeros[i + 1] = numeros[i + 1], numeros[i]

print(*numeros)
