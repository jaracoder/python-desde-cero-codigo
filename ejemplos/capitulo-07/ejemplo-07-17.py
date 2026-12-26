altura = 4

for fila in range(altura):
    espacios = altura - 1 - fila
    asteriscos = 2 * fila + 1
    print(" " * espacios + "*" * asteriscos)