palabras = input().lower().split()

conteo = {}
for palabra in palabras:
    conteo[palabra] = conteo.get(palabra, 0) + 1

for palabra in sorted(conteo):
    print(f"{palabra}: {conteo[palabra]}")
