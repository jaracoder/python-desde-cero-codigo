alumnos = []
for _ in range(4):
    nombre = input()
    nota = int(input())
    alumnos.append((nota, nombre))

alumnos.sort(reverse=True)

for nota, nombre in alumnos:
    print(f"{nombre}: {nota}")
