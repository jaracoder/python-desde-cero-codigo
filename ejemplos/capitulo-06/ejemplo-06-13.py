objetivo = int(input())

for numero in range(1, 20):
    if numero * numero == objetivo:
        print("Es el cuadrado de", numero)
        break
else:
    print("No es un cuadrado de la lista")