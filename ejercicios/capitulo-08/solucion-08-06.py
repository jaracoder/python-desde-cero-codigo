grupos = [[], []]

for notas in grupos:
    for _ in range(5):
        notas.append(int(input()))

for indice, notas in enumerate(grupos):
    media = sum(notas) / len(notas)
    print(f"El promedio para el grupo {indice + 1} es {media}")
