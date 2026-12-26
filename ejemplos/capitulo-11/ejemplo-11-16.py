votos = ["playa", "monte", "playa"]
conteo = {}

for lugar in votos:
    conteo[lugar] = conteo.get(lugar, 0) + 1

ganador = ""
mayor = 0

for lugar, cantidad in conteo.items():
    if cantidad > mayor:
        ganador = lugar
        mayor = cantidad

print(ganador, mayor)