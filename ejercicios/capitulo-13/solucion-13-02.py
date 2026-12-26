texto = input()

try:
    numero = int(texto)
except ValueError:
    print("Número no válido")
else:
    print(numero * 2)
