notas = [
    [7, 5, 9],
    [4, 8, 6],
]
suspensos = 0

for fila in notas:
    print(*fila)
    for nota in fila:
        if nota < 5:
            suspensos += 1

print("Suspensos:", suspensos)