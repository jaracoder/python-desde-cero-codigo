palabras = input().split()
grupos = {}

for palabra in palabras:
    longitud = len(palabra)
    if longitud not in grupos:
        grupos[longitud] = []
    grupos[longitud].append(palabra)

for longitud in sorted(grupos):
    print(f"{longitud}:", *grupos[longitud])
