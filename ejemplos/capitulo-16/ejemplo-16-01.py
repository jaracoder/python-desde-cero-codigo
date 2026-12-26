cantidad = int(input())

for _ in range(cantidad):
    partes = input().split()
    if partes[0] == "saludar":
        print("Hola,", partes[1])
    elif partes[0] == "sumar":
        print(int(partes[1]) + int(partes[2]))