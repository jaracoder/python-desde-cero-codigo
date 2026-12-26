notas = {"Luis": 6, "Ana": 7, "Eva": 9}
parejas = []

for nombre, nota in notas.items():
    parejas.append((nota, nombre))

parejas.sort(reverse=True)

for nota, nombre in parejas:
    print(f"{nombre}: {nota}")