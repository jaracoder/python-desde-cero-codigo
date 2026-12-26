numeros = []

for _ in range(5):
    numeros.append(int(input()))

print(*numeros[::-1])
