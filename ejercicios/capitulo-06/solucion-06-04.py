mayor = int(input())
menor = int(input())

numero = mayor
if numero % 2 == 0:
    numero -= 1  # El recorrido debe empezar en un impar

while numero >= menor:
    print(numero, end=" ")
    numero -= 2
print()
