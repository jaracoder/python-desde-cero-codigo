cantidad = int(input())
numeros = []

for _ in range(cantidad):
    numeros.append(int(input()))

respuesta = input()

while respuesta != "fin":
    buscado = int(respuesta)
    if buscado in numeros:
        print(f"El número {buscado} existe")
    else:
        print(f"El número {buscado} no existe")
    respuesta = input()
