simbolo = input()
ancho = int(input())

for fila in range(ancho):
    if fila == 0 or fila == ancho - 1:
        print(simbolo * ancho)
    else:
        print(simbolo + " " * (ancho - 2) + simbolo)
