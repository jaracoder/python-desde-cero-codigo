conteo = {"playa": 2, "monte": 1}
ganador = ""
mayor = 0

for lugar, cantidad in conteo.items():
    if cantidad > mayor:
        ganador = lugar
        mayor = cantidad

print(ganador, mayor)