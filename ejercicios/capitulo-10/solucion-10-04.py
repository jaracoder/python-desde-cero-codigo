cantidad = int(input())
notas = {}

for _ in range(cantidad):
    nombre, nota = input().split()
    if nombre not in notas:
        notas[nombre] = []
    notas[nombre].append(int(nota))

for nombre in sorted(notas):
    media = sum(notas[nombre]) / len(notas[nombre])
    print(f"{nombre}: {media:.2f}")
