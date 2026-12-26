from collections import Counter

palabras = input().lower().split()

conteo = Counter(palabras)

for palabra, veces in conteo.most_common(3):
    print(f"{palabra}: {veces}")
