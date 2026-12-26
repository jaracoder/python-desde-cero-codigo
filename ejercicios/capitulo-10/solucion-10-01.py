cantidad = int(input())
agenda = {}

for _ in range(cantidad):
    nombre = input()
    telefono = input()
    agenda[nombre] = telefono

buscado = input()

if buscado in agenda:
    print(agenda[buscado])
else:
    print("No encontrado")
