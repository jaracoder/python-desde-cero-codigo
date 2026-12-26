tablero = []

for _ in range(3):
    fila = ["."] * 4
    tablero.append(fila)

tablero[1][2] = "X"

for fila in tablero:
    print("".join(fila))