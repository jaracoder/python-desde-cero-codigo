notas = [[7, 5], [4, 8]]
copia = []

for fila in notas:
    copia.append(fila.copy())

copia[0][0] = 10
print(notas)