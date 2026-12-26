def contar(valores):
    conteo = {}
    for valor in valores:
        conteo[valor] = conteo.get(valor, 0) + 1
    return conteo


def mas_frecuente(conteo):
    ganador = ""
    mayor = 0
    for valor, cantidad in conteo.items():
        if cantidad > mayor:
            ganador = valor
            mayor = cantidad
    return ganador, mayor


def main():
    votos = ["playa", "monte", "playa"]
    lugar, cantidad = mas_frecuente(contar(votos))
    print(lugar, cantidad)


main()