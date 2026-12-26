votos = ["playa", "monte", "playa"]
conteo = {}

for lugar in votos:
    conteo[lugar] = conteo.get(lugar, 0) + 1

print(conteo)